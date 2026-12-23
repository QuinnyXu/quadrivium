# GSS 2023 → 2024: the eligibility review

Date: 2026-12-22. Checked by `etl/spikes/gss/gss_2025_anchor_verify.py`.

## Result

Total graduate enrollment barely moved from 2023 to 2024 (−17). Underneath, NCSES removed 53 institutions with 6,909 students, and continuing institutions grew by 7,310.

| Component | Graduate students |
| --- | ---: |
| 2023 total | 818,095 |
| Removed by the eligibility review (53) | −6,909 |
| Other exits (2) | −433 |
| New institutions (3) | +15 |
| Growth at continuing institutions | +7,310 |
| **2024 total** | **818,078** |

Counts are full-time plus part-time. Growth at continuing institutions is 0.9%. For master's students, the review removed 6,587.

This is a frame change with a published cause. It is not late or partial data, as an earlier version of the methods note said.

## What NCSES did

Before the 2024 survey, NCSES reviewed the 198 institutions in the 2023 GSS with six or fewer organizational units. It found that 53 no longer offered research-based master's or doctoral programs in the surveyed fields, and removed them. Source: [NSF 25-346](https://ncses.nsf.gov/pubs/nsf25346), which reports the same 6,909 graduate students.

## Why the panel loses 56 UNITIDs and not 53

NCSES counts GSS institutions. The panel counts UNITIDs.

| UNITIDs in 2023 but not 2024 | Count | 2023 graduate students |
| --- | ---: | ---: |
| Removed by the review | 53 | 6,909 |
| Slippery Rock University (216038), found ineligible during data collection | 1 | 106 |
| Eastern Virginia Medical School (231970), merged into Old Dominion University | 1 | 327 |
| Rensselaer Polytechnic Institute, second UNITID (129428); the institution continues | 1 | 40 |
| **Total** | **56** | **7,382** |

NCSES's count closes too: 687 − 53 − 1 − 1 + 3 = 635. The new institutions are Dine College, Union University, and Inter American University of Puerto Rico, Barranquitas. NCSES lists these changes in Table A-11 of the 2024 technical tables (NSF 26-307).

## Using the list of removed institutions

NCSES ships the list inside the 2024 zip. It is staged at `data/reference/gss/gss2023adjusted_institutions.xlsx`.

- **`f_2023adj = 0` means removed. 1 means kept.** This is easy to read backwards. There are 53 zeros and 634 ones.
- The list uses the GSS `institution_id`, not UNITID. The panel does not carry `institution_id`, so join through the 2023 source file.
- The removed institutions have no rows in the 2024 data. NCSES says the 2024 files "include" them, which refers to this list.

## Limits

- Some Eastern Virginia students may now be counted under Old Dominion, inside the growth line.
- University of Maryland changed its GSS institution ID in 2024 (726 to 3025) and kept its UNITIDs. By institution ID it looks like an exit and an entry. It is treated here as continuing.
