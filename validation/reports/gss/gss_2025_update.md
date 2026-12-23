# GSS Fall 2025 update — validation report

Date: 2026-12-22. Scope: `gss_race.parquet`, `gss_support.parquet`, `gss_pd_nfr.parquet`.

## Result

2025 is added, and all 386 published figures compared match. Rows through 2024 are identical to v4.1.0.

| Check (`etl/spikes/gss/gss_2025_anchor_verify.py`) | Figures | Match |
| --- | ---: | ---: |
| Graduate students, 1975–2025 (Table 1-1) | 51 | 51 |
| Full-time and part-time, 1975–2025 (Table 1-9) | 102 | 102 |
| First-time full-time, 1975–2025 (Table 1-10) | 51 | 51 |
| Federal support, full-time, 1975–2025 (Table 1-11) | 51 | 51 |
| Postdocs and nonfaculty researchers, 1979–2025 (Table 1-1) | 94 | 94 |
| Master's and doctoral, 2017–2025 (Table 1-1) | 18 | 18 |
| Postdocs by source and by federal agency, 2025 (Tables 3-2, 3-4) | 9 | 9 |
| 2023 → 2024 institution change | 10 | 10 |

Tables are from NSF 27-303. Graduate students are full-time plus part-time. First-time full-time students are already inside the full-time count.

## What 2025 adds

| Measure | 2024 | 2025 | Change |
| --- | ---: | ---: | ---: |
| Graduate students | 818,078 | 796,304 | −2.7% |
| Master's | 505,930 | 481,206 | −4.9% |
| Doctoral | 312,148 | 315,098 | +0.9% |
| Postdocs | 69,877 | 68,324 | −2.2% |
| Nonfaculty researchers | 35,142 | 36,021 | +2.5% |

| Panel | Rows before | 2025 rows | Rows now |
| --- | ---: | ---: | ---: |
| `gss_race` | 12,661,021 | 808,236 | 13,469,257 |
| `gss_support` | 10,847,111 | 616,246 | 11,463,357 |
| `gss_pd_nfr` | 4,130,678 | 225,036 | 4,355,714 |

- **No instrument change.** Sheets, columns and the 108 field codes are the same as in 2024. The crosswalks changed only in `last_year`.
- **Institutions:** 635 in both years. Merrimack College and Wentworth Institute of Technology joined. Salus University merged into Drexel University, and University of Portland became ineligible.

## Source files

NCSES added user guides to every zip in October 2026, so all 53 earlier hashes changed. The data did not. The evidence and the earlier hashes are in `data/raw/MANIFEST.md`.

## New build checks

- **Workbook by name.** The converter used to open the first `.xlsx` in each zip. In the 2025 zip that is a user-guide appendix, and the year would have been skipped with no error.
- **Record counts.** Institutions, schools and records must equal the NCSES counts for each of the 54 years.
- **Years and duplicates.** Each panel must hold every year, with no repeated key at its grain. `gss_pd_nfr` has one named exception, 1978, because the source file has no postdoc or researcher counts that year.

The converter was tested on zips with no data workbook, a missing sheet and a wrong record count. It stopped each time.

## Related

- The 2024 institution drop: `gss_boundary_2024_decomposition.md`.
- Not updated: the HERD match rate for GSS still uses 2024. It moves to 2025 when the receipt is rerun after the Federal S&E Support update.
- Field names are unchanged. 17 active codes, used only for postdocs and researchers, still have none.
