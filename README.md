# quadrivium

Open-source harmonization of U.S. higher-education survey data into reproducible analytical panels.

The current scope is three integrated datasets: **NSF HERD** (Higher Education Research and Development survey, FY 1972–2025) — the R&D expenditure-OUT face; **Federal S&E Support** (NSF Survey of Federal Science and Engineering Support to Universities, Colleges, and Nonprofit Institutions, FY 1971–2024) — the federal funding-IN face; and **NSF GSS** (Survey of Graduate Students and Postdoctorates in Science and Engineering, 1972–2025) — the human-capital face (the federally-supported graduate students and postdocs research funding trains) — joined on the institution-year via a cross-survey identity spine and GSS's native IPEDS UnitID, completing the funding → people → productivity picture. The roadmap continues with the IPEDS IC snapshot (dataset #4), then other NCSES surveys.

## What makes this different

Higher-education survey data has methodological discontinuities — era boundaries in survey instruments, encoding shifts, taxonomy redesigns, infrastructure changes. Most published analyses treat the data as if those discontinuities don't exist, or skip the eras where they do.

Quadrivium applies **Reconstructive Harmonization**:

> (a) reconstruct what each era can support on its own terms (rules, crosswalks, validated reconstructions);
>
> (b) decompose what crossing a discontinuity actually involves into named, quantified components (real growth, definitional change, population expansion, residual unmeasurables);
>
> (c) publish both the reconstruction and the decomposition with sufficient documentation that a cold reader can use either without misreading the discontinuity.

This is not a bridge across discontinuities. It is the discipline of making operational data legible across them by being precise about what is reconstructible, what is decomposable, and what remains unmeasurable. See [`docs/methods_notes/reconstructive_harmonization.md`](docs/methods_notes/reconstructive_harmonization.md) for the methodological account applied to the 2010 HERD era boundary.

## Canonical artifacts

- **`data/harmonized/herd_panel.parquet`** — 51-year field-level R&D expenditure panel (FY 1975–2025), two parallel reconstructed series across the 2010 era boundary.
- **`data/harmonized/herd_panel_attributes.parquet`** — institution-year Q4/Q5 attribute sibling: medical-school and clinical-trials share and value columns.
- **`data/harmonized/herd_personnel.parquet`** — Q15 headcount + Q16 FTE personnel panel for FY 2022–2025 (the microdata-bearing years; NCSES Data Table 26 publishes totals for FY 2020–2025, but FY 2020–2021 are aggregate-only, with no per-institution microdata). Carries no `quality_flag` column — a documented imputation-provenance asymmetry with the financial panel (see [`docs/methods_notes/herd_panel_etl_scoping.md`](docs/methods_notes/herd_panel_etl_scoping.md) §12).
- **`data/harmonized/fedsupport_obligations.parquet`** — Federal S&E Support full-series long panel (FY 1971–2024): federal S&E obligations by department × agency × broad/detailed activity × institution × type × state, with a native IPEDS UnitID and a `na_*`/`no_match`/`matched` status column. All universes (higher-ed / nonprofit / FFRDC) are carried; filter via `institution_type`.
- **`data/harmonized/fedsupport_institution_year.parquet`** — HERD-join-ready aggregate: higher-ed (academic + consortium), matched-UNITID, aggregated to `(fiscal_year, ipeds_unitid)` with R&D / S&E-support / total obligation columns. R&D-broad is the like-for-like counterpart to HERD federal R&D expenditure. See the discontinuity methods note [`docs/methods_notes/fedsupport/discontinuities.md`](docs/methods_notes/fedsupport/discontinuities.md).
- **`data/harmonized/gss_support.parquet`** — GSS funding-of-human-capital face: full-time graduate students by support mechanism × federal agency × federal/nonfederal, 1972–2025, native IPEDS UnitID. The direct join to HERD/FedSupport federal agencies (NIH, NSF, DOD, DOE, USDA, NASA).
- **`data/harmonized/gss_race.parquet`** — GSS enrollment by enrollment-status × degree level × gender × race, 1972–2025 (OMB-1997 race taxonomy pre-bridged across the 2017 redesign).
- **`data/harmonized/gss_pd_nfr.parquet`** — GSS postdoctoral appointees and doctorate-holding non-faculty researchers (support, demographics, degree, citizenship); carries a `measure_group` discriminator (the source sheet is overlapping marginal tables — sum within a group, never across). See the GSS methods note [`docs/methods_notes/gss/reconstructive_harmonization_gss.md`](docs/methods_notes/gss/reconstructive_harmonization_gss.md) and its five boundary decompositions (1984–87, 2007, 2014, 2017 and 2024).
- **`crosswalks/_shared/institution_identity.csv`** — the identity spine that joins the three surveys on UnitID. UnitIDs we reviewed for 8 HERD institutions are in its `resolved_*` columns. A match does not mean the two surveys cover the same units; check `resolution_scope`.
- **`crosswalks/_shared/record_links_without_unitid.csv`** — one reviewed link for Nebraska's merged record, which has no UnitID in either HERD or the federal survey.

**Before using the federal panels:**

- **A join by institution and year matches 81.6% of FY 2024 federal dollars to HERD** with the reviewed UnitIDs, 75.8% without. Rates: `validation/reports/fedsupport/identity_spine_match_rate.md`.
- **Nebraska's Lincoln campus, Medical Center and Central Administration are one record from FY 2023**, with no UnitID. It is in `fedsupport_obligations.parquet` only.
- **Air Force figures for FY 2021–2023 changed in version 4.2.0.** NCSES moved $147M there from "Department of Defense, other". Defense totals did not change.

**Before using the GSS panels:**

- **1984–87 was a sample.** NCSES estimated the master's institutions it did not survey. Those rows are marked `quality_flag = 'estimated'`. Keep them for national totals; leave them out of anything by institution or state. Versions 4.0.0 through 4.1.0 described these years wrongly and marked the rows `reported`.
- **A field code can change meaning.** Names come from NCSES code lists for each period. Check `scope_note` in `crosswalks/gss/field_code_map.csv` before comparing a field across 2007, 2017 or 2020.
- **`gss_institution_id` is not permanent.** Follow an institution by UnitID. Known changes: `crosswalks/gss/institution_id_changes.csv`.

Companion validation reports in `validation/reports/` carry the reconciliation against published NSF / NCSES ground truth.

## Quick start

```bash
git clone https://github.com/QuinnyXu/quadrivium.git quadrivium
cd quadrivium
uv sync
uv run etl/acquire_herd_2020_repair.py            # repair the truncated NCSES FY 2020 CSV (once)
uv run python etl/build_herd_panel.py             # rebuild HERD financial + attribute parquets
uv run python etl/build_herd_personnel.py         # rebuild HERD personnel parquet
uv run python etl/build_fedsupport_obligations.py # rebuild Federal S&E Support panels
uv run python etl/build_fedsupport_identity_spine.py  # rebuild the cross-survey identity spine
uv run python etl/acquire_gss.py                  # convert GSS zips -> CSV (acquisition)
uv run python etl/build_gss_support.py            # rebuild GSS support / race / pd_nfr panels
uv run python etl/build_gss_race.py
uv run python etl/build_gss_pd_nfr.py
```

The GSS panel builds read the committed crosswalks under `crosswalks/gss/` (column maps + `field_code_map.csv`); see [`data/harmonized/MANIFEST.md`](data/harmonized/MANIFEST.md) for the full GSS regeneration order.

Requirements: Python 3.12 and `uv` (installed locally; this repo pins `uv` 0.11.8 in the lockfile and runtime deps to `duckdb==1.5.2` + `pypdf==6.10.2`).

Raw NSF HERD zips are not redistributed via git. SHA-256 manifests in [`data/raw/MANIFEST.md`](data/raw/MANIFEST.md) document the exact files that reproduce the harmonized outputs; download from NSF's HERD survey archive (URLs listed in the MANIFEST).

## Reproducibility contract

A cold reader with the lockfile, the raw zips named in `data/raw/MANIFEST.md`, and the NCSES reference PDFs in `data/reference/` reaches the same harmonized parquet bit-equivalently (modulo parquet writer determinism on a fixed input-and-code-version pair).

### What ships in the deposit vs. what you fetch from NSF

**Ships in the deposit** (tracked in git, CC-BY-4.0): the eight harmonized parquets in `data/harmonized/` — SHA-256s pinned in [`data/harmonized/MANIFEST.md`](data/harmonized/MANIFEST.md) — plus the crosswalks, the methods notes, the validation reports, the NCSES reference files (`data/reference/`), the lockfile, and the build scripts. You can use the harmonized panels directly, or rebuild them.

**Fetched from NSF** (not redistributed): the 54 raw HERD year zips and 14 short-form zips, the 54 GSS year zips, and the Federal S&E Support export. Their SHA-256s and download URLs are in [`data/raw/MANIFEST.md`](data/raw/MANIFEST.md); they are U.S. government work, staged by checksum rather than redistributed (the provenance-clean choice — the zip is the bit-identical artifact NSF shipped). A consumer rebuilding from raw obtains them from NSF.

**The integrity round-trip:** raw-zip SHAs (NSF-fetched, `data/raw/MANIFEST.md`) → `uv sync` + build → harmonized-parquet SHAs (deposit-shipped, `data/harmonized/MANIFEST.md`). A consumer who fetches the raw zips, verifies them against `data/raw/MANIFEST.md`, runs `uv sync` and the build scripts, reproduces the harmonized SHAs in `data/harmonized/MANIFEST.md`. This round-trip is verified end-to-end from a clean checkout (the harmonized panel rebuilds to the exact pinned SHA, and the FY 2024 verification grid re-asserts 58/58). The FY 2025 update is reconciled to NSF 27-308 in [`validation/reports/herd_fy2025_update.md`](validation/reports/herd_fy2025_update.md), which also lists the prior-year revisions NCSES made in the same release. The GSS 2025 update is reconciled to NSF 27-303 in [`validation/reports/gss/gss_2025_update.md`](validation/reports/gss/gss_2025_update.md). Federal S&E Support FY 2024 is reconciled to NSF 26-320 in [`validation/reports/fedsupport/anchor_reconciliation.md`](validation/reports/fedsupport/anchor_reconciliation.md).

Methods-note figures are not deposit runtime. To rebuild figures:

```bash
uv sync --group charts
uv run --group charts python etl/spikes/era_2010_decomposition_chart.py
uv run --group charts python etl/spikes/herd_question_count_cliff_chart.py
```

## Methods note

The HERD methods note lives at [`docs/methods_notes/reconstructive_harmonization.md`](docs/methods_notes/reconstructive_harmonization.md). The deposit's personnel sibling README is at [`docs/methods_notes/herd_personnel_README.md`](docs/methods_notes/herd_personnel_README.md). The HERD per-year profile is at [`docs/methods_notes/herd_profile.md`](docs/methods_notes/herd_profile.md).

The full HD 2.1 / HD 2.4 implementation contract — schema, era handling, codeset policy, validation gates — is in [`docs/methods_notes/herd_panel_etl_scoping.md`](docs/methods_notes/herd_panel_etl_scoping.md) and [`docs/hd_2_1_scoping.md`](docs/hd_2_1_scoping.md).

## Repository layout

```
quadrivium/
├── CLAUDE.md                    project doctrine, locked decisions
├── README.md                    you are here
├── LICENSE                      MIT (code)
├── LICENSE-DATA.md              CC-BY-4.0 (data)
├── crosswalks/                  discipline + question-mapping CSVs (decision_rationale tracked)
├── data/
│   ├── raw/                     raw NSF zips (gitignored payload); MANIFEST.md is the SHA-256 anchor
│   ├── harmonized/              canonical parquets
│   └── reference/               NCSES reference PDFs; MANIFEST.md is the staging anchor
├── docs/                        methods notes, scoping, source documents
├── etl/                         loaders, builders, spikes
└── validation/                  reconciliation reports, per-year profiling
```

## Roadmap

Quadrivium is at **Stage 1** of a three-stage trajectory:

- **Stage 1 (current) — open datasets.** HERD, Federal S&E Support, and NSF GSS harmonized (current). Future migrations: the IPEDS IC snapshot (the authoritative-identity spine backfill), then other NCSES surveys. Each migration applies the Reconstructive Harmonization methodology to that survey's discontinuities; the schema and validation patterns adapt to the survey's structure, the methodology does not.
- **Stage 2 (planned) — platform.** Interactive query and comparative-panel surface on top of the harmonized data.
- **Stage 3 (planned) — commercial analytics.** Analytics built on the platform.

Stages 2 and 3 are not built now; they are the durable framing of where the project goes. Stage-1 work does not assume Stage-2 readiness.

## License

- **Code:** MIT — see [`LICENSE`](LICENSE).
- **Data:** CC-BY-4.0 — see [`LICENSE-DATA.md`](LICENSE-DATA.md).

## Citation

If you use quadrivium's harmonized panels in research, please cite the deposit and the methods note. Machine-readable citation metadata is in [`CITATION.cff`](CITATION.cff) — the single source of truth for the DOI. The DOI below is the concept DOI (all versions), minted on Zenodo.

**Plain text:**

> Quadrivium contributors (2026). *Quadrivium: Reconstructive Harmonization of U.S. Higher-Education Survey Data.* Version 4.2.0. Zenodo. DOI: [10.5281/zenodo.20404785](https://doi.org/10.5281/zenodo.20404785) (concept DOI, all versions; see `CITATION.cff`). License: CC-BY-4.0. Version 4.2 contains three datasets — HERD (R&D expenditure-OUT panels), Federal S&E Support (federal funding-IN), and NSF GSS (graduate-student & postdoc human-capital, 1972–2025) — joined on the institution-year via the cross-survey institution-identity spine.

**BibTeX:**

```bibtex
@dataset{quadrivium_2026,
  author    = {{Quadrivium contributors}},
  title     = {{Quadrivium: Reconstructive Harmonization of U.S. Higher-Education Survey Data}},
  year      = {2026},
  version   = {4.2.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.20404785},
  note      = {Concept DOI (all versions); v4.2.0 version DOI 10.5281/zenodo.25575079 (adds GSS 2025 and Federal S\&E Support FY 2024, corrects GSS 1984-87); v4.1.0 version DOI 10.5281/zenodo.25538412 (adds HERD FY 2025); v4.0.1 version DOI 10.5281/zenodo.23093309 (corrects a HERD duplicate-row defect in v1.0.0-v4.0.0); v4.0.0 version DOI 10.5281/zenodo.20530949; v3.0.0 version DOI 10.5281/zenodo.20514381; v2.0.0 version DOI 10.5281/zenodo.20469884; v1.0.0 (HERD-only) version DOI 10.5281/zenodo.20404786. Data CC-BY-4.0; code MIT.}
}
```

## Contributing

External contribution flow is currently issue-based. To propose a crosswalk amendment or methodology extension, open a GitHub issue with: the proposed change, the empirical anchor (which raw HERD year and file, or which published NSF document), and the `decision_rationale` you would add to the crosswalk row. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for full proposal guidance; pull-request mechanics arrive at the platform stage.
