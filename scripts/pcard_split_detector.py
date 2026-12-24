#!/usr/bin/env python3
"""P-Card split-purchase detector (TaxDollarWatch local-gov-audit-kit).

Flags groups of purchasing-card charges by the same cardholder at the same
merchant, dated within a short window, where every individual charge is below a
single-transaction limit but the grouped total reaches or exceeds that limit.
Groups are labeled SAME_GL (all charges share one GL code) or MULTI_GL (charges
span two or more GL codes).

Every flagged item is a statistical anomaly or investigative lead requiring
primary-record verification, never proof of wrongdoing.

Python standard library only. Deterministic output.
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

CAVEAT = ("Every flagged item is a statistical anomaly or investigative lead "
          "requiring primary-record verification, never proof of wrongdoing.")

REQUIRED = ["txn_id", "txn_date", "cardholder", "merchant", "gl_code", "amount"]

OUT_FIELDS = [
    "group_id", "split_type", "cardholder", "department", "merchant",
    "first_date", "last_date", "span_days", "charge_count", "group_total",
    "limit", "gl_codes", "txn_ids", "source_rows",
]


def money(value):
    return Decimal(str(value)).quantize(Decimal("0.01"))


def parse_amount(text, rownum, path):
    cleaned = (text or "").strip().replace("$", "").replace(",", "")
    try:
        return Decimal(cleaned)
    except InvalidOperation:
        raise SystemExit(f"error: {path}: row {rownum}: invalid amount {text!r}")


def parse_date(text, rownum, path):
    try:
        return date.fromisoformat((text or "").strip())
    except ValueError:
        raise SystemExit(f"error: {path}: row {rownum}: invalid date {text!r} (expected YYYY-MM-DD)")


def load_transactions(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            raise SystemExit(f"error: {path}: missing required columns: {', '.join(missing)}")
        for rownum, rec in enumerate(reader, start=2):
            rows.append({
                "row": rownum,
                "txn_id": rec["txn_id"].strip(),
                "date": parse_date(rec["txn_date"], rownum, path),
                "cardholder": rec["cardholder"].strip(),
                "department": (rec.get("department") or "").strip(),
                "merchant": rec["merchant"].strip(),
                "gl_code": rec["gl_code"].strip(),
                "amount": parse_amount(rec["amount"], rownum, path),
            })
    return rows


def detect_splits(rows, limit, window_days, min_count):
    """Greedy non-overlapping window scan per (cardholder, merchant)."""
    groups = defaultdict(list)
    skipped_nonpositive = 0
    for r in rows:
        if r["amount"] <= 0:
            skipped_nonpositive += 1
            continue
        if r["amount"] < limit:
            groups[(r["cardholder"].upper(), r["merchant"].upper())].append(r)

    found = []
    for key in sorted(groups):
        txns = sorted(groups[key], key=lambda r: (r["date"], r["txn_id"], r["row"]))
        i = 0
        n = len(txns)
        while i < n:
            j = i
            while j + 1 < n and (txns[j + 1]["date"] - txns[i]["date"]).days <= window_days:
                j += 1
            window = txns[i:j + 1]
            total = sum((t["amount"] for t in window), Decimal("0"))
            if len(window) >= min_count and total >= limit:
                gls = sorted({t["gl_code"] for t in window})
                found.append({
                    "split_type": "SAME_GL" if len(gls) == 1 else "MULTI_GL",
                    "cardholder": window[0]["cardholder"],
                    "department": window[0]["department"],
                    "merchant": window[0]["merchant"],
                    "first_date": window[0]["date"].isoformat(),
                    "last_date": window[-1]["date"].isoformat(),
                    "span_days": (window[-1]["date"] - window[0]["date"]).days,
                    "charge_count": len(window),
                    "group_total": money(total),
                    "limit": money(limit),
                    "gl_codes": ";".join(gls),
                    "txn_ids": ";".join(t["txn_id"] for t in window),
                    "source_rows": ";".join(str(t["row"]) for t in window),
                })
                i = j + 1
            else:
                i += 1
    found.sort(key=lambda g: (g["first_date"], g["cardholder"].upper(), g["merchant"].upper(), g["txn_ids"]))
    for idx, g in enumerate(found, start=1):
        g["group_id"] = f"SPLIT-{idx:04d}"
    return found, skipped_nonpositive


def write_output(path, groups, summary):
    path = Path(path)
    if path.suffix.lower() == ".json":
        payload = {"caveat": CAVEAT, "summary": summary, "groups": groups}
        path.write_text(json.dumps(payload, indent=2, default=str) + "\n", encoding="utf-8")
    else:
        with open(path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=OUT_FIELDS, lineterminator="\n")
            w.writeheader()
            for g in groups:
                w.writerow({k: g[k] for k in OUT_FIELDS})


def build_parser():
    p = argparse.ArgumentParser(
        prog="pcard_split_detector.py",
        description=("Detect same-day or short-window P-Card split charges (same cardholder + merchant, "
                     "each charge below the single-transaction limit, grouped total at or above it), "
                     "separated into SAME_GL and MULTI_GL groups. " + CAVEAT),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("input", nargs="?", help="P-Card CSV (columns: txn_id,txn_date,cardholder,merchant,gl_code,amount[,department])")
    p.add_argument("--input", dest="input_opt", help="P-Card CSV (alternative to positional input)")
    p.add_argument("--limit", type=Decimal, default=Decimal("2500.00"), help="single-transaction limit")
    p.add_argument("--window-days", type=int, default=1,
                   help="maximum span in days from the first to the last charge in a group (0 = same day only, 1 = up to 2 calendar days)")
    p.add_argument("--min-count", type=int, default=2, help="minimum charges per group")
    p.add_argument("--out", help="write flagged groups to this .csv or .json file")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    path = args.input_opt or args.input
    if not path:
        build_parser().error("a P-Card CSV input is required")
    if args.window_days < 0:
        build_parser().error("--window-days must be >= 0")
    if args.min_count < 2:
        build_parser().error("--min-count must be >= 2")
    if args.limit <= 0:
        build_parser().error("--limit must be > 0")

    rows = load_transactions(path)
    groups, skipped = detect_splits(rows, args.limit, args.window_days, args.min_count)
    same = [g for g in groups if g["split_type"] == "SAME_GL"]
    multi = [g for g in groups if g["split_type"] == "MULTI_GL"]
    summary = {
        "input": Path(path).name,
        "transactions_read": len(rows),
        "limit": str(money(args.limit)),
        "window_days": args.window_days,
        "min_count": args.min_count,
        "groups_flagged": len(groups),
        "same_gl_groups": len(same),
        "multi_gl_groups": len(multi),
        "same_gl_total": str(money(sum((g["group_total"] for g in same), Decimal("0")))),
        "multi_gl_total": str(money(sum((g["group_total"] for g in multi), Decimal("0")))),
        "nonpositive_rows_ignored": skipped,
    }

    print("P-Card Split-Purchase Detector")
    print("=" * 30)
    print(f"Input: {summary['input']}  ({len(rows)} transactions)")
    print(f"Limit: {summary['limit']}   Window: {args.window_days} day(s)   Min charges: {args.min_count}")
    print()
    if groups:
        hdr = f"{'group_id':<11} {'type':<9} {'cardholder':<14} {'merchant':<26} {'first_date':<10} {'last_date':<10} {'n':>2} {'total':>10}  gl_codes"
        print(hdr)
        print("-" * len(hdr))
        for g in groups:
            print(f"{g['group_id']:<11} {g['split_type']:<9} {g['cardholder'][:14]:<14} {g['merchant'][:26]:<26} "
                  f"{g['first_date']:<10} {g['last_date']:<10} {g['charge_count']:>2} {g['group_total']:>10}  {g['gl_codes']}")
            print(f"{'':<11} txn_ids={g['txn_ids']}  source_rows={g['source_rows']}")
    else:
        print("No split-charge groups flagged.")
    print()
    print(f"Groups flagged: {len(groups)}  (SAME_GL: {len(same)}, total {summary['same_gl_total']}; "
          f"MULTI_GL: {len(multi)}, total {summary['multi_gl_total']})")
    if args.out:
        write_output(args.out, groups, summary)
        print(f"Wrote: {args.out}")
    print()
    print("NOTE: " + CAVEAT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
