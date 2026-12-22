"""etl/build_gss_support.py — HD 4.2 GSS Support harmonized panel (MVP).

Builds ``data/harmonized/gss_support.parquet``: the long-format funding face of
GSS — full-time graduate students by support mechanism × federal agency ×
fed/nonfed, FY1972–2025, native-UNITID-keyed. Wide → long via the committed
crosswalk ``crosswalks/gss/support_column_map.csv`` (every Support column →
canonical tuple), reconciling the 2017 redesign (clause-(a)).

Grain decision (HD 4.2): GSS reports a **complete grid with explicit zeros**
(2023: 86.5% of support cells are 0, 13.5% positive, 0 empty). The panel emits
**non-zero values only**; an omitted (institution × field × degree × gender ×
mechanism × source × agency) cell is a **structural zero** (lossless — the source
grid is complete per reported institution-field). Field names come from
``crosswalks/gss/field_code_map.csv``, by code and period.

Input: gitignored converted CSVs (``etl/acquire_gss.py``) + the crosswalk.
Output: the deposit parquet (deterministic ORDER BY before COPY, §3).

    uv run python etl/build_gss_support.py
"""
from __future__ import annotations
import csv, glob, os, re, sys
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from etl.acquire_gss import (  # noqa: E402
    ESTIMATE_NAMES, ESTIMATE_YEARS, RECORD_COUNTS)

# Rows NCSES estimated for institutions it did not sample in 1984-87.
N_ESTIMATED = 5_591

CSV_GLOB = str(ROOT / "data" / "raw" / "gss" / "csv" / "gss*_support.csv")
XWALK = ROOT / "crosswalks" / "gss" / "support_column_map.csv"
OUT = ROOT / "data" / "harmonized" / "gss_support.parquet"

ID_MAP = {  # source column -> schema column
    "UNITID": "unitid", "Institution_Name": "institution_name",
    "institution_id": "gss_institution_id",
    "school_id": "gss_school_id", "gss_code": "gss_code", "hdg_code": "hdg_code",
    "institution_state": "state", "hbcu_flag": "hbcu_flag",
    "land_grant_flag": "land_grant_flag",
}


def crosswalk_columns(con) -> set[str]:
    con.execute(f"CREATE OR REPLACE TABLE xwalk AS "
                f"SELECT * FROM read_csv('{XWALK.as_posix()}', header=true, all_varchar=true)")
    return {r[0] for r in con.execute("SELECT source_column FROM xwalk").fetchall()}


def build_year(con, path: str, xcols: set[str]) -> int:
    year = int(re.search(r"(\d{4})", os.path.basename(path)).group(1))
    era = "pre2017" if year <= 2016 else "post2017"
    with open(path, encoding="utf-8") as fh:
        header = next(csv.reader(fh))
    measure = [c for c in header if c in xcols]
    con.execute(f"CREATE OR REPLACE TABLE raw AS "
                f"SELECT * FROM read_csv('{Path(path).as_posix()}', header=true, all_varchar=true)")
    on_list = ", ".join(f'"{c}"' for c in measure)
    id_sel = ", ".join(f'"{src}"' for src in ID_MAP if src in header)
    # UNPIVOT measure columns -> (source_column, value); keep id columns.
    con.execute(f"""
        CREATE OR REPLACE TABLE long_y AS
        SELECT {id_sel}, source_column, value
        FROM (UNPIVOT raw ON {on_list} INTO NAME source_column VALUE value)
        WHERE TRY_CAST(value AS DOUBLE) IS NOT NULL
          AND TRY_CAST(value AS DOUBLE) <> 0
    """)
    # join crosswalk, project to schema, append to result
    sel_ids = ", ".join(f'l."{src}" AS {dst}' for src, dst in ID_MAP.items() if src in header)
    con.execute(f"""
        INSERT INTO panel
        SELECT
          {sel_ids},
          fc.fc AS field_coarse, fc.ff AS field_fine,
          fc.fb AS field_broad, fc.nb AS field_name_basis,
          {year} AS year, '{era}' AS era,
          'full_time' AS enrollment_status,
          x.degree_level, x.gender, x.support_mechanism, x.source_class, x.funding_agency,
          CAST(ROUND(CAST(l.value AS DOUBLE)) AS BIGINT) AS value,
          'headcount' AS unit, 'count' AS value_type, 
          CASE WHEN l."Institution_Name" IN {ESTIMATE_NAMES} THEN 'estimated'
               ELSE 'reported' END AS quality_flag,
          'Support' AS source_sheet,
          '{os.path.basename(path)}' AS source_file,
          CAST(NULL AS VARCHAR) AS notes
        FROM long_y l JOIN xwalk x USING (source_column)
        LEFT JOIN fcmap fc ON l."gss_code" = fc.gss_code
          AND {year} BETWEEN fc.y0 AND fc.y1
    """)
    return con.execute("SELECT COUNT(*) FROM long_y").fetchone()[0]


def main() -> int:
    con = duckdb.connect()
    xcols = crosswalk_columns(con)
    # One row per code and period: the join below must use the year as well.
    con.execute(f"CREATE OR REPLACE TABLE fcmap AS SELECT gss_code, "
                f"CAST(first_year AS INT) y0, CAST(last_year AS INT) y1, "
                f"field_coarse fc, field_fine ff, field_broad fb, field_name_basis nb FROM "
                f"read_csv('{(ROOT / 'crosswalks' / 'gss' / 'field_code_map.csv').as_posix()}', "
                f"header=true, all_varchar=true)")
    con.execute("""
        CREATE TABLE panel (
          unitid VARCHAR, institution_name VARCHAR, gss_institution_id VARCHAR, gss_school_id VARCHAR,
          gss_code VARCHAR, hdg_code VARCHAR, state VARCHAR,
          hbcu_flag VARCHAR, land_grant_flag VARCHAR,
          field_coarse VARCHAR, field_fine VARCHAR,
          field_broad VARCHAR, field_name_basis VARCHAR,
          year BIGINT, era VARCHAR, enrollment_status VARCHAR,
          degree_level VARCHAR, gender VARCHAR, support_mechanism VARCHAR,
          source_class VARCHAR, funding_agency VARCHAR,
          value BIGINT, unit VARCHAR, value_type VARCHAR, quality_flag VARCHAR,
          source_sheet VARCHAR, source_file VARCHAR, notes VARCHAR)
    """)
    total = 0
    for f in sorted(glob.glob(CSV_GLOB)):
        n = build_year(con, f, xcols)
        total += n
    # A year that was never converted, or a repeated row, passes every total
    # check it happens not to touch. Stop on either.
    years = {r[0] for r in con.execute("SELECT DISTINCT year FROM panel").fetchall()}
    if years != set(RECORD_COUNTS):
        raise RuntimeError(f"years missing or unexpected: {sorted(years ^ set(RECORD_COUNTS))}")
    dups = con.execute(f"""SELECT COUNT(*) FROM (SELECT 1 FROM panel
        GROUP BY year, gss_school_id, gss_code, degree_level, gender, support_mechanism, source_class, funding_agency HAVING COUNT(*) > 1)""").fetchone()[0]
    unnamed = con.execute("SELECT COUNT(*) FROM panel WHERE field_fine IS NULL "
                          "OR field_broad IS NULL OR field_name_basis IS NULL").fetchone()[0]
    if unnamed:
        raise RuntimeError(f"{unnamed} rows without a field name")
    est = con.execute("SELECT COUNT(*), MIN(year), MAX(year) FROM panel "
                      "WHERE quality_flag = 'estimated'").fetchone()
    if est != (N_ESTIMATED, *ESTIMATE_YEARS):
        raise RuntimeError(f"estimated rows changed: {est}")
    if dups:
        raise RuntimeError(f"{dups} duplicated keys at the declared grain")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    con.execute(f"""
        COPY (SELECT * FROM panel
              ORDER BY unitid, gss_school_id, year, gss_code, hdg_code,
                       degree_level, gender, support_mechanism, source_class,
                       funding_agency, value)
        TO '{OUT.as_posix()}' (FORMAT parquet)
    """)
    rows = con.execute("SELECT COUNT(*) FROM panel").fetchone()[0]
    insts = con.execute("SELECT COUNT(DISTINCT unitid) FROM panel").fetchone()[0]
    yrs = con.execute("SELECT MIN(year), MAX(year) FROM panel").fetchone()
    print(f"Wrote {OUT.relative_to(ROOT)}: {rows:,} rows, {insts} institutions, "
          f"FY{yrs[0]}-{yrs[1]} ({OUT.stat().st_size/1e6:.1f} MB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
