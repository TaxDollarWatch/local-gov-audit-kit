#!/usr/bin/env python3
"""Self-check for the TaxDollarWatch local-gov-audit-kit.

Run from the kit root:
    python3 -B -W error tests/test_kit.py

Verifies --help on every script, runs all four audit screens on the 100%
synthetic examples (outputs go to a temporary directory), asserts the planted
synthetic findings, checks determinism across consecutive runs, and confirms
that only Python standard-library modules are imported.

Every flagged item is a statistical anomaly or investigative lead requiring
primary-record verification, never proof of wrongdoing.
"""
import ast
import csv
import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
SCRIPTS = KIT / "scripts"
EXAMPLES = KIT / "examples"
ALL_SCRIPTS = [
    "pcard_split_detector.py",
    "ap_threshold_clustering.py",
    "entity_crosscheck.py",
    "timing_permutation_test.py",
    "run_demo.py",
]
CAVEAT = "never proof of wrongdoing"


def run(script, *args):
    cmd = [sys.executable, "-B", "-W", "error", str(SCRIPTS / script)] + [str(a) for a in args]
    return subprocess.run(cmd, capture_output=True, text=True, cwd=str(KIT))


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class KitTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory(prefix="audit_kit_test_")
        cls.tmp = Path(cls._tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def assertClean(self, proc, label):
        self.assertEqual(proc.returncode, 0, f"{label}: exit {proc.returncode}\n{proc.stderr}")
        self.assertEqual(proc.stderr, "", f"{label}: stderr not empty:\n{proc.stderr}")

    # ---------- CLI basics ----------
    def test_help_all_scripts(self):
        for s in ALL_SCRIPTS:
            with self.subTest(script=s):
                proc = run(s, "--help")
                self.assertClean(proc, f"{s} --help")
                self.assertIn("usage:", proc.stdout)
                self.assertIn(CAVEAT, " ".join(proc.stdout.split()))

    def test_stdlib_only_imports(self):
        stdlib = set(sys.stdlib_module_names)
        for s in ALL_SCRIPTS:
            tree = ast.parse((SCRIPTS / s).read_text(encoding="utf-8"))
            mods = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    mods.update(a.name.split(".")[0] for a in node.names)
                elif isinstance(node, ast.ImportFrom) and node.module:
                    mods.add(node.module.split(".")[0])
            with self.subTest(script=s):
                self.assertTrue(mods <= stdlib, f"{s} imports non-stdlib modules: {sorted(mods - stdlib)}")

    def test_examples_are_valid_csv(self):
        expected = {
            "sample_ap.csv": (["payment_id", "payment_date", "vendor_id", "vendor_name", "vendor_address",
                               "po_number", "department", "amount", "description"], 60, 90),
            "sample_pcard.csv": (["txn_id", "txn_date", "cardholder", "department", "merchant", "gl_code",
                                  "amount", "description"], 50, 70),
            "sample_donations.csv": (["contribution_id", "donation_date", "donor_name", "donor_address",
                                      "recipient", "amount"], 35, 50),
            "sample_awards.csv": (["award_id", "award_date", "vendor_name", "vendor_id", "department",
                                   "amount", "contract_title"], 25, 35),
        }
        for name, (cols, lo, hi) in expected.items():
            with self.subTest(file=name):
                raw = (EXAMPLES / name).read_bytes()
                self.assertNotIn(b"\r", raw, f"{name}: expected LF line endings")
                rows = list(csv.reader(raw.decode("utf-8").splitlines()))
                self.assertEqual(rows[0], cols)
                self.assertTrue(all(len(r) == len(cols) for r in rows), f"{name}: ragged rows")
                self.assertTrue(lo <= len(rows) - 1 <= hi, f"{name}: {len(rows) - 1} rows outside {lo}-{hi}")
                ids = [r[0] for r in rows[1:]]
                self.assertEqual(len(ids), len(set(ids)), f"{name}: duplicate IDs")

    # ---------- Screen 1: P-Card ----------
    def test_pcard_split_detector(self):
        out = self.tmp / "pcard.csv"
        proc = run("pcard_split_detector.py", EXAMPLES / "sample_pcard.csv", "--out", out)
        self.assertClean(proc, "pcard")
        self.assertIn(CAVEAT, " ".join(proc.stdout.split()))
        rows = read_csv(out)
        self.assertEqual(len(rows), 2)
        by_type = {r["split_type"]: r for r in rows}
        self.assertEqual(set(by_type), {"SAME_GL", "MULTI_GL"})
        s = by_type["SAME_GL"]
        self.assertEqual((s["cardholder"], s["merchant"], s["first_date"], s["last_date"]),
                         ("Jordan Patel", "Northstar Office Goods", "2025-04-14", "2025-04-14"))
        self.assertEqual((s["charge_count"], s["group_total"], s["gl_codes"]), ("3", "6840.00", "5210"))
        self.assertEqual(s["txn_ids"], "PC-0032;PC-0033;PC-0034")
        m = by_type["MULTI_GL"]
        self.assertEqual((m["cardholder"], m["merchant"], m["first_date"], m["last_date"]),
                         ("Casey Morgan", "Pinecone IT Solutions", "2025-05-06", "2025-05-07"))
        self.assertEqual((m["charge_count"], m["group_total"], m["gl_codes"]), ("3", "6450.00", "5310;5320"))
        flagged = set(";".join(r["txn_ids"] for r in rows).split(";"))
        # non-split controls must not be flagged
        for control in ["PC-0011", "PC-0012", "PC-0016", "PC-0017", "PC-0019", "PC-0020",
                        "PC-0059", "PC-0060", "PC-0051", "PC-0061", "PC-0062"]:
            self.assertNotIn(control, flagged)
        self.assertIn("SAME_GL: 1", proc.stdout)
        self.assertIn("MULTI_GL: 1", proc.stdout)

    def test_pcard_window_options(self):
        out0 = self.tmp / "pcard_w0.csv"
        self.assertClean(run("pcard_split_detector.py", EXAMPLES / "sample_pcard.csv", "--window-days", "0", "--out", out0), "pcard w0")
        rows0 = read_csv(out0)
        multi0 = [r for r in rows0 if r["split_type"] == "MULTI_GL"]
        self.assertEqual(len(multi0), 1)
        self.assertEqual(multi0[0]["charge_count"], "2")  # same-day portion only
        outj = self.tmp / "pcard.json"
        self.assertClean(run("pcard_split_detector.py", "--input", EXAMPLES / "sample_pcard.csv", "--out", outj), "pcard json")
        self.assertTrue(outj.read_text(encoding="utf-8").lstrip().startswith("{"))

    # ---------- Screen 2: AP ----------
    def test_ap_threshold_clustering(self):
        out = self.tmp / "ap.csv"
        proc = run("ap_threshold_clustering.py", EXAMPLES / "sample_ap.csv", "--out", out)
        self.assertClean(proc, "ap")
        self.assertIn(CAVEAT, " ".join(proc.stdout.split()))
        rows = read_csv(out)
        self.assertEqual(len(rows), 2)
        cedar = [r for r in rows if r["vendor_name"] == "Cedar Creek Consulting Inc"][0]
        maple = [r for r in rows if r["vendor_name"] == "Maple Ridge Paving Co"][0]
        self.assertEqual((cedar["band_low"], cedar["band_high"], cedar["payment_count"]), ("45000.00", "50000.00", "6"))
        self.assertEqual(cedar["payment_ids"], "AP-0003;AP-0011;AP-0021;AP-0033;AP-0041;AP-0058")
        self.assertEqual(cedar["band_total"], "285790.50")
        self.assertEqual((maple["band_low"], maple["band_high"], maple["payment_count"]), ("90000.00", "100000.00", "4"))
        self.assertEqual(maple["payment_ids"], "AP-0012;AP-0029;AP-0035;AP-0062")
        self.assertEqual(maple["band_total"], "381705.90")
        flagged = set(";".join(r["payment_ids"] for r in rows).split(";"))
        ap = {r["payment_id"]: r for r in read_csv(EXAMPLES / "sample_ap.csv")}
        for pid in flagged:
            self.assertEqual(ap[pid]["po_number"].strip(), "", f"{pid} is PO-backed but was flagged")
        # PO-backed payments inside the bands, exact-threshold blank-PO payments, and isolated blank-PO payments are ignored
        for control in ["AP-0027", "AP-0049", "AP-0067", "AP-0023", "AP-0044", "AP-0056", "AP-0071",
                        "AP-0037", "AP-0050", "AP-0042", "AP-0064"]:
            self.assertNotIn(control, flagged)
        # exact threshold payments exist and are blank-PO, proving the half-open band
        self.assertEqual((ap["AP-0037"]["amount"], ap["AP-0037"]["po_number"].strip()), ("50000.00", ""))
        self.assertEqual((ap["AP-0050"]["amount"], ap["AP-0050"]["po_number"].strip()), ("100000.00", ""))
        # whitespace-only PO counts as blank
        self.assertEqual(ap["AP-0058"]["po_number"].strip(), "")
        self.assertNotEqual(ap["AP-0058"]["po_number"], "")

    def test_ap_custom_bands(self):
        out = self.tmp / "ap_custom.csv"
        proc = run("ap_threshold_clustering.py", EXAMPLES / "sample_ap.csv", "--bands", "45000:50000", "--min-count", "7", "--out", out)
        self.assertClean(proc, "ap custom")
        self.assertEqual(read_csv(out), [])

    # ---------- Screen 3: entity cross-check ----------
    def _links(self, name="xl.csv", *extra):
        out = self.tmp / name
        proc = run("entity_crosscheck.py", "--ap", EXAMPLES / "sample_ap.csv", "--donations",
                   EXAMPLES / "sample_donations.csv", "--awards", EXAMPLES / "sample_awards.csv", "--out", out, *extra)
        self.assertClean(proc, "entity")
        return proc, read_csv(out), out

    @staticmethod
    def _find(rows, mtype, a, b):
        return [l for l in rows if l["match_type"] == mtype and {l["left_name"], l["right_name"]} == {a, b}]

    def test_entity_crosscheck_tiers(self):
        proc, rows, _ = self._links()
        self.assertIn(CAVEAT, " ".join(proc.stdout.split()))
        exact = self._find(rows, "exact", "Bluebell Civil Engineering LLC", "Bluebell Civil Engineering LLC")
        self.assertTrue(exact and all(l["status"] == "Confirmed" and l["confidence"] == "High" for l in exact))
        suffix = self._find(rows, "exact", "Maple Ridge Paving Co", "Maple Ridge Paving LLC")
        self.assertTrue(suffix, "suffix variation Co/LLC should be an exact normalized match")
        self.assertTrue(self._find(rows, "exact", "Silver Oak Builders LLC", "Silver Oak Builders Inc"))
        srt = self._find(rows, "sorted_token", "Maple Ridge Paving Co", "Paving Co Maple Ridge")
        self.assertTrue(srt and all(l["status"] == "Probable" and l["confidence"] == "Medium" for l in srt))
        tok = self._find(rows, "token_overlap", "Cedar Creek Consulting Inc", "Cedar Creek Advisory & Consulting Group")
        self.assertTrue(tok and all(l["status"] == "Candidate" and l["confidence"] == "Low" for l in tok))
        sid = self._find(rows, "stable_id", "Lakeshore Survey Partners LLC", "Lakeshore Survey Partner Co")
        self.assertTrue(sid and all(l["status"] == "Confirmed" and "V-10042" in l["notes"] for l in sid))
        addr = self._find(rows, "shared_address", "Willow Lane Printing LLC", "Aspen Ridge Security LLC")
        self.assertTrue(addr and all(l["status"] == "Probable" and l["confidence"] == "Medium" for l in addr))
        # homonym traps
        hom = [l for l in rows if {l["left_name"], l["right_name"]} == {"Summit Transit Services", "Summit Bakery Services"}]
        self.assertTrue(hom and all(l["status"] == "Homonym_Warning" for l in hom))
        hom2 = [l for l in rows if {l["left_name"], l["right_name"]} == {"Oakridge Christian School", "Oakridge Charter School"}]
        self.assertTrue(hom2 and all(l["status"] == "Homonym_Warning" for l in hom2))
        for l in rows:
            if "Summit Bakery Services" in (l["left_name"], l["right_name"]) and "Summit Transit Services" in (l["left_name"], l["right_name"]):
                self.assertNotIn(l["status"], {"Confirmed", "Probable", "Candidate"})
        mail = [l for l in rows if l["status"] == "Excluded_MailDrop"]
        self.assertTrue(mail)
        self.assertTrue(all("700 CEDAR BLVD SUITE 900" in l["notes"] for l in mail))
        # confidence tiers stay separated
        for l in rows:
            if l["status"] == "Confirmed":
                self.assertEqual(l["confidence"], "High")
            if l["status"] == "Candidate":
                self.assertEqual(l["confidence"], "Low")

    def test_entity_source_rows_traceable(self):
        _, rows, _ = self._links("xl_rows.csv")
        files = {"ap": EXAMPLES / "sample_ap.csv", "donations": EXAMPLES / "sample_donations.csv",
                 "awards": EXAMPLES / "sample_awards.csv"}
        names = {}
        for ds, path in files.items():
            with open(path, newline="", encoding="utf-8") as fh:
                for rownum, rec in enumerate(csv.DictReader(fh), start=2):
                    col = "donor_name" if ds == "donations" else "vendor_name"
                    names[(ds, rownum)] = rec[col]
        for l in rows:
            for side in ("left", "right"):
                for rn in l[f"{side}_rows"].split(";"):
                    self.assertEqual(names[(l[f"{side}_dataset"], int(rn))], l[f"{side}_name"])

    # ---------- Screen 4: timing ----------
    def _timing(self, name, *extra):
        out = self.tmp / name
        proc = run("timing_permutation_test.py", "--donations", EXAMPLES / "sample_donations.csv",
                   "--awards", EXAMPLES / "sample_awards.csv", "--out", out, *extra)
        self.assertClean(proc, "timing")
        return proc, {r["entity"]: r for r in read_csv(out)}, out

    def test_timing_permutation(self):
        proc, res, out1 = self._timing("t1.csv")
        _, _, out2 = self._timing("t2.csv")
        self.assertEqual(sha(out1), sha(out2), "timing output not deterministic")
        self.assertIn("never proof of causation or wrongdoing", proc.stdout)
        blue = res["BLUEBELL CIVIL ENGINEERING"]
        self.assertEqual(blue["status"], "TESTED")
        self.assertGreaterEqual(int(blue["n_donations"]), 5)
        self.assertLess(float(blue["p_value"]), 0.05)
        self.assertEqual(blue["lead_flag"], "YES")
        self.assertGreater(float(blue["p_value"]), 0.0)
        maple = res["MAPLE RIDGE PAVING"]
        self.assertEqual(maple["status"], "TESTED")
        self.assertGreaterEqual(int(maple["n_donations"]), 4)
        self.assertGreaterEqual(float(maple["p_value"]), 0.15)
        self.assertEqual(maple["lead_flag"], "NO")
        river = res["RIVERBEND SUPPLIES"]
        self.assertEqual(river["n_donations"], "2")
        self.assertTrue(river["status"].startswith("EXCLUDED"))
        self.assertEqual(river["p_value"], "")

    # ---------- Demo + determinism + hygiene ----------
    def test_run_demo(self):
        out = self.tmp / "demo"
        proc = run("run_demo.py", "--out-dir", out)
        self.assertClean(proc, "run_demo")
        self.assertIn("0 FAILED", proc.stdout)
        self.assertNotIn("[FAIL]", proc.stdout)
        self.assertTrue((out / "timing_permutation.csv").exists())
        proc2 = run("run_demo.py")
        self.assertClean(proc2, "run_demo default")

    def test_deterministic_outputs(self):
        for i in ("a", "b"):
            d = self.tmp / f"det_{i}"
            d.mkdir()
            self.assertClean(run("pcard_split_detector.py", EXAMPLES / "sample_pcard.csv", "--out", d / "pc.csv"), "pc")
            self.assertClean(run("ap_threshold_clustering.py", EXAMPLES / "sample_ap.csv", "--out", d / "ap.csv"), "ap")
            self.assertClean(run("entity_crosscheck.py", "--ap", EXAMPLES / "sample_ap.csv", "--donations",
                                 EXAMPLES / "sample_donations.csv", "--awards", EXAMPLES / "sample_awards.csv",
                                 "--out", d / "xl.csv"), "xl")
        for f in ("pc.csv", "ap.csv", "xl.csv"):
            self.assertEqual(sha(self.tmp / "det_a" / f), sha(self.tmp / "det_b" / f), f"{f} differs between runs")

    def test_inputs_unchanged_and_no_pycache(self):
        before = {p.name: sha(p) for p in sorted(EXAMPLES.glob("*.csv"))}
        self.assertClean(run("run_demo.py"), "demo")
        after = {p.name: sha(p) for p in sorted(EXAMPLES.glob("*.csv"))}
        self.assertEqual(before, after)
        self.assertEqual(list(KIT.rglob("__pycache__")), [])
        self.assertEqual(list(KIT.rglob("*.pyc")), [])


if __name__ == "__main__":
    unittest.main(verbosity=2, testRunner=unittest.TextTestRunner(stream=sys.stdout, verbosity=2))
