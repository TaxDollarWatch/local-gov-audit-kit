#!/usr/bin/env python3
"""AP blank-PO threshold-clustering detector (TaxDollarWatch local-gov-audit-kit).

Flags vendors with several accounts-payable payments that have no purchase
order (blank or whitespace-only po_number) and whose amounts fall just below a
configurable approval threshold, e.g. the bands [45000, 50000) and
[90000, 100000). Bands are half-open, so a payment of exactly 50000 is NOT
counted as below 50000. PO-backed payments are never counted toward a cluster.

Every flagged item is a statistical anomaly or investigative lead requiring
primary-record verification, never proof of wrongdoing.

Python standard library only. Deterministic output.
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

CAVEAT = ("Every flagged item is a statistical anomaly or investigative lead "
          "requiring primary-record verification, never proof of wrongdoing.")

REQUIRED = ["payment_id", "vendor_id", "vendor_name", "po_number", "amount"]
DEFAULT_BANDS = "45000:50000,90000:100000"

OUT_FIELDS = [
    "cluster_id", "vendor_id", "vendor_name", "band_low", "band_high", "band_label",
    "payment_count", "band_total", "vendor_blank_po_count", "vendor_blank_po_total",
    "band_share_of_blank_po_count", "band_share_of_blank_po_total",
    "payment_ids", "source_rows",
]


def money(value):
    return Decimal(str(value)).quantize(Decimal("0.01"))


def parse_amount(text, rownum, path):
    cleaned = (text or "").strip().replace("$", "").replace(",", "")
    try:
        return Decimal(cleaned)
    except InvalidOperation:
        raise SystemExit(f"error: {path}: row {rownum}: invalid amount {text!r}")


def parse_bands(spec):
    bands = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if ":" not in part:
            raise SystemExit(f"error: invalid band {part!r}; expected LOW:HIGH")
        lo_s, hi_s = part.split(":", 1)
        try:
            lo, hi = Decimal(lo_s.strip()), Decimal(hi_s.strip())
        except InvalidOperation:
            raise SystemExit(f"error: invalid band {part!r}; LOW and HIGH must be numbers")
        if lo >= hi:
            raise SystemExit(f"error: invalid band {part!r}; LOW must be < HIGH")
        bands.append((lo, hi))
    if not bands:
        raise SystemExit("error: no bands supplied")
    return sorted(set(bands))


def fmt_band(lo, hi):
    return f"{lo:,.2f}-{hi:,.2f}"


def load_payments(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            raise SystemExit(f"error: {path}: missing required columns: {', '.join(missing)}")
        for rownum, rec in enumerate(reader, start=2):
            rows.append({
                "row": rownum,
                "payment_id": rec["payment_id"].strip(),
                "vendor_id": rec["vendor_id"].strip(),
                "vendor_name": rec["vendor_name"].strip(),
                "blank_po": (rec["po_number"] or "").strip() == "",
                "amount": parse_amount(rec["amount"], rownum, path),
            })
    return rows


def detect_clusters(rows, bands, min_count):
    blank = [r for r in rows if r["blank_po"] and r["amount"] > 0]
    by_vendor = defaultdict(list)
    for r in blank:
        by_vendor[r["vendor_id"] or r["vendor_name"].upper()].append(r)

    clusters = []
    for vkey in sorted(by_vendor):
        pays = by_vendor[vkey]
        v_count = len(pays)
        v_total = sum((p["amount"] for p in pays), Decimal("0"))
        for lo, hi in bands:
            hits = sorted((p for p in pays if lo <= p["amount"] < hi),
                          key=lambda p: (p["payment_id"], p["row"]))
            if len(hits) < min_count:
                continue
            band_total = sum((p["amount"] for p in hits), Decimal("0"))
            names = sorted({p["vendor_name"] for p in hits})
            clusters.append({
                "vendor_id": hits[0]["vendor_id"],
                "vendor_name": " | ".join(names),
                "band_low": money(lo),
                "band_high": money(hi),
                "band_label": f"[{fmt_band(lo, hi)})",
                "payment_count": len(hits),
                "band_total": money(band_total),
                "vendor_blank_po_count": v_count,
                "vendor_blank_po_total": money(v_total),
                "band_share_of_blank_po_count": f"{Decimal(len(hits)) / Decimal(v_count):.4f}",
                "band_share_of_blank_po_total": f"{(band_total / v_total) if v_total else Decimal(0):.4f}",
                "payment_ids": ";".join(p["payment_id"] for p in hits),
                "source_rows": ";".join(str(p["row"]) for p in hits),
            })
    clusters.sort(key=lambda c: (c["band_low"], c["vendor_id"], c["vendor_name"]))
    for i, c in enumerate(clusters, start=1):
        c["cluster_id"] = f"APCL-{i:04d}"
    return clusters, len(blank)


def write_output(path, clusters, summary):
    path = Path(path)
    if path.suffix.lower() == ".json":
        payload = {"caveat": CAVEAT, "summary": summary, "clusters": clusters}
        path.write_text(json.dumps(payload, indent=2, default=str) + "\n", encoding="utf-8")
    else:
        with open(path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=OUT_FIELDS, lineterminator="\n")
            w.writeheader()
            for c in clusters:
                w.writerow({k: c[k] for k in OUT_FIELDS})


def build_parser():
    p = argparse.ArgumentParser(
        prog="ap_threshold_clustering.py",
        description=("Flag vendors whose blank-PO (no purchase order) AP payments cluster just below "
                     "approval thresholds. Bands are half-open [LOW, HIGH). " + CAVEAT),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("input", nargs="?", help="AP check register CSV (columns: payment_id,vendor_id,vendor_name,po_number,amount,...)")
    p.add_argument("--input", dest="input_opt", help="AP CSV (alternative to positional input)")
    p.add_argument("--bands", default=DEFAULT_BANDS,
                   help="comma-separated half-open bands LOW:HIGH")
    p.add_argument("--min-count", type=int, default=3, help="minimum blank-PO payments per vendor per band")
    p.add_argument("--out", help="write flagged clusters to this .csv or .json file")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    path = args.input_opt or args.input
    if not path:
        build_parser().error("an AP CSV input is required")
    if args.min_count < 1:
        build_parser().error("--min-count must be >= 1")
    bands = parse_bands(args.bands)

    rows = load_payments(path)
    clusters, blank_count = detect_clusters(rows, bands, args.min_count)
    summary = {
        "input": Path(path).name,
        "payments_read": len(rows),
        "blank_po_payments": blank_count,
        "po_backed_payments": len(rows) - blank_count,
        "bands": [f"[{fmt_band(lo, hi)})" for lo, hi in bands],
        "min_count": args.min_count,
        "clusters_flagged": len(clusters),
        "clustered_payments": sum(c["payment_count"] for c in clusters),
        "clustered_total": str(money(sum((c["band_total"] for c in clusters), Decimal("0")))),
    }

    print("AP Blank-PO Threshold-Clustering Detector")
    print("=" * 41)
    print(f"Input: {summary['input']}  ({len(rows)} payments; blank-PO: {blank_count}; PO-backed: {len(rows) - blank_count})")
    print(f"Bands (half-open): {', '.join(summary['bands'])}   Min payments per vendor per band: {args.min_count}")
    print()
    if clusters:
        hdr = (f"{'cluster_id':<10} {'vendor_id':<9} {'vendor_name':<28} {'band':<24} {'n':>2} {'band_total':>12} "
               f"{'blank_po_n':>10} {'blank_po_total':>14} {'share_n':>7}")
        print(hdr)
        print("-" * len(hdr))
        for c in clusters:
            print(f"{c['cluster_id']:<10} {c['vendor_id']:<9} {c['vendor_name'][:28]:<28} {c['band_label']:<24} "
                  f"{c['payment_count']:>2} {c['band_total']:>12} {c['vendor_blank_po_count']:>10} "
                  f"{c['vendor_blank_po_total']:>14} {c['band_share_of_blank_po_count']:>7}")
            print(f"{'':<10} payment_ids={c['payment_ids']}  source_rows={c['source_rows']}")
    else:
        print("No blank-PO threshold clusters flagged.")
    print()
    print(f"Clusters flagged: {len(clusters)}  (payments: {summary['clustered_payments']}, total {summary['clustered_total']})")
    if args.out:
        write_output(args.out, clusters, summary)
        print(f"Wrote: {args.out}")
    print()
    print("NOTE: " + CAVEAT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
