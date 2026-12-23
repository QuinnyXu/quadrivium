"""etl/build_gss_field_code_map.py — GSS field names, by code and period.

Builds ``crosswalks/gss/field_code_map.csv`` from the NCSES code lists
transcribed in ``data/reference/gss/gss_code_lists.csv``. NCSES changed its field
list in 2007, 2017 and 2020, and some codes changed meaning, so a code has one
row per period and the panel builders join on code AND year.

  1972-2000  names from the 2001 public use guide (ncses_retrospective)
  2001-2006  the same names, confirmed by the 2006 survey form
  2007-2016  GSS 2016 Table A-17; earlier titles from the 2007, 2010, 2011 lists
  2017-2019  NSF 22-319 Table A-18b, 2019 columns; GSS 2017 Table A-1
  2020-2025  the 2025 user guide

Within a period the latest NCSES name is used and earlier titles go in
``decision_rationale``. The build stops if a code in use has no name.

This replaces the earlier count-matching of codes to Table 4-3 of NSF 25-317.
Scope and evidence: docs/gss/gss_field_names_scope.md.

    uv run python etl/build_gss_field_code_map.py
"""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from etl.acquire_gss import RECORD_COUNTS  # noqa: E402

LISTS = ROOT / "data" / "reference" / "gss" / "gss_code_lists.csv"
CSV_DIR = ROOT / "data" / "raw" / "gss" / "csv"
OUT = ROOT / "crosswalks" / "gss" / "field_code_map.csv"

FIELDS = ["gss_code", "first_year", "last_year", "field_coarse", "field_broad",
          "field_fine", "field_name_basis", "scope_note", "decision_rationale"]

# (first_year, last_year, basis, lists in order of preference)
PERIODS = [
    (1972, 2000, "ncses_retrospective", ["guide_2001"]),
    (2001, 2006, "ncses_code_list", ["guide_2001", "form_2006"]),
    (2007, 2016, "ncses_code_list", ["table_2016", "list_2011", "list_2010", "list_2007"]),
    (2017, 2019, "ncses_code_list", ["table_2019", "table_2017"]),
    (2020, 2025, "ncses_code_list", ["guide_2025", "table_2020"]),
]

# Broad field in 2017-2019. Table A-1 prints the 2016 broad field, so the
# assignment follows NSF 22-319 Table A-18a and A-18b. It is confirmed by
# reproducing NSF 27-303 Tables 1-1 and 1-14.
BROAD_2017 = {
    "1": "Engineering", "2": "Physical sciences",
    "3": "Geoscience, atmospheric, and ocean sciences",
    "6": "Biological and biomedical sciences", "8": "Psychology", "9": "Social sciences",
    "402": "Mathematics and statistics", "403": "Mathematics and statistics",
    "410": "Computer and information sciences", "411": "Computer and information sciences",
    "412": "Computer and information sciences", "501": "Agricultural sciences",
    "510": "Natural resources and conservation", "511": "Natural resources and conservation",
    "950": "Biological and biomedical sciences",
    "980": "Multidisciplinary and interdisciplinary studies",
}

# What a code covered beyond its name, or how its content changed.
# {code: {first_year of the period row: note}}. 2007 notes are from NSF 10-307
# Exhibits 1-3, 2011 notes from NSF 13-331, 2017 from GSS 2017 Table A-1, 2020
# from NSF 22-319 Table A-18b.
SCOPE = {
    "102": {2007: "Public files include biological and biosystems engineering (115) until 2016."},
    "103": {2007: "From 2007, master's in biomedical technology no longer count."},
    "105": {1972: "Includes architecture until 2006 (940 from 2007).",
            2007: "Architecture moved out to 940 in 2007. Includes architectural, environmental and construction engineering until 2019.",
            2017: "Includes architectural, environmental, construction and surveying engineering until 2019 (117 from 2020).",
            2020: "Split in 2020: architectural, environmental, construction and surveying engineering moved to 117."},
    "106": {1972: "Includes computer engineering until 2019.",
            2007: "Includes computer engineering until 2019.",
            2017: "Includes computer engineering until 2019 (118 from 2020).",
            2020: "Split in 2020: computer engineering moved to 118."},
    "107": {2007: "From 2011, engineering mechanics moved in from 109."},
    "104": {2007: "In 2011, polymer and plastics engineering moved out to 110 and wood science to 501."},
    "108": {1972: "Includes systems engineering, systems science and engineering management.",
            2007: "In 2007, operations research moved in from 402, systems science moved out to 980, and engineering management became ineligible. Includes systems engineering until 2019.",
            2017: "Includes systems engineering and operations research until 2019 (119 from 2020).",
            2020: "Split in 2020: systems engineering and operations research moved to 119."},
    "109": {2007: "In 2011, engineering mechanics moved out to 107."},
    "110": {2007: "Public files include materials sciences (205) until 2016. In 2011, polymer and plastics engineering moved in from 104.",
            2017: "Materials sciences reported separately (205) from 2017."},
    "202": {2007: "In 2007, medicinal and pharmaceutical chemistry moved out to 720."},
    "402": {1972: "Includes operations research, and mathematics and computer science programs, until 2006.",
            2007: "In 2007, operations research moved out to 108, and mathematics and computer science programs to 980."},
    "411": {2017: "Includes information technology, and artificial intelligence and informatics, until 2019 (414 and 416 from 2020).",
            2020: "Split in 2020: information technology moved to 414, artificial intelligence and informatics to 416."},
    "412": {2017: "Includes systems security, and information science and studies, until 2019 (413 and 415 from 2020).",
            2020: "Split in 2020: systems security moved to 413, information science and studies to 415."},
    "501": {2007: "From 2007, general agriculture and agricultural extension no longer count.",
            2017: "Environmental science and forestry moved out to 510 and 511 in 2017."},
    "603": {2007: "In 2007, general biomedical sciences moved out to 617.",
            2017: "In 2017, biomedical sciences became its own code (623)."},
    "604": {2007: "In 2007, biostatistics moved in from 712."},
    "610": {2007: "In 2011, evolutionary biology moved out to 617."},
    "612": {2007: "From 2007, dietetics and food systems administration no longer count.",
            2017: "Some nutrition programs became ineligible in 2017."},
    "615": {2007: "In 2007, animal physiology moved out to 616."},
    "616": {2007: "In 2007, animal physiology moved in from 615."},
    "617": {1972: "Includes biological and physical sciences, and biopsychology, until 2006.",
            2007: "In 2007, biomedical sciences moved in from 603 and 717; biological and physical sciences, and biopsychology, moved out to 980. In 2011, evolutionary biology moved in from 610.",
            2017: "In 2017, biotechnology became its own code (624)."},
    "701": {2007: "From 2007, master's nurse anesthetists no longer count."},
    "707": {1972: "Includes neuroscience until 2006 (950 from 2007).",
            2007: "Neuroscience moved out to 950 in 2007."},
    "709": {2007: "From 2007, optometry (OD) no longer counts."},
    "712": {1972: "Includes biostatistics until 2006.",
            2007: "In 2007, biostatistics moved out to 604."},
    "717": {2007: "In 2007, general biological and biomedical sciences moved out to 617, and MD, DO, podiatry and clinical laboratory master's programs stopped counting.",
            2020: "Postdocs and nonfaculty researchers only from 2020."},
    "718": {2007: "From 2007, DDS and DMD, advanced general dentistry, and master's in dental hygiene no longer count."},
    "719": {2007: "From 2007, most nursing master's programs no longer count (NSF 10-307 Exhibit 1). From 2008, NCSES followed up more closely on practitioner programs."},
    "720": {2007: "In 2007, medicinal and pharmaceutical chemistry moved in from 202. PharmD, and master's in pharmacy administration, no longer count."},
    "721": {2007: "From 2007, veterinary medicine (DVM) no longer counts."},
    "722": {2007: "From 2007, master's in physical therapy, occupational therapy and general health professions no longer count. From 2008, NCSES followed up more closely on practitioner programs. Includes kinesiology and exercise science until 2019.",
            2017: "Includes kinesiology and exercise science until 2019 (724 from 2020).",
            2020: "Split in 2020: kinesiology and exercise science moved to 724."},
    "723": {2007: "From 2007, sign language interpreting no longer counts."},
    "801": {1972: "Before 1988 this code holds almost all psychology. Compare 801, 802 and 803 separately only from 1988. No NCSES statement of the reason was found."},
    "802": {1972: "Almost empty before 1988, when psychology was reported in 801.",
            2007: "From 2007, art therapy master's, hypnotherapy and psychoanalysis no longer count."},
    "803": {1972: "Almost empty before 1988, when psychology was reported in 801."},
    "804": {2017: "Includes counseling psychology until 2019 (806 from 2020).",
            2020: "Split in 2020: counseling psychology moved to 806."},
    "805": {2020: "In 2020, two programs moved in from 804."},
    "901": {2007: "From 2007, agricultural business programs no longer count."},
    "907": {1972: "Includes public administration, public policy and international relations.",
            2007: "Public files include international relations (912), public administration (913) and public policy (914) until 2016.",
            2017: "International relations (912) and public policy (914) reported separately from 2017. Public administration became ineligible."},
    "908": {2020: "In 2020, population studies programs were added."},
    "910": {1972: "Includes area studies, criminal justice, urban planning, urban studies and gerontology.",
            2007: "In 2007, gerontology moved out to 980, and urban planning and several criminal justice programs stopped counting. Public files include criminal justice and safety studies (911) until 2016.",
            2017: "Includes area studies, criminology and urban studies until 2019 (916, 917 and 918 from 2020)."},
    "915": {2017: "Human development. Moved to Psychology as 815 in 2020."},
    "920": {2007: "Newly eligible in 2007. Discontinued in 2017; human development continued as 915."},
    "930": {2007: "Newly eligible in 2007. Ineligible from 2017."},
    "940": {2007: "New in 2007, from 105. Landscape architecture stopped counting in 2011. Ineligible from 2017."},
    "950": {2007: "New in 2007, from 707.",
            2017: "Continued as 626 from 2020."},
    "980": {2007: "Newly eligible in 2007; takes programs from 108, 402, 617 and 910. Public files include nanotechnology (116) until 2016.",
            2017: "Includes computational science, biological and physical sciences, and international and global studies until 2019 (981, 982 and 983 from 2020).",
            2020: "Split in 2020 into 980, 981, 982 and 983."},
    "120": {2020: "Combines the collected codes 103 and 115."},
    "121": {2020: "Combines the collected codes 110 and 111."},
    "122": {2020: "Combines the collected codes 114 and 116."},
    "626": {2020: "Collected as 950."},
    "729": {2020: "Combines the collected codes 725 and 730."},
    "815": {2020: "Collected as 915. Under Social sciences until 2019."},
    "919": {2020: "Combines the collected codes 905 and 910."},
    "502": {2020: "Was 721, under Other health, until 2019."},
}
# Clinical fields that report only postdocs and nonfaculty researchers.
for _c in [str(c) for c in range(701, 717) if c != 712]:
    SCOPE.setdefault(_c, {})
    for _y in (2017, 2020):
        SCOPE[_c][_y] = "Postdocs and nonfaculty researchers only from 2017."
SCOPE["304"] = {2020: "Postdocs and nonfaculty researchers only from 2020."}
PLUS_1972 = {"801", "802", "803"}  # notes that apply only before 1988


def read_lists() -> dict[str, dict[str, dict[str, str]]]:
    out: dict = defaultdict(dict)
    with LISTS.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            if r["gss_code"] in out[r["list_id"]]:
                raise ValueError(f"{r['list_id']}: code {r['gss_code']} listed twice")
            out[r["list_id"]][r["gss_code"]] = r
    return out


def codes_in_use() -> dict[int, set[str]]:
    used: dict[int, set[str]] = {}
    for year in RECORD_COUNTS:
        path = CSV_DIR / f"gss{year}_race.csv"
        with path.open(encoding="utf-8", newline="") as fh:
            used[year] = {r["gss_code"] for r in csv.DictReader(fh)}
    return used


def broad_field(code: str, first: int, lists: dict) -> str:
    # Clinical medicine (701-717) and Other health (718-724) are separate in the
    # published series back to 1975 (NSF 13-314 Table 1).
    if code[0] == "7" and first < 2020:
        return "Clinical medicine" if code <= "717" else "Other health"
    if first < 2007:
        return lists["guide_2001"][code]["broad_field"].capitalize()
    if first == 2007:
        return lists["table_2016"][code]["broad_field"]
    if first == 2017:
        return BROAD_2017.get(code) or BROAD_2017[code[0]]
    return lists["table_2020"][code]["broad_field"]


def coarse_field(code: str, first: int) -> str:
    if code[0] == "1" or code == "940":
        return "Engineering"
    return "Health" if code[0] == "7" else "Science"


def main() -> int:
    lists = read_lists()
    used = codes_in_use()
    rows, problems = [], []
    for first, last, basis, order in PERIODS:
        codes = set().union(*(used[y] for y in range(first, last + 1)))
        for code in sorted(codes):
            hits = [lists[i][code] for i in order if code in lists[i]]
            if not hits:
                problems.append(f"{code} in {first}-{last}")
                continue
            name = hits[0]["field_name"]
            why = [f"Name from {hits[0]['source']}."]
            earlier = []
            for h in hits[1:]:
                same = h["field_name"].lower() == name.lower()
                if not same and h["field_name"] not in earlier:
                    earlier.append(h["field_name"])
                    why.append(f"Printed as \"{h['field_name']}\" in {h['source']}.")
            if first == 1972:
                why.append("NCSES describes this list as the codes used in the data "
                           "files from 1972 on; it was not printed at the time.")
            if code == "416":
                why = [f"Current NCSES name, from {hits[0]['source']}. Collected as "
                       "\"Artificial intelligence, informatics, and computer and "
                       "information science topics\", per the footnote to that list."]
            notes = SCOPE.get(code, {})
            key = 1972 if first == 2001 and code not in PLUS_1972 else first
            rows.append({
                "gss_code": code, "first_year": first, "last_year": last,
                "field_coarse": coarse_field(code, first),
                "field_broad": broad_field(code, first, lists),
                "field_fine": name, "field_name_basis": basis,
                "scope_note": notes.get(key, ""), "decision_rationale": " ".join(why)})
    if problems:
        raise SystemExit(f"FAIL: codes in use without an NCSES name: {problems}")

    # Every code in use must be covered exactly once in every year.
    for year, codes in used.items():
        hit = [r["gss_code"] for r in rows if r["first_year"] <= year <= r["last_year"]]
        if len(hit) != len(set(hit)) or not codes <= set(hit):
            raise SystemExit(f"FAIL: map does not cover {year} exactly once")
    unused = [(c, y) for c, n in SCOPE.items() for y in n
              if not any(r["gss_code"] == c and r["first_year"] == y for r in rows)]
    if unused:
        raise SystemExit(f"FAIL: scope notes for rows that do not exist: {unused}")

    rows.sort(key=lambda r: (r["gss_code"], r["first_year"]))
    with OUT.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    data = OUT.read_bytes()
    assert data.count(0) == 0 and data.count(13) == 0
    data.decode("utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(rows)} rows, "
          f"{len({r['gss_code'] for r in rows})} codes, "
          f"{sum(bool(r['scope_note']) for r in rows)} with a scope note")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
