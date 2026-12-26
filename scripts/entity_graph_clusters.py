#!/usr/bin/env python3
"""entity_graph_clusters.py - county-agnostic multi-hop entity-graph clustering.

Standard library only. Reads one or more edge-list CSVs with columns
    source_type,source_id,source_label,edge_type,target_type,target_id,target_label,dataset,citation
builds an undirected multigraph, prunes configurable hub nodes (commercial
registered-agent mills, PO-box / mail drops, government buildings, and any
address/agent/officer/person node whose degree exceeds --max-hub-degree), logs
every pruned hub transparently, then computes connected components and reports
multi-hop clusters that span two or more distinct datasets.

Every cluster is an anomaly / lead requiring primary-record verification, never
proof of wrongdoing. Shared names, agents, or addresses can be coincidental.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict, deque
from pathlib import Path

EDGE_FIELDS = [
    "source_type", "source_id", "source_label", "edge_type",
    "target_type", "target_id", "target_label", "dataset", "citation",
]

DEFAULT_EXCLUDE_HUBS = [
    "CT CORPORATION", "C T CORPORATION", "CORPORATION SERVICE COMPANY", "CSC",
    "REGISTERED AGENTS INC", "NORTHWEST REGISTERED AGENT", "INCFILE", "LEGALZOOM",
    "COGENCY GLOBAL", "INCORP SERVICES", "UNITED STATES CORPORATION AGENTS",
    "NATIONAL REGISTERED AGENTS", "CAPITOL CORPORATE SERVICES", "ROCKET LAWYER",
    "HARBOR COMPLIANCE", "BUSINESS FILINGS", "CORPORATE CREATIONS",
]

DEFAULT_HUB_PATTERNS = [
    r"\bP\.?\s*O\.?\s*BOX\b", r"\bPOST OFFICE BOX\b", r"\bPOB\b",
    r"\bUPS STORE\b", r"\bMAILBOX(ES)?\b", r"\bMAIL DROP\b", r"\bPMB\b",
]

csv.field_size_limit(50_000_000)


def norm_text(s):
    u = (s or "").upper().replace("&", " AND ")
    u = re.sub(r"[.'`]", "", u)
    u = re.sub(r"[^A-Z0-9]+", " ", u)
    return " ".join(u.split())


def read_edges(paths):
    edges = []
    for p in paths:
        with open(p, newline="", encoding="utf-8-sig") as fh:
            rdr = csv.DictReader(fh)
            missing = [f for f in EDGE_FIELDS if f not in (rdr.fieldnames or [])]
            if missing:
                raise SystemExit("edge file " + str(p) + " missing columns: " + ",".join(missing))
            for i, r in enumerate(rdr, start=2):
                e = {k: (r.get(k) or "").strip() for k in EDGE_FIELDS}
                if not e["source_id"] or not e["target_id"]:
                    continue
                e["_file"] = Path(p).name
                e["_row"] = i
                edges.append(e)
    return edges


def load_exclude_list(spec):
    items = list(DEFAULT_EXCLUDE_HUBS)
    if spec:
        p = Path(spec)
        if p.exists():
            for line in p.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if line and not line.startswith("#"):
                    items.append(line)
        else:
            items.extend(x.strip() for x in spec.split(",") if x.strip())
    return items


def write_csv(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})


class UF:
    def __init__(self):
        self.p = {}

    def find(self, x):
        self.p.setdefault(x, x)
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            if rb < ra:
                ra, rb = rb, ra
            self.p[rb] = ra


def bfs_dist(start, adj, allowed):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v in allowed and v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def diameter_and_path(nodes, adj):
    """Exact diameter for small components; double-sweep lower bound otherwise."""
    nodes = sorted(nodes)
    allowed = set(nodes)
    if len(nodes) <= 400:
        best = (0, nodes[0], nodes[0])
        ecc = {}
        for s in nodes:
            d = bfs_dist(s, adj, allowed)
            far = max(sorted(d), key=lambda k: (d[k], k))
            ecc[s] = d[far]
            if d[far] > best[0]:
                best = (d[far], s, far)
        return best
    d0 = bfs_dist(nodes[0], adj, allowed)
    a = max(sorted(d0), key=lambda k: (d0[k], k))
    d1 = bfs_dist(a, adj, allowed)
    b = max(sorted(d1), key=lambda k: (d1[k], k))
    return (d1[b], a, b)


def shortest_path(a, b, adj, allowed):
    prev = {a: None}
    q = deque([a])
    while q:
        u = q.popleft()
        if u == b:
            break
        for v in sorted(adj[u]):
            if v in allowed and v not in prev:
                prev[v] = u
                q.append(v)
    if b not in prev:
        return [a]
    path = []
    cur = b
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    return list(reversed(path))


def run(args):
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    edges = read_edges(args.edges)
    hub_types = set(t.strip() for t in args.hub_types.split(",") if t.strip())
    exclude_names = [norm_text(x) for x in load_exclude_list(args.exclude_hubs)]
    exclude_names = [x for x in exclude_names if x]
    patterns = list(DEFAULT_HUB_PATTERNS)
    if args.hub_label_regex:
        patterns.extend(args.hub_label_regex)
    compiled = [re.compile(p, re.I) for p in patterns]

    nodes = {}
    nbrs = defaultdict(set)
    inc = defaultdict(list)
    for idx, e in enumerate(edges):
        s = e["source_type"] + ":" + e["source_id"]
        t = e["target_type"] + ":" + e["target_id"]
        nodes.setdefault(s, {"type": e["source_type"], "id": e["source_id"], "label": e["source_label"]})
        nodes.setdefault(t, {"type": e["target_type"], "id": e["target_id"], "label": e["target_label"]})
        if s != t:
            nbrs[s].add(t)
            nbrs[t].add(s)
        inc[s].append(idx)
        inc[t].append(idx)

    degree = {n: len(nbrs[n]) for n in nodes}
    pruned = {}
    for n in sorted(nodes):
        info = nodes[n]
        if degree[n] == 0:
            continue  # isolated nodes (e.g. dataset-membership self-loops only) cannot bridge clusters
        lab_norm = norm_text(info["label"]) or norm_text(info["id"])
        raw_label = info["label"] or info["id"]
        reason = ""
        for pat in exclude_names:
            if info["type"] in hub_types or info["type"] in {"organization", "vendor", "entity"}:
                if info["type"] in hub_types:
                    # agents/addresses: exact, prefix, or whole-phrase containment
                    hit = lab_norm == pat or lab_norm.startswith(pat + " ") or (" " + pat + " ") in (" " + lab_norm + " ")
                    if len(pat) <= 3 and not (lab_norm == pat or lab_norm.startswith(pat + " ")):
                        hit = False
                else:
                    # organizations: exact or prefix only, so descriptive labels that merely
                    # mention a government body are not pruned
                    hit = lab_norm == pat or lab_norm.startswith(pat + " ")
                if hit:
                    reason = "exclude_list:" + pat
                    break
        if not reason and info["type"] in hub_types:
            for rx in compiled:
                if rx.search(raw_label) or rx.search(info["id"]):
                    reason = "hub_label_pattern:" + rx.pattern
                    break
        if not reason and info["type"] in hub_types and degree[n] > args.max_hub_degree:
            reason = "degree_" + str(degree[n]) + "_gt_max_hub_degree_" + str(args.max_hub_degree)
        if not reason and args.max_any_degree > 0 and degree[n] > args.max_any_degree:
            reason = "degree_" + str(degree[n]) + "_gt_max_any_degree_" + str(args.max_any_degree)
        if reason:
            pruned[n] = reason

    pruned_rows = []
    for n in sorted(pruned, key=lambda k: (-degree[k], k)):
        ds = sorted(set(edges[i]["dataset"] for i in inc[n]))
        cites = sorted(set(edges[i]["citation"] for i in inc[n] if edges[i]["citation"]))
        pruned_rows.append({
            "hub_node": n, "hub_type": nodes[n]["type"], "hub_label": nodes[n]["label"],
            "degree": degree[n], "incident_edges": len(inc[n]), "reason": pruned[n],
            "datasets": ";".join(ds),
            "neighbor_sample": ";".join(sorted(nbrs[n])[:12]),
            "citations_sample": ";".join(cites[:8]),
        })

    kept_edges = []
    removed_edge_count = 0
    for idx, e in enumerate(edges):
        s = e["source_type"] + ":" + e["source_id"]
        t = e["target_type"] + ":" + e["target_id"]
        if s in pruned or t in pruned:
            removed_edge_count += 1
            continue
        kept_edges.append(idx)

    uf = UF()
    adj = defaultdict(set)
    node_edges = defaultdict(list)
    for idx in kept_edges:
        e = edges[idx]
        s = e["source_type"] + ":" + e["source_id"]
        t = e["target_type"] + ":" + e["target_id"]
        uf.find(s)
        uf.find(t)
        node_edges[s].append(idx)
        if t != s:
            node_edges[t].append(idx)
            uf.union(s, t)
            adj[s].add(t)
            adj[t].add(s)

    comps = defaultdict(set)
    for n in list(uf.p):
        comps[uf.find(n)].add(n)

    clusters = []
    member_rows = []
    edge_rows = []
    for root, members in comps.items():
        if len(members) < 2:
            continue
        cedges = sorted(set(i for m in members for i in node_edges[m]))
        datasets = sorted(set(edges[i]["dataset"] for i in cedges if edges[i]["dataset"]))
        dia, a, b = diameter_and_path(members, adj)
        path = shortest_path(a, b, adj, set(members))
        clusters.append({
            "members": members, "edges": cedges, "datasets": datasets, "diameter": dia,
            "path": path,
        })

    def rank_key(c):
        return (-len(c["datasets"]), -c["diameter"], -len(c["members"]), sorted(c["members"])[0])

    clusters.sort(key=rank_key)
    out_clusters = []
    cid = 0
    for c in clusters:
        multi = len(c["datasets"]) >= args.min_datasets and c["diameter"] >= args.min_hops
        cid += 1
        cluster_id = "C%04d" % cid
        members = sorted(c["members"])
        types = Counter(nodes[m]["type"] for m in members)
        ent_members = [m for m in members if nodes[m]["type"] not in hub_types]
        labels = [nodes[m]["label"] or nodes[m]["id"] for m in ent_members]
        cites = []
        for i in c["edges"]:
            ct = edges[i]["citation"]
            if ct and ct not in cites:
                cites.append(ct)
        out_clusters.append({
            "cluster_id": cluster_id,
            "multi_hop_multi_dataset": "YES" if multi else "NO",
            "node_count": len(members),
            "entity_node_count": len(ent_members),
            "edge_count": len(c["edges"]),
            "dataset_count": len(c["datasets"]),
            "datasets": ";".join(c["datasets"]),
            "diameter_hops": c["diameter"],
            "hop_class": (str(c["diameter"]) + "-hop") if c["diameter"] < 4 else "4+-hop",
            "node_types": ";".join(k + "=" + str(v) for k, v in sorted(types.items())),
            "member_labels": " | ".join(labels[:40]),
            "diameter_path": " -> ".join(nodes[p]["label"] or nodes[p]["id"] for p in c["path"]),
            "citation_count": len(cites),
            "citations_sample": " ; ".join(cites[:15]),
            "label": "anomaly/lead requiring primary-record verification",
        })
        for m in members:
            mds = sorted(set(edges[i]["dataset"] for i in node_edges[m] if edges[i]["dataset"]))
            member_rows.append({
                "cluster_id": cluster_id, "node": m, "node_type": nodes[m]["type"],
                "node_label": nodes[m]["label"], "degree_in_cluster": len(adj[m]),
                "datasets": ";".join(mds),
            })
        for i in c["edges"]:
            e = edges[i]
            edge_rows.append({
                "cluster_id": cluster_id,
                "source_type": e["source_type"], "source_id": e["source_id"], "source_label": e["source_label"],
                "edge_type": e["edge_type"],
                "target_type": e["target_type"], "target_id": e["target_id"], "target_label": e["target_label"],
                "dataset": e["dataset"], "citation": e["citation"],
                "edge_file": e["_file"], "edge_file_row": e["_row"],
            })

    write_csv(outdir / "clusters.csv", [
        "cluster_id", "multi_hop_multi_dataset", "node_count", "entity_node_count", "edge_count",
        "dataset_count", "datasets", "diameter_hops", "hop_class", "node_types", "member_labels",
        "diameter_path", "citation_count", "citations_sample", "label"], out_clusters)
    write_csv(outdir / "cluster_members.csv", [
        "cluster_id", "node", "node_type", "node_label", "degree_in_cluster", "datasets"], member_rows)
    write_csv(outdir / "cluster_edges.csv", [
        "cluster_id", "source_type", "source_id", "source_label", "edge_type", "target_type",
        "target_id", "target_label", "dataset", "citation", "edge_file", "edge_file_row"], edge_rows)
    write_csv(outdir / "edges_pruned_hubs.csv", [
        "hub_node", "hub_type", "hub_label", "degree", "incident_edges", "reason", "datasets",
        "neighbor_sample", "citations_sample"], pruned_rows)

    multi = [c for c in out_clusters if c["multi_hop_multi_dataset"] == "YES"]
    summary = {
        "input_edges": len(edges),
        "input_nodes": len(nodes),
        "hub_types": sorted(hub_types),
        "max_hub_degree": args.max_hub_degree,
        "max_any_degree": args.max_any_degree,
        "pruned_hubs": len(pruned_rows),
        "pruned_hub_reasons": dict(sorted(Counter(r["reason"].split(":")[0].split("_gt_")[0] if not r["reason"].startswith("degree") else "degree_gt_limit" for r in pruned_rows).items())),
        "edges_removed_by_hub_pruning": removed_edge_count,
        "edges_kept": len(kept_edges),
        "components_with_2plus_nodes": len(out_clusters),
        "multi_hop_multi_dataset_clusters": len(multi),
        "min_datasets": args.min_datasets,
        "min_hops": args.min_hops,
        "multi_hop_by_dataset_count": dict(sorted(Counter(str(c["dataset_count"]) for c in multi).items())),
        "multi_hop_by_hop_class": dict(sorted(Counter(c["hop_class"] for c in multi).items())),
    }
    (outdir / "graph_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(summary, sort_keys=True))
    return 0


def build_parser():
    p = argparse.ArgumentParser(
        description="County-agnostic entity-graph clustering with transparent hub pruning. "
                    "Outputs are anomalies/leads requiring primary-record verification.")
    p.add_argument("--edges", nargs="+", required=True, help="Edge-list CSV(s): " + ",".join(EDGE_FIELDS))
    p.add_argument("--outdir", required=True, help="Directory for clusters.csv, edges_pruned_hubs.csv, etc.")
    p.add_argument("--max-hub-degree", type=int, default=5,
                   help="Prune hub-type nodes (addresses/agents/officers/persons) with degree above this (default 5).")
    p.add_argument("--max-any-degree", type=int, default=0,
                   help="Optionally prune ANY node with degree above this (0 = disabled).")
    p.add_argument("--hub-types", default="address,registered_agent,agent,officer,person",
                   help="Comma list of node types treated as potential hubs.")
    p.add_argument("--exclude-hubs", default="",
                   help="Optional file (one label per line) or comma list of hub labels to prune "
                        "(commercial registered-agent mills etc.). Defaults always include common mills.")
    p.add_argument("--hub-label-regex", action="append", default=[],
                   help="Extra regex (repeatable) matched against hub-type labels, e.g. government buildings.")
    p.add_argument("--min-datasets", type=int, default=2, help="Minimum distinct datasets for a multi-dataset cluster.")
    p.add_argument("--min-hops", type=int, default=2, help="Minimum diameter (hops) for a multi-hop cluster.")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
