#!/usr/bin/env python3
"""3-tier cross-dataset entity cross-check (TaxDollarWatch local-gov-audit-kit).

Links entity names across two or more public-record CSVs (for example an AP
check register, campaign-contribution filings, and board contract awards):

  Tier 1  exact          normalized legal names equal (case, punctuation and
                         entity suffixes such as LLC/INC/CORP/CO removed)
                         -> confidence High,     status Confirmed
  Tier 2  sorted_token   same normalized tokens in a different order
                         -> confidence Medium,   status Probable
  Tier 3  token_overlap  token-overlap coefficient >= --overlap (default 0.60)
                         with >= 2 shared significant tokens of >= 4 chars
                         -> confidence Low,      status Candidate
  stable_id              same vendor/entity ID recorded under different names
                         -> confidence High,     status Confirmed
  shared_address         different names at the same normalized street address
                         -> confidence Medium,   status Probable

Homonym guardrails: medium/low name matches whose names contain conflicting
activity words (e.g. TRANSIT vs BAKERY, CHRISTIAN vs CHARTER) are downgraded to
status Homonym_Warning. Name pairs that share significant tokens but fall below
the overlap threshold are listed as Homonym_Warning / near_miss_name so they
can be reviewed and excluded. Addresses shared by more than
--max-address-entities distinct names are treated as multi-tenant suites or
mail drops: their address links are emitted with status Excluded_MailDrop
(confidence Homonym_Warning) and never as shared_address links.

Medium and low matches should be confirmed with a second identifier (address,
officer, registered agent, ID) before being treated as the same entity.

Every flagged item is a statistical anomaly or investigative lead requiring
primary-record verification, never proof of wrongdoing.

Python standard library only. Deterministic output.
"""
import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

CAVEAT = ("Every flagged item is a statistical anomaly or investigative lead "
          "requiring primary-record verification, never proof of wrongdoing.")

SUFFIXES = {
    "LLC", "INC", "CORP", "CO", "LTD", "GROUP", "LP", "LLP", "PC", "PLLC",
    "INCORPORATED", "CORPORATION", "COMPANY", "LIMITED",
}

# Generic civic/business words ignored when counting significant tokens.
STOPWORDS = {
    "THE", "AND", "OF", "FOR", "SERVICES", "SERVICE", "ASSOCIATES", "ASSOCIATE",
    "PARTNERS", "PARTNER", "ENTERPRISES", "ENTERPRISE", "SOLUTIONS", "HOLDINGS",
    "INTERNATIONAL", "NATIONAL", "AMERICAN", "GENERAL",
}

# Activity / sector words; two names carrying different words from this set
# describe different lines of business and are treated as likely homonyms.
ACTIVITY_WORDS = {
    "TRANSIT", "BAKERY", "CHRISTIAN", "CHARTER", "PAVING", "CONSULTING",
    "ADVISORY", "ENGINEERING", "ENGINEERS", "SURVEY", "PRINTING", "SECURITY",
    "LEGAL", "LAW", "LANDSCAPING", "OFFICE", "BUILDERS", "CONSTRUCTION",
    "SUPPLIES", "SUPPLY", "MAILING", "STAFFING", "COURIER", "SCANNING",
    "SCHOOL", "ACADEMY", "CHURCH", "REALTY", "INSURANCE", "BANK", "MEDICAL",
    "DENTAL", "PLUMBING", "ELECTRIC", "ROOFING", "CATERING", "TRANSPORT",
}

DATASET_COLUMNS = {
    "ap": (["vendor_name"], ["vendor_id"], ["vendor_address"]),
    "donations": (["donor_name"], ["donor_id", "vendor_id"], ["donor_address"]),
    "awards": (["vendor_name"], ["vendor_id"], ["vendor_address"]),
    "pcard": (["merchant"], ["merchant_id", "vendor_id"], ["merchant_address"]),
}

OUT_FIELDS = [
    "link_id", "match_type", "confidence", "status",
    "left_dataset", "left_name", "left_normalized", "left_id", "left_address", "left_rows",
    "right_dataset", "right_name", "right_normalized", "right_id", "right_address", "right_rows",
    "score", "shared_tokens", "corroboration", "notes",
]

STATUS_ORDER = {"Confirmed": 0, "Probable": 1, "Candidate": 2, "Homonym_Warning": 3, "Excluded_MailDrop": 4}


def normalize_tokens(name):
    text = (name or "").upper().replace("&", " AND ")
    text = re.sub(r"[^A-Z0-9 ]+", " ", text.replace("'", "").replace(".", ""))
    tokens = [t for t in text.split() if t]
    stripped = [t for t in tokens if t not in SUFFIXES]
    return stripped if stripped else tokens


def significant(tokens):
    return {t for t in tokens if len(t) >= 4 and not t.isdigit() and t not in STOPWORDS}


UNIT_RE = re.compile(r"\b(SUITE|STE|UNIT|APT|BLDG|FLOOR|FL|RM|ROOM)\b\s*([A-Z0-9]+)")


def normalize_address(addr, keep_unit=True):
    text = (addr or "").upper()
    text = re.sub(r"[^A-Z0-9 ]+", " ", text.replace(".", "").replace("#", " UNIT "))
    text = re.sub(r"\s+", " ", text).strip()
    if not keep_unit:
        text = UNIT_RE.sub(" ", text)
        text = re.sub(r"\s+", " ", text).strip()
    return text


def first_col(fieldnames, candidates):
    for c in candidates:
        if c in fieldnames:
            return c
    return None


def load_dataset(label, path, name_col=None, id_col=None, addr_col=None):
    records = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        fields = reader.fieldnames or []
        names, ids, addrs = DATASET_COLUMNS.get(label, ([], [], []))
        ncol = name_col or first_col(fields, names + ["name", "entity_name", "owner_name"])
        if not ncol or ncol not in fields:
            raise SystemExit(f"error: {path}: cannot find an entity-name column for dataset {label!r}")
        icol = id_col or first_col(fields, ids)
        acol = addr_col or first_col(fields, addrs + ["address"])
        for rownum, rec in enumerate(reader, start=2):
            name = (rec.get(ncol) or "").strip()
            if not name:
                continue
            records.append({
                "dataset": label,
                "file": Path(path).name,
                "row": rownum,
                "name": name,
                "id": (rec.get(icol) or "").strip().lstrip("0") if icol else "",
                "address": (rec.get(acol) or "").strip() if acol else "",
            })
    return records


class Entity:
    """One distinct (dataset, raw name) pair with its rows, IDs and addresses."""

    def __init__(self, dataset, name):
        self.dataset = dataset
        self.name = name
        self.rows = []
        self.ids = set()
        self.addresses = set()
        self.tokens = normalize_tokens(name)
        self.norm = " ".join(self.tokens)
        self.sorted = " ".join(sorted(self.tokens))
        self.sig = significant(self.tokens)
        self.activity = {t for t in self.tokens if t in ACTIVITY_WORDS}

    def add(self, rec, keep_unit):
        self.rows.append(rec["row"])
        if rec["id"]:
            self.ids.add(rec["id"])
        a = normalize_address(rec["address"], keep_unit)
        if a:
            self.addresses.add(a)

    @property
    def key(self):
        return (self.dataset, self.name)


def build_entities(records, keep_unit):
    ents = {}
    for rec in records:
        k = (rec["dataset"], rec["name"])
        if k not in ents:
            ents[k] = Entity(*k)
        ents[k].add(rec, keep_unit)
    return [ents[k] for k in sorted(ents)]


def overlap_score(a, b):
    if not a.sig or not b.sig:
        return 0.0, set()
    shared = a.sig & b.sig
    return len(shared) / min(len(a.sig), len(b.sig)), shared


def name_tier(a, b, overlap_min, min_shared):
    """Return (match_type, score, shared) or None."""
    if a.norm == b.norm:
        return "exact", 1.0, a.sig & b.sig
    if a.sorted == b.sorted:
        return "sorted_token", 1.0, a.sig & b.sig
    score, shared = overlap_score(a, b)
    if score >= overlap_min and len(shared) >= min_shared:
        return "token_overlap", score, shared
    return None


def corroboration(a, b):
    bits = []
    if a.ids & b.ids:
        bits.append("same_id")
    if a.addresses & b.addresses:
        bits.append("same_address")
    return ";".join(bits)


def rows_str(e):
    return ";".join(str(r) for r in sorted(e.rows))


def make_link(match_type, confidence, status, a, b, score, shared, notes):
    left, right = sorted([a, b], key=lambda e: (e.dataset, e.name))
    return {
        "match_type": match_type,
        "confidence": confidence,
        "status": status,
        "left_dataset": left.dataset,
        "left_name": left.name,
        "left_normalized": left.norm,
        "left_id": ";".join(sorted(left.ids)),
        "left_address": " | ".join(sorted(left.addresses)),
        "left_rows": rows_str(left),
        "right_dataset": right.dataset,
        "right_name": right.name,
        "right_normalized": right.norm,
        "right_id": ";".join(sorted(right.ids)),
        "right_address": " | ".join(sorted(right.addresses)),
        "right_rows": rows_str(right),
        "score": f"{score:.4f}",
        "shared_tokens": " ".join(sorted(shared)),
        "corroboration": corroboration(left, right),
        "notes": notes,
    }


def resolve(entities, overlap_min=0.60, min_shared=2, max_address_entities=3,
            near_miss_min=0.40, include_same_dataset=True):
    links = []
    seen = set()

    def add(link):
        k = (link["match_type"], link["left_dataset"], link["left_name"], link["right_dataset"], link["right_name"])
        if k not in seen:
            seen.add(k)
            links.append(link)

    for a, b in combinations(entities, 2):
        if a.dataset == b.dataset and not include_same_dataset:
            continue
        if a.norm == b.norm and a.dataset == b.dataset:
            continue
        tier = name_tier(a, b, overlap_min, min_shared)
        conflict = bool((a.activity - b.activity) and (b.activity - a.activity))
        if tier:
            mtype, score, shared = tier
            if mtype == "exact":
                conf, status = "High", "Confirmed"
                notes = "normalized legal names identical"
            elif mtype == "sorted_token":
                conf, status = "Medium", "Probable"
                notes = "same tokens in different order; confirm with a second identifier"
            else:
                conf, status = "Low", "Candidate"
                notes = "partial token overlap; confirm with a second identifier"
            if conflict and mtype != "exact":
                status, conf = "Homonym_Warning", "Homonym_Warning"
                notes = "names carry conflicting activity words; possible homonym, review before linking"
            add(make_link(mtype, conf, status, a, b, score, shared, notes))
        else:
            score, shared = overlap_score(a, b)
            near = (len(shared) >= min_shared and near_miss_min <= score < overlap_min)
            if conflict and len(a.sig & b.sig) >= 1 and score >= near_miss_min:
                near = True
            if near and a.norm != b.norm:
                add(make_link("near_miss_name", "Homonym_Warning", "Homonym_Warning", a, b, score, shared,
                              "shares significant tokens but below overlap threshold; likely distinct entities (homonym), do not link"))

    # stable ID links: same ID, different normalized names
    by_id = defaultdict(list)
    for e in entities:
        for i in e.ids:
            by_id[i].append(e)
    for i in sorted(by_id):
        group = sorted(set(by_id[i]), key=lambda e: e.key)
        for a, b in combinations(group, 2):
            if a.norm == b.norm:
                continue
            add(make_link("stable_id", "High", "Confirmed", a, b, 1.0, a.sig & b.sig,
                          f"shared stable ID {i} recorded under different names"))

    # shared address links
    by_addr = defaultdict(list)
    for e in entities:
        for addr in e.addresses:
            by_addr[addr].append(e)
    for addr in sorted(by_addr):
        group = sorted(set(by_addr[addr]), key=lambda e: e.key)
        distinct_names = {e.norm for e in group}
        if len(distinct_names) < 2:
            continue
        maildrop = len(distinct_names) > max_address_entities
        for a, b in combinations(group, 2):
            if a.norm == b.norm:
                continue
            if maildrop:
                add(make_link("shared_address", "Homonym_Warning", "Excluded_MailDrop", a, b, 0.0, a.sig & b.sig,
                              f"address '{addr}' shared by {len(distinct_names)} distinct names (> {max_address_entities}); "
                              "multi-tenant suite or mail drop, address link excluded"))
            else:
                add(make_link("shared_address", "Medium", "Probable", a, b, 1.0, a.sig & b.sig,
                              f"shared address '{addr}' ({len(distinct_names)} distinct names); confirm with a second identifier"))

    links.sort(key=lambda l: (STATUS_ORDER[l["status"]], l["match_type"], l["left_dataset"], l["left_name"],
                              l["right_dataset"], l["right_name"]))
    for i, l in enumerate(links, start=1):
        l["link_id"] = f"XL-{i:04d}"
    return links


def write_output(path, links, summary):
    path = Path(path)
    if path.suffix.lower() == ".json":
        payload = {"caveat": CAVEAT, "summary": summary, "links": links}
        path.write_text(json.dumps(payload, indent=2, default=str) + "\n", encoding="utf-8")
    else:
        with open(path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=OUT_FIELDS, lineterminator="\n")
            w.writeheader()
            for l in links:
                w.writerow({k: l[k] for k in OUT_FIELDS})


def build_parser():
    p = argparse.ArgumentParser(
        prog="entity_crosscheck.py",
        description=("3-tier cross-dataset entity resolution (exact / sorted-token / token-overlap) plus "
                     "stable-ID and shared-address links, with homonym and mail-drop guardrails. " + CAVEAT),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("--ap", help="AP check register CSV (vendor_name, vendor_id, vendor_address)")
    p.add_argument("--donations", help="campaign contributions CSV (donor_name, donor_address)")
    p.add_argument("--awards", help="board awards CSV (vendor_name, vendor_id)")
    p.add_argument("--pcard", help="P-Card CSV (merchant)")
    p.add_argument("--extra", action="append", default=[], metavar="LABEL=PATH",
                   help="additional CSV; name column auto-detected (repeatable)")
    p.add_argument("--overlap", type=float, default=0.60, help="minimum token-overlap coefficient for tier 3")
    p.add_argument("--min-shared-tokens", type=int, default=2, help="minimum shared significant tokens for tier 3")
    p.add_argument("--near-miss-min", type=float, default=0.40,
                   help="lower overlap bound for listing below-threshold near-miss name pairs as Homonym_Warning")
    p.add_argument("--max-address-entities", type=int, default=3,
                   help="addresses shared by more distinct names than this are treated as mail drops")
    p.add_argument("--ignore-unit", action="store_true",
                   help="drop suite/unit numbers when normalizing addresses")
    p.add_argument("--cross-dataset-only", action="store_true",
                   help="only compare entities from different datasets")
    p.add_argument("--out", help="write links to this .csv or .json file")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    inputs = []
    for label in ("ap", "donations", "awards", "pcard"):
        if getattr(args, label):
            inputs.append((label, getattr(args, label)))
    for spec in args.extra:
        if "=" not in spec:
            build_parser().error(f"--extra expects LABEL=PATH, got {spec!r}")
        label, path = spec.split("=", 1)
        inputs.append((label.strip(), path.strip()))
    if len(inputs) < 1:
        build_parser().error("supply at least one input CSV (e.g. --ap, --donations, --awards)")
    if not 0 < args.overlap <= 1:
        build_parser().error("--overlap must be in (0, 1]")

    records = []
    for label, path in inputs:
        records.extend(load_dataset(label, path))
    entities = build_entities(records, keep_unit=not args.ignore_unit)
    links = resolve(entities, args.overlap, args.min_shared_tokens, args.max_address_entities,
                    args.near_miss_min, include_same_dataset=not args.cross_dataset_only)

    by_status = defaultdict(int)
    by_type = defaultdict(int)
    for l in links:
        by_status[l["status"]] += 1
        by_type[l["match_type"]] += 1
    summary = {
        "inputs": {label: Path(path).name for label, path in inputs},
        "records_read": len(records),
        "distinct_dataset_names": len(entities),
        "links_total": len(links),
        "by_status": {s: by_status[s] for s in sorted(by_status, key=lambda s: STATUS_ORDER[s])},
        "by_match_type": {t: by_type[t] for t in sorted(by_type)},
    }

    print("Cross-Dataset Entity Cross-Check")
    print("=" * 32)
    print("Inputs: " + ", ".join(f"{k}={v}" for k, v in summary["inputs"].items()))
    print(f"Records: {len(records)}   Distinct dataset/name pairs: {len(entities)}")
    print()
    for status in sorted(by_status, key=lambda s: STATUS_ORDER[s]):
        subset = [l for l in links if l["status"] == status]
        print(f"[{status}] {len(subset)} link(s)")
        for l in subset:
            print(f"  {l['link_id']} {l['match_type']:<15} {l['confidence']:<15} "
                  f"{l['left_dataset']}:{l['left_name']}  <->  {l['right_dataset']}:{l['right_name']}"
                  f"  score={l['score']}" + (f"  corroboration={l['corroboration']}" if l["corroboration"] else ""))
        print()
    print("Status totals: " + ", ".join(f"{s}={by_status[s]}" for s in sorted(by_status, key=lambda s: STATUS_ORDER[s])))
    print("Match-type totals: " + ", ".join(f"{t}={by_type[t]}" for t in sorted(by_type)))
    if args.out:
        write_output(args.out, links, summary)
        print(f"Wrote: {args.out}")
    print()
    print("NOTE: " + CAVEAT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
