"""
etl/spikes/fedsupport_fy2024_anchor_verify.py — Federal S&E Support FY 2024.

Checks the figures in docs/fedsupport/fss_fy2024_scope.md against the rebuilt
parquets and the published table:

  A. NSF 26-320 Table 12, cell by cell: the FY 2024 total, each activity column
     and every institution's total.
  B. Match rates, headline and same-year, FY 2023 and FY 2024; GSS 2025.
  C. Nebraska: the merged record in both surveys, and no UNITID in either.
  D. The Defense move and the 8 resolved UNITIDs.
  E. With --previous PATH (the v4.1.0 fedsupport_obligations.parquet): before
     FY 2024 the only changed rows are those in
     docs/fedsupport/fss_fy2024_prior_year_changes.csv.

Get the v4.1.0 file with:
  git show v4.1.0:data/harmonized/fedsupport_obligations.parquet > previous.parquet

Table 12 is a read-once anchor, never loaded by the build. Exit code 1 if any
check fails.

Run: uv run python etl/spikes/fedsupport_fy2024_anchor_verify.py [--previous PATH]
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent.parent
HARM = ROOT / "data" / "harmonized"
FED = (HARM / "fedsupport_obligations.parquet").as_posix()
HERD = (HARM / "herd_panel.parquet").as_posix()
GSS = (HARM / "gss_race.parquet").as_posix()
SHARED = ROOT / "crosswalks" / "_shared"
CHANGES = ROOT / "docs" / "fedsupport" / "fss_fy2024_prior_year_changes.csv"
TABLE12 = ROOT / "data" / "reference" / "fedsupport" / "nsf26320-tab012.xlsx"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
HE = "institution_type IN ('Academic institution', 'Academic consortium')"
ANCHOR = {2023: 48_961_658, 2024: 46_854_308}
# Expected rates in percent: native, with the 8 resolutions.
HEADLINE = {2023: (78.0, 83.6), 2024: (78.0, 83.8)}
SAME_YEAR = {2023: (76.4, 81.9), 2024: (75.8, 81.6)}
WITH_LINK = {2023: 84.1, 2024: 84.2}
DOD_MOVED = {2021: 42.9, 2022: 31.4, 2023: 72.8}

failures = 0


def check(label: str, ok: bool, detail: str) -> None:
    global failures
    failures += not ok
    print(f"  {'PASS' if ok else 'FAIL'}  {label}: {detail}")


def read_table12() -> list[list[str]]:
    """Rows of the published table: label, then six dollar columns."""
    with zipfile.ZipFile(TABLE12) as z:
        shared = ["".join(t.text or "" for t in si.iter(NS + "t"))
                  for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(NS + "si")]
        rows = []
        for row in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).iter(NS + "row"):
            cells = []
            for c in row.iter(NS + "c"):
                v = c.find(NS + "v")
                text = "" if v is None else v.text or ""
                cells.append(shared[int(text)] if c.get("t") == "s" and text else text)
            if len(cells) == 7 and re.fullmatch(r"[\d.E]+", cells[1]):
                rows.append(cells)
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--previous", help="v4.1.0 fedsupport_obligations.parquet")
    args = ap.parse_args()
    con = duckdb.connect()
    one = lambda sql, *p: con.execute(sql, list(p)).fetchone()  # noqa: E731

    print("A. Published Table 12, FY 2024")
    pub = read_table12()
    total = float(pub[0][1])
    got = one(f"SELECT SUM(obligations_kusd) FROM '{FED}' WHERE fiscal_year=2024 AND {HE}")[0]
    check("total", total == ANCHOR[2024] and abs(got - total) <= 5_000,
          f"published {total:,.0f}, panel {got:,.0f}, difference {got - total:+,.0f}")
    rd = one(f"""SELECT SUM(obligations_kusd) FROM '{FED}' WHERE fiscal_year=2024 AND {HE}
                 AND broad_category='Research and development'""")[0]
    check("R&D", abs(rd - float(pub[0][2])) <= 5_000,
          f"published {float(pub[0][2]):,.0f}, panel {rd:,.0f}")
    ours = {(s, i): v for s, i, v in con.execute(
        f"""SELECT state, institution_name_raw, SUM(obligations_kusd) FROM '{FED}'
            WHERE fiscal_year=2024 AND {HE} GROUP BY 1, 2""").fetchall()}
    states = {s for s, _ in ours}
    state, seen, worst, unknown = None, set(), 0.0, []
    for label, *vals in pub[1:]:
        # A footnote letter can follow a name; an institution never has a
        # state's name, so a state label starts a new block.
        base = label if label in states else label[:-1] if label[:-1] in states else None
        if base and base != state:
            state = base
            continue
        key = next((k for k in ((state, label), (state, label[:-1])) if k in ours), None)
        if key is None:
            unknown.append((state, label))
            continue
        seen.add(key)
        worst = max(worst, abs(ours[key] - float(vals[0])))
    check("institutions", not unknown and seen == set(ours),
          f"{len(seen):,} of {len(ours):,} matched by state and name; unmatched {unknown[:3]}")
    check("institution totals", worst <= 10, f"largest difference ${worst:,.0f}K (rounding)")

    print("B. Match rates")
    res = list(csv.DictReader((SHARED / "herd_unitid_resolutions.csv").open(encoding="utf-8")))
    links = list(csv.DictReader((SHARED / "record_links_without_unitid.csv").open(encoding="utf-8")))

    def uids(where: str) -> set[str]:
        return {r[0] for r in con.execute(
            f"SELECT DISTINCT ipeds_unitid FROM '{HERD}' WHERE ipeds_unitid IS NOT NULL "
            f"AND {where}").fetchall()}

    def fed(year: int, ids: set[str]) -> float:
        return one(f"""SELECT SUM(obligations_kusd) FROM '{FED}' WHERE fiscal_year=? AND {HE}
                       AND CAST(ipeds_unitid AS VARCHAR) IN (SELECT UNNEST(?))""",
                   year, sorted(ids))[0]

    ever, eight = uids("era='B'"), {r["resolved_unitid"] for r in res}
    for y, anc in ANCHOR.items():
        head = tuple(round(100 * fed(y, s) / anc, 1) for s in (ever, ever | eight))
        check(f"FY {y} headline", head == HEADLINE[y], f"{head[0]}% and {head[1]}%")
        present = {r["resolved_unitid"] for r in res if one(
            f"SELECT COUNT(*) FROM '{HERD}' WHERE institution_id=? AND year=?",
            r["herd_institution_id"], y)[0]}
        now = uids(f"year={y}")
        same = tuple(round(100 * fed(y, s) / anc, 1) for s in (now, now | present))
        check(f"FY {y} same year", same == SAME_YEAR[y], f"{same[0]}% and {same[1]}%")
        linked = sum(one(f"""SELECT SUM(obligations_kusd) FROM '{FED}' WHERE fiscal_year=?
                             AND {HE} AND institution_name_raw=?""", y, k["fedsupport_name"])[0]
                     for k in links)
        pct = round(100 * (fed(y, ever | eight) + linked) / anc, 1)
        check(f"FY {y} with the Nebraska link", pct == WITH_LINK[y], f"{pct}%")
    base, nat, both = one(
        f"""SELECT SUM(value), SUM(value) FILTER (WHERE unitid IN (SELECT UNNEST(?))),
                   SUM(value) FILTER (WHERE unitid IN (SELECT UNNEST(?)))
            FROM '{GSS}' WHERE year=2025 AND degree_level='all_grad' AND gender='total'
              AND race='all_races' AND enrollment_status IN ('full_time', 'part_time')""",
        sorted(ever), sorted(ever | eight))
    gss = (round(100 * nat / base, 1), round(100 * both / base, 1))
    check("GSS 2025", base == 796_304 and gss == (91.5, 96.8), f"{gss[0]}% and {gss[1]}% of {base:,.0f}")

    print("C. Nebraska")
    neb = con.execute(
        f"""SELECT fiscal_year, SUM(obligations_kusd), COUNT(ipeds_unitid) FROM '{FED}'
            WHERE institution_name_raw='U. Nebraska, Lincoln and Medical Center'
            GROUP BY 1 ORDER BY 1""").fetchall()
    check("federal record", neb == [(2023, 238_161, 0), (2024, 203_337, 0)], str(neb))
    old = one(f"""SELECT MAX(fiscal_year) FROM '{FED}'
                  WHERE ipeds_unitid IN (181428, 181464, 181747)""")[0]
    check("three old UNITIDs end", old == 2022, f"last year FY {old}")
    herd = one(f"SELECT MIN(year), COUNT(ipeds_unitid) FROM '{HERD}' WHERE institution_id='102130'")
    check("HERD 102130", herd == (2023, 0), f"starts FY {herd[0]}, rows with a UNITID: {herd[1]}")

    print("D. Defense agencies and resolved UNITIDs")
    rows = list(csv.DictReader(CHANGES.open(encoding="utf-8")))
    moved, dod = defaultdict(float), defaultdict(float)
    for r in rows:
        if r["change_type"] == "dod_agency_moved":
            v = float(r["obligations_kusd"]) * (1 if r["version"] == "now" else -1)
            dod[r["fiscal_year"], r["institution_name"]] += v
            if r["federal_agency"] == "Department of the Air Force":
                moved[int(r["fiscal_year"])] += v
    got_moved = {y: round(v / 1000, 1) for y, v in sorted(moved.items())}
    check("moved to the Air Force, $M", got_moved == DOD_MOVED,
          f"{got_moved}, total {sum(moved.values()) / 1000:.1f}")
    check("Defense totals", max(map(abs, dod.values())) <= 1,
          f"every institution within $1K ({len({i for _, i in dod})} institutions)")
    carry = [r["resolved_unitid"] for r in res if not fed(2024, {r["resolved_unitid"]})]
    check("8 UNITIDs carry FY 2024 dollars", len(res) == 8 and not carry, f"{len(res) - len(carry)} of 8")
    late = one(f"""SELECT COUNT(*) FROM '{FED}' WHERE fiscal_year >= 2023
                   AND ipeds_unitid IN (163611, 204662, 201946)""")[0]
    check("second UNITIDs unused from FY 2023", late == 0, f"{late} rows")

    if args.previous:
        print("E. Rows before FY 2024 against v4.1.0")
        cols = ("fiscal_year, institution_name_raw, federal_department, broad_category, "
                "detailed_category, federal_agency, state, "
                "COALESCE(CAST(ipeds_unitid AS VARCHAR), ipeds_unitid_status) AS uid, "
                "obligations_kusd, institution_type")
        con.execute(f"CREATE TEMP TABLE prev AS SELECT {cols} FROM '{Path(args.previous).as_posix()}'")
        con.execute(f"CREATE TEMP TABLE cur AS SELECT {cols} FROM '{FED}' WHERE fiscal_year < 2024")
        for version, a, b in (("before", "prev", "cur"), ("now", "cur", "prev")):
            diff = sorted(tuple(map(str, r)) for r in con.execute(
                f"SELECT * FROM {a} EXCEPT ALL SELECT * FROM {b}").fetchall())
            want = sorted((r["fiscal_year"], r["institution_name"], r["federal_department"],
                           r["broad_category"], r["detailed_category"], r["federal_agency"],
                           r["state"], r["ipeds_unitid"], str(float(r["obligations_kusd"])),
                           r["institution_type"]) for r in rows if r["version"] == version)
            if diff != want:
                # The list may write a missing UNITID as blank.
                key = lambda t: t[:7] + t[8:]  # noqa: E731
                same = sorted(map(key, diff)) == sorted(map(key, want))
            else:
                same = True
            check(f"rows {version}", same, f"{len(diff)} differ, {len(want)} listed")
        gap = one("""SELECT MAX(ABS(a.v - b.v)) FROM
                     (SELECT fiscal_year y, SUM(obligations_kusd) v FROM prev GROUP BY 1) a
                     JOIN (SELECT fiscal_year y, SUM(obligations_kusd) v FROM cur GROUP BY 1) b
                     USING (y)""")[0]
        check("yearly totals", gap <= 1, f"largest difference ${gap:,.0f}K")

    print(f"\n{'ALL CHECKS PASS' if not failures else f'{failures} CHECK(S) FAILED'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
