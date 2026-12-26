#!/usr/bin/env python3
"""pdf_metadata_forensics.py - county-agnostic PDF metadata forensics.

Standard library only (calls poppler-utils `pdfinfo` when available, with a
pure-Python fallback that reads the PDF Info dictionary / XMP).

Scans --pdf-dir recursively for *.pdf and extracts Author, Creator, Producer,
CreationDate, ModDate, Title, Pages, FileSize and SHA-256. Flags:
  1. shared-authoring clusters (same Author, or same Author+Creator) across
     distinct PDFs, separated into internal-staff vs external/cross-submission
     clusters by --internal-author-regex;
  2. tight timestamp clusters (CreationDate or ModDate within --window-minutes
     across distinct PDFs in different folders or with different filenames);
  3. post-creation modification gaps (ModDate - CreationDate > 24h) and
     metadata-stripped / anomalous PDFs.

Metadata is easily edited or inherited from templates; every flag is an
anomaly / lead requiring primary-record verification, never proof of wrongdoing.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

csv.field_size_limit(50_000_000)

TZ_OFFSETS = {
    "UT": 0, "UTC": 0, "GMT": 0, "Z": 0,
    "EST": -5, "EDT": -4, "CST": -6, "CDT": -5, "MST": -7, "MDT": -6, "PST": -8, "PDT": -7,
    "AKST": -9, "AKDT": -8, "HST": -10,
}


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def pdfinfo_meta(path):
    try:
        cp = subprocess.run(["pdfinfo", "-isodates", str(path)], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            timeout=120)
    except Exception as exc:  # noqa: BLE001
        return None, "pdfinfo_error:" + type(exc).__name__
    text = cp.stdout.decode("utf-8", "replace")
    if cp.returncode != 0 and not text.strip():
        err = cp.stderr.decode("utf-8", "replace").strip().splitlines()
        return None, "pdfinfo_failed:" + (err[0][:120] if err else str(cp.returncode))
    meta = {}
    for line in text.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, ""


def _decode_pdf_string(raw):
    raw = raw.strip()
    if raw.startswith(b"<") and raw.endswith(b">"):
        try:
            b = bytes.fromhex(re.sub(rb"\s", b"", raw[1:-1]).decode("ascii"))
        except Exception:  # noqa: BLE001
            return ""
    elif raw.startswith(b"(") and raw.endswith(b")"):
        b = raw[1:-1]
        b = re.sub(rb"\\([nrtbf()\\])", lambda m: {b"n": b"\n", b"r": b"\r", b"t": b"\t"}.get(m.group(1), m.group(1)), b)
    else:
        return ""
    if b.startswith(b"\xfe\xff"):
        return b[2:].decode("utf-16-be", "replace")
    return b.decode("latin-1", "replace")


def fallback_meta(path):
    data = Path(path).read_bytes()
    meta = {}
    for key in ("Title", "Author", "Creator", "Producer", "CreationDate", "ModDate"):
        m = None
        for mm in re.finditer(rb"/" + key.encode() + rb"\s*(\((?:\\.|[^\\)])*\)|<[0-9A-Fa-f\s]*>)", data):
            m = mm
        if m:
            meta[key] = _decode_pdf_string(m.group(1))
    pages = len(re.findall(rb"/Type\s*/Page[^s]", data))
    if pages:
        meta["Pages"] = str(pages)
    return meta


def parse_pdf_date(s):
    """Return (aware UTC datetime or None, raw)."""
    s = (s or "").strip()
    if not s:
        return None
    t = s
    m = re.match(r"^D:(\d{4})(\d{2})?(\d{2})?(\d{2})?(\d{2})?(\d{2})?\s*([+\-Z])?(\d{2})?'?(\d{2})?'?", t)
    if m:
        y, mo, d, h, mi, se = (int(m.group(i)) if m.group(i) else (1 if i in (2, 3) else 0) for i in range(1, 7))
        try:
            base = dt.datetime(y, mo, d, h, mi, se)
        except ValueError:
            return None
        sign = m.group(7)
        if sign in ("+", "-"):
            off = int(m.group(8) or 0) * 60 + int(m.group(9) or 0)
            off = off if sign == "+" else -off
        else:
            off = 0
        return base - dt.timedelta(minutes=off)
    m = re.match(r"^\w{3}\s+(\w{3})\s+(\d{1,2})\s+(\d{2}):(\d{2}):(\d{2})\s+(\d{4})(?:\s+(\S+))?", t)
    if m:
        try:
            base = dt.datetime.strptime(m.group(1) + " " + m.group(2) + " " + ":".join(m.group(i) for i in (3, 4, 5)) + " " + m.group(6), "%b %d %H:%M:%S %Y")
        except ValueError:
            return None
        tz = m.group(7) or ""
        off_min = 0
        if tz in TZ_OFFSETS:
            off_min = TZ_OFFSETS[tz] * 60
        else:
            mm = re.match(r"^([+\-])(\d{2}):?(\d{2})$", tz)
            if mm:
                off_min = int(mm.group(2)) * 60 + int(mm.group(3))
                if mm.group(1) == "-":
                    off_min = -off_min
        return base - dt.timedelta(minutes=off_min)
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2})(?::(\d{2}))?\s*(Z|[+\-]\d{2}(?::?\d{2})?)?", t)
    if m:
        try:
            base = dt.datetime(int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(6) or 0))
        except ValueError:
            return None
        tz = m.group(7) or ""
        off_min = 0
        mm = re.match(r"^([+\-])(\d{2}):?(\d{2})?$", tz)
        if mm:
            off_min = int(mm.group(2)) * 60 + int(mm.group(3) or 0)
            if mm.group(1) == "-":
                off_min = -off_min
        return base - dt.timedelta(minutes=off_min)
    return None


def iso(d):
    return d.strftime("%Y-%m-%d %H:%M:%S") if d else ""


def write_csv(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})


def process_one(args_tuple):
    path, root, use_pdfinfo, do_hash = args_tuple
    rel = os.path.relpath(path, root)
    rec = {"path": rel, "folder": os.path.dirname(rel) or ".", "filename": os.path.basename(rel)}
    try:
        rec["file_size"] = os.path.getsize(path)
    except OSError:
        rec["file_size"] = ""
    meta, err = (None, "")
    method = ""
    if use_pdfinfo:
        meta, err = pdfinfo_meta(path)
        method = "pdfinfo"
    if meta is None:
        try:
            meta = fallback_meta(path)
            method = "python_fallback"
            err = ""
        except Exception as exc:  # noqa: BLE001
            meta = {}
            err = "read_error:" + type(exc).__name__
            method = "failed"
    rec["method"] = method
    rec["error"] = err
    for k_out, k_in in (("title", "Title"), ("author", "Author"), ("creator", "Creator"), ("producer", "Producer"),
                        ("creation_raw", "CreationDate"), ("mod_raw", "ModDate"), ("pages", "Pages"),
                        ("encrypted", "Encrypted")):
        rec[k_out] = (meta.get(k_in) or "").strip()
    c = parse_pdf_date(rec["creation_raw"])
    m = parse_pdf_date(rec["mod_raw"])
    rec["creation_utc"] = iso(c)
    rec["mod_utc"] = iso(m)
    rec["_c"] = c
    rec["_m"] = m
    if c and m:
        rec["mod_minus_creation_hours"] = "%.2f" % ((m - c).total_seconds() / 3600.0)
    else:
        rec["mod_minus_creation_hours"] = ""
    rec["sha256"] = sha256_file(path) if do_hash else ""
    return rec


def timestamp_clusters(recs, key, window_min):
    items = sorted([r for r in recs if r[key] is not None], key=lambda r: (r[key], r["path"]))
    clusters = []
    i = 0
    n = len(items)
    while i < n:
        j = i
        while j + 1 < n and (items[j + 1][key] - items[i][key]).total_seconds() <= window_min * 60:
            j += 1
        if j > i:
            grp = items[i:j + 1]
            names = set(g["filename"] for g in grp)
            folders = set(g["folder"] for g in grp)
            if len(names) > 1 or len(folders) > 1:
                clusters.append(grp)
            i = j + 1
        else:
            i += 1
    return clusters


def run(args):
    root = Path(args.pdf_dir)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    includes = [s.strip("/").lower() for s in (args.include_subdir or [])]
    excludes = [s.strip("/").lower() for s in (args.exclude_subdir or [])]
    paths = []
    for dp, dn, fn in os.walk(root):
        dn.sort()
        for f in sorted(fn):
            if not f.lower().endswith(".pdf"):
                continue
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, root).lower()
            top = rel.split("/")[0]
            if includes and not any(rel.startswith(s) or top == s for s in includes):
                continue
            if excludes and any(rel.startswith(s) or top == s for s in excludes):
                continue
            paths.append(p)
    paths.sort()
    use_pdfinfo = (not args.no_pdfinfo) and shutil.which("pdfinfo") is not None
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        recs = list(ex.map(process_one, [(p, str(root), use_pdfinfo, not args.no_hash) for p in paths]))
    recs.sort(key=lambda r: r["path"])

    internal_rx = re.compile(args.internal_author_regex, re.I) if args.internal_author_regex else None
    internal_creator_rx = re.compile(args.internal_creator_regex, re.I) if args.internal_creator_regex else None

    def author_class(r):
        a = r["author"]
        if not a:
            return "no_author"
        if internal_rx and internal_rx.search(a):
            return "internal"
        return "external_or_unclassified"

    for r in recs:
        r["author_class"] = author_class(r)
        r["doc_category"] = r["path"].split("/")[0] if "/" in r["path"] else "."

    meta_fields = ["path", "doc_category", "folder", "filename", "title", "author", "author_class", "creator",
                   "producer", "creation_raw", "creation_utc", "mod_raw", "mod_utc", "mod_minus_creation_hours",
                   "pages", "file_size", "encrypted", "sha256", "method", "error"]
    write_csv(outdir / "pdf_metadata.csv", meta_fields, recs)

    # duplicate content
    by_hash = defaultdict(list)
    for r in recs:
        if r["sha256"]:
            by_hash[r["sha256"]].append(r["path"])

    # shared authoring
    clusters = []
    for basis, keyfn in (("author", lambda r: r["author"].strip().lower()),
                         ("author+creator", lambda r: (r["author"].strip().lower() + " || " + r["creator"].strip().lower()) if r["author"].strip() else "")):
        groups = defaultdict(list)
        for r in recs:
            k = keyfn(r)
            if k:
                groups[k].append(r)
        for k in sorted(groups):
            grp = groups[k]
            if len(grp) < args.min_cluster_size:
                continue
            folders = sorted(set(g["folder"] for g in grp))
            cats = sorted(set(g["doc_category"] for g in grp))
            classes = Counter(g["author_class"] for g in grp)
            cls = "internal" if classes.get("internal", 0) == len(grp) else "external_or_unclassified"
            creators = Counter(g["creator"] for g in grp)
            producers = Counter(g["producer"] for g in grp)
            distinct_hashes = len(set(g["sha256"] for g in grp if g["sha256"]))
            clusters.append({
                "basis": basis, "key": k, "author": grp[0]["author"], "cluster_class": cls,
                "pdf_count": len(grp), "distinct_sha256": distinct_hashes,
                "folder_count": len(folders), "doc_categories": ";".join(cats),
                "creators": "; ".join(c + " (" + str(n) + ")" for c, n in sorted(creators.items(), key=lambda kv: (-kv[1], kv[0]))[:5]),
                "producers": "; ".join(c + " (" + str(n) + ")" for c, n in sorted(producers.items(), key=lambda kv: (-kv[1], kv[0]))[:5]),
                "first_creation_utc": min((g["creation_utc"] for g in grp if g["creation_utc"]), default=""),
                "last_creation_utc": max((g["creation_utc"] for g in grp if g["creation_utc"]), default=""),
                "sample_paths": " ; ".join(g["path"] for g in grp[:6]),
                "label": "anomaly/lead requiring primary-record verification",
            })
    clusters.sort(key=lambda c: (c["basis"], c["cluster_class"] != "external_or_unclassified", -c["pdf_count"], c["key"]))
    for i, c in enumerate(clusters, start=1):
        c["cluster_id"] = "A%04d" % i
    write_csv(outdir / "shared_author_clusters.csv", [
        "cluster_id", "basis", "key", "author", "cluster_class", "pdf_count", "distinct_sha256", "folder_count",
        "doc_categories", "creators", "producers", "first_creation_utc", "last_creation_utc", "sample_paths", "label"], clusters)

    # timestamp clusters
    ts_rows = []
    for key, name in (("_c", "CreationDate"), ("_m", "ModDate")):
        for grp in timestamp_clusters(recs, key, args.window_minutes):
            authors = Counter(g["author"] or "(none)" for g in grp)
            cats = sorted(set(g["doc_category"] for g in grp))
            folders = sorted(set(g["folder"] for g in grp))
            hashes = set(g["sha256"] for g in grp if g["sha256"])
            classes = Counter(g["author_class"] for g in grp)
            span = (grp[-1][key] - grp[0][key]).total_seconds() / 60.0
            ts_rows.append({
                "timestamp_field": name, "pdf_count": len(grp), "distinct_sha256": len(hashes),
                "start_utc": iso(grp[0][key]), "end_utc": iso(grp[-1][key]), "span_minutes": "%.2f" % span,
                "folder_count": len(folders), "doc_categories": ";".join(cats),
                "distinct_authors": len(authors),
                "authors": "; ".join(a + " (" + str(n) + ")" for a, n in sorted(authors.items(), key=lambda kv: (-kv[1], kv[0]))[:6]),
                "external_or_unclassified_author_count": classes.get("external_or_unclassified", 0),
                "internal_author_count": classes.get("internal", 0),
                "no_author_count": classes.get("no_author", 0),
                "creators": "; ".join(c + " (" + str(n) + ")" for c, n in sorted(Counter(g["creator"] or "(none)" for g in grp).items(), key=lambda kv: (-kv[1], kv[0]))[:4]),
                "sample_paths": " ; ".join(g["path"] for g in grp[:6]),
                "label": "anomaly/lead requiring primary-record verification",
            })
    ts_rows.sort(key=lambda r: (r["timestamp_field"], -r["distinct_authors"], -r["pdf_count"], r["start_utc"]))
    for i, r in enumerate(ts_rows, start=1):
        r["cluster_id"] = "T%04d" % i
    write_csv(outdir / "timestamp_clusters.csv", [
        "cluster_id", "timestamp_field", "pdf_count", "distinct_sha256", "start_utc", "end_utc", "span_minutes",
        "folder_count", "doc_categories", "distinct_authors", "authors", "external_or_unclassified_author_count",
        "internal_author_count", "no_author_count", "creators", "sample_paths", "label"], ts_rows)

    # modification gaps and anomalies
    gaps = []
    anomalies = []
    for r in recs:
        if r["_c"] and r["_m"]:
            hrs = (r["_m"] - r["_c"]).total_seconds() / 3600.0
            if hrs > args.mod_gap_hours:
                gaps.append(dict(r, gap_hours="%.2f" % hrs))
            if hrs < -0.05:
                anomalies.append(dict(r, anomaly="mod_before_creation"))
        missing = [k for k in ("author", "creator", "producer", "creation_raw") if not r[k]]
        if r["error"]:
            anomalies.append(dict(r, anomaly="unreadable:" + r["error"]))
        elif len(missing) == 4:
            anomalies.append(dict(r, anomaly="metadata_stripped_all_core_fields_missing"))
        elif not r["author"]:
            anomalies.append(dict(r, anomaly="author_missing"))
        if not r["creation_raw"] and not r["error"] and len(missing) != 4:
            anomalies.append(dict(r, anomaly="creation_date_missing"))
    gaps.sort(key=lambda r: (-float(r["gap_hours"]), r["path"]))
    write_csv(outdir / "modification_gaps.csv", [
        "path", "doc_category", "author", "author_class", "creator", "producer", "creation_utc", "mod_utc",
        "gap_hours", "pages", "sha256"], gaps)
    anomalies.sort(key=lambda r: (r["anomaly"], r["path"]))
    write_csv(outdir / "metadata_anomalies.csv", [
        "path", "doc_category", "anomaly", "author", "creator", "producer", "creation_raw", "mod_raw", "method", "error"], anomalies)

    author_counts = Counter(r["author"] for r in recs if r["author"])
    summary = {
        "pdf_dir": str(root),
        "pdfs_scanned": len(recs),
        "method_counts": dict(sorted(Counter(r["method"] for r in recs).items())),
        "unreadable": sum(1 for r in recs if r["error"]),
        "with_author": sum(1 for r in recs if r["author"]),
        "without_author": sum(1 for r in recs if not r["author"]),
        "author_class_counts": dict(sorted(Counter(r["author_class"] for r in recs).items())),
        "distinct_authors": len(author_counts),
        "doc_category_counts": dict(sorted(Counter(r["doc_category"] for r in recs).items())),
        "duplicate_content_hash_groups": sum(1 for v in by_hash.values() if len(v) > 1),
        "duplicate_content_files": sum(len(v) for v in by_hash.values() if len(v) > 1),
        "shared_author_clusters_author_basis": sum(1 for c in clusters if c["basis"] == "author"),
        "shared_author_clusters_internal": sum(1 for c in clusters if c["basis"] == "author" and c["cluster_class"] == "internal"),
        "shared_author_clusters_external_or_unclassified": sum(1 for c in clusters if c["basis"] == "author" and c["cluster_class"] != "internal"),
        "window_minutes": args.window_minutes,
        "timestamp_clusters_creation": sum(1 for r in ts_rows if r["timestamp_field"] == "CreationDate"),
        "timestamp_clusters_mod": sum(1 for r in ts_rows if r["timestamp_field"] == "ModDate"),
        "timestamp_clusters_multi_author_creation": sum(1 for r in ts_rows if r["timestamp_field"] == "CreationDate" and r["distinct_authors"] >= 2),
        "mod_gap_hours": args.mod_gap_hours,
        "modification_gaps": len(gaps),
        "metadata_anomalies": len(anomalies),
        "anomaly_types": dict(sorted(Counter(a["anomaly"].split(":")[0] for a in anomalies).items())),
        "top_authors": [[a, n] for a, n in sorted(author_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:25]],
        "top_creators": [[a, n] for a, n in sorted(Counter(r["creator"] for r in recs if r["creator"]).items(), key=lambda kv: (-kv[1], kv[0]))[:15]],
        "top_producers": [[a, n] for a, n in sorted(Counter(r["producer"] for r in recs if r["producer"]).items(), key=lambda kv: (-kv[1], kv[0]))[:15]],
    }
    (outdir / "pdf_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if not k.startswith("top_")}, sort_keys=True))
    return 0


def build_parser():
    p = argparse.ArgumentParser(
        description="County-agnostic PDF metadata forensics (shared authoring, timestamp clusters, modification gaps). "
                    "Outputs are anomalies/leads requiring primary-record verification.")
    p.add_argument("--pdf-dir", required=True)
    p.add_argument("--outdir", required=True)
    p.add_argument("--include-subdir", action="append", default=[], help="Only scan these subdirectories (repeatable)")
    p.add_argument("--exclude-subdir", action="append", default=[], help="Skip these subdirectories (repeatable)")
    p.add_argument("--window-minutes", type=float, default=10.0)
    p.add_argument("--mod-gap-hours", type=float, default=24.0)
    p.add_argument("--min-cluster-size", type=int, default=2)
    p.add_argument("--internal-author-regex", default="", help="Regex identifying internal government-staff authors")
    p.add_argument("--internal-creator-regex", default="", help="Optional regex identifying internal creator software")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--no-pdfinfo", action="store_true", help="Force pure-Python metadata fallback")
    p.add_argument("--no-hash", action="store_true", help="Skip SHA-256 computation")
    return p


def main(argv=None):
    return run(build_parser().parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
