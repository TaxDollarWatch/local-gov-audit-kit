#!/usr/bin/env python3
"""Build a complete, self-contained static mirror of the TaxDollarWatch website.

Assembles ./mirror-dist/ (or --output DIR) from:
  * site/                         the static website files (HTML, CSS, JS, images, ...)
  * the kit files in the repo     copied to kit/ (plain, browsable copies)
  * kit/manifest.json             list of kit files + SHA-256 and size of each file,
                                  plus SHA-256 and size of the downloadable .zip
  * downloads/local-gov-audit-kit.zip
                                  built deterministically from the clean kit files

The .zip contains only the kit files, so website-mirror files (site/, this script,
MIRRORING.md), .git/, caches, and build output are never packaged.

Zero dependencies: Python 3.8+ standard library only.

Usage:
    python3 scripts/build_site_mirror.py
    python3 scripts/build_site_mirror.py --output /path/to/mirror-dist
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import stat
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SITE = REPO / "site"
ARCHIVE_ROOT = "local-gov-audit-kit"

# Top-level repo entries that are NOT part of the downloadable kit.
NON_KIT_TOP_LEVEL = {
    "site",
    "mirror-dist",
    "MIRRORING.md",
    ".git",
    ".github",
    ".gitignore",
    ".gitattributes",
    ".nojekyll",
}
# Files anywhere that are never packaged.
SKIP_NAMES = {"__pycache__", ".DS_Store", ".git"}
SKIP_SUFFIXES = {".pyc", ".pyo"}
# Files inside scripts/ that belong to the website mirror, not the kit.
NON_KIT_SCRIPTS = {"scripts/build_site_mirror.py"}

# Fixed metadata so the same kit files always produce byte-identical archives.
ZIP_DATE = (2026, 1, 1, 0, 0, 0)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def is_skipped(name: str) -> bool:
    return name in SKIP_NAMES or Path(name).suffix in SKIP_SUFFIXES


def collect_kit_files() -> list[str]:
    """Return sorted POSIX paths of kit files relative to the repo root."""
    files: list[str] = []
    for top in sorted(os.listdir(REPO)):
        if top in NON_KIT_TOP_LEVEL or is_skipped(top):
            continue
        p = REPO / top
        if p.is_symlink():
            continue
        if p.is_file():
            files.append(top)
            continue
        if p.is_dir():
            for dirpath, dirnames, filenames in os.walk(p):
                dirnames[:] = sorted(d for d in dirnames if not is_skipped(d))
                for fn in sorted(filenames):
                    if is_skipped(fn):
                        continue
                    full = Path(dirpath) / fn
                    if full.is_symlink() or not full.is_file():
                        continue
                    rel = full.relative_to(REPO).as_posix()
                    if rel in NON_KIT_SCRIPTS:
                        continue
                    files.append(rel)
    return sorted(files)


def collect_site_files() -> list[str]:
    files: list[str] = []
    for dirpath, dirnames, filenames in os.walk(SITE):
        dirnames[:] = sorted(d for d in dirnames if not is_skipped(d))
        for fn in sorted(filenames):
            if is_skipped(fn):
                continue
            full = Path(dirpath) / fn
            if full.is_file():
                files.append(full.relative_to(SITE).as_posix())
    return sorted(files)


def build_zip(kit_files: list[str], dest: Path) -> None:
    """Write a deterministic zip: sorted entries, fixed timestamps and modes."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    dirs: set[str] = {ARCHIVE_ROOT + "/"}
    for rel in kit_files:
        parts = rel.split("/")[:-1]
        for i in range(1, len(parts) + 1):
            dirs.add(ARCHIVE_ROOT + "/" + "/".join(parts[:i]) + "/")
    entries = sorted(dirs | {ARCHIVE_ROOT + "/" + rel for rel in kit_files})
    with zipfile.ZipFile(dest, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for name in entries:
            info = zipfile.ZipInfo(name, date_time=ZIP_DATE)
            info.create_system = 3  # Unix
            if name.endswith("/"):
                info.compress_type = zipfile.ZIP_STORED
                info.external_attr = (stat.S_IFDIR | 0o755) << 16 | 0x10
                zf.writestr(info, b"")
            else:
                rel = name[len(ARCHIVE_ROOT) + 1:]
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = (stat.S_IFREG | 0o644) << 16
                zf.writestr(info, (REPO / rel).read_bytes(), compresslevel=9)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--output", "-o", default=str(REPO / "mirror-dist"),
        help="output directory (default: ./mirror-dist/ in the repo root)",
    )
    parser.add_argument(
        "--keep", action="store_true",
        help="do not delete an existing output directory first (fails if it exists)",
    )
    args = parser.parse_args()

    out = Path(args.output).resolve()
    if not SITE.is_dir():
        print(f"error: missing site directory: {SITE}", file=sys.stderr)
        return 1
    if out == REPO or out == SITE or REPO in out.parents and out == REPO / "site":
        print("error: refusing to write into the repo root or site/", file=sys.stderr)
        return 1
    if out.exists():
        if args.keep:
            print(f"error: output already exists: {out}", file=sys.stderr)
            return 1
        if any(out.iterdir()) and not (out / "index.html").exists():
            print(f"error: {out} exists, is not empty, and is not a previous mirror build", file=sys.stderr)
            return 1
        shutil.rmtree(out)
    out.mkdir(parents=True)

    # 1. Website files
    site_files = collect_site_files()
    for rel in site_files:
        dst = out / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SITE / rel, dst)
    # Tell GitHub Pages not to run Jekyll (keeps files/folders starting with "_").
    (out / ".nojekyll").write_bytes(b"")

    # 2. Kit files (plain copies under kit/)
    kit_files = collect_kit_files()
    details = []
    for rel in kit_files:
        dst = out / "kit" / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO / rel, dst)
        details.append({"path": rel, "sha256": sha256_file(REPO / rel), "bytes": (REPO / rel).stat().st_size})

    # 3. Downloadable archive
    zip_path = out / "downloads" / "local-gov-audit-kit.zip"
    build_zip(kit_files, zip_path)

    # 4. Manifest
    manifest = {
        "files": kit_files,
        "sha256": sha256_file(zip_path),
        "bytes": zip_path.stat().st_size,
        "file_details": details,
    }
    (out / "kit").mkdir(exist_ok=True)
    (out / "kit" / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    total = sum(1 for p in out.rglob("*") if p.is_file())
    print(f"Mirror built: {out}")
    print(f"  website files: {len(site_files)} (+ .nojekyll)")
    print(f"  kit files:     {len(kit_files)} (+ kit/manifest.json)")
    print(f"  zip:           downloads/local-gov-audit-kit.zip  {manifest['bytes']} bytes  sha256 {manifest['sha256']}")
    print(f"  total files:   {total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
