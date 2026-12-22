# Scope note: GSS 1984–87 was a sample, not a frame contraction

- **Date:** 2026-12-22
- **Status:** approved by the Maintainer on 2026-12-22, with two additions (section 12). Built the same day.
- **Must ship in v4.2.0.** The wrong explanation is in v4.0.0 through v4.1.0.
- **Follows:** package C (commit `ad90a93`), on `feat/gss-2025`

## 1. Recommendation

Correct the explanation, mark the estimated rows, and leave every value as it is.

About 190 institutions did not leave the survey in 1984 and return in 1988. NCSES **sampled** master's institutions in those years and estimated the rest. The estimates are in our panel as two rows of institutions that do not exist, "Unsampled Public Masters" and "Unsampled Private Masters", marked `reported`.

Our 1984 report read those estimates as growth at continuing institutions. It gives +26,724 (+6.8%). The real figure is **+3,802 (+1.0%)**.

## 2. What NCSES says

> "1984–87: Data on master's-granting institutions were collected on a sample basis. Enrollment data for this period have been adjusted to account for the sampling and reflect estimated universe totals."
> — NSF 13-331, Technical Notes. NSF 10-307 has the same text.

> "The survey design was changed to stratified random sample with certainty stratum that included all doctorate-granting institutions; all master's-granting, historically black colleges and universities; and all land-grant institutions. The remaining master's-granting institutions were divided into two sample strata, based on enrollment size."
> — NSF 13-331, Technical Notes

> "The scope of the survey remained the same until 1984, when NSF converted from a full population survey of 618 graduate institutions to a sample survey of 401 institutions. […] Data for departments for schools not sampled for 1984-1987 were imputed based on data received from departments in the preceding and following survey years. The survey returned to a full population survey in 1988."
> — Guide to the 2001 public use files, staged as `data/reference/gss/gss_2001_public_use_guide.htm`

## 3. What the estimated rows are

| Year | Public | Private | Both | Share of all graduate students |
| --- | ---: | ---: | ---: | ---: |
| 1984 | 14,931 | 8,560 | 23,491 | 6.0% |
| 1985 | 15,205 | 8,492 | 23,697 | 5.9% |
| 1986 | 15,479 | 8,424 | 23,903 | 5.8% |
| 1987 | 15,753 | 8,356 | 24,109 | 5.7% |

- They also carry 499 to 517 federally supported students and 24 to 30 postdocs a year.
- They have no state. About 6% of students in these years therefore drop out of any total by state.
- Their UNITID is the 999999 placeholder, shared with 11 real institutions.

**Rows affected**

| Panel | 1984 | 1985 | 1986 | 1987 | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| `gss_race` | 1,076 | 1,087 | 1,081 | 1,082 | 4,326 |
| `gss_support` | 1,371 | 1,410 | 1,409 | 1,401 | 5,591 |
| `gss_pd_nfr` | 93 | 98 | 92 | 91 | 374 |
| **All** | **2,540** | **2,595** | **2,582** | **2,574** | **10,291** |

All 10,291 rows have the institution names above and `quality_flag = 'reported'`.

## 4. The corrected decomposition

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
- The old report explained −22,157 at "continuing" institutions in 1988 as reallocation between reporting units. It was the estimated rows disappearing.

This also explains part of the 1988 jump in psychology code 801 (package C). About 6,200 of these estimated students were in it.

## 5. Institution counts and match rates

**Institutions**

| | 1983 | 1984 | 1985 | 1986 | 1987 | 1988 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GSS institutions, as NCSES counts them | 609 | 412 | 412 | 412 | 416 | 606 |
| Without the two estimated rows | 609 | **410** | **410** | **410** | **414** | 606 |
| Distinct UNITIDs with graduate students, with or without | 599 | 408 | 407 | 409 | 410 | 599 |

The UNITID count does not change when the rows are removed, because real institutions use the same placeholder. That is why the problem was easy to miss.

**Match rates, by graduate headcount**

| | 1983 | 1984 | 1985 | 1986 | 1987 | 1988 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| To the identity spine, with | 98.7% | 93.0% | 92.8% | 93.0% | 93.0% | 98.5% |
| To the identity spine, **without** | 98.7% | **98.9%** | **98.6%** | **98.7%** | **98.7%** | 98.5% |
| To HERD UNITIDs, with | 94.9% | 89.5% | 89.7% | 89.9% | 89.7% | 94.6% |
| To HERD UNITIDs, **without** | 94.9% | **95.2%** | **95.3%** | **95.4%** | **95.2%** | 94.6% |

- The dip to 93% that the gate report noticed is entirely these rows. It was put down to "a few large institutions".
- The match by number of institutions is the same either way: about 97.3% for the spine and 90.4–90.7% for HERD.
- HERD carries UNITIDs only from 2010, so this row asks whether an institution appears in HERD in any later year. It includes the 8 resolved IDs.

## 6. Other rows that are not what they seem

Every year and all three panels were scanned by name, ID and flag.

**Estimated, not an institution: 2 rows of names.** The two above are the only ones. No other name suggests an estimate, total or unknown.

**Real institutions with no ID: 32.** They use UNITID 999999 because they are not in NCSES's IPEDS reference year. Most have closed or merged. They are **not** estimates and keep `reported`.

| Institution | Years | Average students a year |
| --- | --- | ---: |
| National Technological University | 1990–2004 | 691 |
| US International University | 1972–2000 | 590 |
| California School of Professional Psychology, Los Angeles | 1976–2001 | 424 |
| West Virginia Graduate College | 1975–1996 | 384 |
| Atlanta University | 1972–1988 | 350 |
| California School of Professional Psychology, Alameda | 1976–2001 | 349 |
| Scripps Research Institute | 2014–2025 | 294 |
| University of Colorado (one school only) | 1976–1989 | 291 |
| California School of Professional Psychology, Fresno | 1975–2001 | 248 |
| George Williams College | 1975–1983 | 189 |
| George Peabody College for Teachers | 1972–1978 | 120 |
| Lone Mountain College | 1975–1978 | 102 |
| Woods Hole Oceanographic Institution (has an ID from 2009) | 1972–2008 | 102 |

The other 19 average under 100 students: Boston State College; California University of Science and Medicine (has an ID from 2022); Cedars-Sinai Medical Center; Elmezzi Graduate School of Molecular Medicine (has an ID from 2015); Heed University; Immaculate Heart College; Institute of Paper Science and Technology; Institute of Textile Technology; Instituto International de las Americas; Marycrest International University; Medical College of Pennsylvania; Midwest College of Engineering; New England Institute; Northrop University; Phillips University; Rosemead Graduate School of Psychology; Texas Tech University (one school, 2016); University of Tennessee at Nashville; and Van Andel (under two names).

Together they hold at most 3,848 students in any year (1980).

**One placeholder, many institutions.** Counting distinct UNITIDs treats all of these as one. In 1982, 14 real institutions count as one. In the panels, `gss_school_id` tells them apart, but there is no institution-level ID. See decision 2.

**Real institutions with estimated values: 1978.** NCSES did not survey master's institutions in 1978. Its published figures for them "are estimates based on 1977 and 1979 data". These sit in the rows of real institutions. Of 224 institutions coded as master's-granting with data in all three years, 220 have a 1978 value equal to the average of 1977 and 1979, within 1%. The source does not mark them, and the degree field was later overwritten, so they cannot be flagged row by row with certainty. Proposal: say so in the note, and do not flag them.

**What `reported` means in GSS.** NCSES also imputes missing answers every year, and the public files do not mark which. In the GSS panels `reported` therefore means "as published by NCSES". The note should say this.

## 7. Proposed changes

**Flag.** Set `quality_flag = 'estimated'` on the 10,291 rows, in the three builders, by exact institution name and year. `estimated` is already an allowed value. NCSES uses both "imputed" and "estimated" for these figures. `estimated` fits better, because `imputed` in this database means a missing answer filled in for a real institution.

The build stops if the two names appear outside 1984–87, or if the row count is not 10,291.

**Values stay the same.** The published national totals include these rows, and all 2,143 published figures must still match.

**How to use the rows**

| Work | Rule |
| --- | --- |
| National totals and trends, by field, sex or support | Keep them. Totals are about 6% too low without them |
| Anything by institution: rankings, averages, counts, institution trends | Remove them: `quality_flag <> 'estimated'` |
| Totals by state | They have no state. State totals for 1984–87 are too low for master's programs and should not be compared with other years |
| Following institutions through 1984–87 | A missing institution was usually not sampled. Treat it as missing, not as zero |
| Joins to HERD and Federal S&E Support | Remove them first |

## 8. Every place that needs correcting

| File | What it says now | Change |
| --- | --- | --- |
| `validation/reports/gss/gss_boundary_1984_decomposition.md` | Whole report: "frame contraction", +26,724, "reallocation" | Rewritten with sections 2–5. A note at the top says what was wrong |
| `docs/methods_notes/gss/reconstructive_harmonization_gss.md` §1 | Institution count "collapses by ~190", "snaps back" | Says the survey was sampled |
| Same, §3 | "a frame contraction that masks real growth"; +26,724; "reduced-coverage window"; "reporting-unit reallocation" | Corrected. The usage rules in section 7 are added |
| Same, §6 | Nothing on what `reported` means, or on 1978 | Both added |
| `gss_frame_instability.png` | "1984–87 frame contraction" | "1984–87 master's institutions sampled". The institution line excludes the estimated rows |
| `gss_boundary_decomposition.png` | Bars of +26.7 and −22.5; title "a frame contraction masking real growth" | +3.8 for surveyed institutions, and +0.4 for sampling (−23.2 not surveyed, +0.1 new, +23.5 estimated). Title corrected |
| `gss_boundary_2014_decomposition.md` line 10 | "1984–87 (frame contraction with flat net)" | Corrected |
| `gss_boundary_2017_decomposition.md` line 27 | Calls 1984–87 "frame-dominated" | Corrected |
| `docs/gss/hd_4_1_gate_findings.md` lines 90, 98 and 144 | "frame contraction"; the 93% dip from "a few large institutions" | Kept as the record, with a dated correction at each place |
| `.zenodo.json` description | "the 1984–87 / 2014 GSS frame shifts" | Corrected with the v4.2.0 metadata, **before the tag** |
| `README.md` line 30 | Lists the 1984–87 decomposition | Wording checked in the v4.2.0 pass |
| `seeds/overrides.md` | Two entries repeat the old reading | Not edited. A new dated entry records the correction |

`CITATION.cff` does not mention it.

## 9. Files that would change

- The files in section 8, and `etl/spikes/gss/gss_methods_figures.py`
- `etl/build_gss_{race,support,pd_nfr}.py` and the three GSS parquets, with `data/harmonized/MANIFEST.md`
- `etl/spikes/gss/gss_2025_anchor_verify.py`: adds the figures in sections 3 and 4
- `CLAUDE.md` §4: one line giving `estimated` a GSS meaning, with NSF 13-331 as the source. Diff shown before commit

**Not changed:** HERD and Federal S&E Support files, the crosswalks, and the identity spine.

## 10. Checks before it is done

- [x] Exactly 10,291 rows are `estimated`: 4,326, 5,591 and 374.
- [x] Apart from the flag (and any new column), all three panels are identical to package C.
- [x] All 2,143 published figures still match (2,160 with the new checks).
- [x] Both decompositions in section 4 add up, from the committed script.
- [x] No file or figure still calls 1984–87 a frame contraction, except in a dated correction.
- [x] Two builds are byte-identical, and text files pass the validity gate.

## 11. Decisions for the Maintainer

1. **Flag** the 10,291 rows as `estimated`? *Recommended.*
2. **Add `gss_institution_id`** to the three panels? *Recommended.* It is NCSES's own institution ID, already in the source files. Without it, users cannot count institutions correctly while many share the 999999 placeholder, and cannot use NCSES's list of institutions removed in 2024. It is another schema change, so v4.2.0 is the right time.
3. **1978:** describe the estimates in the note, without flagging rows? *Recommended,* because the source does not identify them.
4. **CLAUDE.md:** add the one line on `estimated`, with the diff shown first?

## 12. Additions at sign-off

1. **`gss_institution_id` can change.** All years were checked. 54 changes were found, across 51 UNITIDs. They are listed in `crosswalks/gss/institution_id_changes.csv`, and the methods note tells users not to treat the ID as permanent.

   | Change | Count | Example |
   | --- | ---: | --- |
   | Returned to the survey under a new ID | 28 | Gonzaga University, 32 to 2564 in 2014 |
   | Renumbered | 10 | University of Maryland, 726 to 3025 in 2024 |
   | Moved to an ID already in use | 6 | Polytechnic Institute of NYU into New York University, 2014 |
   | Two IDs with the same UNITID in the same year | 5 | Troy University and Troy State University Montgomery |
   | Left a parent institution | 3 | University of New Orleans, from Louisiana State University, 2012 |
   | Closed and divided | 2 | University of Medicine and Dentistry of New Jersey, into Rowan and Rutgers, 2013 |

   Institutions that use the 999999 placeholder cannot be checked this way.
2. **The correction goes in the v4.2.0 release notes,** with advice to recheck work that used 1984–87 institution counts or growth.
