# `data/harmonized/` Manifest

HERD rows updated 2026-12-22 (FY 2025 added; FY 2010–2024 rebuilt from the NCSES reissue — see `validation/reports/herd_fy2025_update.md`).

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
| `33511ffcbf791b931d793ab02a4ee2648b329c38b400f17edd46652220bd8e64` | 3,163,984 | `fedsupport_obligations.parquet` | Federal S&E Support full-series long panel, FY1971–FY2023 (v3.0 re-base): one row per dept × agency × broad/detailed activity × institution × type × state, with native IPEDS UnitID + status. All universes (higher-ed / nonprofit / FFRDC); filter via `institution_type`. Built by `etl/build_fedsupport_obligations.py`. |
| `5f6e0d215307bf3bb9ea51f0c70c3f3320a5379651c813309769fb12dea8b352` | 730,708 | `fedsupport_institution_year.parquet` | HERD-join-ready aggregate: higher-ed (academic+consortium), matched-UNITID, aggregated to (fiscal_year, ipeds_unitid) with R&D / S&E-support / total obligation columns. |
| `7131dad9470211b086dce7d08a78910c4ab2e009180a764dfbe215d284555918` | 10,626,138 | `gss_pd_nfr.parquet` | GSS postdoc + non-faculty-researcher face (dataset #3): long-format, FY1972–2025, native-UNITID-keyed. **Overlapping-marginal grain** — each row tagged `measure_group` (support / demographic / degree / citizenship / nfr …); sum WITHIN a group only. Non-zero grain; field names deferred. Built by `etl/build_gss_pd_nfr.py` from `crosswalks/gss/pd_nfr_column_map.csv`. §5 PASS vs Tables 1-9b/3-2/3-4/1-2a; validation `validation/reports/gss/gss_pd_nfr_validation.md`. FY 2025 update: `validation/reports/gss/gss_2025_update.md`. |
| `f78b11bf73dfc4c71c7566f5fbe9189609396659d37ff52ece3f475b0dc9464c` | 25,098,903 | `gss_race.parquet` | GSS enrollment/demographic face (dataset #3): long-format graduate students by enrollment-status × `degree_level` × gender × race, FY1972–2025, native-UNITID-keyed. Race taxonomy pre-bridged (legacy `*_98` → `*_legacy`, retained). Non-zero grain. `field_coarse`/`field_fine` populated (SEH super-broad + detailed) for 2023-active `gss_code`s via `crosswalks/gss/field_code_map.csv`; historical-only codes NULL. Built by `etl/build_gss_race.py` from `crosswalks/gss/race_column_map.csv`. §5 PASS vs Tables 4-3/1-2a; validation `validation/reports/gss/gss_race_validation.md`. FY 2025 update: `validation/reports/gss/gss_2025_update.md`. |
| `c2b434622c70a012d16514c5e5210755b50123d12cdf372f0e8bdadf54388b6d` | 25,237,300 | `gss_support.parquet` | GSS funding face (dataset #3 MVP): long-format full-time graduate students by support mechanism × federal agency × fed/nonfed, FY1972–2025, native-UNITID-keyed; `degree_level` (all_grad / masters / doctoral — post-2017 split). Non-zero grain (omitted cell = structural zero). `field_coarse`/`field_fine` populated (SEH super-broad + detailed) for 2023-active `gss_code`s via `crosswalks/gss/field_code_map.csv` (count-matched to Table 4-3); historical-only codes NULL. Built by `etl/build_gss_support.py` from the crosswalk `crosswalks/gss/support_column_map.csv`. Validation: `validation/reports/gss/gss_support_validation.md`. FY 2025 update: `validation/reports/gss/gss_2025_update.md`. |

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
uv run python etl/acquire_gss.py             # GSS zips -> CSV (acquisition, gitignored)
uv run python etl/build_gss_support_column_map.py   # crosswalks/gss/support_column_map.csv
uv run python etl/build_gss_support.py       # gss_support.parquet
uv run python etl/build_gss_race_column_map.py      # crosswalks/gss/race_column_map.csv
uv run python etl/build_gss_race.py          # gss_race.parquet
uv run python etl/build_gss_pd_nfr_column_map.py    # crosswalks/gss/pd_nfr_column_map.csv
uv run python etl/build_gss_pd_nfr.py        # gss_pd_nfr.parquet
```

`crosswalks/gss/field_code_map.csv` (which the three GSS panel builds read to fill
`field_coarse`/`field_fine`) is a **committed crosswalk** — a cold reader uses it
directly. Its provenance generator `etl/build_gss_field_code_map.py` count-matches
each `gss_code`'s 2023 total to NSF 25-317 Table 4-3; **regenerating it needs a
prior field-less `gss_race.parquet`** (a one-time bootstrap), so the committed CSV
is canonical (not on the standard build path above).

If a recomputed hash diverges from this manifest, either the build inputs or code changed (the raw zips, the crosswalks, `era_b_reconstruction_rule.yaml`, the build scripts, or the `uv.lock` runtime pins — regenerate this manifest and re-tag the release) **or** the deposited file drifted from the build (re-verify the inputs against `data/raw/MANIFEST.md` and rebuild). The committed SHA is the ground truth a rebuild must reproduce; do not edit this manifest to match a divergent rebuild without first diagnosing the divergence.
