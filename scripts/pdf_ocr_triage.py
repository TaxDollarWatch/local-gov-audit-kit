#!/usr/bin/env python3
"""pdf_ocr_triage.py - county-agnostic PDF text-layer triage and bounded-CPU OCR helper.

Standard library only. Calls external command-line tools when needed:
poppler-utils (pdftotext, pdftoppm) and tesseract (or ocrmypdf if explicitly
selected with --ocr-engine ocrmypdf).

Built for large public-records PDF dumps (for example 1,500+ scanned
campaign-finance reports, deeds or agenda packets) where some files already
carry a text layer and others are image-only scans.

Triage mode (default):
  Scans a directory of *.pdf files (recursively by default; --no-recursive for
  the top level only) and classifies each file as
    text_ready  extracted text has at least --min-chars non-whitespace
                characters AND at least --min-words words;
    needs_ocr   readable PDF whose text layer is below either threshold
                (typically an image-only scan);
    error       unreadable, corrupt, encrypted or otherwise failing pdftotext.
  Writes pdf_triage.csv and pdf_triage.json (per-file relative path, size,
  character count, word count, page count, status, error detail) and prints a
  summary JSON to stdout.

Optional --run-ocr mode:
  Runs OCR only on needs_ocr files, writing one .txt per PDF (plus a searchable
  PDF when --ocr-engine ocrmypdf is used) under --ocr-out-dir, preserving the
  relative folder structure. The default engine renders pages with pdftoppm and
  OCRs each page with tesseract; every OCR subprocess runs with
  OMP_THREAD_LIMIT=1 so tesseract cannot spawn unbounded OpenMP threads.
  Work runs in a bounded thread pool (--workers, default 2, allowed 1..4) so
  automated runs cannot spike CPU load.

Missing external tools produce a clear error on stderr and a non-zero exit.
Triage status describes machine readability only; it is not a finding about
any record. Any later analytic flag remains an anomaly / lead requiring
primary-record verification, never proof of wrongdoing.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DEFAULT_WORKERS = 2
MAX_WORKERS = 4
DEFAULT_MIN_CHARS = 100
DEFAULT_MIN_WORDS = 20
TRIAGE_FIELDS = [
    "relative_path", "file_size_bytes", "pages", "char_count", "word_count",
    "status", "error", "ocr_status", "ocr_output", "ocr_error",
]
STATUSES = ("text_ready", "needs_ocr", "error")


# ---------------------------------------------------------------- helpers
def find_pdfs(input_dir, recursive=True):
    root = Path(input_dir)
    it = root.rglob("*") if recursive else root.glob("*")
    files = [p for p in it if p.is_file() and p.suffix.lower() == ".pdf"]
    return sorted(files, key=lambda p: p.relative_to(root).as_posix())


def missing_tools(names, which=shutil.which):
    return [n for n in names if which(n) is None]


def required_tools(run_ocr=False, engine="tesseract"):
    tools = ["pdftotext"]
    if run_ocr:
        if engine == "ocrmypdf":
            tools.append("ocrmypdf")
        else:
            tools += ["pdftoppm", "tesseract"]
    return tools


def text_metrics(text):
    """Return (non-whitespace character count, word count) of extracted text."""
    text = (text or "").replace("\f", " ")
    chars = sum(1 for c in text if not c.isspace())
    words = len(text.split())
    return chars, words


def classify(chars, words, min_chars=DEFAULT_MIN_CHARS, min_words=DEFAULT_MIN_WORDS):
    return "text_ready" if (chars >= min_chars and words >= min_words) else "needs_ocr"


def ocr_env(base=None):
    env = dict(os.environ if base is None else base)
    env["OMP_THREAD_LIMIT"] = "1"
    return env


def run_cmd(cmd, env=None, timeout=None):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env,
                          timeout=timeout, check=False)


def _short_err(proc):
    msg = (proc.stderr or b"").decode("utf-8", "replace").strip().replace("\n", " | ")
    return msg[:300] or ("exit code " + str(proc.returncode))


def page_count(path, timeout):
    if shutil.which("pdfinfo") is None:
        return ""
    try:
        proc = run_cmd(["pdfinfo", str(path)], timeout=timeout)
    except (subprocess.TimeoutExpired, OSError):
        return ""
    if proc.returncode != 0:
        return ""
    for line in proc.stdout.decode("utf-8", "replace").splitlines():
        if line.startswith("Pages:"):
            return line.split(":", 1)[1].strip()
    return ""


def triage_one(path, root, min_chars, min_words, timeout):
    rel = path.relative_to(root).as_posix()
    rec = {"relative_path": rel, "file_size_bytes": "", "pages": "", "char_count": "", "word_count": "",
           "status": "error", "error": "", "ocr_status": "", "ocr_output": "", "ocr_error": ""}
    try:
        rec["file_size_bytes"] = path.stat().st_size
    except OSError as exc:
        rec["error"] = "stat failed: " + str(exc)
        return rec
    try:
        with open(path, "rb") as fh:
            head = fh.read(1024)
    except OSError as exc:
        rec["error"] = "read failed: " + str(exc)
        return rec
    if b"%PDF-" not in head:
        rec["error"] = "not a PDF file (missing %PDF- header)"
        return rec
    try:
        proc = run_cmd(["pdftotext", "-enc", "UTF-8", "-q", str(path), "-"], timeout=timeout)
    except subprocess.TimeoutExpired:
        rec["error"] = "pdftotext timed out after " + str(timeout) + "s"
        return rec
    except OSError as exc:
        rec["error"] = "pdftotext failed to start: " + str(exc)
        return rec
    if proc.returncode != 0:
        rec["error"] = "pdftotext error: " + _short_err(proc)
        return rec
    text = proc.stdout.decode("utf-8", "replace")
    chars, words = text_metrics(text)
    rec["char_count"] = chars
    rec["word_count"] = words
    rec["pages"] = page_count(path, timeout)
    rec["status"] = classify(chars, words, min_chars, min_words)
    return rec


def _ocr_output_base(ocr_out, rel):
    target = Path(ocr_out) / rel
    return target.with_name(target.name[:-4] if target.name.lower().endswith(".pdf") else target.name)


def ocr_one(path, root, ocr_out, engine, dpi, lang, timeout):
    rel = path.relative_to(root).as_posix()
    base = _ocr_output_base(ocr_out, rel)
    base.parent.mkdir(parents=True, exist_ok=True)
    env = ocr_env()
    try:
        if engine == "ocrmypdf":
            out_pdf = base.with_name(base.name + ".ocr.pdf")
            out_txt = base.with_name(base.name + ".txt")
            proc = run_cmd(["ocrmypdf", "--force-ocr", "--output-type", "pdf", "-l", lang,
                            "--sidecar", str(out_txt), str(path), str(out_pdf)], env=env, timeout=timeout)
            if proc.returncode != 0:
                return "ocr_error", "", "ocrmypdf error: " + _short_err(proc)
            return "ocr_done", str(out_txt.relative_to(ocr_out).as_posix()), ""
        with tempfile.TemporaryDirectory(prefix="pdf_ocr_triage_") as td:
            prefix = str(Path(td) / "page")
            proc = run_cmd(["pdftoppm", "-r", str(dpi), "-png", str(path), prefix], env=env, timeout=timeout)
            if proc.returncode != 0:
                return "ocr_error", "", "pdftoppm error: " + _short_err(proc)
            images = sorted(Path(td).glob("page-*.png"))
            if not images:
                return "ocr_error", "", "pdftoppm produced no page images"
            parts = []
            for img in images:
                tp = run_cmd(["tesseract", str(img), "stdout", "-l", lang], env=env, timeout=timeout)
                if tp.returncode != 0:
                    return "ocr_error", "", "tesseract error on " + img.name + ": " + _short_err(tp)
                parts.append(tp.stdout.decode("utf-8", "replace"))
        out_txt = base.with_name(base.name + ".txt")
        out_txt.write_text("\f".join(parts), encoding="utf-8")
        return "ocr_done", out_txt.relative_to(ocr_out).as_posix(), ""
    except subprocess.TimeoutExpired:
        return "ocr_error", "", "OCR timed out after " + str(timeout) + "s"
    except OSError as exc:
        return "ocr_error", "", "OCR failed: " + str(exc)


def write_reports(records, summary, out_csv, out_json):
    if out_csv:
        Path(out_csv).parent.mkdir(parents=True, exist_ok=True)
        with open(out_csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=TRIAGE_FIELDS, lineterminator="\n", extrasaction="ignore")
            w.writeheader()
            for r in records:
                w.writerow({k: r.get(k, "") for k in TRIAGE_FIELDS})
    if out_json:
        Path(out_json).parent.mkdir(parents=True, exist_ok=True)
        Path(out_json).write_text(json.dumps({"summary": summary, "files": records}, indent=2, sort_keys=True) + "\n",
                                  encoding="utf-8")


def workers_arg(value):
    try:
        n = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("--workers must be an integer from 1 to " + str(MAX_WORKERS) + "; got " + repr(value))
    if n < 1 or n > MAX_WORKERS:
        raise argparse.ArgumentTypeError("--workers must be between 1 and " + str(MAX_WORKERS)
                                         + " to keep CPU load bounded; got " + str(n))
    return n


def build_parser():
    p = argparse.ArgumentParser(
        description="County-agnostic PDF triage (text_ready vs needs_ocr vs error) with optional bounded-CPU OCR. "
                    "Standard library only; uses pdftotext, and pdftoppm + tesseract (or ocrmypdf) for --run-ocr.",
        epilog="Outputs describe machine readability only. Any later analytic flag is an anomaly/lead requiring "
               "primary-record verification, never proof of wrongdoing.",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input_dir_pos", nargs="?", default="", metavar="INPUT_DIR", help="Directory of PDFs (or use --input-dir)")
    p.add_argument("--input-dir", default="", help="Directory of PDFs to triage")
    p.add_argument("--recursive", dest="recursive", action="store_true", default=True,
                   help="Scan subdirectories (default)")
    p.add_argument("--no-recursive", dest="recursive", action="store_false", help="Scan only the top level")
    p.add_argument("--min-chars", type=int, default=DEFAULT_MIN_CHARS,
                   help="Minimum non-whitespace characters for text_ready (default 100)")
    p.add_argument("--min-words", type=int, default=DEFAULT_MIN_WORDS,
                   help="Minimum words for text_ready (default 20)")
    p.add_argument("--out-dir", default="", help="Directory for pdf_triage.csv and pdf_triage.json (default ./pdf_ocr_triage_out)")
    p.add_argument("--out-csv", default="", help="Explicit CSV report path (overrides --out-dir for CSV)")
    p.add_argument("--out-json", default="", help="Explicit JSON report path (overrides --out-dir for JSON)")
    p.add_argument("--workers", type=workers_arg, default=DEFAULT_WORKERS,
                   help="Bounded worker count, 1 to 4 (default 2)")
    p.add_argument("--timeout", type=int, default=300, help="Per-command timeout in seconds (default 300)")
    p.add_argument("--run-ocr", action="store_true", help="OCR files classified needs_ocr")
    p.add_argument("--ocr-out-dir", default="", help="Directory for OCR text output (default <out-dir>/ocr_text)")
    p.add_argument("--ocr-engine", choices=["tesseract", "ocrmypdf"], default="tesseract",
                   help="tesseract = pdftoppm + tesseract (default); ocrmypdf = ocrmypdf with sidecar text")
    p.add_argument("--dpi", type=int, default=300, help="Render resolution for pdftoppm (default 300)")
    p.add_argument("--lang", default="eng", help="OCR language (default eng)")
    return p


def run(args):
    input_dir = args.input_dir or args.input_dir_pos
    if not input_dir:
        print("error: provide an input directory (positional INPUT_DIR or --input-dir)", file=sys.stderr)
        return 2
    if args.input_dir and args.input_dir_pos and Path(args.input_dir).resolve() != Path(args.input_dir_pos).resolve():
        print("error: positional INPUT_DIR and --input-dir disagree", file=sys.stderr)
        return 2
    root = Path(input_dir)
    if not root.is_dir():
        print("error: input directory not found: " + str(root), file=sys.stderr)
        return 2
    if args.min_chars < 0 or args.min_words < 0:
        print("error: --min-chars and --min-words must be >= 0", file=sys.stderr)
        return 2
    if not (1 <= int(args.workers) <= MAX_WORKERS):
        print("error: --workers must be between 1 and " + str(MAX_WORKERS) + " to keep CPU load bounded; got "
              + str(args.workers), file=sys.stderr)
        return 2
    missing = missing_tools(required_tools(args.run_ocr, args.ocr_engine))
    if missing:
        print("error: required external tool(s) not found on PATH: " + ", ".join(missing)
              + ". Install poppler-utils (pdftotext, pdftoppm) and tesseract-ocr (or ocrmypdf) and retry.",
              file=sys.stderr)
        return 3

    out_dir = Path(args.out_dir) if args.out_dir else Path("pdf_ocr_triage_out")
    out_csv = Path(args.out_csv) if args.out_csv else out_dir / "pdf_triage.csv"
    out_json = Path(args.out_json) if args.out_json else out_dir / "pdf_triage.json"
    ocr_out = Path(args.ocr_out_dir) if args.ocr_out_dir else out_dir / "ocr_text"

    pdfs = find_pdfs(root, args.recursive)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        records = list(pool.map(lambda p: triage_one(p, root, args.min_chars, args.min_words, args.timeout), pdfs))

    if args.run_ocr:
        todo = [i for i, r in enumerate(records) if r["status"] == "needs_ocr"]
        for r in records:
            if r["status"] != "needs_ocr":
                r["ocr_status"] = "skipped"
        ocr_out.mkdir(parents=True, exist_ok=True)
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            results = list(pool.map(
                lambda i: ocr_one(pdfs[i], root, ocr_out, args.ocr_engine, args.dpi, args.lang, args.timeout), todo))
        for i, (st, outp, err) in zip(todo, results):
            records[i]["ocr_status"] = st
            records[i]["ocr_output"] = outp
            records[i]["ocr_error"] = err

    counts = {s: sum(1 for r in records if r["status"] == s) for s in STATUSES}
    summary = {
        "input_dir": root.name,
        "recursive": bool(args.recursive),
        "pdf_files": len(records),
        "text_ready": counts["text_ready"],
        "needs_ocr": counts["needs_ocr"],
        "error": counts["error"],
        "min_chars": args.min_chars,
        "min_words": args.min_words,
        "workers": int(args.workers),
        "run_ocr": bool(args.run_ocr),
        "ocr_engine": args.ocr_engine if args.run_ocr else "",
        "ocr_done": sum(1 for r in records if r["ocr_status"] == "ocr_done"),
        "ocr_error": sum(1 for r in records if r["ocr_status"] == "ocr_error"),
        "out_csv": str(out_csv),
        "out_json": str(out_json),
        "ocr_out_dir": str(ocr_out) if args.run_ocr else "",
        "note": "Triage status describes machine readability only; not a finding about any record.",
    }
    write_reports(records, summary, out_csv, out_json)
    print(json.dumps(summary, sort_keys=True))
    return 0


def main(argv=None):
    return run(build_parser().parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
