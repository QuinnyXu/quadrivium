"""
etl/spikes/herd_fy2025_anchor_verify.py — HERD panels vs. NSF 27-308 (FY 2025).

Compares the harmonized HERD parquets cell by cell with the published FY 2025
data tables staged in ``data/reference/``:

  A. Table 12 — standard-form total R&D, FY 2010-2025.
  B. Table 2  — all-institution (standard + short form) total R&D, FY 2010-2025.
  C. Table 10 — FY 2025 R&D by field: federal, nonfederal, all-source.
  D. Table 26 — personnel headcount and FTE by function, FY 2022-2025.

The xlsx tables are read-once reconciliation anchors, parsed with the standard
library; they are never loaded by the build. Exit code 1 if any cell differs
from the published value by more than rounding (0.5 of the published unit).

Run: uv run python etl/spikes/herd_fy2025_anchor_verify.py
"""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent.parent
REF = ROOT / "data" / "reference"
PANEL = (ROOT / "data" / "harmonized" / "herd_panel.parquet").as_posix()
PERSONNEL = (ROOT / "data" / "harmonized" / "herd_personnel.parquet").as_posix()
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
YEARS = range(2010, 2026)
GEO = "Geosciences, atmospheric sciences, and ocean sciences"

# Published Table 10 label -> panel discipline_fine. Labels are matched in
# table order because "nec" residual rows are only unique within their block.
FIELDS = [
    ("All R&D fields", "All"),
    ("Computer and information sciences", "Computer and information sciences, all"),
    (GEO, f"{GEO}, all"),
    ("Atmospheric science and meteorology", f"{GEO}, atmospheric science and meteorology"),
    ("Geological and earth sciences", f"{GEO}, geological and earth sciences"),
    ("Ocean sciences and marine sciences", f"{GEO}, ocean sciences and marine sciences"),
    (f"{GEO} nec", f"{GEO}, other"),
    ("Life sciences", "Life sciences, all"),
    ("Agricultural sciences", "Life sciences, agricultural sciences"),
    ("Biological and biomedical sciences", "Life sciences, biological and biomedical sciences"),
    ("Health sciences", "Life sciences, health sciences"),
    ("Natural resources and conservation", "Life sciences, natural resources and conservation"),
    ("Life sciences nec", "Life sciences, other"),
    ("Mathematics and statistics", "Mathematics and statistics, all"),
    ("Physical sciences", "Physical sciences, all"),
    ("Astronomy and astrophysics", "Physical sciences, astronomy and astrophysics"),
    ("Chemistry", "Physical sciences, chemistry"),
    ("Materials science", "Physical sciences, materials science"),
    ("Physics", "Physical sciences, physics"),
    ("Physical sciences nec", "Physical sciences, other"),
    ("Psychology", "Psychology, all"),
    ("Social sciences", "Social sciences, all"),
    ("Anthropology", "Social sciences, anthropology"),
    ("Economics", "Social sciences, economics"),
    ("Political science and government", "Social sciences, political science and government"),
    ("Sociology, demography, and population studies", "Social sciences, sociology, demography, and population studies"),
    ("Social sciences nec", "Social sciences, other"),
    ("Sciences nec", "Other sciences, all"),
    ("Engineering", "Engineering, all"),
    ("Aerospace, aeronautical, and astronautical engineering", "Engineering, aerospace, aeronautical, and astronautical"),
    ("Bioengineering and biomedical engineering", "Engineering, bioengineering and biomedical engineering"),
    ("Chemical engineering", "Engineering, chemical"),
    ("Civil engineering", "Engineering, civil"),
    ("Electrical, electronic, and communications engineering", "Engineering, electrical, electronic, and communications"),
    ("Industrial and manufacturing engineering", "Engineering, industrial and manufacturing"),
    ("Mechanical engineering", "Engineering, mechanical"),
    ("Metallurgical and materials engineering", "Engineering, metallurgical and materials"),
    ("Engineering nec", "Engineering, other"),
    ("Non-S&E", "Non-S&E, all"),
    ("Business management and business administration", "Non-S&E, business management and business administration"),
    ("Communication and communications technologies", "Non-S&E, communication and communications technologies"),
    ("Education", "Non-S&E, education"),
    ("Humanities", "Non-S&E, humanities"),
    ("Law", "Non-S&E, law"),
    ("Social work", "Non-S&E, social work"),
    ("Visual and performing arts", "Non-S&E, visual and performing arts"),
    ("Non-S&E nec", "Non-S&E, other"),
]
FUNCTIONS = {
    "All personnel functions": "total",
    "Researchers": "researchers",
    "R&D technicians": "technicians",
    "R&D support staff": "support_staff",
}


def read_table(name: str) -> list[list[str]]:
    """Return the first worksheet as rows of text, honouring cell references."""
    with zipfile.ZipFile(REF / name) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            shared = [
                "".join(t.text or "" for t in si.iter(NS + "t"))
                for si in ET.fromstring(z.read("xl/sharedStrings.xml"))
            ]
        sheet = sorted(n for n in z.namelist() if n.startswith("xl/worksheets/sheet"))[0]
        out = []
        for row in ET.fromstring(z.read(sheet)).iter(NS + "row"):
            cells: list[str] = []
            for c in row.iter(NS + "c"):
                idx = 0
                for ch in re.match(r"[A-Z]+", c.get("r", "A")).group():
                    idx = idx * 26 + ord(ch) - 64
                v, inline = c.find(NS + "v"), c.find(NS + "is")
                text = "" if v is None else v.text or ""
                if c.get("t") == "s" and v is not None:
                    text = shared[int(text)]
                if inline is not None:
                    text = "".join(t.text or "" for t in inline.iter(NS + "t"))
                cells += [""] * (idx - 1 - len(cells)) + [text.strip()]
            out.append(cells)
        return out


def year_of(text: str) -> int | None:
    m = re.match(r"(20\d\d)", text)
    return int(m.group(1)) if m else None


def main() -> int:
    con = duckdb.connect()
    results: list[tuple[str, str, float, float | None]] = []

    def total(year: int, forms: str) -> float:
        return con.execute(
            f"""SELECT SUM(value) FROM '{PANEL}' WHERE year={year} AND source_class='all_source'
                AND expenditure_type='r&d' AND discipline_fine='All' AND form_type IN ({forms})"""
        ).fetchone()[0]

    # A. Table 12: first "All R&D" row is the all-institutions block.
    t12 = read_table("nsf27308-tab012.xlsx")
    head = next(r for r in t12 if sum(year_of(x) is not None for x in r) >= 10)
    row = next(r for r in t12 if r and r[0] == "All R&D")
    pub12 = {year_of(h): float(v) for h, v in zip(head, row) if year_of(h)}
    for y in YEARS:
        results.append(("A Table 12 standard-form total", f"FY{y}", pub12[y], total(y, "'standard'")))

    # B. Table 2: first year block is "All institutions".
    pub2: dict[int, float] = {}
    for r in read_table("nsf27308-tab002.xlsx"):
        y = year_of(r[0]) if r else None
        if y and y not in pub2:
            pub2[y] = float(r[1])
    for y in YEARS:
        results.append(("B Table 2 all-institution total", f"FY{y}", pub2[y], total(y, "'standard','short'")))

    # C. Table 10: walk in order so duplicate-looking labels cannot cross-match.
    t10 = read_table("nsf27308-tab010.xlsx")
    pos = 0
    for label, fine in FIELDS:
        while pos < len(t10) and not (t10[pos] and re.fullmatch(re.escape(label) + "[a-z]?", t10[pos][0])):
            pos += 1
        if pos == len(t10):
            raise RuntimeError(f"Table 10 label not found in order: {label!r}")
        allsrc, fed = float(t10[pos][1]), float(t10[pos][2])
        pos += 1
        got = dict(con.execute(
            f"""SELECT source_class, SUM(value) FROM '{PANEL}' WHERE year=2025 AND form_type='standard'
                AND expenditure_type='r&d' AND discipline_fine=? GROUP BY 1""", [fine]).fetchall())
        for cls, pub in (("all_source", allsrc), ("federal", fed), ("nonfederal", allsrc - fed)):
            results.append(("C Table 10 FY2025 field x source", f"{fine} / {cls}", pub, got.get(cls)))

    # D. Table 26: two columns (headcount, FTE) per year.
    t26 = read_table("nsf27308-tab026.xlsx")
    head = next(r for r in t26 if sum(year_of(x) is not None for x in r) >= 5)
    start = {year_of(h): i for i, h in enumerate(head) if year_of(h)}
    for r in t26:
        fn = FUNCTIONS.get(r[0]) if r else None
        if not fn:
            continue
        for y in (2022, 2023, 2024, 2025):
            for off, measure in ((0, "headcount"), (1, "fte")):
                got = con.execute(
                    f"""SELECT SUM(value) FROM '{PERSONNEL}' WHERE year={y}
                        AND measure_type='{measure}' AND personnel_function='{fn}'""").fetchone()[0]
                results.append(("D Table 26 personnel", f"FY{y} {fn} {measure}", float(r[start[y] + off]), got))

    bad = [r for r in results if r[3] is None or abs(r[2] - r[3]) > 0.5]
    for group in sorted({r[0] for r in results}):
        cells = [r for r in results if r[0] == group]
        ok = sum(r not in bad for r in cells)
        print(f"{group:<36} {ok}/{len(cells)} cells match")
    for g, cell, pub, got in bad:
        print(f"  MISMATCH {g} | {cell}: published {pub:,.1f}, panel {got}")
    print(f"VERDICT: {'PASS' if not bad else 'FAIL'} ({len(results) - len(bad)}/{len(results)})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
