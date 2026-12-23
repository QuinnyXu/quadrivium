# Release notes: v4.2.0

> **Draft for review.** Not tagged or published. Delete this line before pasting into the GitHub release.

**Title:** v4.2.0: GSS 2025, Federal S&E Support FY 2024, and a correction to GSS 1984–87

## Correction: GSS 1984–87

**v4.0.0 through v4.1.0 described these years wrongly.** They said about 190 institutions left the survey in 1984 and came back in 1988. In fact NCSES sampled master's institutions in 1984–87 and estimated the rest.

Those releases also marked 10,291 rows of estimates as `reported`. They are now `estimated`. No value changed, and national totals are the same.

**If you used 1984–87 institution counts or growth from those releases, recheck them.**

| | v4.0.0–v4.1.0 | Correct |
| --- | ---: | ---: |
| Growth at continuing institutions, 1983 to 1984 | +26,724 (+6.8%) | +3,802 (+1.0%) |
| Why the number of institutions fell | Left the survey | Not sampled |
| Estimated rows | `reported` | `estimated` |

- For national totals, keep the estimated rows. Totals are about 6% too low without them.
- For anything by institution or state, remove them: `quality_flag <> 'estimated'`.
- A master's institution missing in 1984–87 was usually not sampled. Do not read it as zero.

Details: `validation/reports/gss/gss_boundary_1984_decomposition.md`

## Air Force figures changed for FY 2021–2023

**NCSES moved $147M from "Department of Defense, other" to the Air Force** in its FY 2024 release of the Federal S&E Support data. Its notes do not mention this.

| $M | FY 2021 | FY 2022 | FY 2023 | Total |
| --- | ---: | ---: | ---: | ---: |
| Moved to the Air Force | 42.9 | 31.4 | 72.8 | 147.1 |

**If you use figures by agency, download the federal files again.** Air Force and "Department of Defense, other" figures for those years differ from v4.1.0. Defense totals do not, apart from rounding. Fifteen institutions are affected, most of all Johns Hopkins, MITRE, Utah State and MIT.

## What is new

**GSS 2025.** Graduate students fell 2.7% to 796,304. Master's students fell 4.9% and doctoral students rose 0.9%. Postdocs fell 2.2% to 68,324.

**Federal S&E Support FY 2024.** Obligations to universities and colleges fell 4.3% to $46.9 billion. The full series, FY 1971–2024, is rebuilt from the current NCSES release.

- **Some FY 2024 data is imputed.** NCSES imputed three Defense offices and one Energy office. It does not say which rows, so they are not flagged.
- **Nebraska is one record from FY 2023.** The Lincoln campus, the Medical Center and Central Administration now report together in both the federal survey and HERD, with no UnitID. `crosswalks/_shared/record_links_without_unitid.csv` links the two. To compare with earlier years, add the three former records.
- **Other changes before FY 2024** are listed row by row in `docs/fedsupport/fss_fy2024_prior_year_changes.csv`. Yearly totals are the same within $1K.

**GSS field names.** Every row now has a field name from an NCSES document. Before, up to 34% of graduate students in a year had none. Names follow the code list NCSES used in each period, so 54 earlier names changed. They are listed in `validation/reports/gss/gss_field_names.md`. New columns: `field_broad` and `field_name_basis`.

**GSS institution ID.** The three GSS panels now carry `gss_institution_id`. Use it to count institutions, because 32 of them share one placeholder UnitID (999999). **Do not treat it as permanent.** University of Maryland went from 726 to 3025 in 2024 with the same UnitIDs. We found 54 such changes, listed in `crosswalks/gss/institution_id_changes.csv`.

**UnitIDs for 8 HERD institutions.** Johns Hopkins, Ohio State, Texas A&M, Vanderbilt, Cincinnati, Connecticut, Scripps Research and Oregon State now join to the other surveys through the identity spine.

| Matched to HERD | Without the 8 | With the 8 |
| --- | ---: | ---: |
| **Federal dollars, FY 2024** | **78.0%** | **83.8%** |
| Federal dollars, FY 2024, same year | 75.8% | 81.6% |
| Federal dollars, FY 2023 | 78.0% | 83.6% |
| Federal dollars, FY 2023, same year | 76.4% | 81.9% |
| GSS graduate students, 2025 | 91.5% | 96.8% |
| GSS graduate students, 2025, same year | 89.6% | 94.9% |

**The headline rates count a UnitID that HERD used in any year since 2010; a join by institution and year gets the same-year rate.** v4.1.0 gave 78.5% for FY 2023. It is lower now because NCSES removed Nebraska's three UnitIDs. Counting the Nebraska link, FY 2024 is 84.2%.

A match does not mean equal scope. Five of the eight are marked `herd_broader`: do not compute ratios of obligations to spending for them without adjustment. HERD's own `ipeds_unitid` column is unchanged.

## Other corrections

- **GSS 2024.** The fall in institutions was an NCSES eligibility review that removed 53 institutions, not late reporting.
- **GSS 2007.** This change of fields now has its own decomposition.
- **Federal S&E Support coverage.** The methods note said UnitIDs cover 92–97% of dollars every year. The range is 90.1–97.7% through FY 2015 and 89.0–90.2% from FY 2016.

## What changed in the files

| File | Change |
| --- | --- |
| `gss_race`, `gss_support`, `gss_pd_nfr` | 2025 added, three new columns, new field names, `estimated` flag. **Download again** |
| `fedsupport_obligations`, `fedsupport_institution_year` | FY 2024 added, FY 1971–2023 replaced by the current NCSES release. **Download again** |
| `crosswalks/_shared/record_links_without_unitid.csv` | New file |
| `crosswalks/_shared/institution_identity.csv` | New `resolved_*` and `resolution_*` columns |
| `herd_panel`, `herd_panel_attributes`, `herd_personnel` | None |

The three new columns sit in the middle of the GSS tables. Code that reads columns by position will need updating.

## Checks

- GSS: 2,160 of 2,160 published figures and decomposition values match.
- Federal S&E Support: the FY 2024 total is $56K from the published $46,854,308K, and all 1,125 institutions are within $4K. The differences are rounding.
- HERD: 205 of 205 published figures match.
- Two builds of every generated file are identical: the eight parquets, the GSS column and field maps, the GSS institution ID changes, the identity spine and backfill offer, the three federal receipts, and the HERD profile. Other crosswalks and reports are written by hand.
- SHA-256 hashes: `data/harmonized/MANIFEST.md`.

**Cite:** 10.5281/zenodo.20404785 (all versions).
