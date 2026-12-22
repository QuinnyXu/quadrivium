# /// script
# requires-python = "==3.12.*"
# dependencies = ["pyreadstat==1.2.8", "pandas==2.2.3", "numpy==2.1.3"]
# ///
"""
etl/acquire_herd_2020_repair.py — one-time FY 2020 CSV repair (acquisition step).

Why this exists
---------------
NCSES reissued the FY 2010-2024 HERD public-use zips alongside the FY 2025
release (member timestamps 2026-09-29). In the reissued FY 2020 standard-form
zip the CSV member is TRUNCATED: 6,387 rows / 15 institutions (Alabama through
Arizona), against ~240,000 rows / ~647 institutions in FY 2019 and FY 2021.
The ``herd2020.sas7bdat`` member of the same zip is complete.

``data/raw/MANIFEST.md`` designates the SAS member as the fallback source, so
this script converts it ONCE, at acquisition, to
``data/raw/herd/repaired/herd2020.csv`` (gitignored, regenerable), which
``etl/_load.py`` reads for FY 2020 in place of the truncated member. Same
pattern as the CLAUDE.md §3 acquisition-format lock: the reader dependency
(pyreadstat) is pinned in this script's inline metadata and never enters the
deposit runtime.

Self-check: every row of the truncated CSV must equal the first rows of the
SAS conversion, column for column. Any mismatch aborts before writing.

Run::

    uv run etl/acquire_herd_2020_repair.py

Retire this script (and ``_load.REPAIRED_CSV``) once NCSES posts a complete
FY 2020 CSV.
"""

from __future__ import annotations

import csv
import io
import sys
import tempfile
import zipfile
from pathlib import Path

import pyreadstat

ROOT = Path(__file__).resolve().parent.parent
ZIP_PATH = ROOT / "data" / "raw" / "herd" / "higher_education_r_and_d_2020.zip"
OUT_PATH = ROOT / "data" / "raw" / "herd" / "repaired" / "herd2020.csv"


def _text(v) -> str:
    """Render a SAS cell the way the NCSES CSV does (blank for missing)."""
    if v is None or v != v:
        return ""
    if isinstance(v, float):
        return str(int(v)) if v.is_integer() else repr(v)
    return str(v)


def main() -> int:
    with zipfile.ZipFile(ZIP_PATH) as zf:
        raw = zf.read("herd2020.csv")
        with tempfile.TemporaryDirectory() as tmp:
            sas = zf.extract("herd2020.sas7bdat", tmp)
            df, _ = pyreadstat.read_sas7bdat(sas, disable_datetime_conversion=True)

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        text = raw.decode("latin-1")
    truncated = list(csv.reader(io.StringIO(text, newline="")))
    header, trunc_rows = truncated[0], truncated[1:]

    by_lower = {c.lower(): c for c in df.columns}
    missing = [h for h in header if h.lower() not in by_lower]
    if missing:
        print(f"ABORT: SAS member lacks CSV columns {missing}; has {list(df.columns)}")
        return 1
    cols = [df[by_lower[h.lower()]].tolist() for h in header]
    rows = [[_text(v) for v in r] for r in zip(*cols)]
    print(f"truncated CSV rows: {len(trunc_rows):,}; SAS rows: {len(rows):,}")

    bad = [
        (i, h, a, b)
        for i, (t, s) in enumerate(zip(trunc_rows, rows))
        for h, a, b in zip(header, t, s)
        if a.strip() != b.strip()
    ]
    if bad or len(rows) <= len(trunc_rows):
        print(f"ABORT: {len(bad)} cell mismatches vs. truncated CSV; first: {bad[:8]}")
        return 1
    print("self-check PASS: truncated CSV is an exact prefix of the SAS member.")

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"wrote {OUT_PATH} ({OUT_PATH.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
