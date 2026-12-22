# Scope note: GSS Fall 2025 (package A)

- **Date:** 2026-12-22
- **Status:** approved by the Maintainer on 2026-12-22, with four changes (section 11). Built the same day.
- **Plan:** `docs/dataset_plan_post_herd_fy2025.md` §3 A
- **Branch:** `feat/gss-2025`, from `feat/resolved-unitids`

## 1. Recommendation

Go ahead. 2025 has the same layout as 2024, and a trial build matches every published total checked. No crosswalk mapping has to change.

The 2024 institution drop is fully explained, and it is not late data. NCSES removed 53 ineligible institutions, two more left for other reasons, and one institution dropped a second ID.

One code fix is required first: the converter would read the wrong workbook from the 2025 zip (section 4).

## 2. Raw files

All 54 zips, 1972–2025, downloaded from NCSES without being blocked. They are in `data/raw/gss/` (gitignored).

**All 53 earlier zips differ from the manifest, but the data did not change.** In October 2026 NCSES added the same four documents to every zip: a new user guide and its appendices.

| Test | Result |
| --- | --- |
| Zips whose hash differs from `data/raw/MANIFEST.md` | 53 of 53 (every year, 1972–2024) |
| Original zip recovered by removing the four added files, hash equal to the manifest | 52 of 53 |
| Exception | 2023 |

For 2023, removing the four files gives the right length but a different hash, because the zip was repackaged. Its data workbook gives an identical panel (section 3), so the values are the same. Its SAS file could not be checked against the original.

NCSES also publishes a `2017_old` bridge file. It is outside this package.

## 3. Baseline

The three panels were rebuilt through 2024 from the new downloads, in a scratch folder.

| Panel | SHA-256, rebuilt | Against v4.1.0 |
| --- | --- | --- |
| `gss_support` | `5f064091…` | Identical |
| `gss_race` | `44e3993e…` | Identical |
| `gss_pd_nfr` | `9b4b748b…` | Identical |

No earlier year was revised, so there are no differences to itemize.

## 4. 2025 compared with 2024

| Item | 2024 | 2025 | Change |
| --- | ---: | ---: | --- |
| Sheets | 3 | 3 | None |
| Columns (Race / Support / PD_NFR) | 293 / 365 / 191 | 293 / 365 / 191 | Same names, same order |
| Records | 13,251 | 13,394 | +143 |
| GSS field codes | 108 | 108 | Same codes |
| GSS institutions | 635 | 635 | 2 in, 2 out |
| Distinct UNITIDs (with the 999999 placeholder) | 653 | 653 | 2 in, 2 out |

- **New:** Merrimack College (166850) and Wentworth Institute of Technology (168227).
- **Gone:** Salus University (214564), merged into Drexel University, and University of Portland (209825), newly ineligible. NCSES Table A-11 lists the same four.
- **No school changed its UNITID.**

**Not covered by the crosswalks:**

- **Columns:** nothing. The only unmapped columns are the 23 identifier columns, as in 2024. The column maps need `last_year` moved from 2024 to 2025.
- **Field codes:** all 108 are in `field_code_map.csv`, but 17 have no name. They are codes with postdocs and researchers only, and hold 22.9% of 2025 postdocs. This is not new in 2025. Package C fixes it.

**The converter must be fixed.** `etl/acquire_gss.py` opens the first `.xlsx` in each zip. In the 2025 zip that is a user-guide appendix. The converter would find none of the three sheets, print "MISSING — skipped" and carry on, leaving 2025 out with no error. It should select `gssYYYY_Code.xlsx` by name and stop if a sheet is missing.

## 5. Anchors

Counts are full-time plus part-time. First-year full-time students are already in the full-time count and must not be added.

| Published total | 2024 | 2025 | Trial build |
| --- | ---: | ---: | --- |
| Graduate students | 818,078 | 796,304 | Match |
| Full-time | 596,638 | 573,138 | Match |
| Part-time | 221,440 | 223,166 | Match |
| Master's | 505,930 | 481,206 | Match |
| Doctoral | 312,148 | 315,098 | Match |
| Postdocs | 69,877 | 68,324 | Match |
| Nonfaculty researchers | 35,142 | 36,021 | Match |
| Full-time students with federal support | 83,962 | 79,472 | Match |
| Postdocs with federal support | not compared | 31,736 | Match |

Source: NSF 27-303, Tables 1-1, 1-9, 1-11 and 3-2.

- **Earlier years:** graduate students, full-time, part-time, first-year full-time and federal support match for every published year from 1975. Postdocs and nonfaculty researchers match from 1979.
- **Record counts:** institutions, schools and records match the NCSES user guide in all 54 years. The build should use that table as its guard against truncated files.
- **Duplicates:** none at the declared grain in 2024 or 2025.

**Expected size after the build**

| Panel | Rows now | 2025 rows | Rows after |
| --- | ---: | ---: | ---: |
| `gss_race` | 12,661,021 | 808,236 | 13,469,257 |
| `gss_support` | 10,847,111 | 616,246 | 11,463,357 |
| `gss_pd_nfr` | 4,130,678 | 225,036 | 4,355,714 |

## 6. The 2024 institution drop

### The two counts reconcile

NCSES counts GSS institutions, and our panel counts UNITIDs. The 2024 zip includes NCSES's list of the removed institutions (`gss2023adjusted_institutions.xlsx`), so the match is exact.

| UNITIDs in 2023 but not 2024 | Count | 2023 graduate students |
| --- | ---: | ---: |
| Removed by the eligibility review | 53 | 6,909 |
| Slippery Rock University, found ineligible during collection | 1 | 106 |
| Eastern Virginia Medical School, merged into Old Dominion University | 1 | 327 |
| Rensselaer Polytechnic Institute, second UNITID (129428) no longer reported | 1 | 40 |
| **Total** | **56** | **7,382** |

Both totals equal the plan's. The 6,909 equals the figure NCSES published in NSF 25-346.

NCSES's own count also closes: 687 − 53 − 1 − 1 + 3 new = 635. The new institutions are Dine College, Union University, and Inter American University of Puerto Rico, Barranquitas.

**One trap:** University of Maryland changed its GSS institution ID in 2024 (726 to 3025) with the same UNITIDs. By institution ID it looks like an exit and an entry. By UNITID it continues.

### Short decomposition, 2023 to 2024

| Component | Graduate students |
| --- | ---: |
| 2023 total | 818,095 |
| Removed by the eligibility review | −6,909 |
| Other exits (Slippery Rock, Eastern Virginia) | −433 |
| New institutions | +15 |
| Growth at continuing institutions | +7,310 |
| **2024 total** | **818,078** |

The flat total (−17) hides growth of 0.9% at continuing institutions. Some of Eastern Virginia's students may now be counted under Old Dominion, inside the growth line. For master's students the review removed 6,587.

### Are the removed institutions in the 2024 file?

No. NCSES says the 2024 files "include" them, but that means a separate list with a flag. None has a row in the 2024 data, so our build drops nothing. In that list, `f_2023adj = 0` means **removed** and 1 means kept, which is easy to read backwards.

### Draft replacement for the methods note

Replaces the paragraph in `docs/methods_notes/gss/reconstructive_harmonization_gss.md` §1 that begins "(The smaller FY2024 dip":

> **2024 is a small, named frame change, not late data.** Before the 2024 survey, NCSES reviewed 198 institutions with six or fewer units and removed 53 that no longer offered research-based programs (NSF 25-346). They held 6,909 graduate students in 2023, or 0.8% of the total. Two more institutions left for other reasons. Total enrollment looks flat from 2023 to 2024 (818,095 to 818,078), but at continuing institutions it grew by about 7,300, or 0.9%. To compare the two years, leave the 53 out of 2023; NCSES lists them in the 2024 public use file. Earlier versions of this note called 2024 a "still-collecting cycle" with preliminary coverage. That was wrong.

The same mistake is printed on a figure, `gss_frame_instability.png`: "FY2024: latest cycle, still collecting". Its label becomes "2024: 53 ineligible institutions removed".

## 7. Should package C follow directly?

**Yes, right after A and before v4.2.0.** The current field-code tables are already downloaded, and C changes only names, so it is easier to check once the 2025 counts are fixed.

What a first look shows:

- Table A-6 covers 103 of the 108 active codes and names all 17 that have none today.
- It agrees with 83 of the 86 names it can be compared with, apart from case and punctuation. Two differences are singular against plural. The third is code 416, which NCSES has renamed: it is now "Super Intelligence, informatics, and computer and information science topics". The footnote to the `gss_code` list in the 2025 user guide says it was collected as "artificial intelligence, informatics, and computer and information science topics". Package C uses the current name and records the earlier one.
- Five active health codes (718, 719, 720, 722, 724) are not in Table A-6, but the field list in the 2025 user guide names all five. It gives 719 as "Nursing Science", which agrees with our map. For 722 it has "Health-Related, not elsewhere classified", where ours is "Other health nec".
- Of 23 older codes with no name, Table A-6 names 10. The other 13 need the 2017 and 2020 technical tables, which are a separate small download.

Keep C as its own commits and scope note. A should not wait for it.

## 8. Files that would change

| File | Change |
| --- | --- |
| `etl/acquire_gss.py` | Select the workbook by name; stop on a missing sheet |
| `etl/build_gss_{race,support,pd_nfr}.py` | Year range text; record-count and duplicate checks |
| `crosswalks/gss/{race,support,pd_nfr}_column_map.csv` | `last_year` 2024 → 2025, through their generators |
| `data/harmonized/gss_{race,support,pd_nfr}.parquet` | 2025 added; rows through 2024 unchanged |
| `data/harmonized/MANIFEST.md` | New hashes and row counts |
| `data/raw/MANIFEST.md` | New zip hashes for all 54 years, with the reason and the old hashes kept |
| `data/reference/gss/` and its MANIFEST | NSF 27-303 anchor tables, the user guide and the removed-institution list |
| `etl/spikes/gss/gss_2025_anchor_verify.py` | New: the anchor checks in section 5 |
| `validation/reports/gss/gss_2025_update.md` | New: receipt |
| `validation/reports/gss/gss_boundary_2024_decomposition.md` | New: section 6 |
| `docs/methods_notes/gss/reconstructive_harmonization_gss.md` | 2024 paragraph, year ranges, row counts |
| `etl/spikes/gss/gss_methods_figures.py` and its figures | 2025 added; label corrected |

**Not changed here:** HERD and Federal S&E Support parquets, `field_code_map.csv`, `CLAUDE.md`, and release metadata (once, for v4.2.0).

## 9. Checks before it is done

- [x] All anchors in section 5 match, from the committed script.
- [x] Rows through 2024 are identical to v4.1.0 in all three panels.
- [x] Record counts match the user guide for all 54 years.
- [x] No duplicate rows at the declared grain.
- [x] The converter stops when given a zip with a missing sheet.
- [x] Two builds are byte-identical, and text files pass the validity gate.
- [x] No text or figure still says "still collecting".

## 10. Decisions for the Maintainer

1. **Build** 2025 as described?
2. **Manifest:** pin the new zips, and keep the old hashes with a note on how they were recovered? *Recommended,* because NCSES no longer serves the old zips.
3. **2024 text:** approve the replacement paragraph in section 6?
4. **HERD match rate:** the receipt uses GSS 2024 (91.8% → 97.0%). With 2025 it would be 91.5% → 96.8%. Keep 2024 for now and move to 2025 when the receipt is rerun after package B? *Recommended.*
5. **Package C:** start its scope note directly after A?

## 11. Changes at sign-off

1. **Code 416** is a rename by NCSES, not an error. Section 7 is corrected.
2. **"198 institutions"** is now cited. It comes from NSF 25-346. The guide in the 2024 zip confirms the 53 and the "six or fewer" rule, but not the 198.
3. **The removed-institution flag** is documented here, in the reference manifest, in the methods note and in the 2024 report.
4. **Package C** also uses the field list in the 2025 user guide.

One thing found during the build: the 1978 file has no postdoc or researcher counts, so `gss_pd_nfr` has no 1978 rows. This was already true in v4.1.0. The build now treats 1978 as a named exception.
