# HERD FY 2025 update — validation report

Date: 2026-12-22. Scope: `herd_panel.parquet`, `herd_panel_attributes.parquet`, `herd_personnel.parquet`.

## Result

FY 2025 is added, and every one of 205 published cells checked against NSF 27-308 matches the rebuilt panels (FTE sums to the published whole number).

| Check (`etl/spikes/herd_fy2025_anchor_verify.py`) | Cells | Match |
|---|---:|---:|
| Table 12, standard-form total R&D, FY 2010–2025 | 16 | 16 |
| Table 2, all-institution total R&D, FY 2010–2025 | 16 | 16 |
| Table 10, FY 2025 R&D by field (federal / nonfederal / all) | 141 | 141 |
| Table 26, personnel by function (headcount, FTE), FY 2022–2025 | 32 | 32 |

The FY 2024 Table Builder grid (`panel_anchor_verify.py`) still passes 58/58. Two independent builds are byte-identical.

## What FY 2025 adds

- 54,986 panel rows for 934 institutions (694 standard form, 240 short form); 2,106 rows are imputed. The full panel has 1,473,461 rows.
- Standard-form R&D of $124.27B, against $117.50B in FY 2024 (+5.8%). Federal: $67.36B (+4.2%). Nonfederal: $56.91B (+7.6%).
- No instrument change. Columns, question labels, row labels and column labels are the same as in FY 2024, and the FY 2025 Guide reports no major questionnaire changes, so no crosswalk mapping changed (only year ranges).

## Prior years changed too

NCSES reissued the FY 2010–2024 files with this release, and the panel now uses them. FY 1975–2011 values are unchanged. Totals below include standard and short forms, in $K.

| FY | Rows before | Rows now | Rows dropped | Rows added | Values changed | Total before | Total now | Change |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2010 | 47,025 | 47,025 | 0 | 0 | 0 | 61,286,610 | 61,286,610 | +0 |
| 2011 | 53,201 | 53,201 | 0 | 0 | 0 | 65,274,393 | 65,274,393 | +0 |
| 2012 | 46,647 | 46,591 | 60 | 4 | 42 | 65,872,505 | 65,873,562 | +1,057 |
| 2013 | 46,116 | 46,059 | 61 | 4 | 40 | 67,109,094 | 67,110,175 | +1,081 |
| 2014 | 46,218 | 46,213 | 5 | 0 | 18 | 67,314,545 | 67,314,545 | +0 |
| 2015 | 46,753 | 46,707 | 52 | 6 | 49 | 68,664,244 | 68,665,268 | +1,024 |
| 2016 | 47,311 | 47,307 | 4 | 0 | 5 | 71,881,043 | 71,881,043 | +0 |
| 2017 | 48,957 | 48,898 | 64 | 5 | 46 | 75,293,270 | 75,294,368 | +1,098 |
| 2018 | 48,952 | 48,895 | 62 | 5 | 44 | 79,176,358 | 79,177,412 | +1,054 |
| 2019 | 49,596 | 49,592 | 4 | 0 | 5 | 83,646,838 | 83,646,838 | +0 |
| 2020 | 50,395 | 50,410 | 19 | 34 | 114 | 86,445,081 | 86,447,512 | +2,431 |
| 2021 | 50,185 | 50,194 | 40 | 49 | 218 | 89,840,673 | 89,845,938 | +5,265 |
| 2022 | 50,724 | 50,697 | 125 | 98 | 278 | 97,836,106 | 97,850,870 | +14,764 |
| 2023 | 52,735 | 52,673 | 299 | 237 | 702 | 108,842,723 | 108,864,380 | +21,657 |
| 2024 | 53,942 | 53,982 | 118 | 158 | 525 | 117,718,608 | 117,666,032 | -52,576 |

The Guide describes retro-imputation: when an institution reports again, NCSES recomputes the values it had imputed for earlier years. That accounts for revisions of this kind, though NCSES does not itemize them. Largest FY 2024 institution revisions ($K):

| Institution | Before | Now |
|---|---:|---:|
| University of Arkansas for Medical Sciences | 226,842 | 163,509 |
| Northern Illinois University | 34,467 | 74,288 |
| Uniformed Services University of the Health Sciences | 569,050 | 531,763 |
| University of the Pacific | 2,362 | 9,769 |
| Meharry Medical College | 23,691 | 20,195 |

Two smaller effects of the reissue: the nine FY 2020 `unspecified_zero` rows (institution 003446) are now `imputed`, leaving none in the panel; and a duplicate question label was merged, so era-B years show one fewer distinct question (see `docs/methods_notes/herd_profile.md`).

NCSES also renamed the FY 2010–2015 CSVs inside the zips (`herd_2014.csv` is now `herd2014.csv`). The `source_file` column now records the actual file name in every row. In the attribute table this also corrects FY 2016–2024 rows without medical-school or clinical-trial answers, which previously named a file that does not exist.

## FY 2020: defective NCSES file

The CSV in the reissued FY 2020 standard-form zip stops after 15 institutions (6,387 of 242,141 rows). Built as-is, the previous pipeline raised no error and reported FY 2020 R&D of $2.3B instead of $86.3B. FY 2020 is therefore read from the SAS file in the same zip (`etl/acquire_herd_2020_repair.py`). The truncated CSV is an exact prefix of that file, and the resulting FY 2020 totals match Tables 2 and 12 exactly. The loader now fails on any era-B standard-form file with fewer than 500 institutions.

Retire the repair when NCSES posts a complete FY 2020 CSV.

## Downstream

`crosswalks/_shared/institution_identity.csv` and its receipt were rebuilt from the new panel: FY 2023 dollar match 78.5% (was 78.4%), institution match 38.6% (was 38.2%).

*Later rates: NCSES's FY 2024 release lowered the FY 2023 figures. Current rates are in `validation/reports/fedsupport/identity_spine_match_rate.md`.*

The methods note was updated to FY 2025 after the v4.1.0 release. Its 2008–2011 boundary decomposition was rerun from the current files and every dollar figure and residual is unchanged; the FY 2010 and FY 2011 institution counts were corrected (737 to 744, 896 to 912).
