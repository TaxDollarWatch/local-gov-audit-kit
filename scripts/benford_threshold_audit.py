#!/usr/bin/env python3
"""benford_threshold_audit.py - county-agnostic Benford, round-number and threshold-bunching audit.

Standard library only.

Inputs: a transaction CSV (--input) with an amount column and optional entity,
department and PO columns. Computes:
  1. First-digit and second-digit Benford tests (dataset-wide, per entity, per
     department) with Pearson chi-square, exact chi-square survival p-value
     (regularized upper incomplete gamma) and Nigrini MAD conformity bands.
  2. Exact round-number shares (multiples of 100, 500, 1,000, 5,000 currency units).
  3. Approval-threshold bunching: just-below band [T*(1-band), T) vs just-above
     control band [T, T*(1+band)) with an exact one-sided binomial test, overall
     and per entity, split by blank vs populated PO when a PO column is given.

All flagged rows are statistical anomalies / leads requiring primary-record
verification, never proof of wrongdoing.

NOTE ON SUITABLE INPUTS: the Benford first-digit (D1) and second-digit (D2)
screens are designed for AP (accounts payable) and P-Card payment transaction
ledgers, i.e. amounts that were actually paid. Do NOT run them on round-number
not-to-exceed (NTE) contract ceilings or other administratively set limits:
those values naturally cluster on round numbers (e.g. 10,000 / 25,000 /
50,000 / 100,000) and will trigger false Benford nonconformity. For NTE
ceilings, use the approval-threshold bunching screen instead, or screen the
payments made under each contract.

--band-pct is a decimal fraction strictly between 0 and 1 (0.1 means 10%).
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

csv.field_size_limit(50_000_000)

D1_EXPECTED = {d: math.log10(1 + 1 / d) for d in range(1, 10)}
D2_EXPECTED = {d: sum(math.log10(1 + 1 / (10 * k + d)) for k in range(1, 10)) for d in range(0, 10)}
NIGRINI_D1 = (0.006, 0.012, 0.015)
NIGRINI_D2 = (0.008, 0.010, 0.012)


# ---------------------------------------------------------------- statistics
def _gamma_p_series(a, x):
    if x <= 0:
        return 0.0
    ap = a
    total = 1.0 / a
    delta = total
    for _ in range(10000):
        ap += 1
        delta *= x / ap
        total += delta
        if abs(delta) < abs(total) * 1e-16:
            break
    return total * math.exp(-x + a * math.log(x) - math.lgamma(a))


def _gamma_q_cf(a, x):
    tiny = 1e-300
    b = x + 1 - a
    c = 1 / tiny
    d = 1 / b
    h = d
    for i in range(1, 10000):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        c = b + an / c
        if abs(c) < tiny:
            c = tiny
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-16:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def gamma_q(a, x):
    """Regularized upper incomplete gamma Q(a, x)."""
    if x < 0 or a <= 0:
        raise ValueError("invalid arguments")
    if x == 0:
        return 1.0
    if x < a + 1:
        return 1.0 - _gamma_p_series(a, x)
    return _gamma_q_cf(a, x)


def chi2_sf(x, df):
    return gamma_q(df / 2.0, x / 2.0)


def binom_sf_half(k, n):
    """P(X >= k) for X ~ Binomial(n, 0.5), exact."""
    if n <= 0:
        return 1.0
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    return sum(math.comb(n, i) for i in range(k, n + 1)) / (2 ** n)


def mad_band(mad, cuts):
    if mad <= cuts[0]:
        return "Close"
    if mad <= cuts[1]:
        return "Acceptable"
    if mad <= cuts[2]:
        return "Marginally Acceptable"
    return "Nonconformity"


def benford(values, which):
    digits = range(1, 10) if which == 1 else range(0, 10)
    exp = D1_EXPECTED if which == 1 else D2_EXPECTED
    counts = {d: 0 for d in digits}
    for v in values:
        counts[v] += 1
    n = len(values)
    if n == 0:
        return None
    chi = 0.0
    mad = 0.0
    obs = {}
    for d in digits:
        e = exp[d] * n
        chi += (counts[d] - e) ** 2 / e
        p = counts[d] / n
        obs[d] = p
        mad += abs(p - exp[d])
    mad /= len(list(digits))
    df = len(list(digits)) - 1
    return {
        "n": n, "chi_square": chi, "df": df, "p_value": chi2_sf(chi, df), "mad": mad,
        "mad_band": mad_band(mad, NIGRINI_D1 if which == 1 else NIGRINI_D2),
        "observed": obs, "counts": counts,
    }


# ---------------------------------------------------------------- parsing
def parse_amount(s):
    if s is None:
        return None
    t = str(s).strip().replace(",", "").replace("$", "")
    neg = False
    if t.startswith("(") and t.endswith(")"):
        neg = True
        t = t[1:-1]
    if not t:
        return None
    try:
        v = Decimal(t)
    except InvalidOperation:
        return None
    return -v if neg else v


def signif_digits(v):
    """Return (first_digit, second_digit) of a positive Decimal."""
    s = format(v.normalize(), "f")
    ds = [c for c in s if c.isdigit()]
    stripped = "".join(ds).lstrip("0")
    if not stripped:
        return None, None
    first = int(stripped[0])
    second = int(stripped[1]) if len(stripped) > 1 else 0
    return first, second


def write_csv(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})


def fnum(x, nd=6):
    if x is None:
        return ""
    return ("%." + str(nd) + "f") % x


def fp(x):
    if x is None:
        return ""
    return "%.6g" % x


def money(v):
    return "%.2f" % v


# ---------------------------------------------------------------- validation
BAND_PCT_HELP = ("Just-below/just-above band width as a decimal fraction strictly between 0 and 1 "
                 "(default 0.10 = 10%%; pass 0.1 for 10%%, not 10)")


def band_pct_error(value):
    """Return an error message if band_pct is not a finite decimal strictly inside (0, 1), else ""."""
    try:
        v = float(value)
    except (TypeError, ValueError):
        v = float("nan")
    if not math.isfinite(v) or not (0.0 < v < 1.0):
        return ("error: --band-pct must be a decimal strictly between 0 and 1 "
                "(for example 0.1 for 10%, not 10); got " + repr(value))
    return ""


def parse_band_pct(value):
    msg = band_pct_error(value)
    if msg:
        raise argparse.ArgumentTypeError(msg[len("error: "):])
    return float(value)


# ---------------------------------------------------------------- main
def run(args):
    band_error = band_pct_error(args.band_pct)
    if band_error:
        print(band_error, file=sys.stderr)
        return 2
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    prefix = args.prefix
    thresholds = [Decimal(t.strip()) for t in args.thresholds.split(",") if t.strip()]
    band = Decimal(str(args.band_pct))
    excl = re.compile(args.exclude_regex, re.I) if args.exclude_regex else None
    excl_cols = [c.strip() for c in args.exclude_cols.split(",") if c.strip()] if args.exclude_cols else None

    rows = []
    with open(args.input, newline="", encoding="utf-8-sig") as fh:
        rdr = csv.DictReader(fh)
        fields = rdr.fieldnames or []
        if args.amount_col not in fields:
            raise SystemExit("amount column not found: " + args.amount_col)
        for i, r in enumerate(rdr, start=2):
            rows.append((i, r))

    total_n = len(rows)
    total_amt = Decimal(0)
    nonpos_n = 0
    nonpos_amt = Decimal(0)
    excluded = defaultdict(lambda: {"n": 0, "amt": Decimal(0)})
    kept = []
    bad_amount = 0
    for i, r in rows:
        amt = parse_amount(r.get(args.amount_col))
        if amt is None:
            bad_amount += 1
            continue
        total_amt += amt
        if amt <= 0:
            nonpos_n += 1
            nonpos_amt += amt
            continue
        if excl is not None:
            cols = excl_cols or list(r.keys())
            hit = None
            for c in cols:
                m = excl.search(r.get(c) or "")
                if m:
                    hit = (c, m.group(0).upper())
                    break
            if hit:
                key = hit[0] + " ~ " + hit[1]
                excluded[key]["n"] += 1
                excluded[key]["amt"] += amt
                continue
        kept.append({
            "row": i,
            "amount": amt,
            "entity": (r.get(args.entity_col) or "").strip() if args.entity_col else "",
            "dept": (r.get(args.dept_col) or "").strip() if args.dept_col else "",
            "po": (r.get(args.po_col) or "").strip() if args.po_col else None,
            "cite": (r.get(args.citation_col) or "").strip() if args.citation_col else str(i),
        })

    excl_rows = [{"exclusion_match": k, "positive_rows_excluded": v["n"], "amount_excluded": money(v["amt"])}
                 for k, v in sorted(excluded.items(), key=lambda kv: (-kv[1]["n"], kv[0]))]
    write_csv(outdir / (prefix + "_exclusion_log.csv"),
              ["exclusion_match", "positive_rows_excluded", "amount_excluded"], excl_rows)

    # ---- Benford
    min_amt = Decimal(str(args.benford_min_amount))
    bvals = []
    for k in kept:
        if k["amount"] >= min_amt:
            d1, d2 = signif_digits(k["amount"])
            if d1:
                bvals.append((d1, d2, k))

    ben_rows = []

    def add_ben(scope, name, items):
        r1 = benford([x[0] for x in items], 1)
        r2 = benford([x[1] for x in items], 2)
        if r1 is None:
            return
        amt = sum((x[2]["amount"] for x in items), Decimal(0))
        ben_rows.append({
            "scope": scope, "name": name, "n": r1["n"], "amount": money(amt),
            "d1_chi_square": fnum(r1["chi_square"], 4), "d1_df": r1["df"], "d1_p_value": fp(r1["p_value"]),
            "d1_mad": fnum(r1["mad"], 6), "d1_mad_band": r1["mad_band"],
            "d2_chi_square": fnum(r2["chi_square"], 4), "d2_df": r2["df"], "d2_p_value": fp(r2["p_value"]),
            "d2_mad": fnum(r2["mad"], 6), "d2_mad_band": r2["mad_band"],
            "d1_observed_pct": ";".join(str(d) + ":" + "%.2f" % (100 * r1["observed"][d]) for d in range(1, 10)),
            "d2_observed_pct": ";".join(str(d) + ":" + "%.2f" % (100 * r2["observed"][d]) for d in range(0, 10)),
            "label": "statistical anomaly/lead requiring primary-record verification",
        })

    add_ben("dataset", "ALL_ANALYZED", bvals)
    by_ent = defaultdict(list)
    by_dept = defaultdict(list)
    for x in bvals:
        if x[2]["entity"]:
            by_ent[x[2]["entity"]].append(x)
        if x[2]["dept"]:
            by_dept[x[2]["dept"]].append(x)
    for name in sorted(by_ent):
        if len(by_ent[name]) >= args.min_n:
            add_ben("entity", name, by_ent[name])
    for name in sorted(by_dept):
        if len(by_dept[name]) >= args.min_n:
            add_ben("department", name, by_dept[name])
    ben_fields = ["scope", "name", "n", "amount", "d1_chi_square", "d1_df", "d1_p_value", "d1_mad", "d1_mad_band",
                  "d2_chi_square", "d2_df", "d2_p_value", "d2_mad", "d2_mad_band", "d1_observed_pct",
                  "d2_observed_pct", "label"]
    write_csv(outdir / (prefix + "_benford.csv"), ben_fields, ben_rows)

    # ---- round numbers
    mults = [Decimal(m) for m in args.round_multiples.split(",") if m.strip()]
    round_rows = []

    def round_stats(scope, name, items):
        n = len(items)
        if n == 0:
            return
        rec = {"scope": scope, "name": name, "positive_n": n,
               "amount": money(sum((k["amount"] for k in items), Decimal(0)))}
        for m in mults:
            c = sum(1 for k in items if (k["amount"] % m) == 0)
            tag = str(int(m))
            rec["mult_" + tag + "_n"] = c
            rec["mult_" + tag + "_share"] = fnum(c / n, 6)
        rec["label"] = "statistical anomaly/lead requiring primary-record verification"
        round_rows.append(rec)

    round_stats("dataset", "ALL_ANALYZED", kept)
    ent_kept = defaultdict(list)
    dept_kept = defaultdict(list)
    for k in kept:
        if k["entity"]:
            ent_kept[k["entity"]].append(k)
        if k["dept"]:
            dept_kept[k["dept"]].append(k)
    for name in sorted(ent_kept):
        if len(ent_kept[name]) >= args.min_round_n:
            round_stats("entity", name, ent_kept[name])
    for name in sorted(dept_kept):
        if len(dept_kept[name]) >= args.min_round_n:
            round_stats("department", name, dept_kept[name])
    round_fields = ["scope", "name", "positive_n", "amount"]
    for m in mults:
        round_fields += ["mult_" + str(int(m)) + "_n", "mult_" + str(int(m)) + "_share"]
    round_fields.append("label")
    write_csv(outdir / (prefix + "_round_numbers.csv"), round_fields, round_rows)

    # ---- threshold bunching
    def po_class(k):
        if k["po"] is None:
            return "po_not_available"
        p = k["po"].strip()
        if p == "" or p.upper() in {"N/A", "NA", "NONE", "NULL", "0"}:
            return "blank_po"
        if p.upper() == "UNAVAILABLE":
            return "po_field_unavailable"
        return "po_backed"

    thr_rows = []
    detail_rows = []

    def bunch(scope, name, poc, T, items, record_detail):
        lo = T * (1 - band)
        hi = T * (1 + band)
        below = [k for k in items if lo <= k["amount"] < T]
        above = [k for k in items if T <= k["amount"] < hi]
        nb, na = len(below), len(above)
        n = nb + na
        p = binom_sf_half(nb, n) if n else 1.0
        rec = {
            "scope": scope, "name": name, "po_class": poc, "threshold": money(T),
            "below_band": "[" + money(lo) + ", " + money(T) + ")",
            "above_band": "[" + money(T) + ", " + money(hi) + ")",
            "below_n": nb, "above_n": na, "band_total_n": n,
            "below_share": fnum(nb / n, 6) if n else "",
            "below_amount": money(sum((k["amount"] for k in below), Decimal(0))),
            "above_amount": money(sum((k["amount"] for k in above), Decimal(0))),
            "p_below_gt_above": fp(p),
            "flag_bunching": "YES" if (n >= args.min_band_n and nb > na and p < args.alpha) else "NO",
            "label": "statistical anomaly/lead requiring primary-record verification",
        }
        thr_rows.append(rec)
        if record_detail:
            for side, lst in (("below", below), ("above", above)):
                for k in lst:
                    detail_rows.append({
                        "scope": scope, "name": name, "po_class": poc, "threshold": money(T), "side": side,
                        "amount": money(k["amount"]), "entity": k["entity"], "dept": k["dept"],
                        "po": "" if k["po"] is None else k["po"], "citation": k["cite"],
                    })

    po_classes = ["all"]
    if args.po_col:
        po_classes += sorted(set(po_class(k) for k in kept))
    for T in thresholds:
        for poc in po_classes:
            items = kept if poc == "all" else [k for k in kept if po_class(k) == poc]
            bunch("dataset", "ALL_ANALYZED", poc, T, items, True)
        for name in sorted(ent_kept):
            for poc in po_classes:
                items = ent_kept[name] if poc == "all" else [k for k in ent_kept[name] if po_class(k) == poc]
                lo = T * (1 - band)
                hi = T * (1 + band)
                if sum(1 for k in items if lo <= k["amount"] < hi) >= args.min_band_n:
                    bunch("entity", name, poc, T, items, False)
        for name in sorted(dept_kept):
            items = dept_kept[name]
            lo = T * (1 - band)
            hi = T * (1 + band)
            if sum(1 for k in items if lo <= k["amount"] < hi) >= args.min_band_n:
                bunch("department", name, "all", T, items, False)

    thr_fields = ["scope", "name", "po_class", "threshold", "below_band", "above_band", "below_n", "above_n",
                  "band_total_n", "below_share", "below_amount", "above_amount", "p_below_gt_above",
                  "flag_bunching", "label"]
    write_csv(outdir / (prefix + "_threshold_bunching.csv"), thr_fields, thr_rows)
    write_csv(outdir / (prefix + "_threshold_band_detail.csv"),
              ["scope", "name", "po_class", "threshold", "side", "amount", "entity", "dept", "po", "citation"],
              detail_rows)

    overall = [r for r in ben_rows if r["scope"] == "dataset"][0] if ben_rows else {}
    summary = {
        "input": Path(args.input).name,
        "input_rows": total_n,
        "input_amount_sum": money(total_amt),
        "unparseable_amount_rows": bad_amount,
        "nonpositive_rows_skipped": nonpos_n,
        "nonpositive_amount": money(nonpos_amt),
        "excluded_noise_rows": sum(v["n"] for v in excluded.values()),
        "excluded_noise_amount": money(sum((v["amt"] for v in excluded.values()), Decimal(0))),
        "analyzed_positive_rows": len(kept),
        "analyzed_positive_amount": money(sum((k["amount"] for k in kept), Decimal(0))),
        "benford_min_amount": str(min_amt),
        "benford_rows_tested": len(bvals),
        "min_n": args.min_n,
        "entities_tested_benford": sum(1 for r in ben_rows if r["scope"] == "entity"),
        "departments_tested_benford": sum(1 for r in ben_rows if r["scope"] == "department"),
        "entities_d1_nonconformity": sum(1 for r in ben_rows if r["scope"] == "entity" and r["d1_mad_band"] == "Nonconformity"),
        "departments_d1_nonconformity": sum(1 for r in ben_rows if r["scope"] == "department" and r["d1_mad_band"] == "Nonconformity"),
        "overall_d1_mad": overall.get("d1_mad", ""),
        "overall_d1_mad_band": overall.get("d1_mad_band", ""),
        "overall_d1_chi_square": overall.get("d1_chi_square", ""),
        "overall_d1_p_value": overall.get("d1_p_value", ""),
        "overall_d2_mad": overall.get("d2_mad", ""),
        "overall_d2_mad_band": overall.get("d2_mad_band", ""),
        "overall_d2_chi_square": overall.get("d2_chi_square", ""),
        "overall_d2_p_value": overall.get("d2_p_value", ""),
        "thresholds": [money(t) for t in thresholds],
        "band_pct": str(band),
        "threshold_rows": len(thr_rows),
        "threshold_flagged_rows": sum(1 for r in thr_rows if r["flag_bunching"] == "YES"),
        "exclude_regex": args.exclude_regex or "",
    }
    (outdir / (prefix + "_summary.json")).write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(summary, sort_keys=True))
    return 0


def build_parser():
    p = argparse.ArgumentParser(
        description="County-agnostic Benford / round-number / approval-threshold bunching audit. "
                    "Outputs are statistical anomalies/leads requiring primary-record verification. "
                    "NOTE: Benford first-digit (D1) and second-digit (D2) screens are designed for AP and "
                    "P-Card payment transaction ledgers, not round-number not-to-exceed (NTE) contract ceilings.",
        epilog="Suitable inputs: Benford D1/D2 screens are designed for AP and P-Card payment transaction "
               "ledgers (amounts actually paid), NOT round-number not-to-exceed (NTE) contract ceilings, "
               "which naturally cluster on round numbers and trigger false nonconformity. "
               "--band-pct must be a decimal strictly between 0 and 1 (0.1 = 10%). "
               "All flags are anomalies/leads requiring primary-record verification, never proof of wrongdoing.",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--input", required=True, help="Transaction CSV")
    p.add_argument("--outdir", required=True)
    p.add_argument("--prefix", default="audit", help="Output filename prefix")
    p.add_argument("--amount-col", default="amount")
    p.add_argument("--entity-col", default="")
    p.add_argument("--dept-col", default="")
    p.add_argument("--po-col", default="")
    p.add_argument("--citation-col", default="")
    p.add_argument("--min-n", type=int, default=50, help="Minimum Benford-tested transactions per entity/department")
    p.add_argument("--benford-min-amount", type=float, default=10.0)
    p.add_argument("--thresholds", default="10000,50000,100000")
    p.add_argument("--band-pct", type=parse_band_pct, default=0.10, help=BAND_PCT_HELP)
    p.add_argument("--min-band-n", type=int, default=5, help="Minimum combined band count for entity/department bunching rows and flags")
    p.add_argument("--alpha", type=float, default=0.05)
    p.add_argument("--round-multiples", default="100,500,1000,5000")
    p.add_argument("--min-round-n", type=int, default=20)
    p.add_argument("--exclude-regex", default="", help="Regex for benign fixed-rate/utility/government/payroll noise")
    p.add_argument("--exclude-cols", default="", help="Comma list of columns searched by --exclude-regex (default all)")
    return p


def main(argv=None):
    return run(build_parser().parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
