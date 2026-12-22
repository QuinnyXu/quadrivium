# GSS 1984–87: master's institutions were sampled

Date: 2026-12-22. Replaces the report of 2026-06-02. Checked by `etl/spikes/gss/gss_2025_anchor_verify.py`.

> **Correction.** The earlier version, in v4.0.0 through v4.1.0, called 1984–87 a "frame contraction": about 190 institutions leaving and returning. That was wrong. It also read NCSES's estimates for unsampled institutions as growth at continuing ones, and gave +26,724 (+6.8%) for 1983 to 1984. The correct figure is +3,802 (+1.0%). In the panels, 10,291 estimated rows were marked `reported`; they are now `estimated`. No value changed.

## What NCSES did

> "1984–87: Data on master's-granting institutions were collected on a sample basis. Enrollment data for this period have been adjusted to account for the sampling and reflect estimated universe totals."
> — NSF 13-331, Technical Notes. NSF 10-307 has the same text.

> "The survey design was changed to stratified random sample with certainty stratum that included all doctorate-granting institutions; all master's-granting, historically black colleges and universities; and all land-grant institutions. The remaining master's-granting institutions were divided into two sample strata, based on enrollment size."
> — NSF 13-331, Technical Notes

> "The scope of the survey remained the same until 1984, when NSF converted from a full population survey of 618 graduate institutions to a sample survey of 401 institutions. […] Data for departments for schools not sampled for 1984-1987 were imputed based on data received from departments in the preceding and following survey years. The survey returned to a full population survey in 1988."
> — Guide to the 2001 public use files, staged as `data/reference/gss/gss_2001_public_use_guide.htm`

## The estimated rows

| Year | Public | Private | Both | Share of all graduate students |
| --- | ---: | ---: | ---: | ---: |
| 1984 | 14,931 | 8,560 | 23,491 | 6.0% |
| 1985 | 15,205 | 8,492 | 23,697 | 5.9% |
| 1986 | 15,479 | 8,424 | 23,903 | 5.8% |
| 1987 | 15,753 | 8,356 | 24,109 | 5.7% |

They appear under two names that are not institutions, "Unsampled Public Masters" and "Unsampled Private Masters", with UNITID 999999 and no state.

| Panel | 1984 | 1985 | 1986 | 1987 | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| `gss_race` | 1,076 | 1,087 | 1,081 | 1,082 | 4,326 |
| `gss_support` | 1,371 | 1,410 | 1,409 | 1,401 | 5,591 |
| `gss_pd_nfr` | 93 | 98 | 92 | 91 | 374 |
| **All** | **2,540** | **2,595** | **2,582** | **2,574** | **10,291** |

## Decomposition

Counted by GSS institution, with the estimated rows separate.

| 1983 → 1984 | Institutions | Graduate students |
| --- | ---: | ---: |
| 1983 total | | 390,432 |
| Growth at institutions surveyed in both years | 409 | +3,802 |
| Not surveyed in 1984 | 200 | −23,201 |
| New | 1 | +146 |
| NCSES estimate for institutions not sampled | | +23,491 |
| **1984 total** | | **394,670** |

| 1987 → 1988 | Institutions | Graduate students |
| --- | ---: | ---: |
| 1987 total | | 421,497 |
| Growth at institutions surveyed in both years | 411 | +1,889 |
| Back in the survey, or new | 195 | +25,519 |
| Left | 3 | −273 |
| Estimate no longer needed | | −24,109 |
| **1988 total** | | **424,523** |

- The estimate (+23,491) almost exactly replaces the institutions not surveyed (−23,201). The national total is continuous because NCSES made it so.
- 183 of the 200 institutions missing in 1984 are back in 1988.
- 174 of the 200 are coded as master's-granting. The other 26 are coded as doctorate-granting because NCSES overwrote that field with 2006 values.

## Institution counts and match rates

**Institutions**

| | 1983 | 1984 | 1985 | 1986 | 1987 | 1988 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSS institutions, as NCSES counts them | 609 | 412 | 412 | 412 | 416 | 606 |
| Without the two estimated rows | 609 | **410** | **410** | **410** | **414** | 606 |
| Distinct UNITIDs with graduate students, with or without | 599 | 408 | 407 | 409 | 410 | 599 |

**Match rates, by graduate headcount**

| | 1983 | 1984 | 1985 | 1986 | 1987 | 1988 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| To the identity spine, with | 98.7% | 93.0% | 92.8% | 93.0% | 93.0% | 98.5% |
| To the identity spine, **without** | 98.7% | **98.9%** | **98.6%** | **98.7%** | **98.7%** | 98.5% |
| To HERD UNITIDs, with | 94.9% | 89.5% | 89.7% | 89.9% | 89.7% | 94.6% |
| To HERD UNITIDs, **without** | 94.9% | **95.2%** | **95.3%** | **95.4%** | **95.2%** | 94.6% |

HERD carries UNITIDs only from 2010, so the HERD rows ask whether an institution appears there in any later year.

## How to use these years

| Work | Rule |
| --- | --- |
| National totals and trends, by field, sex or support | Keep them. Totals are about 6% too low without them |
| Anything by institution: rankings, averages, counts, institution trends | Remove them: `quality_flag <> 'estimated'` |
| Totals by state | They have no state. State totals for 1984–87 are too low for master's programs and should not be compared with other years |
| Following institutions through 1984–87 | A missing institution was usually not sampled. Treat it as missing, not as zero |
| Joins to HERD and Federal S&E Support | Remove them first |

## Limits

- The estimates cannot be assigned to institutions or states.
- NCSES says it imputed them from the years before and after, so they carry no independent information about 1984–87.
