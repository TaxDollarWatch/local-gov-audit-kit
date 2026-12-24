#!/usr/bin/env python3
"""One-command demo runner for the TaxDollarWatch local-gov-audit-kit.

Runs all four audit screens on the 100% synthetic "Oakridge County" examples
and checks that the planted synthetic findings are detected:

  1. scripts/pcard_split_detector.py     - P-Card split charges (SAME_GL / MULTI_GL)
  2. scripts/ap_threshold_clustering.py  - blank-PO payments just under approval thresholds
  3. scripts/entity_crosscheck.py        - 3-tier cross-dataset entity resolution
  4. scripts/timing_permutation_test.py  - donation-to-award timing permutation test

By default outputs go to a temporary directory that is deleted afterwards, so
running the demo does not add files to the repository. Pass --out-dir DIR to
keep the CSV outputs.

Every flagged item is a statistical anomaly or investigative lead requiring
primary-record verification, never proof of wrongdoing.

Python standard library only. Exit code 0 means every expected synthetic
finding was reproduced.
"""
import argparse
import csv
import subprocess
import sys
import tempfile
import time
from pathlib import Path

CAVEAT = ("Every flagged item is a statistical anomaly or investigative lead "
          "requiring primary-record verification, never proof of wrongdoing.")

KIT = Path(__file__).resolve().parent.parent
SCRIPTS = KIT / "scripts"
EXAMPLES = KIT / "examples"


def run(script, args):
    cmd = [sys.executable, "-B", "-W", "error", str(SCRIPTS / script)] + [str(a) for a in args]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0 or proc.stderr:
        sys.stdout.write(proc.stdout)
        sys.stderr.write(proc.stderr)
        raise SystemExit(f"error: {script} failed (exit {proc.returncode})")
    return proc.stdout


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def demo(out_dir, verbose):
    t0 = time.perf_counter()
    checks = []

    def check(label, ok):
        checks.append((label, bool(ok)))

    # 1. P-Card split detector
    pc_out = out_dir / "pcard_splits.csv"
    pc_stdout = run("pcard_split_detector.py", [EXAMPLES / "sample_pcard.csv", "--out", pc_out])
    pc = read_csv(pc_out)
    same = [g for g in pc if g["split_type"] == "SAME_GL"]
    multi = [g for g in pc if g["split_type"] == "MULTI_GL"]
    check("P-Card: same-day SAME_GL split (Jordan Patel / Northstar Office Goods, 3 charges, 6840.00)",
          any(g["cardholder"] == "Jordan Patel" and g["charge_count"] == "3" and g["group_total"] == "6840.00" for g in same))
    check("P-Card: 2-day MULTI_GL split (Casey Morgan / Pinecone IT Solutions, 3 charges, 6450.00)",
          any(g["cardholder"] == "Casey Morgan" and g["charge_count"] == "3" and g["group_total"] == "6450.00" for g in multi))
    check("P-Card: exactly the 2 planted split groups flagged (non-splits ignored)", len(pc) == 2)

    # 2. AP threshold clustering
    ap_out = out_dir / "ap_threshold_clusters.csv"
    ap_stdout = run("ap_threshold_clustering.py", [EXAMPLES / "sample_ap.csv", "--out", ap_out])
    ap = read_csv(ap_out)
    check("AP: blank-PO cluster just below 50,000 (Cedar Creek Consulting Inc)",
          any(c["vendor_name"] == "Cedar Creek Consulting Inc" and c["band_low"] == "45000.00" and int(c["payment_count"]) >= 3 for c in ap))
    check("AP: blank-PO cluster just below 100,000 (Maple Ridge Paving Co)",
          any(c["vendor_name"] == "Maple Ridge Paving Co" and c["band_low"] == "90000.00" and int(c["payment_count"]) >= 3 for c in ap))
    check("AP: exactly the 2 planted clusters flagged", len(ap) == 2)

    # 3. Entity cross-check
    xl_out = out_dir / "entity_cross_links.csv"
    xl_stdout = run("entity_crosscheck.py", ["--ap", EXAMPLES / "sample_ap.csv", "--donations", EXAMPLES / "sample_donations.csv",
                                             "--awards", EXAMPLES / "sample_awards.csv", "--out", xl_out])
    xl = read_csv(xl_out)

    def has(mtype, status, a, b):
        for l in xl:
            names = {l["left_name"], l["right_name"]}
            if l["match_type"] == mtype and l["status"] == status and a in names and b in names:
                return True
        return False

    check("Entity: exact match (Bluebell Civil Engineering LLC)",
          has("exact", "Confirmed", "Bluebell Civil Engineering LLC", "Bluebell Civil Engineering LLC"))
    check("Entity: sorted-token match (Maple Ridge Paving Co vs Paving Co Maple Ridge)",
          has("sorted_token", "Probable", "Maple Ridge Paving Co", "Paving Co Maple Ridge"))
    check("Entity: token-overlap candidate (Cedar Creek Consulting Inc vs Cedar Creek Advisory & Consulting Group)",
          has("token_overlap", "Candidate", "Cedar Creek Consulting Inc", "Cedar Creek Advisory & Consulting Group"))
    check("Entity: stable-ID match (V-10042: Lakeshore Survey Partners LLC vs Lakeshore Survey Partner Co)",
          has("stable_id", "Confirmed", "Lakeshore Survey Partners LLC", "Lakeshore Survey Partner Co"))
    check("Entity: shared-address match (Willow Lane Printing LLC vs Aspen Ridge Security LLC)",
          has("shared_address", "Probable", "Willow Lane Printing LLC", "Aspen Ridge Security LLC"))
    check("Entity: homonym warning (Summit Transit Services vs Summit Bakery Services)",
          has("near_miss_name", "Homonym_Warning", "Summit Transit Services", "Summit Bakery Services"))
    check("Entity: mail-drop address excluded (700 Cedar Blvd, Suite 900)",
          any(l["status"] == "Excluded_MailDrop" for l in xl))

    # 4. Timing permutation test
    tp_out = out_dir / "timing_permutation.csv"
    tp_stdout = run("timing_permutation_test.py", ["--donations", EXAMPLES / "sample_donations.csv",
                                                   "--awards", EXAMPLES / "sample_awards.csv", "--out", tp_out])
    tp_out2 = out_dir / "timing_permutation_rerun.csv"
    run("timing_permutation_test.py", ["--donations", EXAMPLES / "sample_donations.csv",
                                       "--awards", EXAMPLES / "sample_awards.csv", "--out", tp_out2])
    tp = {r["entity"]: r for r in read_csv(tp_out)}
    blue = tp.get("BLUEBELL CIVIL ENGINEERING", {})
    maple = tp.get("MAPLE RIDGE PAVING", {})
    check("Timing: tightly clustered donor Bluebell Civil Engineering LLC flagged (p < 0.05)",
          blue.get("status") == "TESTED" and float(blue["p_value"]) < 0.05)
    check("Timing: spread-out donor Maple Ridge Paving Co not flagged (p >= 0.15)",
          maple.get("status") == "TESTED" and float(maple["p_value"]) >= 0.15)
    check("Timing: donor with < 3 donations excluded (Riverbend Supplies Corp)",
          tp.get("RIVERBEND SUPPLIES", {}).get("status", "").startswith("EXCLUDED"))
    check("Timing: deterministic across two consecutive runs", tp_out.read_bytes() == tp_out2.read_bytes())

    if verbose:
        for title, text in (("P-CARD SPLIT DETECTOR", pc_stdout), ("AP THRESHOLD CLUSTERING", ap_stdout),
                            ("ENTITY CROSS-CHECK", xl_stdout), ("TIMING PERMUTATION TEST", tp_stdout)):
            print("#" * 78)
            print("# " + title)
            print("#" * 78)
            print(text)

    print("=" * 78)
    print("TaxDollarWatch local-gov-audit-kit - Demo Summary (100% synthetic Oakridge County data)")
    print("=" * 78)
    print(f"[1] P-Card splits flagged:          {len(pc)}  (SAME_GL: {len(same)}, MULTI_GL: {len(multi)})")
    for g in pc:
        print(f"      {g['group_id']} {g['split_type']:<8} {g['cardholder']} @ {g['merchant']} "
              f"{g['first_date']}..{g['last_date']} n={g['charge_count']} total={g['group_total']} GL={g['gl_codes']}")
    print(f"[2] AP blank-PO threshold clusters: {len(ap)}")
    for c in ap:
        print(f"      {c['cluster_id']} {c['vendor_id']} {c['vendor_name']} band={c['band_label']} "
              f"n={c['payment_count']} total={c['band_total']} payments={c['payment_ids']}")
    status_counts = {}
    for l in xl:
        status_counts[l["status"]] = status_counts.get(l["status"], 0) + 1
    type_counts = {}
    for l in xl:
        type_counts[l["match_type"]] = type_counts.get(l["match_type"], 0) + 1
    print(f"[3] Entity cross-links:             {len(xl)}  by status: "
          + ", ".join(f"{k}={status_counts[k]}" for k in sorted(status_counts)))
    print("      by match type: " + ", ".join(f"{k}={type_counts[k]}" for k in sorted(type_counts)))
    tested = [r for r in tp.values() if r["status"] == "TESTED"]
    print(f"[4] Timing permutation test:        {len(tested)} pair(s) tested, "
          f"{len(tp) - len(tested)} excluded (< 3 donations), seed=42, shuffles=1000")
    for r in sorted(tested, key=lambda r: r["entity"]):
        print(f"      {r['entity']}: n_donations={r['n_donations']} obs_mean_days={r['observed_mean_days']} "
              f"null_mean_days={r['null_mean_days']} p={r['p_value']} lead={r['lead_flag']}")
    print()
    print("Expected-finding checks:")
    for label, ok in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {label}")
    passed = sum(1 for _, ok in checks if ok)
    elapsed = time.perf_counter() - t0
    print()
    print(f"Checks: {passed} PASSED, {len(checks) - passed} FAILED   Elapsed: {elapsed:.2f} s")
    print("NOTE: " + CAVEAT)
    return 0 if passed == len(checks) else 1


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="run_demo.py",
        description="Run all four audit screens on the synthetic Oakridge County examples and verify the planted findings. " + CAVEAT,
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("--out-dir", help="directory to keep CSV outputs (default: temporary directory, deleted afterwards)")
    p.add_argument("--verbose", action="store_true", help="also print each script's full stdout")
    args = p.parse_args(argv)
    if args.out_dir:
        out = Path(args.out_dir)
        out.mkdir(parents=True, exist_ok=True)
        return demo(out, args.verbose)
    with tempfile.TemporaryDirectory(prefix="audit_kit_demo_") as tmp:
        return demo(Path(tmp), args.verbose)


if __name__ == "__main__":
    sys.exit(main())
