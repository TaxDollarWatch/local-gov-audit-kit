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

Sparse county vendor masters (--vendors-csv):
  A vendor-master CSV can be converted into graph edges directly. Vendors are
  linked through shared normalized street address, TIN/EIN or phone values.
  When any of those linkage signals is absent (no such column) or empty (column
  present but no non-empty values), a WARNING naming the unavailable signals is
  written to stderr, to stdout (inside the printed JSON summary) and to
  graph_summary.json, so that zero clusters is not misread as "clean".

Optional Secretary of State join (--sos-csv):
  Vendor records (from --vendors-csv and/or vendor/organization nodes in
  --edges) are matched to Secretary of State rows by normalized entity name.
  Vendors sharing a normalized registered agent, officer/principal name, or
  SoS principal/agent address are linked with edge types sos_registered_agent,
  sos_officer and sos_address. This works even when the vendor master only has
  vendor name + city/state/ZIP. Generated edges are also written to
  generated_vendor_edges.csv for traceability. Without --vendors-csv and
  --sos-csv the behavior is unchanged.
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


# ---------------------------------------------------------------- vendor master / Secretary of State join
BLANK_VALUES = {"", "N/A", "NA", "NONE", "NULL", "UNKNOWN", "-", "--", "NOT AVAILABLE", "UNAVAILABLE"}

VENDOR_COLUMN_ALIASES = {
    "name": ["vendor_name", "vendor", "name", "business_name", "entity_name", "company_name",
             "supplier_name", "supplier", "payee_name", "payee", "legal_name"],
    "id": ["vendor_id", "vendor_number", "vendor_no", "vendor_num", "supplier_id", "supplier_number", "id"],
    "address": ["street_address", "vendor_address", "address", "address_1", "address1", "address_line_1",
                "address_line1", "street", "mailing_address", "physical_address", "addr", "addr1"],
    "tin": ["tin", "ein", "tin_ein", "ein_tin", "tax_id", "taxid", "tax_id_number", "fein",
            "federal_tax_id", "federal_ein", "vendor_tin", "vendor_ein"],
    "phone": ["phone", "phone_number", "phone_no", "telephone", "vendor_phone", "tel", "contact_phone"],
}
SOS_COLUMN_ALIASES = {
    "name": ["entity_name", "business_name", "name", "company_name", "legal_name", "corporation_name",
             "organization_name", "entity"],
    "agent": ["registered_agent", "registered_agent_name", "agent_name", "agent", "ra_name", "reg_agent"],
    "officer": ["officer", "officers", "officer_name", "officer_names", "principal", "principals",
                "principal_name", "principal_names", "officer_principal", "officers_principals"],
    "address": ["principal_address", "principal_office_address", "agent_address", "registered_agent_address",
                "sos_address", "office_address", "address", "business_address"],
}
SIGNAL_LABELS = {"address": "street address", "tin": "TIN/EIN", "phone": "phone"}
VENDOR_NODE_TYPES = {"vendor", "organization", "entity", "company", "business", "contractor", "supplier"}
LABEL = "anomaly/lead requiring primary-record verification"


def header_key(h):
    return re.sub(r"[^a-z0-9]+", "_", (h or "").strip().lower()).strip("_")


def is_blank(v):
    return (v or "").strip().upper() in BLANK_VALUES


def read_table(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rdr = csv.DictReader(fh)
        fields = list(rdr.fieldnames or [])
        rows = []
        for i, r in enumerate(rdr, start=2):
            rows.append((i, r))
    return fields, rows


def resolve_column(fields, override, aliases, kind, path):
    """Return the header to use, or None if absent. Explicit overrides must exist."""
    if override:
        for f in fields:
            if f == override or header_key(f) == header_key(override):
                return f
        raise SystemExit("error: " + kind + " column '" + override + "' not found in " + str(path)
                         + "; available columns: " + ", ".join(fields))
    by_key = {}
    for f in fields:
        by_key.setdefault(header_key(f), f)
    for a in aliases:
        if a in by_key:
            return by_key[a]
    return None


def norm_digits(v, min_len):
    d = re.sub(r"\D", "", v or "")
    if len(d) == 11 and d.startswith("1") and min_len == 10:
        d = d[1:]
    if len(d) < min_len or len(set(d)) == 1:
        return ""
    return d


def split_people(v):
    out = []
    for part in re.split(r"[;|\n]+", v or ""):
        n = norm_text(part)
        if n and not is_blank(part) and n not in out:
            out.append(n)
    return out


def load_vendors(args):
    path = args.vendors_csv
    fields, rows = read_table(path)
    cols = {}
    for kind in ("name", "id", "address", "tin", "phone"):
        cols[kind] = resolve_column(fields, getattr(args, "vendor_" + kind + "_col", "") or "",
                                    VENDOR_COLUMN_ALIASES[kind], "vendor " + kind, path)
    if cols["name"] is None and cols["id"] is None:
        raise SystemExit("error: vendor CSV " + str(path) + " has no recognizable vendor name column "
                         "(use --vendor-name-col); available columns: " + ", ".join(fields))
    signals = {}
    for kind in ("address", "tin", "phone"):
        col = cols[kind]
        if col is None:
            signals[kind] = {"column": None, "status": "absent", "non_empty_values": 0}
        else:
            n = sum(1 for _, r in rows if not is_blank(r.get(col)))
            signals[kind] = {"column": col, "status": "available" if n else "empty", "non_empty_values": n}
    vendors = []
    seen = {}
    for i, r in rows:
        name = (r.get(cols["name"]) or "").strip() if cols["name"] else ""
        vid = (r.get(cols["id"]) or "").strip() if cols["id"] else ""
        if is_blank(name) and is_blank(vid):
            continue
        key = ("id:" + vid) if not is_blank(vid) else ("name:" + norm_text(name))
        if key in seen:
            v = seen[key]
            v["rows"].append(i)
        else:
            v = {"key": key, "id": vid if not is_blank(vid) else (norm_text(name) or key),
                 "label": name or vid, "norm_name": norm_text(name), "rows": [i],
                 "address": "", "tin": "", "phone": ""}
            seen[key] = v
            vendors.append(v)
        if not v["address"] and cols["address"] and not is_blank(r.get(cols["address"])):
            v["address"] = norm_text(r.get(cols["address"]))
        if not v["tin"] and cols["tin"] and not is_blank(r.get(cols["tin"])):
            v["tin"] = norm_digits(r.get(cols["tin"]), 5)
        if not v["phone"] and cols["phone"] and not is_blank(r.get(cols["phone"])):
            v["phone"] = norm_digits(r.get(cols["phone"]), 7)
    return vendors, cols, signals, len(rows)


def load_sos(args):
    path = args.sos_csv
    fields, rows = read_table(path)
    cols = {}
    for kind in ("name", "agent", "officer", "address"):
        cols[kind] = resolve_column(fields, getattr(args, "sos_" + kind + "_col", "") or "",
                                    SOS_COLUMN_ALIASES[kind], "SoS " + kind, path)
    if cols["name"] is None:
        raise SystemExit("error: SoS CSV " + str(path) + " has no recognizable entity name column "
                         "(use --sos-name-col); available columns: " + ", ".join(fields))
    index = defaultdict(list)
    for i, r in rows:
        nm = norm_text(r.get(cols["name"]))
        if not nm:
            continue
        rec = {"row": i, "agents": [], "officers": [], "addresses": []}
        if cols["agent"] and not is_blank(r.get(cols["agent"])):
            rec["agents"] = [norm_text(r.get(cols["agent"]))]
        if cols["officer"] and not is_blank(r.get(cols["officer"])):
            rec["officers"] = split_people(r.get(cols["officer"]))
        if cols["address"] and not is_blank(r.get(cols["address"])):
            rec["addresses"] = [norm_text(r.get(cols["address"]))]
        index[nm].append(rec)
    return index, cols, len(rows)


def build_vendor_sos_edges(args, existing_edges):
    """Build edges from --vendors-csv and/or --sos-csv. Returns (edges, report_dict, warnings)."""
    fname_v = Path(args.vendors_csv).name if args.vendors_csv else ""
    fname_s = Path(args.sos_csv).name if args.sos_csv else ""
    out = []
    warnings = []
    report = {}

    def add(src_id, src_label, edge_type, ttype, tid, tlabel, dataset, citation):
        e = {"source_type": "vendor", "source_id": src_id, "source_label": src_label, "edge_type": edge_type,
             "target_type": ttype, "target_id": tid, "target_label": tlabel, "dataset": dataset,
             "citation": citation}
        e["_file"] = citation.split(":")[0] if ":" in citation else citation
        e["_row"] = int(citation.rsplit(":", 1)[1]) if citation.rsplit(":", 1)[-1].isdigit() else 0
        out.append(e)

    # entities that can be matched to SoS: key -> (node_id, label, norm_name)
    matchable = []
    vendors = []
    if args.vendors_csv:
        vendors, vcols, signals, nrows = load_vendors(args)
        report["vendors_csv"] = fname_v
        report["vendor_rows"] = nrows
        report["vendor_entities"] = len(vendors)
        report["vendor_columns_detected"] = {k: (v or "") for k, v in vcols.items()}
        report["vendor_linkage_signals"] = {SIGNAL_LABELS[k]: v for k, v in signals.items()}
        unavailable = [SIGNAL_LABELS[k] + (" (column absent)" if signals[k]["status"] == "absent" else " (column empty)")
                       for k in ("address", "tin", "phone") if signals[k]["status"] != "available"]
        report["vendor_linkage_signals_unavailable"] = unavailable
        if unavailable:
            msg = ("WARNING: sparse vendor CSV " + fname_v + ": linkage signal(s) unavailable: "
                   + "; ".join(unavailable) + ". Vendor clusters based on shared street address, TIN/EIN or "
                   "phone cannot be detected for these signals, so zero (or few) clusters does NOT mean the "
                   "vendor list is clean. Consider joining Secretary of State data with --sos-csv "
                   "(shared registered agents, officers/principals, SoS addresses).")
            warnings.append(msg)
        for v in vendors:
            cite = fname_v + ":" + str(v["rows"][0])
            if v["address"]:
                add(v["id"], v["label"], "shared_address", "address", v["address"], v["address"], "vendor_master", cite)
            if v["tin"]:
                add(v["id"], v["label"], "shared_tin", "tin", v["tin"], "TIN/EIN " + v["tin"], "vendor_master", cite)
            if v["phone"]:
                add(v["id"], v["label"], "shared_phone", "phone", v["phone"], "phone " + v["phone"], "vendor_master", cite)
            matchable.append((v["id"], v["label"], v["norm_name"]))

    # vendor-like nodes already in the edge list
    known_ids = set(v["id"] for v in vendors)
    seen_nodes = set()
    for e in existing_edges:
        for side in ("source", "target"):
            if e[side + "_type"] in VENDOR_NODE_TYPES:
                nid = e[side + "_id"]
                if nid in known_ids or nid in seen_nodes:
                    continue
                seen_nodes.add(nid)
                lab = e[side + "_label"] or nid
                matchable.append((nid, lab, norm_text(lab)))

    # Keep only attribute links shared by two or more distinct vendors, so that a
    # vendor attached to its own unique address/TIN/phone is not reported as a cluster.
    holders = defaultdict(set)
    for e in out:
        holders[(e["target_type"], e["target_id"])].add(e["source_id"])
    out[:] = [e for e in out if len(holders[(e["target_type"], e["target_id"])]) >= 2]

    sos_edges_by_type = Counter()
    sos_links = []
    if args.sos_csv:
        index, scols, srows = load_sos(args)
        report["sos_csv"] = fname_s
        report["sos_rows"] = srows
        report["sos_columns_detected"] = {k: (v or "") for k, v in scols.items()}
        missing_sos = [k for k in ("agent", "officer", "address") if scols[k] is None]
        if missing_sos:
            warnings.append("WARNING: SoS CSV " + fname_s + ": column(s) not found for "
                            + ", ".join({"agent": "registered agent", "officer": "officer/principal",
                                         "address": "principal/agent address"}[k] for k in missing_sos)
                            + "; those SoS linkage signals are unavailable (override with --sos-*-col).")
        matched = 0
        unmatched = []
        for nid, lab, nn in matchable:
            recs = index.get(nn) if nn else None
            if not recs:
                unmatched.append(lab)
                continue
            matched += 1
            for rec in recs:
                cite = fname_s + ":" + str(rec["row"])
                for a in rec["agents"]:
                    if a:
                        sos_links.append((nid, lab, "sos_registered_agent", "registered_agent", a, a, "sos_registry", cite))
                for o in rec["officers"]:
                    sos_links.append((nid, lab, "sos_officer", "officer", o, o, "sos_registry", cite))
                for ad in rec["addresses"]:
                    if ad:
                        sos_links.append((nid, lab, "sos_address", "address", ad, ad, "sos_registry", cite))
        holders = defaultdict(set)
        for l in sos_links:
            holders[(l[3], l[4])].add(l[0])
        seen_links = set()
        for l in sos_links:
            if len(holders[(l[3], l[4])]) >= 2 and (l[0], l[2], l[4]) not in seen_links:
                seen_links.add((l[0], l[2], l[4]))
                add(*l)
                sos_edges_by_type[l[2]] += 1
        report["sos_entities_considered"] = len(matchable)
        report["sos_entities_matched"] = matched
        report["sos_entities_unmatched"] = len(unmatched)
        report["sos_unmatched_sample"] = sorted(unmatched)[:20]
        report["sos_edges_by_type"] = dict(sorted(sos_edges_by_type.items()))
        if matchable and matched == 0:
            warnings.append("WARNING: --sos-csv matched 0 of " + str(len(matchable)) + " vendor entities by "
                            "normalized name; no SoS linkage signals were added.")
        if not matchable:
            warnings.append("WARNING: --sos-csv given but no vendor entities were found to match (provide "
                            "--vendors-csv or --edges containing vendor/organization nodes).")
    report["generated_edges"] = len(out)
    report["warnings"] = warnings
    report["label"] = LABEL
    return out, report, warnings


def run(args):
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    edge_paths = list(args.edges or [])
    vendor_mode = bool(getattr(args, "vendors_csv", None) or getattr(args, "sos_csv", None))
    if not edge_paths and not getattr(args, "vendors_csv", None):
        raise SystemExit("error: provide --edges and/or --vendors-csv")
    edges = read_edges(edge_paths) if edge_paths else []
    vendor_report = None
    if vendor_mode:
        gen_edges, vendor_report, gen_warnings = build_vendor_sos_edges(args, edges)
        edges = edges + gen_edges
        for w in gen_warnings:
            print(w, file=sys.stderr)
        write_csv(outdir / "generated_vendor_edges.csv", EDGE_FIELDS + ["edge_file", "edge_file_row"],
                  [dict(e, edge_file=e["_file"], edge_file_row=e["_row"]) for e in gen_edges])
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
    if vendor_report is not None:
        summary["vendor_sos_join"] = vendor_report
        summary["warnings"] = list(vendor_report.get("warnings", []))
    (outdir / "graph_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(summary, sort_keys=True))
    return 0


def build_parser():
    p = argparse.ArgumentParser(
        description="County-agnostic entity-graph clustering with transparent hub pruning. "
                    "Outputs are anomalies/leads requiring primary-record verification.")
    p.add_argument("--edges", nargs="+", default=None,
                   help="Edge-list CSV(s): " + ",".join(EDGE_FIELDS) + " (required unless --vendors-csv is given)")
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
    g = p.add_argument_group("vendor master / Secretary of State join (optional)")
    g.add_argument("--vendors-csv", default="",
                   help="Vendor-master CSV. Vendors are linked by shared normalized street address, TIN/EIN and "
                        "phone. A WARNING is emitted (stderr, stdout JSON summary, graph_summary.json) when any of "
                        "those columns is absent or empty, so zero clusters is not misread as clean.")
    g.add_argument("--vendor-name-col", default="", help="Vendor name column (auto-detected if omitted).")
    g.add_argument("--vendor-id-col", default="", help="Vendor ID column (auto-detected if omitted).")
    g.add_argument("--vendor-address-col", default="", help="Vendor street address column (auto-detected if omitted).")
    g.add_argument("--vendor-tin-col", default="", help="Vendor TIN/EIN column (auto-detected if omitted).")
    g.add_argument("--vendor-phone-col", default="", help="Vendor phone column (auto-detected if omitted).")
    g.add_argument("--sos-csv", default="",
                   help="Secretary of State CSV. Vendors (from --vendors-csv and/or vendor nodes in --edges) are "
                        "matched by normalized entity name and linked through shared registered agent "
                        "(sos_registered_agent), officer/principal (sos_officer) or SoS principal/agent address "
                        "(sos_address). Works when the vendor master has only name + city/state/ZIP.")
    g.add_argument("--sos-name-col", default="", help="SoS entity/business name column (auto-detected if omitted).")
    g.add_argument("--sos-agent-col", default="", help="SoS registered agent column (auto-detected if omitted).")
    g.add_argument("--sos-officer-col", default="",
                   help="SoS officer/principal column (auto-detected if omitted; ';'- or '|'-separated lists are split).")
    g.add_argument("--sos-address-col", default="",
                   help="SoS principal/agent address column (auto-detected if omitted).")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
