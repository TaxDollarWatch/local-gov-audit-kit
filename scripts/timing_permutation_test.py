#!/usr/bin/env python3
"""Donation-to-award timing permutation test (TaxDollarWatch local-gov-audit-kit).

For each donor that matches a board-award vendor (normalized exact or
sorted-token name match) and has at least --min-events dated donations plus at
least one dated award, measures each donation's distance in days to the nearest
award for that vendor. A fixed-seed permutation test then shuffles the donation
dates uniformly across the study window and computes a one-tailed p-value

    p = (count(null_mean <= observed_mean) + 1) / (shuffles + 1)

so p is never zero. A small p-value means the donations fall unusually close to
awards relative to random dates; it is an investigative lead only.

Statistical caveat: a p-value below 0.05 is an investigative lead only, never
proof of causation or wrongdoing.

Every flagged item is a statistical anomaly or investigative lead requiring
primary-record verification, never proof of wrongdoing.

Python standard library only. Deterministic output.
"""
import argparse
import csv
import json
import random
import re
import statistics
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

CAVEAT = ("Every flagged item is a statistical anomaly or investigative lead "
          "requiring primary-record verification, never proof of wrongdoing.")
STAT_CAVEAT = ("Statistical caveat: a p-value below 0.05 is an investigative lead only, "
               "never proof of causation or wrongdoing.")

SUFFIXES = {"LLC", "INC", "CORP", "CO", "LTD", "GROUP", "LP", "LLP", "PC", "PLLC",
            "INCORPORATED", "CORPORATION", "COMPANY", "LIMITED"}

OUT_FIELDS = [
    "entity", "donor_names", "award_vendor_names", "match_basis", "status",
    "n_donations", "n_awards", "observed_mean_days", "observed_median_days",
    "donations_before_award", "donations_after_award", "donations_on_award_day",
    "null_mean_days", "shuffles", "seed", "p_value", "lead_flag",
    "window_start", "window_end", "donation_ids", "donation_rows", "award_ids", "award_rows",
    "nearest_award_detail",
]


def normalize_tokens(name):
    text = (name or "").upper().replace("&", " AND ")
    text = re.sub(r"[^A-Z0-9 ]+", " ", text.replace("'", "").replace(".", ""))
    tokens = [t for t in text.split() if t]
    stripped = [t for t in tokens if t not in SUFFIXES]
    return stripped if stripped else tokens


def keys(name):
    toks = normalize_tokens(name)
    return " ".join(toks), " ".join(sorted(toks))


def parse_date(text, rownum, path):
    try:
        return date.fromisoformat((text or "").strip())
    except ValueError:
        raise SystemExit(f"error: {path}: row {rownum}: invalid date {text!r} (expected YYYY-MM-DD)")


def load(path, required, id_col, date_col, name_col):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in required if c not in (reader.fieldnames or [])]
        if missing:
            raise SystemExit(f"error: {path}: missing required columns: {', '.join(missing)}")
        for rownum, rec in enumerate(reader, start=2):
            name = (rec.get(name_col) or "").strip()
            if not name:
                continue
            rows.append({"row": rownum, "id": (rec.get(id_col) or "").strip(),
                         "date": parse_date(rec[date_col], rownum, path), "name": name})
    return rows


def nearest(d, awards):
    """Return (absolute distance, signed offset donation-minus-award, award)."""
    best = None
    for a in awards:
        signed = (d - a["date"]).days
        cand = (abs(signed), signed, a)
        if best is None or (cand[0], cand[1], cand[2]["id"]) < (best[0], best[1], best[2]["id"]):
            best = cand
    return best


def mean_distance(dates, award_dates):
    total = 0
    for d in dates:
        total += min(abs((d - a).days) for a in award_dates)
    return total / len(dates)


def build_pairs(donations, awards):
    """Group donors under award vendors by normalized exact / sorted-token name."""
    award_groups = defaultdict(list)
    for a in awards:
        award_groups[keys(a["name"])[0]].append(a)
    sorted_index = defaultdict(set)
    for norm in award_groups:
        sorted_index[" ".join(sorted(norm.split()))].add(norm)

    donor_groups = defaultdict(list)
    for d in donations:
        donor_groups[keys(d["name"])[0]].append(d)

    pairs = {}
    unmatched_donors = []
    for dnorm in sorted(donor_groups):
        if dnorm in award_groups:
            target, basis = dnorm, "exact"
        else:
            cands = sorted(sorted_index.get(" ".join(sorted(dnorm.split())), set()))
            if len(cands) == 1:
                target, basis = cands[0], "sorted_token"
            else:
                unmatched_donors.append(dnorm)
                continue
        p = pairs.setdefault(target, {"donations": [], "basis": set()})
        p["donations"].extend(donor_groups[dnorm])
        p["basis"].add(basis)
    return pairs, award_groups, unmatched_donors


def run_test(donations, awards, min_events, shuffles, seed, window_start=None, window_end=None, alpha=0.05):
    pairs, award_groups, unmatched = build_pairs(donations, awards)
    all_don_dates = [d["date"] for d in donations]
    w_start = window_start or min(all_don_dates)
    w_end = window_end or max(all_don_dates)
    span = (w_end - w_start).days

    results = []
    for target in sorted(pairs):
        dons = sorted(pairs[target]["donations"], key=lambda d: (d["date"], d["id"], d["row"]))
        aws = sorted(award_groups[target], key=lambda a: (a["date"], a["id"], a["row"]))
        in_window = [d for d in dons if w_start <= d["date"] <= w_end]
        res = {
            "entity": target,
            "donor_names": ";".join(sorted({d["name"] for d in dons})),
            "award_vendor_names": ";".join(sorted({a["name"] for a in aws})),
            "match_basis": ";".join(sorted(pairs[target]["basis"])),
            "n_donations": len(in_window),
            "n_awards": len(aws),
            "donation_ids": ";".join(d["id"] for d in in_window),
            "donation_rows": ";".join(str(d["row"]) for d in in_window),
            "award_ids": ";".join(a["id"] for a in aws),
            "award_rows": ";".join(str(a["row"]) for a in aws),
            "window_start": w_start.isoformat(),
            "window_end": w_end.isoformat(),
            "shuffles": shuffles,
            "seed": seed,
        }
        if len(in_window) < min_events:
            res.update({"status": f"EXCLUDED_FEWER_THAN_{min_events}_DONATIONS", "lead_flag": "NO"})
            results.append(res)
            continue

        details = []
        dists = []
        before = after = onday = 0
        for d in in_window:
            dist, signed, a = nearest(d["date"], aws)
            dists.append(dist)
            if signed < 0:
                before += 1
            elif signed > 0:
                after += 1
            else:
                onday += 1
            direction = "before" if signed < 0 else ("after" if signed > 0 else "same_day")
            details.append(f"{d['id']}:{d['date'].isoformat()}->{a['id']}:{a['date'].isoformat()}|{dist}d|{direction}")
        obs = statistics.mean(dists)

        rng = random.Random(f"{seed}|{target}")
        award_dates = [a["date"] for a in aws]
        null_means = []
        le = 0
        for _ in range(shuffles):
            sim = [w_start + timedelta(days=rng.randint(0, span)) for _ in in_window]
            m = mean_distance(sim, award_dates)
            null_means.append(m)
            if m <= obs:
                le += 1
        p = (le + 1) / (shuffles + 1)
        res.update({
            "status": "TESTED",
            "observed_mean_days": f"{obs:.4f}",
            "observed_median_days": f"{statistics.median(dists):.4f}",
            "donations_before_award": before,
            "donations_after_award": after,
            "donations_on_award_day": onday,
            "null_mean_days": f"{statistics.mean(null_means):.4f}",
            "p_value": f"{p:.4f}",
            "lead_flag": "YES" if p < alpha else "NO",
            "nearest_award_detail": ";".join(details),
        })
        results.append(res)
    return results, unmatched, w_start, w_end


def write_output(path, results, summary):
    path = Path(path)
    if path.suffix.lower() == ".json":
        payload = {"caveat": CAVEAT, "statistical_caveat": STAT_CAVEAT, "summary": summary, "results": results}
        path.write_text(json.dumps(payload, indent=2, default=str) + "\n", encoding="utf-8")
    else:
        with open(path, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=OUT_FIELDS, lineterminator="\n", extrasaction="ignore")
            w.writeheader()
            for r in results:
                w.writerow({k: r.get(k, "") for k in OUT_FIELDS})


def iso(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"invalid date {text!r}; expected YYYY-MM-DD")


def build_parser():
    p = argparse.ArgumentParser(
        prog="timing_permutation_test.py",
        description=("Fixed-seed permutation test of whether campaign donations cluster unusually close "
                     "in time to board contract awards for the same entity. " + STAT_CAVEAT + " " + CAVEAT),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("--donations", required=True, help="contributions CSV (contribution_id,donation_date,donor_name,...)")
    p.add_argument("--awards", required=True, help="awards CSV (award_id,award_date,vendor_name,...)")
    p.add_argument("--min-events", type=int, default=3, help="minimum dated donations per donor-vendor pair")
    p.add_argument("--shuffles", type=int, default=1000, help="number of permutations")
    p.add_argument("--seed", type=int, default=42, help="random seed (combined with entity name for stability)")
    p.add_argument("--alpha", type=float, default=0.05, help="lead threshold for p-value")
    p.add_argument("--window-start", type=iso, help="study window start (default: earliest donation date)")
    p.add_argument("--window-end", type=iso, help="study window end (default: latest donation date)")
    p.add_argument("--out", help="write results to this .csv or .json file")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.min_events < 1:
        build_parser().error("--min-events must be >= 1")
    if args.shuffles < 1:
        build_parser().error("--shuffles must be >= 1")
    donations = load(args.donations, ["contribution_id", "donation_date", "donor_name"],
                     "contribution_id", "donation_date", "donor_name")
    awards = load(args.awards, ["award_id", "award_date", "vendor_name"], "award_id", "award_date", "vendor_name")
    if not donations or not awards:
        raise SystemExit("error: donations and awards must both contain dated rows")
    if args.window_start and args.window_end and args.window_start >= args.window_end:
        build_parser().error("--window-start must be before --window-end")

    results, unmatched, w_start, w_end = run_test(
        donations, awards, args.min_events, args.shuffles, args.seed,
        args.window_start, args.window_end, args.alpha)
    tested = [r for r in results if r["status"] == "TESTED"]
    excluded = [r for r in results if r["status"] != "TESTED"]
    summary = {
        "donations_file": Path(args.donations).name,
        "awards_file": Path(args.awards).name,
        "donations_read": len(donations),
        "awards_read": len(awards),
        "window_start": w_start.isoformat(),
        "window_end": w_end.isoformat(),
        "min_events": args.min_events,
        "shuffles": args.shuffles,
        "seed": args.seed,
        "alpha": args.alpha,
        "pairs_tested": len(tested),
        "pairs_excluded": len(excluded),
        "pairs_flagged_lead": sum(1 for r in tested if r["lead_flag"] == "YES"),
        "donor_names_without_award_match": len(unmatched),
    }

    print("Donation-to-Award Timing Permutation Test")
    print("=" * 41)
    print(f"Donations: {summary['donations_file']} ({len(donations)} rows)   Awards: {summary['awards_file']} ({len(awards)} rows)")
    print(f"Study window: {w_start} to {w_end}   Shuffles: {args.shuffles}   Seed: {args.seed}   "
          f"Min donations: {args.min_events}   Alpha: {args.alpha}")
    print()
    if tested:
        hdr = (f"{'entity':<32} {'n_don':>5} {'n_awd':>5} {'obs_mean':>9} {'null_mean':>9} {'p_value':>8} "
               f"{'before':>6} {'after':>5} {'lead':>4}")
        print(hdr)
        print("-" * len(hdr))
        for r in tested:
            print(f"{r['entity'][:32]:<32} {r['n_donations']:>5} {r['n_awards']:>5} {r['observed_mean_days']:>9} "
                  f"{r['null_mean_days']:>9} {r['p_value']:>8} {r['donations_before_award']:>6} "
                  f"{r['donations_after_award']:>5} {r['lead_flag']:>4}")
            print(f"{'':<32} donor_names={r['donor_names']}  match_basis={r['match_basis']}")
            print(f"{'':<32} donation_rows={r['donation_rows']}  award_rows={r['award_rows']}")
    else:
        print("No donor-vendor pairs met the minimum event count.")
    print()
    if excluded:
        print(f"Excluded pairs (< {args.min_events} donations in window):")
        for r in excluded:
            print(f"  {r['entity']}: n_donations={r['n_donations']} ({r['status']})")
    print()
    print(f"Pairs tested: {len(tested)}   Excluded: {len(excluded)}   Flagged as timing lead (p < {args.alpha}): "
          f"{summary['pairs_flagged_lead']}")
    if args.out:
        write_output(args.out, results, summary)
        print(f"Wrote: {args.out}")
    print()
    print("NOTE: " + STAT_CAVEAT)
    print("NOTE: " + CAVEAT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
