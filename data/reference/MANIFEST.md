# `data/reference/` Manifest

Generated: 2026-05-20 (Skipper, HD 2.4.g entry sub-action, item 5).
Per maintainer disposition 2026-05-20 (Option (b)): `data/reference/`
queried-from-authoritative-public-sources material gets its own
audit anchor parallel to `data/raw/MANIFEST.md` (collected raw data).
Supports future reference-data expansion at HD 2.4.g full run and beyond.

## What is here, what is not

`data/reference/` is tracked in git (small public-source PDFs and CSV
snapshots). This MANIFEST is the audit trail. The mirror discipline of
`data/raw/MANIFEST.md` applies — filename, SHA-256, byte size, source
citation, brief description.

## Staged files — root `data/reference/`

Static-PDF anchors per `docs/methods_notes/herd_panel_etl_scoping.md`
§2(d.1). Provenance and access dates live in
`docs/source_documents/citations.md`.

| SHA-256 | Bytes | File | Description |
|---------|-------|------|-------------|
| `19dc6c61844f08994befa2acb5f3a1f14793f5db6fb6f23fa810c921909d4c8e` | 9,192,189 | `nsf26304.pdf` | NSF NCSES 26-304 full HERD FY 2024 DST report |
| `2feb1d03efbe9763fa823cc59bae647e3476fdd61eca359702fd75c3bc0dc5ec` | 71,805 | `nsf26304-tab010.pdf` | Table 10 — R&D expenditures by R&D field and source of funds: FY 2024 |
| `f0158f94dfe3f0598e6d173e1c20b9cc0624fdd7ccb97aa50c310f860fa65987` | 73,579 | `nsf26304-tab011.pdf` | Table 11 — Federally financed R&D expenditures by federal agency and R&D field: FY 2024 |
| `85b5a083628fb6142d1a5a68c99c19aecd11b2da612bb9eb596200e0f5bd91f3` | 705,942 | `nsf26304-tab015.pdf` | Table 15 — R&D expenditures ranked by all R&D, by R&D field: FY 2024 |
| `5c71f38129021f85ad17d0adc94df8fecf0cc5f273ab011cd1de1e5b76d0727d` | 64,191 | `nsf26304-tab026.pdf` | Table 26 — Headcount and FTEs of R&D personnel (personnel sibling anchor) FYs 2020–24 |
| `4e54ce316784df6926d8d148e92f3bbc7fe1b56520a10bf54623c364cb1440f5` | 58,716 | `nsf26304-taba-003.pdf` | Table A-3 — Population counts by degree level FYs 2019–24 (personnel sibling completeness cross-check) |
| `ca69f36496cf859e836f3c6d74865948186f866f5a26f2a62b54e258e766e347` | 100,767 | `nsf26304-taba-023.pdf` | Table A-23 — HERD Survey data table crosswalk FY 2023 vs. FY 2024 |

## Staged files — HERD FY 2025 anchors (NSF 27-308)

Staged 2026-12-22 for the FY 2025 update. Read-once reconciliation anchors for
`etl/spikes/herd_fy2025_anchor_verify.py`; never loaded by the build. Source:
`https://ncses.nsf.gov/pubs/nsf27308/assets/data-tables/tables/{file}`.

| SHA-256 | Bytes | File | Description |
|---------|-------|------|-------------|
| `fb27c8fab5eac11b1cc7fc76062fbef141a94438fe1addb8071e8eefb7e6cea2` | 11,976 | `nsf27308-tab002.xlsx` | Table 2 — R&D by source of funds, all institutions and by survey form: FYs 2010–25 |
| `6a13d15c7dd7563b3c60871db707dfd9f42a0f1e32e5a2e762039a44a06fd089` | 10,648 | `nsf27308-tab010.xlsx` | Table 10 — R&D by field and source of funds: FY 2025 |
| `93a825a7b88635e6a0ce80b39c726ccf8d1718e258b737632198f7923bd2bda3` | 17,490 | `nsf27308-tab012.xlsx` | Table 12 — R&D by type of cost (standard-form totals): FYs 2010–25 |
| `5da3d020994b3275f7fb75fd54e712147b3b5817007d34d2627a97702e35d3ba` | 8,183 | `nsf27308-tab026.xlsx` | Table 26 — Headcount and FTEs of R&D personnel: FYs 2020–25 |

## Staged files — Federal S&E Support Table 12 PDF audit siblings (dataset #2)

Added 2026-05-29 (Skipper, HD 3.2 MVP). The human-readable PDF sibling for
each acquired Federal S&E Support Table 12 (the deposit artifact is the CSV
under `data/raw/fedsupport/`; this PDF is the provenance/audit anchor,
mirroring the FY24 Guide and Table-26 PDFs). Source URL pattern:
`https://ncses.nsf.gov/pubs/{report}/assets/data-tables/tables/{report}-tab012.pdf`.

| SHA-256 | Bytes | File | Description |
|---------|-------|------|-------------|
| `1b0fd21d3764dbf6069a45fc671da6b73137e0268d63b5ecb2864185f6a9ecd8` | 493,628 | `nsf22342-tab012.pdf` | Federal S&E Support Table 12 — FY2020 (NSF 22-342) audit sibling |
| `241469312fb7e608c34cbd1550233b59ce62feb476389a299c0b34389a895dae` | 490,584 | `nsf24311-tab012.pdf` | Federal S&E Support Table 12 — FY2021 (NSF 24-311) audit sibling |
| `8b967a91d4a4c48bc96094651c2bd9095d88b473dc768cccbf7b617ffe0994ef` | 493,443 | `nsf24326-tab012.pdf` | Federal S&E Support Table 12 — FY2022 (NSF 24-326) audit sibling |
| `762e9a8e9f7f790c467009735cd99fbc5217d8b349b08fba4a1c161031d9fb9d` | 513,299 | `nsf25339-tab012.pdf` | Federal S&E Support Table 12 — FY2023 (NSF 25-339) audit sibling; == HD 3.1 §7 gate slice |

## Staged files — `data/reference/fedsupport/` (Federal S&E Support FY 2024 anchor)

Downloaded 2026-12-23 from
`https://ncses.nsf.gov/pubs/nsf26320/assets/data-tables/tables/nsf26320-tab012.xlsx`.
Read-once anchor for `etl/spikes/fedsupport_fy2024_anchor_verify.py`; never
loaded by the build.

| SHA-256 | Bytes | File | Description |
|---------|-------|------|-------------|
| `bdef19d6c4f54d48ca87bbfb1b155149157ebe343192dd200104b655353b3440` | 80,171 | `nsf26320-tab012.xlsx` | Table 12 — federal obligations for S&E to universities and colleges, by state, institution and type of activity: FY 2024 (NSF 26-320) |

## Staged files — `data/reference/dst-table-builder/`

Table Builder CSV snapshots + per-spot-year YAML query sidecars per
`docs/methods_notes/herd_panel_etl_scoping.md` §2(d.2). The CSV snapshot
is the canonical reproducibility anchor; the YAML sidecar captures the
exact Table Builder query parameters at staging time so the live tool
can be re-queried and reconciled against the snapshot while the NSF
tool persists.

### Precondition exports (reproducibility-gate artifacts)

Staged 2026-05-19 / 2026-05-20 by maintainer as the Table Builder
export-reproducibility gate (HD 2.4.a Round 2 verification). Both
exports issued with identical query parameters (JHU 029977 ×
Engineering + Life sciences + Physical sciences × federal/nonfederal
× FY 2024); byte-identical output confirms the live Table Builder
returns deterministic CSVs against fixed query parameters. The
precondition exports are the **pattern-of-staging reference**, not
grid-cell data — they cover one institution of the §2(b) Branch A
10-institution cohort.

| SHA-256 | Bytes | File | Description |
|---------|-------|------|-------------|
| `4153dd0ab2f57f1dd748e1b36414f601bd6c18c7c3e79637f243a5f7f6ee7998` | 8,540 | `dst-table-builder/precondition_export_1.csv` | JHU 029977 / 3-discipline / 2-source / FY 2024 — Round 2 export 1 of 2 (gate artifact) |
| `4153dd0ab2f57f1dd748e1b36414f601bd6c18c7c3e79637f243a5f7f6ee7998` | 8,540 | `dst-table-builder/precondition_export_2.csv` | JHU 029977 / 3-discipline / 2-source / FY 2024 — Round 2 export 2 of 2 (gate artifact, byte-identical to export 1) |
| `eaf6b0b46072e9063b14ad9f88d80e41c6bea78d47d1192f62d2d1b647f3992a` | 600 | `dst-table-builder/precondition_metadata.txt` | Query parameters and access timestamps for the precondition exports |

### Spot-year Table Builder CSV snapshots

Per HD 2.4.g entry sub-action: the FY 2024 grid anchor materialized
2026-05-21 (maintainer drove the Table Builder UI; Skipper staged the
sidecar and audit trail). Historical vintages (FY 2008 / FY 2010 /
FY 2017) remain blocked on the regime-stability finding (see
PANEL_SKIPPER §8 entries 2026-05-20 and 2026-05-21).

**Materialized 2026-05-21:**

| SHA-256 | Bytes | File | Description |
|---------|-------|------|-------------|
| `e0fc1f7b08f32f8963463ba591e18a188fbfc9d9f4584f2ffc50778ef46738a6` | 3,472 | `dst-table-builder/dst-table-builder-FY2024.csv` | NSF NCSES Table Builder export — FY 2024 institution × discipline × source-class anchor (HD 2.1.b 10-institution cohort × 3 disciplines × 2 source classes; 60 cells nominal, 58 substantive — UCSF Engineering structurally absent, health-sciences-only institution); paired query-parameter sidecar at `data/reference/dst-table-builder-FY2024-query.yaml` (filename aligned to scoping doc §2(d.2):190 convention `dst-table-builder-FY{year}-query.yaml` via `git mv` 2026-05-21, re-shape pass step 2) |

**Reserved (blocked on Vision Branch I/II/III scope-shape resolution per PANEL_SKIPPER §8 2026-05-20 Finding 2):**

| Forthcoming path | Description | Status |
|---|---|---|
| `dst-table-builder-FY2017.csv` (if Table Builder path applies) | FY 2017 grid anchor — pending item-2 substrate disposition | Blocked on item-2 regime-stability finding (see PANEL_SKIPPER §8 entry 2026-05-20) |
| `dst-table-builder-FY2010.csv` (if Table Builder path applies) | FY 2010 grid anchor — pending item-2 substrate disposition | Blocked on item-2 regime-stability finding |
| `dst-table-builder-FY2008.csv` (if Table Builder path applies) | FY 2008 grid anchor — pending item-2 substrate disposition | Blocked on item-2 regime-stability finding |

## Staged files — `data/reference/gss/` (GSS §5 ground-truth anchors, dataset #3)

Published statistical tables from the NCSES GSS 2023 report **NSF 25-317**
(`ncses.nsf.gov/pubs/nsf25317/table/{N}`), staged 2026-06-02 as the §5
published-ground-truth anchors for the GSS harmonized panels (the analogue of
HERD Table 26 and the FedSupport Table 12 audit siblings). **Read-once anchors:**
the build reads them for the §5 reconciliation only — they are **not** converted
or loaded at runtime, and the deposit runtime stays `duckdb` + `pypdf`. The
`gss_support.parquet` reconciliation against Tables 1-6 / 1-7 / 1-8 **passed**
(federal-total series 49/49 years FY1975–2023 exact; 2023 agency / source /
mechanism cells exact — see `validation/reports/gss/gss_support_validation.md` §7
and `seeds/overrides.md` §12).

| SHA-256 | Bytes | File |
|---------|-------|------|
| `b5ef632621b4dd459ea3f63d54c775416d63105237377c5d667fad5f3cae4d30` | 17,219 | `nsf25317-tab001-002a.xlsx` (Table 1-2a — sex of grad students / postdocs / NFRs, 1977–2023) |
| `24999d5190cd37abd34a3676e9cfe40435226296d2909c998dd19f94c2705f3c` | 14,716 | `nsf25317-tab001-006.xlsx` (Table 1-6 — primary source of support, FT grad, 1975–2023) |
| `40255ea19fe7310a1ad223ba2db950c57dd4439d1eeb970f0ab39ae36866b9af` | 18,060 | `nsf25317-tab001-007.xlsx` (Table 1-7 — detailed federal source by agency, FT grad, 1975–2023) |
| `1d41c4560e1f1508f24bb51eb99bf5581aa83bb846645b7f81b78fc897a95c03` | 15,955 | `nsf25317-tab001-008.xlsx` (Table 1-8 — primary mechanism of support, FT grad, 1975–2023) |
| `f2278321557edeb26ee2dd431e1ba300266f430d31507d6a05b2399d34dbb024` | 13,997 | `nsf25317-tab001-009b.xlsx` (Table 1-9b — postdoctoral appointees by broad field, 1979–2023) |
| `282baf38b90f27468a43d19f6538b97dc5f82e1979e3496c15f1228f7c82494c` | 17,273 | `nsf25317-tab001-011a.xlsx` (Table 1-11a — master's enrollment by detailed field, 2017–23) |
| `9dee46c772ae123c3092fa4ba6dda4ad4e62a2fbcc0596bfc7a997d4e7ef1017` | 17,176 | `nsf25317-tab001-011b.xlsx` (Table 1-11b — doctoral enrollment by detailed field, 2017–23) |
| `5c8191b401d7aa20851eabcd7aa3bce0ebb8824049f88b26502c772910faf97b` | 20,888 | `nsf25317-tab002-004.xlsx` (Table 2-4 — grad students by broad field, degree, citizenship, ethnicity, race, 2023) |
| `cf41573dfb9951892cded09e55d9b3edcd7361b9dc372e7882a4c913774f1993` | 9,968 | `nsf25317-tab003-002.xlsx` (Table 3-2 — source of support for postdocs by broad field, 2023) |
| `352b36340aac4f57e431062f08833674869e23e5f32867c265f8c4f87f5b007b` | 10,976 | `nsf25317-tab003-004.xlsx` (Table 3-4 — detailed federal source for postdocs by broad field, 2023) |
| `6828c2ce66d007fb35a5fa114ec75c24dfa6e0da4171817c97f157d301c333c0` | 31,598 | `nsf25317-tab004-003.xlsx` (Table 4-3 — master's & doctoral students by enrollment intensity, 2023) |

**GSS 2025 (staged 2026-12-22).** Tables from **NSF 27-303**, plus three files
taken from the public use zips. Checked by `etl/spikes/gss/gss_2025_anchor_verify.py`.

> **Read the flag in `gss2023adjusted_institutions.xlsx` carefully.** In
> `f_2023adj`, **0 means removed** by the eligibility review (53 institutions)
> and **1 means kept** (634). NCSES's guide says to exclude the 0 rows.

| SHA-256 | Bytes | File |
|---------|-------|------|
| `4d00d1bd92c6f1b5a5a156799e23a6f4e13f2c10998a498058cad44ceb374ebd` | 15,764 | `nsf27303-tab001-001.xlsx` (Table 1-1 — graduate students, postdocs, nonfaculty researchers, 1975–2025) |
| `4d2321a80b72f7e63241b4432f3d3d3155e8a7289adb78db63c6d61d57f44d01` | 22,292 | `nsf27303-tab001-009.xlsx` (Table 1-9 — full-time and part-time graduate students, 1975–2025) |
| `3b38d9743475ccca3470046314cbdb432ca92e635b8914bffcc1d76757a3d14b` | 11,004 | `nsf27303-tab001-010.xlsx` (Table 1-10 — first-time full-time graduate students, 1975–2025) |
| `c26217d5d1ba7a9c87f77d927ae6442260e6f69657515f614ae2e5f06e5c7d3f` | 15,293 | `nsf27303-tab001-011.xlsx` (Table 1-11 — primary source of support, 1975–2025) |
| `e26616cf8e0011df358dedaf153ed6023c94e60514299663f38fb4bfe14f2777` | 9,999 | `nsf27303-tab003-002.xlsx` (Table 3-2 — source of support for postdocs, 2025) |
| `7f59b3c9c52f2e9b623b8e6c70f42e3a827211439acd43f1de74d2f7fd66c7fc` | 10,955 | `nsf27303-tab003-004.xlsx` (Table 3-4 — federal source for postdocs, 2025) |
| `ee69c272df0a34a341715461753a9c9a0f93f7e4fdd8a1a9cabcc01bb67dc23d` | 5,473 | `nsf27303-taba-011.xlsx` (Table A-11 — changes in institution status, 2024–25) |
| `197edfc7c7e77890afe84e445f5337055def318e016ce1af3edd69bb6931906b` | 546,565 | `2025_GSS_User_Guide_rev.pdf` (user guide from the 2025 zip: record counts by year, field codes) |
| `a5d1bb256bafdc70cfe4a9cd4900667b0404d379d5d56a7704e032ca99c38d4b` | 16,991 | `gss2023adjusted_institutions.xlsx` (list of 2023 institutions from the 2024 zip, flagged for the eligibility review) |
| `f3154b64b77626e7c0e3bdf59cea14dc9ea59e3b530fd4db9e070d8a11c84e5a` | 175,948 | `2023_GSS_Adjusted_Institutions_User_Guide.pdf` (guide to that list, from the 2024 zip) |

**GSS field names (staged 2026-12-22).** Sources for `crosswalks/gss/field_code_map.csv`.

| SHA-256 | Bytes | File |
|---------|-------|------|
| `8cda4ae95d110c3109af768a8d668487825099fe514c207b078cf41f85cf47c5` | 174,910 | `gss_code_lists.csv` (NCSES code lists, 1972–2025, transcribed; page and URL per list) |
| `8023ceecc674e59bb30d9456f62050ac7ca6623a14cf73fbad2bbc302f141091` | 6,065 | `gss_2007_bridge.csv` (NSF 10-307, graduate students by detailed field, 2001–2007 with 2007old and 2007new, transcribed) |
| `44287f3c166029f4d36869c75c72cc7247135ecf304599f4fa2e3d1769cd1bbf` | 22,901 | `nsf13314_tables_1_3.csv` (NSF 13-314 Tables 1 and 3, health groups and engineering fields, 1975–2010, transcribed) |
| `dda9f102d0812e9c682af0c28cc3dc2eaecbd11d45cbfdff1225eda4d4041eac` | 84,457 | `gss_2001_public_use_guide.htm` (guide to the 2001 public use files, archived page) |
| `eca3499869dc96ea05d2431a0a19b84da1e672d790270aa088876c8580534ac3` | 89,680 | `gss_2006_survey_form.pdf` (Fall 2006 survey form with code list) |
| `77cfbb8876470da456fe82e68716279ada5a31aed4266029d8a1c5e16f68f756` | 21,877 | `gss2016_table_a17.html` (GSS 2016 Table A-17, archived page) |
| `72f1b7d593e2cc6a20fc2c52eab2d470de2041bfedf492ffa58679d73a6c32e2` | 45,555 | `gss2017_table_a1.html` (GSS 2017 Table A-1, archived page) |
| `a5768a3a475dc60024c878e6e20661e876dc5f818ceff3863301c33c44d2781d` | 12,420 | `nsf22319-taba-017.xlsx` (NSF 22-319 Table A-17, 2020 codes and fields) |
| `0ef98220009709d0095eef7e4281074edf1f33b225be18b55404d1e851866808` | 12,848 | `nsf22319-taba-018b.xlsx` (NSF 22-319 Table A-18b, field changes 2019–2020) |
| `b57739858f7377db8c3c25fc2521a3e2143070e08e82ae8c3f42e01c5c4f68ea` | 17,488 | `nsf27303-tab001-014.xlsx` (NSF 27-303 Table 1-14, science broad fields, 1975–2025) |
| `366435f0db6a2d4ca28628eeec0f7493140eae39731282b1ecf9acb2f3d88eb1` | 46,338 | `nsf27303-taba-005.xlsx` (NSF 27-303 Table A-5, CIP to GSS codes) |
| `894b03dd81edc8053dc3e7d3b41f445b3076577f6cdab9e22820b75a446430fe` | 12,710 | `nsf27303-taba-006.xlsx` (NSF 27-303 Table A-6, 2025 codes and fields) |

Three large reports were used but are not stored here:

| SHA-256 | Bytes | Report |
|---------|-------|------|
| `f5717ad4d9c12e121b3f00f0d089634d3651860834062b84eb4bb9cb327b5c95` | 4,588,936 | [NSF 10-307 (Fall 2007)](https://web.archive.org/web/2012/http://www.nsf.gov/statistics/nsf10307/pdf/nsf10307.pdf) |
| `503353189b41ddec4f910a5f435d4b2da09ec79766041e1484767581cf98da71` | 7,724,053 | [NSF 13-314 (Fall 2010)](https://wayback.archive-it.org/5902/2018/https://www.nsf.gov/statistics/nsf13314/pdf/nsf13314.pdf) |
| `aa3367ac16d9edb549cebeeada83f9325aa93d5ae42eb150fce79895f7c3a57e` | 9,255,577 | [NSF 13-331 (Fall 2011)](https://wayback.archive-it.org/5902/2018/https://www.nsf.gov/statistics/nsf13331/pdf/nsf13331.pdf) |

## Regeneration

To recompute the checksum list (Windows PowerShell):

```powershell
Get-ChildItem data/reference/ -File | ForEach-Object {
  $h = (Get-FileHash -Algorithm SHA256 $_.FullName).Hash.ToLower()
  "{0}  {1}  {2}" -f $h, $_.Length, $_.Name
}
Get-ChildItem data/reference/dst-table-builder/ -File | ForEach-Object {
  $h = (Get-FileHash -Algorithm SHA256 $_.FullName).Hash.ToLower()
  "{0}  {1}  {2}" -f $h, $_.Length, $_.Name
}
```

POSIX:

```bash
cd data/reference && sha256sum -- *
cd data/reference/dst-table-builder && sha256sum -- *
```

If a recomputed hash diverges from this manifest, the staged file has
drifted from the source-of-truth — re-fetch from the canonical URL in
`docs/source_documents/citations.md` and verify before continuing.
