"""etl/spikes/gss/gss_2025_anchor_verify.py — GSS panels vs NSF 27-303 (Fall 2025).

Compares the three harmonized GSS panels with the published GSS 2025 tables:
  Table 1-1   graduate students, postdocs, nonfaculty researchers, by year
  Table 1-9   full-time and part-time graduate students, by year
  Table 1-10  first-time full-time graduate students, by year
  Table 1-11  full-time graduate students with federal support, by year
  Table 3-2   postdocs by source of support, 2025
  Table 3-4   federally supported postdocs by agency, 2025
and tests the field names (docs/gss/gss_field_names_scope.md) against:
  NSF 27-303 Table 1-14   science broad fields, 1975-2025
  NSF 27-303 Table 1-1    science, engineering and health, 1975-2025
  NSF 10-307              detailed fields, 2001-2007
  NSF 13-314 Tables 1, 3  health groups and engineering fields, 1975-2010
and reconciles the 2023 -> 2024 institution change with NCSES's own list of
removed institutions, and the 1984-87 sampling period with
docs/gss/gss_1984_sampling_scope.md.

Graduate students are full-time + part-time. First-time full-time students are
already inside the full-time count and are never added to it.

    uv run python etl/spikes/gss/gss_2025_anchor_verify.py
"""
from __future__ import annotations

import csv
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import duckdb

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from etl.acquire_gss import (  # noqa: E402
    ESTIMATE_NAMES, NS, _cell_value, _col_idx, _load_shared_strings, _sheet_paths)

REF = ROOT / "data" / "reference" / "gss"
PANEL = {n: (ROOT / "data" / "harmonized" / f"gss_{n}.parquet").as_posix()
         for n in ("race", "support", "pd_nfr")}
CSV_DIR = ROOT / "data" / "raw" / "gss" / "csv"

GRAD = "degree_level='all_grad' AND gender='total' AND race='all_races'"
PD = ("population='postdoc' AND measure_group='support' "
      "AND support_mechanism='all'")


def sheet(name: str) -> list[list[str]]:
    z = zipfile.ZipFile(REF / name)
    sst = _load_shared_strings(z)
    path = next(iter(_sheet_paths(z).values()))
    out = []
    for row in ET.fromstring(z.read(path)).iter(NS + "row"):
        d = {_col_idx(c.get("r")): _cell_value(c, sst) for c in row.iter(NS + "c")}
        if any(d.values()):
            out.append([d.get(i, "").strip() for i in range(max(d) + 1)])
    return out


def series(name: str, col: int) -> dict[int, int]:
    """Year -> value from the first (all-students) block of a trend table.

    Bridge rows ("2017old") are skipped: the panel carries the current basis."""
    out: dict[int, int] = {}
    for r in sheet(name):
        if r[0].startswith(("Master", "Doctoral")):
            break
        m = re.match(r"^(\d{4})(\D*?)(\.0)?$", r[0])
        if m and "old" not in m[2] and len(r) > col and re.match(r"^[\d.]+$", r[col]):
            out[int(m[1])] = int(float(r[col]))
    return out


def main() -> int:
    con = duckdb.connect()
    ok = total = 0

    def compare(label: str, want: dict, got: dict) -> None:
        nonlocal ok, total
        bad = [(k, want[k], got.get(k)) for k in want if got.get(k) != want[k]]
        ok += len(want) - len(bad)
        total += len(want)
        print(f"{label:<44} {len(want) - len(bad)}/{len(want)} match")
        for k, w, g in bad:
            print(f"    {k}: published {w}, panel {g}")

    def by_year(panel: str, where: str) -> dict:
        return dict(con.execute(
            f"SELECT year, SUM(value) FROM '{PANEL[panel]}' WHERE {where} GROUP BY 1").fetchall())

    t11, t19 = "nsf27303-tab001-001.xlsx", "nsf27303-tab001-009.xlsx"
    compare("Graduate students (Table 1-1)", series(t11, 1),
            by_year("race", f"{GRAD} AND enrollment_status IN ('full_time','part_time')"))
    compare("Full-time (Table 1-9)", series(t19, 2),
            by_year("race", f"{GRAD} AND enrollment_status='full_time'"))
    compare("Part-time (Table 1-9)", series(t19, 4),
            by_year("race", f"{GRAD} AND enrollment_status='part_time'"))
    compare("First-time full-time (Table 1-10)", series("nsf27303-tab001-010.xlsx", 2),
            by_year("race", f"{GRAD} AND enrollment_status='full_time_first_year'"))
    compare("Federal support, full-time (Table 1-11)", series("nsf27303-tab001-011.xlsx", 2),
            by_year("support", "degree_level='all_grad' AND gender='total' "
                    "AND support_mechanism='all' AND source_class='federal' "
                    "AND funding_agency<>'all'"))
    compare("Postdocs (Table 1-1)", series(t11, 5),
            by_year("pd_nfr", f"{PD} AND source_class='all_sources' AND funding_agency='all'"))
    compare("Nonfaculty researchers (Table 1-1)", series(t11, 9),
            by_year("pd_nfr", "population='nonfaculty_researcher' AND "
                    "measure_group='nfr_demographic' AND gender='total' AND degree_type='all'"))

    # Master's and doctoral blocks of Table 1-1, 2017 onward.
    block, want = "", {"masters": {}, "doctoral": {}}
    for r in sheet(t11):
        if r[0].startswith("Master"):
            block = "masters"
        elif r[0].startswith("Doctoral students"):
            block = "doctoral"
        elif block and (m := re.match(r"^(\d{4})(\D*?)(\.0)?$", r[0])):
            want[block][int(m[1])] = int(float(r[1]))
    for level, w in want.items():
        compare(f"{level.capitalize()} (Table 1-1)", w, by_year(
            "race", f"degree_level='{level}' AND gender='total' AND race='all_races' "
            "AND enrollment_status IN ('full_time','part_time')"))

    # Field names. Broad fields are summed from the panel's own field_broad.
    base = (f"FROM '{PANEL['race']}' WHERE {GRAD} "
            "AND enrollment_status IN ('full_time','part_time')")
    broad = {(b, y): v for b, y, v in con.execute(
        f"SELECT field_broad, year, SUM(value) {base} GROUP BY 1, 2").fetchall()}
    coarse = {(c, y): v for c, y, v in con.execute(
        f"SELECT field_coarse, year, SUM(value) {base} GROUP BY 1, 2").fetchall()}
    detail = {(c, y): v for c, y, v in con.execute(
        f"SELECT gss_code, year, SUM(value) {base} GROUP BY 1, 2").fetchall()}
    science = {"Agric": "Agricultural", "Biolog": "Biological", "Commun": "Communication",
               "Comput": "Computer", "Family": "Family", "Geosc": ("Earth", "Geosc"),
               "Mathem": "Mathematic", "Multid": "Multidisc", "Natural": "Natural",
               "Neuro": "Neuro", "Physical": "Physical", "Psych": "Psych", "Social": "Social"}
    head14 = next(r for r in sheet("nsf27303-tab001-014.xlsx") if r[0] == "Year")
    want, got = {}, {}
    for i, h in enumerate(head14):
        for pre, names in science.items():
            if h.startswith(pre):
                for y, v in series("nsf27303-tab001-014.xlsx", i).items():
                    want[(pre, y)] = v
                    # Engineering has its own broad fields from 2020; none start
                    # with these prefixes except "Biological, biomedical, and biosystems".
                    got[(pre, y)] = sum(n for (b, yy), n in broad.items()
                                        if yy == y and b.startswith(names)
                                        and "engineering" not in b)
    compare("Science broad fields (Table 1-14)", want, got)
    want, got = {}, {}
    for i, c in enumerate(("Science", "Engineering", "Health")):
        for y, v in series(t11, i + 2).items():
            want[(c, y)], got[(c, y)] = v, coarse.get((c, y))
    compare("Science, engineering, health (Table 1-1)", want, got)
    want, got = {}, {}
    with (REF / "gss_2007_bridge.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            for col in ("2001", "2002", "2003", "2004", "2005", "2006", "2007new"):
                if r["gss_code"] and r[f"fall_{col}"]:
                    key = (r["gss_code"], int(col[:4]))
                    want[key], got[key] = int(r[f"fall_{col}"]), detail.get(key, 0)
    compare("Detailed fields, 2001-2007 (NSF 10-307)", want, got)
    want, got = {}, {}
    with (REF / "nsf13314_tables_1_3.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["year"].endswith("old"):
                continue
            y, lo = int(r["year"][:4]), r["gss_codes"][:3]
            hi = r["gss_codes"][-3:]
            key = (r["field_as_printed"], y)
            want[key] = int(r["graduate_students"])
            got[key] = sum(v for (c, yy), v in detail.items() if yy == y and lo <= c <= hi)
    compare("Engineering, health groups 1975-2010 (NSF 13-314)", want, got)

    # 2025 postdoc cross-sections, "All surveyed fields" row.
    def fields_row(name: str) -> list[int]:
        r = next(r for r in sheet(name) if r[0] == "All surveyed fields")
        return [int(float(r[i])) for i in range(1, len(r)) if i == 1 or i % 2 == 0]

    def head(name: str) -> list[str]:
        return [h for h in next(r for r in sheet(name) if r[0] == "Broad field")[1:] if h]

    pd25 = {(s, a): v for s, a, v in con.execute(
        f"SELECT source_class, funding_agency, SUM(value) FROM '{PANEL['pd_nfr']}' "
        f"WHERE year=2025 AND {PD} GROUP BY 1, 2").fetchall()}
    source = {"Total": ("all_sources", "all"), "Federal": ("federal", "all"),
              "Institutional": ("nonfederal", "institutional"),
              "Nonfederal domestic": ("nonfederal", "other_us"),
              "Foreign": ("nonfederal", "foreign")}
    t32 = dict(zip(head("nsf27303-tab003-002.xlsx"), fields_row("nsf27303-tab003-002.xlsx")))
    compare("Postdocs by source, 2025 (Table 3-2)", {k: t32[k] for k in source},
            {k: pd25.get(v) for k, v in source.items()})
    agency = {"DOD": "DOD", "DOE": "DOE", "HHS: NIH": "NIH", "NASA": "NASA"}
    t34 = dict(zip(head("nsf27303-tab003-004.xlsx"), fields_row("nsf27303-tab003-004.xlsx")))
    compare("Federal postdocs by agency, 2025 (Table 3-4)", {k: t34[k] for k in agency},
            {k: pd25.get(("federal", v)) for k, v in agency.items()})

    # 1984-87: NCSES sampled master's institutions and estimated the rest.
    counts = {}
    for n in PANEL:
        for flag, k in con.execute(f"SELECT quality_flag, COUNT(*) FROM '{PANEL[n]}' "
                                   "GROUP BY 1").fetchall():
            counts[n, flag] = k
    compare("Estimated rows, 1984-87",
            {("race", "estimated"): 4326, ("support", "estimated"): 5591,
             ("pd_nfr", "estimated"): 374}, counts)
    compare("Estimated graduate students, 1984-87",
            {1984: 23491, 1985: 23697, 1986: 23903, 1987: 24109},
            by_year("race", f"{GRAD} AND quality_flag='estimated' "
                    "AND enrollment_status IN ('full_time','part_time')"))
    # Who was surveyed comes from the source files: the panel omits zero counts,
    # so an institution surveyed with no graduate students would look absent.
    def by_institution(y: int) -> tuple[dict, int]:
        out, est = {}, 0
        with (CSV_DIR / f"gss{y}_race.csv").open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                v = int(float(r["ft_tot_all_races_v"] or 0)) + int(float(r["pt_tot_all_races_v"] or 0))
                if r["Institution_Name"] in ESTIMATE_NAMES:
                    est += v
                else:
                    out[r["institution_id"]] = out.get(r["institution_id"], 0) + v
        return out, est

    for a, b, want in ((1983, 1984, (3802, -23201, 146, 23491, 4238)),
                       (1987, 1988, (1889, -273, 25519, -24109, 3026))):
        if not (CSV_DIR / f"gss{a}_race.csv").exists():
            print("1984-87 decomposition: SKIPPED (run etl/acquire_gss.py first)")
            break
        (p, e0), (q, e1) = by_institution(a), by_institution(b)
        got = (sum(q[i] - p[i] for i in p.keys() & q.keys()),
               -sum(p[i] for i in p.keys() - q.keys()),
               sum(q[i] for i in q.keys() - p.keys()), e1 - e0)
        parts = ("surveyed both years", "not surveyed", "new or returned", "estimate", "net")
        compare(f"Decomposition {a} to {b}", dict(zip(parts, want)),
                dict(zip(parts, (*got, sum(got)))))

    # 2023 -> 2024: UNITIDs that disappear, by reason. Needs the converted CSVs.
    # In NCSES's list f_2023adj = 0 means REMOVED and 1 means kept.
    removed = {r[0] for r in sheet("gss2023adjusted_institutions.xlsx")[1:] if r[1] == "0"}
    year = {}
    for y in (2023, 2024):
        path = CSV_DIR / f"gss{y}_race.csv"
        if not path.exists():
            print("2024 institution change: SKIPPED (run etl/acquire_gss.py first)")
            break
        with path.open(encoding="utf-8", newline="") as f:
            year[y] = [(r["institution_id"], r["UNITID"], r["Institution_Name"],
                        int(float(r["ft_tot_all_races_v"])) + int(float(r["pt_tot_all_races_v"])))
                       for r in csv.DictReader(f)]
    if len(year) == 2:
        uid24, inst24 = {r[1] for r in year[2024]}, {r[0] for r in year[2024]}
        gone = [r for r in year[2023] if r[1] not in uid24]
        cut = [r for r in gone if r[0] in removed]
        other = [r for r in gone if r[0] not in removed]
        exits = [r for r in other if r[0] not in inst24]
        new = [r for r in year[2024] if r[1] not in {q[1] for q in year[2023]}]
        n = lambda rows: len({r[1] for r in rows})  # noqa: E731
        s = lambda rows: sum(r[3] for r in rows)  # noqa: E731
        compare("2024 institution change", {
            "listed as removed": 53, "UNITIDs gone": 56, "students, UNITIDs gone": 7382,
            "removed UNITIDs": 53, "students, removed": 6909, "other exits": 2,
            "students, other exits": 433, "second IDs dropped": 1, "new UNITIDs": 3,
            "students, new": 15}, {
            "listed as removed": len(removed), "UNITIDs gone": n(gone),
            "students, UNITIDs gone": s(gone), "removed UNITIDs": n(cut),
            "students, removed": s(cut), "other exits": n(exits),
            "students, other exits": s(exits), "second IDs dropped": n(other) - n(exits),
            "new UNITIDs": n(new), "students, new": s(new)})

    print(f"VERDICT: {'PASS' if ok == total else 'FAIL'} ({ok}/{total})")
    return 0 if ok == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
