# `data/harmonized/` Manifest

Federal S&E Support rows updated 2026-12-23 (FY 2024 added, full series rebuilt from the new NCSES export). HERD rows updated 2026-12-22 (FY 2025 added; FY 2010–2024 rebuilt from the NCSES reissue — see `validation/reports/herd_fy2025_update.md`).

Generated: 2026-05-25 (Skipper, Stage 2 deposit packaging; Decision A — pin harmonized-parquet SHA-256s for citation).

Parallel to `data/raw/MANIFEST.md` (collected raw data) and `data/reference/MANIFEST.md` (queried-from-public-sources material). This MANIFEST is the integrity anchor for the harmonized analytical panels the deposit ships.

## What is here, what is not

`data/harmonized/` is **tracked in git**; the eight parquets are deposit artifacts. The harmonized parquets are **regenerable artifacts**: a cold reader with the lockfile (`uv.lock`), the raw zips named in `data/raw/MANIFEST.md`, and the reference PDFs in `data/reference/MANIFEST.md` regenerates them bit-equivalently (modulo parquet-writer determinism, which the build holds on a fixed input-and-code-version pair — `etl/build_herd_panel.py` imposes a deterministic `ORDER BY` before the parquet `COPY`).

The SHA-256s below are the **packaging anchor**: they pin the exact bytes the deposit ships, so a consumer who downloads a deposited parquet can verify its integrity, and a consumer who rebuilds can confirm the rebuild matches the deposit. This is the both/and the build's reproducibility contract (CLAUDE.md §3) and the deposit's citability require — **regenerable by the build, pinned for packaging.** The `etl/`-side treatment of the parquets as regenerable (input SHAs + lockfile + code reproduce them) is unchanged; this MANIFEST is a packaging layer on top, per the decision `docs/methods_notes/herd_panel_etl_scoping.md` §12 reserved for deposit-packaging time (Decision A, Stage 2).

## Staged files — `data/harmonized/`

| SHA-256 | Bytes | File | Description |
|---------|-------|------|-------------|
| `f50f8c87714be657414e1c8985ef2483ec5d64da328b5fd6a22c24fdbc42230b` | 6,175,985 | `herd_panel.parquet` | 51-year field-level R&D expenditure panel, FY 1975–2025; two parallel reconstructed series across the 2010 era boundary (era-A direct 1975–2009, era-B reconstructed 2010–2025 via the Q9+Q11 rule). Carries the `quality_flag` column. |
| `0b9d982acf5737677888a03607575e31ca9ed08c067bb86b410552097a1224a4` | 133,587 | `herd_personnel.parquet` | Q15 headcount + Q16 FTE personnel panel, FY 2022–2025 (microdata-bearing years; FY 2020–2021 are aggregate-only in NCSES Data Table 26, no per-institution microdata). No `quality_flag` column — documented imputation-provenance asymmetry vs. the financial panel (README; scoping §12). |
| `c32b60b93ac7c7ad541443b4776b4baebc47e40e1de1a58698c09b92e44f8500` | 160,024 | `herd_panel_attributes.parquet` | Institution-year Q4/Q5 attribute sibling: medical-school and clinical-trials share and value columns (era-B; era-A NULL). |
| `9a550540ee9510572ac631d35ffb8d657770105b3efed90d02d4e37375f79260` | 3,213,137 | `fedsupport_obligations.parquet` | Federal S&E Support full-series long panel, FY1971–FY2024: one row per dept × agency × broad/detailed activity × institution × type × state, with native IPEDS UnitID + status. All universes (higher-ed / nonprofit / FFRDC); filter via `institution_type`. Built by `etl/build_fedsupport_obligations.py`. FY 2024 update and prior-year changes: `docs/fedsupport/fss_fy2024_scope.md`. |
| `95900e0d14785e1be9b35e866c9bd8cf7ecd1c491e603eb9a39c6f746daabe1f` | 743,849 | `fedsupport_institution_year.parquet` | HERD-join-ready aggregate: higher-ed (academic+consortium), matched-UNITID, aggregated to (fiscal_year, ipeds_unitid) with R&D / S&E-support / total obligation columns. FY1971–FY2024. Rows with no UNITID are left out, including Nebraska's merged Lincoln and Medical Center record from FY2023. |
| `5e40b724e377f7b2f1e4a70ce1c85bc4526e9bb96866be42cc1b698a129781ec` | 10,840,630 | `gss_pd_nfr.parquet` | GSS postdoc + non-faculty-researcher face (dataset #3): long-format, FY1972–2025, native-UNITID-keyed. **Overlapping-marginal grain** — each row tagged `measure_group` (support / demographic / degree / citizenship / nfr …); sum WITHIN a group only. Non-zero grain. Built by `etl/build_gss_pd_nfr.py` from `crosswalks/gss/pd_nfr_column_map.csv`. §5 PASS vs Tables 1-9b/3-2/3-4/1-2a; validation `validation/reports/gss/gss_pd_nfr_validation.md`. FY 2025 update: `validation/reports/gss/gss_2025_update.md`. Field names by code and period, from `crosswalks/gss/field_code_map.csv`: `validation/reports/gss/gss_field_names.md`. `quality_flag` is `estimated` for NCSES's 1984–87 estimates of unsampled institutions; `gss_institution_id` is NCSES's institution number, which can change. |
| `8c9ee3d110b903d7d4e4b26dd2807e270f347dd0d2c037da643489347223ceee` | 25,542,388 | `gss_race.parquet` | GSS enrollment/demographic face (dataset #3): long-format graduate students by enrollment-status × `degree_level` × gender × race, FY1972–2025, native-UNITID-keyed. Race taxonomy pre-bridged (legacy `*_98` → `*_legacy`, retained). Non-zero grain. Built by `etl/build_gss_race.py` from `crosswalks/gss/race_column_map.csv`. §5 PASS vs Tables 4-3/1-2a; validation `validation/reports/gss/gss_race_validation.md`. FY 2025 update: `validation/reports/gss/gss_2025_update.md`. Field names by code and period, from `crosswalks/gss/field_code_map.csv`: `validation/reports/gss/gss_field_names.md`. `quality_flag` is `estimated` for NCSES's 1984–87 estimates of unsampled institutions; `gss_institution_id` is NCSES's institution number, which can change. |
| `9d67fd499331c76966d6ee709d425ff56de3fd117e0912602d989366252ee98f` | 25,604,276 | `gss_support.parquet` | GSS funding face (dataset #3 MVP): long-format full-time graduate students by support mechanism × federal agency × fed/nonfed, FY1972–2025, native-UNITID-keyed; `degree_level` (all_grad / masters / doctoral — post-2017 split). Non-zero grain (omitted cell = structural zero). Built by `etl/build_gss_support.py` from the crosswalk `crosswalks/gss/support_column_map.csv`. Validation: `validation/reports/gss/gss_support_validation.md`. FY 2025 update: `validation/reports/gss/gss_2025_update.md`. Field names by code and period, from `crosswalks/gss/field_code_map.csv`: `validation/reports/gss/gss_field_names.md`. `quality_flag` is `estimated` for NCSES's 1984–87 estimates of unsampled institutions; `gss_institution_id` is NCSES's institution number, which can change. |

## Regeneration

To recompute the checksum list (Windows PowerShell):

```powershell
Get-ChildItem data/harmonized/ -File -Filter *.parquet | ForEach-Object {
  $h = (Get-FileHash -Algorithm SHA256 $_.FullName).Hash.ToLower()
  "{0}  {1}  {2}" -f $h, $_.Length, $_.Name
}
```

POSIX:

```bash
cd data/harmonized && sha256sum -- *.parquet
```

To regenerate the parquets themselves from raw inputs:

```bash
uv sync
uv run etl/acquire_herd_2020_repair.py       # FY 2020 CSV repair (acquisition, once)
uv run python etl/build_herd_panel.py        # herd_panel.parquet + herd_panel_attributes.parquet
uv run python etl/build_herd_personnel.py    # herd_personnel.parquet
uv run python etl/build_fedsupport_obligations.py   # both fedsupport parquets
uv run python etl/acquire_gss.py             # GSS zips -> CSV (acquisition, gitignored)
uv run python etl/build_gss_support_column_map.py   # crosswalks/gss/support_column_map.csv
uv run python etl/build_gss_support.py       # gss_support.parquet
uv run python etl/build_gss_race_column_map.py      # crosswalks/gss/race_column_map.csv
uv run python etl/build_gss_race.py          # gss_race.parquet
uv run python etl/build_gss_pd_nfr_column_map.py    # crosswalks/gss/pd_nfr_column_map.csv
uv run python etl/build_gss_pd_nfr.py        # gss_pd_nfr.parquet
```

`crosswalks/gss/field_code_map.csv` (which the three GSS panel builds read for the
field columns, by code and year) is a **committed crosswalk** — a cold reader uses it
directly. `etl/build_gss_field_code_map.py` rebuilds it from the NCSES code lists in
`data/reference/gss/gss_code_lists.csv` and the converted CSVs.

If a recomputed hash diverges from this manifest, either the build inputs or code changed (the raw zips, the crosswalks, `era_b_reconstruction_rule.yaml`, the build scripts, or the `uv.lock` runtime pins — regenerate this manifest and re-tag the release) **or** the deposited file drifted from the build (re-verify the inputs against `data/raw/MANIFEST.md` and rebuild). The committed SHA is the ground truth a rebuild must reproduce; do not edit this manifest to match a divergent rebuild without first diagnosing the divergence.
