"""etl/acquire_gss.py — HD 4.2 GSS acquisition-format conversion (§3 lock).

Per the ratified HD 4.1 §3 decision (seeds/overrides.md 2026-06-02): GSS arrives
as per-year zips carrying ``gssYYYY_Code.xlsx`` (3-sheet wide tabulation) +
``gssYYYY_code.sas7bdat`` (microdata). The **XLSX is authoritative**; this script
converts it **once, at acquisition, to CSV** (Race / Support / PD_NFR → 3 CSVs per
year) using only the Python standard library (xlsx = zip + XML) — **zero new
runtime dependency**; the deposit runtime stays ``duckdb`` + ``pypdf``. The
``sas7bdat`` is retained, unread, as the provenance/audit sibling.

Converted CSVs are **generated artifacts** → this generator emits **UTF-8 / LF**
with a read-back validity assertion (zero NUL, no CR), the HD-4.x complement to
``etl/_load_fedsupport.write_text_clean`` (seeds/overrides.md "reproducible ≠
valid"). The as-downloaded zips are provenance, SHA-256-pinned in
``data/raw/MANIFEST.md``. Output (gitignored, regenerable):
``data/raw/gss/csv/gssYYYY_<sheet>.csv``.

    uv run python etl/acquire_gss.py            # convert all staged years
    uv run python etl/acquire_gss.py 1975 2023  # convert specific years

Faithful passthrough only — column order, row order, and cell values mirror the
source sheet exactly. NO harmonization, schema, or taxonomy decisions are made
here (those belong to the loader/panel build, surfaced separately).
"""
from __future__ import annotations
import sys, io, os, re, csv, glob, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw" / "gss"
OUT_DIR = RAW_DIR / "csv"
SHEETS = ("Race", "Support", "PD_NFR")

# (institutions, schools, records) per year, from the NCSES "Guide to Public-Use
# Data Files", Fall 2025 (data/reference/gss/2025_GSS_User_Guide_rev.pdf). A file
# that does not match stops the conversion: a truncated file otherwise builds.
RECORD_COUNTS = {
    1972: (259, 328, 4079), 1973: (262, 340, 5688), 1974: (284, 375, 6384),
    1975: (584, 682, 7741), 1976: (594, 693, 7815), 1977: (601, 704, 8007),
    1978: (599, 708, 8088), 1979: (629, 745, 8252), 1980: (626, 742, 8306),
    1981: (622, 736, 8240), 1982: (609, 724, 8134), 1983: (609, 723, 8015),
    1984: (412, 530, 7388), 1985: (412, 525, 7437), 1986: (412, 527, 7486),
    1987: (416, 533, 7575), 1988: (606, 723, 8416), 1989: (609, 726, 8515),
    1990: (610, 727, 8597), 1991: (609, 726, 8719), 1992: (608, 725, 8851),
    1993: (606, 723, 8969), 1994: (605, 722, 9092), 1995: (603, 720, 9184),
    1996: (603, 720, 9140), 1997: (601, 722, 9162), 1998: (601, 721, 9198),
    1999: (599, 719, 9267), 2000: (596, 716, 9260), 2001: (601, 720, 9302),
    2002: (596, 715, 9345), 2003: (593, 712, 9377), 2004: (591, 710, 9302),
    2005: (588, 702, 9225), 2006: (588, 707, 9271), 2007: (582, 700, 9563),
    2008: (579, 708, 9782), 2009: (575, 703, 9909), 2010: (574, 692, 10047),
    2011: (565, 686, 10041), 2012: (565, 684, 10115), 2013: (564, 680, 10143),
    2014: (706, 821, 10666), 2015: (711, 824, 10830), 2016: (714, 828, 10892),
    2017: (703, 814, 11303), 2018: (715, 817, 11604), 2019: (714, 809, 11804),
    2020: (712, 806, 12832), 2021: (699, 787, 12905), 2022: (690, 775, 13126),
    2023: (687, 770, 13235), 2024: (635, 715, 13251), 2025: (635, 714, 13394),
}

# Not institutions. In 1984-87 NCSES sampled master's-granting institutions and
# estimated the ones it did not sample; the public files carry the estimates
# under these two names (docs/gss/gss_1984_sampling_scope.md).
ESTIMATE_NAMES = ("Unsampled Public Masters", "Unsampled Private Masters")
ESTIMATE_YEARS = (1984, 1987)

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RNS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def _col_idx(ref: str) -> int:
    letters = re.match(r"[A-Z]+", ref).group(0)
    n = 0
    for c in letters:
        n = n * 26 + (ord(c) - 64)
    return n - 1


def _load_shared_strings(z: zipfile.ZipFile) -> list[str]:
    out: list[str] = []
    if "xl/sharedStrings.xml" not in z.namelist():
        return out
    with z.open("xl/sharedStrings.xml") as f:
        for _, el in ET.iterparse(f):
            if el.tag == NS + "si":
                out.append("".join(t.text or "" for t in el.iter(NS + "t")))
                el.clear()
    return out


def _sheet_paths(z: zipfile.ZipFile) -> dict[str, str]:
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    rid_to_target = {r.get("Id"): r.get("Target") for r in rels}
    out = {}
    for s in wb.iter(NS + "sheet"):
        tgt = rid_to_target[s.get(RNS + "id")]
        out[s.get("name")] = ("xl/" + tgt) if not tgt.startswith("/") else tgt[1:]
    return out


def _cell_value(c, sst: list[str]) -> str:
    v = c.find(NS + "v")
    if v is None:
        isv = c.find(NS + "is")
        if isv is not None:
            return "".join(t.text or "" for t in isv.iter(NS + "t"))
        return ""
    if c.get("t") == "s":
        return sst[int(v.text)]
    return v.text if v.text is not None else ""


def _assert_clean(path: Path) -> None:
    b = path.read_bytes()
    if b.count(0):
        raise AssertionError(f"NUL bytes in {path}")
    if b.count(13):
        raise AssertionError(f"CR byte (non-LF) in {path}")
    b.decode("utf-8")  # raises if not valid UTF-8


def convert_sheet(z: zipfile.ZipFile, spath: str, sst: list[str], out_path: Path) -> tuple[int, int]:
    """Stream one sheet → CSV. Returns (data_rows, ncols). Memory-bounded."""
    # First pass: header width (max column index in row 1).
    ncols = 0
    with z.open(spath) as f:
        for _, row in ET.iterparse(f):
            if row.tag == NS + "row" and row.get("r") == "1":
                for c in row.iter(NS + "c"):
                    ncols = max(ncols, _col_idx(c.get("r")) + 1)
                row.clear()
                break
    data_rows = 0
    with z.open(spath) as f, out_path.open("w", encoding="utf-8", newline="") as out:
        w = csv.writer(out, lineterminator="\n")  # LF-only; csv default is \r\n
        for _, row in ET.iterparse(f):
            if row.tag != NS + "row":
                continue
            width = ncols
            cells = {}
            for c in row.iter(NS + "c"):
                ci = _col_idx(c.get("r"))
                cells[ci] = _cell_value(c, sst)
                width = max(width, ci + 1)
            w.writerow([cells.get(i, "") for i in range(width)])
            if row.get("r") != "1":
                data_rows += 1
            row.clear()
    return data_rows, ncols


def data_workbook(names: list[str], year: str) -> str:
    """The data workbook, by name. Zips also carry user-guide workbooks, and in
    the 2025 zip one of those comes first."""
    hits = [n for n in names if re.fullmatch(rf"gss{year}_code\.xlsx", n, re.I)]
    if len(hits) != 1:
        raise RuntimeError(f"{year}: expected one gss{year}_Code.xlsx, found {hits}")
    return hits[0]


def check_counts(year: str, race_csv: Path, sheet_rows: dict[str, int]) -> None:
    """Compare a converted year with the NCSES record counts."""
    want = RECORD_COUNTS.get(int(year))
    if want is None:
        raise RuntimeError(f"{year}: add the NCSES record counts to RECORD_COUNTS")
    inst, school, records = set(), set(), 0
    with race_csv.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            inst.add(r["institution_id"])
            school.add(r["school_id"])
            records += 1
    got = (len(inst), len(school), records)
    if got != want:
        raise RuntimeError(f"{year}: institutions/schools/records {got}, NCSES says {want}")
    if set(sheet_rows.values()) != {records}:
        raise RuntimeError(f"{year}: sheets differ in length: {sheet_rows}")


def convert_year(zip_path: Path) -> None:
    year = re.search(r"(\d{4})", zip_path.name).group(1)
    zf = zipfile.ZipFile(zip_path)
    xlsx_name = data_workbook(zf.namelist(), year)
    z = zipfile.ZipFile(io.BytesIO(zf.read(xlsx_name)))
    sst = _load_shared_strings(z)
    spaths = _sheet_paths(z)
    missing = [s for s in SHEETS if s not in spaths]
    if missing:
        raise RuntimeError(f"{year}: {xlsx_name} has no sheet {missing}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    sheet_rows = {}
    for sheet in SHEETS:
        out_path = OUT_DIR / f"gss{year}_{sheet.lower()}.csv"
        rows, cols = convert_sheet(z, spaths[sheet], sst, out_path)
        _assert_clean(out_path)
        sheet_rows[sheet] = rows
        print(f"  {year} [{sheet:7s}] -> {out_path.name}  rows={rows} cols={cols}")
    check_counts(year, OUT_DIR / f"gss{year}_race.csv", sheet_rows)


def main(argv: list[str]) -> int:
    years = set(argv[1:])
    zips = sorted(glob.glob(str(RAW_DIR / "*.zip")))
    if years:
        zips = [z for z in zips if re.search(r"(\d{4})", os.path.basename(z)).group(1) in years]
    if not zips:
        print(f"No GSS zips found under {RAW_DIR}", file=sys.stderr)
        return 1
    print(f"Converting {len(zips)} year(s) -> {OUT_DIR}")
    for zp in zips:
        convert_year(Path(zp))
    print("Done. Converted CSVs are gitignored regenerable intermediates;")
    print("the as-downloaded zips are the SHA-pinned provenance (data/raw/MANIFEST.md).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
