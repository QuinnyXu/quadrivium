# Package B: Federal S&E Support FY 2024 — scope note

Date: 2026-12-23. Status: approved by the Maintainer on 2026-12-23, all five decisions as recommended, and built the same day. Two additions:

1. Same-year match rates appear beside the headline rates in the receipt, the methods note and the release notes.
2. The release notes warn agency-level users about the Defense move ($147.1M).

Sections 1 to 8 describe the position before the build.

## 1. Summary

- **The export is good.** It has 442,736 rows, 10 columns and FY 1971–2024. The FY 2024 total matches NSF 26-320 within rounding.
- **Before FY 2024, only labels, agencies and UnitIDs changed.** Yearly totals are the same, except for $1K of rounding in FY 2023.
- **Your match rates reproduce exactly.** They fall because NCSES removed three UnitIDs from Nebraska.
- **Nebraska needs a decision.** HERD made the same merger in the same year, so the two records can be linked by name without inventing a UnitID.

## 2. The file

| Check | Expected | Found |
| --- | --- | --- |
| CSV SHA-256 | `fec1cba1…f4e98c` | Same |
| Rows, columns, years | 442,736, 10, FY 1971–2024 | Same |
| Repeated keys, blank or negative dollars | | None |
| New departments or categories | | None. One new agency: Census Bureau ($4.4M) |

- The folder holds only the zip, SHA-256 `3c178d2b4e80cf9a7ff4b9d83b33e6067fc72416d59c30559664e32a5de4175f` (91,861,112 bytes). The build reads the CSV, so I will extract it there and record both hashes, the download time (2026-12-22, 16:58 EST) and the query (all filters set to "all", current dollars).
- FY 2024 has 8,193 rows.
- The June 2026 export is not on this PC. The comparison below uses `fedsupport_obligations.parquet`, which holds all 434,547 of its rows.

## 3. FY 2024 against the published figure

| Academic institutions plus consortia | $K |
| --- | ---: |
| Export | 46,854,364 |
| Published, NSF 26-320, Table 12 | 46,854,308 |
| Difference | +56 |

FY 2023 differs by +47 or +48 in the same way, because the export rounds each row. The change from FY 2023 is −4.3%, as published. The export has 1,125 institutions with FY 2024 obligations, which is also NCSES's number.

**Imputation.** NCSES imputed FY 2024 data for three Defense offices and one Energy office. The agencies' totals did not agree with their lists of institutions. NCSES took each institution's share from the previous survey and applied it to institutions that had reported money before and $0 this time. The technical notes do not name the offices, and the export does not mark the rows. We can state this but not flag it.

**Missing agency.** The Library of Congress did not report. NCSES expects no effect, because it has never funded institutions in this survey.

Source: NCSES, technical notes for the FY 2024 survey, [ncses.nsf.gov/surveys/federal-support-survey/2024](https://ncses.nsf.gov/surveys/federal-support-survey/2024).

## 4. Changes before FY 2024

All changed rows are listed in [`fss_fy2024_prior_year_changes.csv`](fss_fy2024_prior_year_changes.csv): 180 old rows replaced by 176 new ones.

| Change | Years | Rows before | Rows now | $K |
| --- | --- | ---: | ---: | ---: |
| State label | 1977–2020 (41 years) | 101 | 101 | 57,147 |
| Moved between Defense agencies | 2021–2023 | 46 | 51 | 948,701 |
| Nebraska UnitIDs removed | 2023 | 33 | 24 | 230,961 |

- **State label.** "Trust Territory of the Pacific Islands" became "Northern Mariana Islands". This covers Northern Marianas College, College of Micronesia-FSM and one nonprofit. **Micronesia is an independent country, not part of the Marianas,** so the new label is wrong for its 13 rows (1977–1986). I would keep NCSES's label and say so.
- **Defense agencies.** Money moved from "Department of Defense, other" to the Air Force: $42.9M in FY 2021, $31.4M in FY 2022 and $72.8M in FY 2023. Fifteen institutions are affected. The largest are Johns Hopkins ($65.9M over three years), MITRE ($23.8M), Utah State ($22.8M) and MIT ($13.5M). Each institution's Defense total is the same within $1K. NCSES's notes do not mention this change.

## 5. Nebraska

NCSES says that from FY 2023 "U. Nebraska, Lincoln and Medical Center" combines Lincoln, the Medical Center and Central Administration, after a realignment on 22 June 2023. Our June export still split most of FY 2023 across the three old UnitIDs. The new one gives none.

| FY 2023, $K | June export | New export |
| --- | ---: | ---: |
| 181428 Medical Center | 97,342 | 0 |
| 181464 Lincoln | 58,966 | 0 |
| 181747 Central Administration | 56,977 | 0 |
| No UnitID | 24,877 | 238,161 |

FY 2024 has $203,337K, all with no UnitID.

**HERD did the same thing.** Its three Nebraska records end in FY 2022. Record 102130, "University of Nebraska, Lincoln and Medical Center", starts in FY 2023, also with no UnitID.

| $K | FY 2022, three records added | FY 2023 | FY 2024 |
| --- | ---: | ---: | ---: |
| Federal obligations | 219,787 | 238,161 | 203,337 |
| HERD R&D | 570,915 | 617,372 | 657,468 |

GSS still reports Lincoln (181464) and the Medical Center (181428) separately through 2025.

**The old match was not a real match.** Our published rate counts a UnitID if HERD used it in any year from 2010. So $213M of FY 2023 Nebraska money matched HERD records that ended in FY 2022. The stricter same-year rate is the same with either export: 76.4%, or 81.9% with the resolved UnitIDs.

### Options

| Option | Effect | View |
| --- | --- | --- |
| A. Leave it unmatched and say so | 78.0% → 83.6% (FY 2023) | Honest, but hides a match that is easy to verify |
| B. Restore the old UnitIDs | 78.5% → 84.0% | No. NCSES withdrew them, and FY 2024 has none to restore |
| C. Give the merged record 181464 | | No. It would treat three campuses as Lincoln |
| **D. Link the two merged records by name, with no UnitID** | Adds a third line: 84.1% (FY 2023), 84.2% (FY 2024) | **Recommended** |

**How D would work**

- A new file, `crosswalks/_shared/record_links_without_unitid.csv`, with one row: HERD 102130 to the federal name "U. Nebraska, Lincoln and Medical Center", FY 2023 onward, with a rationale.
- The UnitID stays blank everywhere. The headline rates stay at your figures, and the link is a separate line in the receipt.
- The build stops if either record gains a UnitID or the name disappears.
- The methods note warns that Lincoln, the Medical Center and Central Administration disappear as separate records after FY 2022. To compare across the merger, add the three. In the federal file, the Medical Center's rows are named "U. Nebraska, Omaha" through FY 2022, so use UnitID 181428.
- `fedsupport_institution_year.parquet` holds only rows with a UnitID. Nebraska's merged record is therefore missing from it from FY 2023, and users must take it from `fedsupport_obligations.parquet`.

## 6. Match rates

Share of federal dollars whose UnitID is in HERD.

| | June export | New export | Your figure |
| --- | ---: | ---: | ---: |
| FY 2023, native | 78.5% | 78.0% | 78.0% |
| FY 2023, with the 8 | 84.0% | 83.6% | 83.6% |
| FY 2024, native | | 78.0% | 78.0% |
| FY 2024, with the 8 | | 83.8% | 83.8% |

- Nebraska explains the whole FY 2023 fall: $213,285K.
- With the 8, FY 2024's unmatched 16.2% is 10.6% with no UnitID and 5.7% not in HERD (rounded).
- **Same-year rates for FY 2024:** 75.8%, or 81.6% with the 8.
- **Institutions, all years:** 1,034 of 2,682, 38.6%; with the 8, 38.9%. Three UnitIDs are new: Wingate, Johnson College and DeVry Chicago.
- **GSS graduate students:** 91.5% → 96.8% for 2025 (796,304 students). For 2024 it stays 91.8% → 97.0%.
- **UnitID coverage** is 89.8% in FY 2023 (was 90.2%) and 89.4% in FY 2024. The range in the v4.2.0 draft, 89.0–90.2% from FY 2016, still holds.

## 7. The 8 resolved UnitIDs in FY 2024

All 8 are still right, and each still carries federal money. None needs a new scope.

| Institution | UnitID | FY 2023 $K | FY 2024 $K | Same name, no UnitID, FY 2024 | Note |
| --- | ---: | ---: | ---: | ---: | --- |
| Johns Hopkins | 162928 | 1,335,944 | 1,321,958 | 1,005,150 | Unlabeled part grew by $217M |
| Ohio State | 204796 | 423,368 | 427,127 | 8,854 | Still 98% |
| Texas A&M | 228723 | 75,728 | 96,494 | 204,575 | 30% of College Station plus System Office, was 22% |
| Vanderbilt | 221999 | 172,722 | 225,348 | 591,695 | Unlabeled part grew by $132M |
| Cincinnati | 201885 | 123,659 | 150,546 | 0 | |
| Connecticut | 129020 | 155,448 | 127,316 | 0 | Second UnitID 243762 has $69,559K |
| Scripps Research | 435338 | 212,850 | 154,844 | 0 | |
| Oregon State | 209542 | 220,200 | 186,578 | 0 | |

The second UnitIDs for Johns Hopkins, Ohio State and Cincinnati have no FY 2024 rows. I will add the FY 2024 figures to the rationales.

## 8. What will change

**Data and code**

- `etl/_load_fedsupport.py`: source label and year count. The build will stop unless it finds FY 1971–2024 and 442,736 rows.
- `etl/build_fedsupport_obligations.py`: FY 2024 anchor. Both federal parquets are rebuilt. The `source` label changes in every row.
- `etl/build_fedsupport_identity_spine.py`: FY 2024 rates beside FY 2023, GSS year 2025, the Nebraska line. Federal names in the spine for Nebraska's three UnitIDs go back to separate names.
- `etl/build_fedsupport_coverage_receipt.py`: FY 2024 added. This also replaces the lines I edited by hand on 2026-12-22.
- A check script for sections 2 to 7, so the figures can be rerun.
- `data/raw/MANIFEST.md`, `data/harmonized/MANIFEST.md`: new hashes. The published table used as the anchor needs a file in `data/reference/fedsupport/`; see decision 5.

**Text with 78.5% or 84.0%**

| Place | Action |
| --- | --- |
| `.zenodo.json`, `CITATION.cff`, `docs/release_notes_v4.2.0.md` | Replace |
| `README.md` | Has no rate today. Update years |
| `CLAUDE.md` §4, two places | Replace. Diff shown first |
| `docs/methods_notes/fedsupport/discontinuities.md` | Replace, and add Nebraska, the Defense move, the label change and the imputation |
| `identity_spine_match_rate.md`, `coverage_discontinuity.md`, `anchor_reconciliation.md` | Regenerated |
| `docs/dataset_plan_post_herd_fy2025.md`, `docs/resolved_unitids_scope.md`, `seeds/overrides.md`, `herd_fy2025_update.md` | Dated records. Keep the figures and add one line pointing to the new rates |

**v4.2.0 draft**

- Federal S&E Support becomes FY 1971–2024, 54 years, in every file that gives the range.
- "The HERD and Federal S&E Support panels are unchanged" becomes HERD only.
- "FY 2024 is not included yet" is removed. The two federal parquets move to "Download again".
- New release-note section: FY 2024 total and change, imputation, Nebraska, and the Defense move.

## 9. Done when

- [x] FY 2024 is within $5,000K of the published total, and FY 1971–2023 totals are unchanged within $1K.
- [x] The rebuilt parquet differs from v4.1.0 before FY 2024 only in the rows listed in section 4 and the `source` label.
- [x] Both receipts are regenerated, and their figures match sections 5 to 7.
- [x] No file states 78.5% or 84.0% as the current rate.
- [x] HERD and GSS parquets are byte-identical to now.
- [x] Two builds are identical, and the text and hash checks pass.

All met on 2026-12-23. Rerun with `etl/spikes/fedsupport_fy2024_anchor_verify.py --previous <v4.1.0 parquet>`.

## 10. Decisions

1. **Nebraska.** *Recommended: option D.*
2. **Headline year.** Lead with FY 2024 (78.0% → 83.8%) or FY 2023? *Recommended: FY 2024, with FY 2023 beside it to explain the change.*
3. **Micronesia label.** *Recommended: keep NCSES's label and note the error.*
4. **Dated records.** Keep the old figures with a pointer, or replace them? *Recommended: keep. They record what was true when the decision was made.*
5. **Anchor file.** May I download NSF 26-320 Table 12 (`nsf26320-tab012.xlsx`, from ncses.nsf.gov) into `data/reference/fedsupport/`? I read it on the NCSES page, but the check needs a pinned copy. *Recommended: yes.*
