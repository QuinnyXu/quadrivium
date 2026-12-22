# Scope note: GSS field names (package C)

- **Date:** 2026-12-22, revised the same day after Maintainer review
- **Status:** approved by the Maintainer on 2026-12-22 as recommended, with 1984–87 as a separate package. Built the same day.
- **Plan:** `docs/dataset_plan_post_herd_fy2025.md` §3 C
- **Follows:** package A (`docs/gss/gss_2025_scope.md`), on `feat/gss-2025`

## 1. Recommendation

Go ahead, with names given by period: **1972–2006, 2007–2016, 2017–2019 and 2020–2025.**

**Nothing has to be carried back from 2016.** NCSES published code lists for every period, including one that covers the data files back to 1972. Students without a field name fall from as much as 34% (2016) to none, in every year.

## 2. Code lists found

| Survey years | Codes in use | NCSES source |
| --- | ---: | --- |
| 1972–2000 | 79 | Guide to the 2001 public use files: the discipline codes "used for the data files produced from the 1972 and subsequent" surveys |
| 2001–2006 | 79 | The same guide, and the Fall 2006 survey form |
| 2007–2016 | 84 | Lists for 2007 (NSF 10-307), 2010 (NSF 13-314), 2011 (NSF 13-331) and 2016 (Table A-17) |
| 2017–2019 | 94 | GSS 2017, Table A-1 |
| 2020–2025 | 108 | 2025 user guide, and GSS 2020 Tables A-17 and A-18b |

- **The 2001 and 2006 lists agree on all 79 codes.** That covers 2002–2005, for which no separate list was found.
- **Where they came from.** NSF 13-314, NSF 13-331 and the 2016 and 2017 tables are in NCSES's own web archive. NSF 10-307 is not there; the copy used is from the Internet Archive. The 2006 form and the 2001 guide are from university and government web archives.
- **The limit for 1972–2000.** The 2001 guide describes how the codes are used in the files. It is not a list printed at the time. These years are marked separately in the data (section 5).

## 3. How well do the names hold?

Each name was tested by comparing the panel's count for a code with NCSES's published count for the field of that name.

| Published series | Years | Figures | Match |
| --- | --- | ---: | ---: |
| Detailed fields (NSF 10-307) | 2001–2007 | 546 | 546 |
| Engineering fields (NSF 13-314, Table 3) | 1975–2010 | 508 | 508 |
| Clinical medicine and other health (NSF 13-314, Table 1) | 1975–2010 | 72 | 72 |
| Science broad fields (NSF 27-303, Table 1-14) | 1975–2025 | 466 | 466 |
| Science, engineering and health totals (NSF 27-303, Table 1-1) | 1975–2025 | 153 | 153 |

The detailed series covers 78 of the 79 codes. The exception is hematology (706), whose row is garbled in the PDF text. It holds 30 students or fewer in every one of those years.

**The 91 names in use today are right for 2020–2025.** One, code 416, has been renamed.

## 4. Where codes changed meaning

### 2007

NCSES reviewed its fields and redesigned the survey in 2007. The report lists 13 programs moved to a different code (Exhibit 3), 34 programs made ineligible (Exhibit 2), and 24 fields whose master's students no longer count (Exhibit 1).

"2007old" is NCSES's estimate under the 2006 method. The panel carries "2007new".

| Code | 2006 | 2007old | 2007new | What changed |
| --- | ---: | ---: | ---: | --- |
| 105 Civil engineering | 17,802 | 19,867 | 16,071 | Architecture moved out to 940 |
| 707 Neurology | 2,981 | 3,381 | 1,751 | Neuroscience moved out to 950 |
| 719 Nursing | 35,846 | 31,747 | 31,803 | Most master's programs became ineligible |
| 722 Other health | 27,226 | 24,327 | 23,392 | Master's in physical and occupational therapy became ineligible |
| 720 Pharmaceutical sciences | 6,315 | 4,964 | 5,066 | PharmD and some master's became ineligible; medicinal chemistry moved in from 202 |
| 701 Anesthesiology | 1,370 | 883 | 883 | Master's nurse anesthetists became ineligible |
| 617 Biosciences nec | 8,344 | 9,091 | 10,002 | General biomedical sciences moved in from 603 |
| 920 Family and consumer sciences | — | — | 2,780 | Newly eligible |
| 930 Communication | — | — | 7,303 | Newly eligible |
| 940 Architecture | — | — | 4,601 | New code, from 105 |
| 950 Neuroscience | — | — | 1,584 | New code, from 707 |
| 980 Multidisciplinary studies | — | — | 4,484 | Newly eligible; takes programs from 108, 402, 617 and 910 |

Codes 108, 202, 402, 603, 604, 612, 615, 616, 709, 712, 717, 718, 721, 723, 802, 901, 907 and 910 also gained or lost programs. Each gets a scope note naming them.

### 1988

| Code | 1987 | 1988 |
| --- | ---: | ---: |
| 801 Psychology, combined | 41,360 | 20,384 |
| 802 Psychology, except clinical | 473 | 15,607 |
| 803 Clinical psychology | 779 | 7,972 |

Before 1988 almost all psychology sits in 801. Total psychology barely moves (42,612 to 43,963). Most of the shift is the same schools changing code. About 6,200 more were NCSES's estimates for institutions it did not sample in 1984–87, which it put in 801. No NCSES statement about the psychology codes was found, so the scope note will say that the split is usable from 1988 and that the reason is not documented.

### 2011, 2017 and 2020

- **2011:** 58 programs were added, 14 moved and 24 removed. Eight codes were renamed, for example 907 from "Political science/public administration".
- **Codes that covered more than their name.** NCSES combined some codes in the public files until 2016, and split others in 2020:

| Code | Until | Also covered |
| --- | --- | --- |
| 102 | 2016 | Biological and biosystems engineering |
| 110 | 2016 | Materials sciences |
| 907 | 2016 | International relations, public administration, public policy |
| 910 | 2016 | Criminal justice; and until 2019, area studies, criminology and urban studies |
| 105 | 2019 | Architectural, environmental and construction engineering; and until 2006, architecture |
| 106 | 2019 | Computer engineering |
| 108 | 2019 | Systems engineering and operations research |
| 411 | 2019 | Information technology; AI and informatics |
| 412 | 2019 | Systems security; information science and studies |
| 804 | 2019 | Counseling psychology |
| 722 | 2019 | Kinesiology and exercise science |
| 980 | 2019 | Computational science, biological and physical sciences, international and global studies; and until 2016, nanotechnology |

**How much this affects.** The ten codes 102, 105, 106, 108, 411, 412, 722, 804, 907 and 980 held 22.1% of graduate students in 2016 and **31.6% in 2019**. An earlier version of this note said 30%. That left out 102 and 907, which stopped covering extra fields after 2016; the other eight held 30.2%.

## 5. Large one-year jumps before 2017

Every code was scanned for graduate-student changes of at least 25% and 300 students, or a code appearing or vanishing with at least 100. There are 78.

| When | Jumps | Explanation |
| --- | ---: | --- |
| 1973–1975 | 39 | NCSES was still adding fields and institutions. It says years before 1975 are not comparable |
| 1988 | 3 | Psychology, above |
| 2007 | 7 | Above |
| Other years | 29 | 9 documented, 1 partly, 19 not explained |

**Documented (9):** 906 in 1979 (master's institutions were not surveyed in 1978). 719 in 2009, 2010 and 2011, and 722 in 2009 and 2011 (from 2008 NCSES followed up harder on practitioner programs in other health). 707, 940 and 950 in 2011 (code changes that year).

**Partly explained (1):** 401 Computer science in 2014, +20,207. New institutions account for 8,115. The rest is growth at schools already in the survey.

**Not explained (19).** No NCSES statement was found. The pattern in the data is given where there is one.

| Code | Year | Change | Pattern |
| --- | ---: | ---: | --- |
| 719 Nursing | 1976 | +1,948 | |
| 719 Nursing | 1977 | +3,688 | |
| 802 Psychology, except clinical | 1976 | −308 | |
| 604 Biometry and epidemiology | 1985 | +359 | Yale +165 |
| 114 Engineering nec | 1992 | −1,634 | Schools that dropped to zero; gains in 105, 106 and 109 at the same schools |
| 617 Biosciences nec | 1992 | +647 | Spread over 40 schools |
| 717 Clinical medicine nec | 2001 | +391 | Barry University, new, +217 |
| 717 Clinical medicine nec | 2008 | +551 | Cleveland State +340 |
| 709 Ophthalmology | 2008 | −378 | Berkeley and Ferris State; optometry became ineligible in 2007 |
| 920 Family and consumer sciences | 2008 | +769 | Second year of a new field |
| 940 Architecture | 2008 | +1,304 | Second year of a new code |
| 950 Neuroscience | 2008 | +428 | Second year of a new code |
| 905 History and philosophy of science | 2010 | −301 | Several schools drop to zero |
| 701 Anesthesiology | 2011 | −317 | Most schools reporting it drop to zero |
| 719 Nursing | 2013 | −2,480 | Spread over 74 schools |
| 707 Neurology | 2013 | −171 | Code empties |
| 711 Pediatrics | 2013 | −125 | Code empties |
| 713 Psychiatry | 2013 | −100 | Code empties |
| 113 Petroleum engineering | 2014 | +447 | University of Southern California +208 |

These go in the validation report. The postdoc counts by code were scanned too. Their jumps are smaller, mostly under 700 people, and the report will list them the same way.

## 6. Design

`crosswalks/gss/field_code_map.csv` changes from 131 rows, one per code, to 444 rows.

| Column | Content |
| --- | --- |
| `gss_code` | As now |
| `first_year`, `last_year` | 1972–2000, 2001–2006, 2007–2016, 2017–2019 or 2020–2025 |
| `field_coarse` | As now: Science, Engineering or Health |
| `field_broad` | **New:** NCSES's broad field in that period |
| `field_fine` | NCSES's name in that period |
| `field_name_basis` | **New,** see below |
| `scope_note` | **New:** what else the code covered, or how it changed |
| `decision_rationale` | The source list for the name, with page |

**Why five row groups for four naming periods.** The names are the same in 1972–2000 and 2001–2006. The rows are separate only so that the basis can differ.

**`field_name_basis`** goes in the crosswalk and in all three panels:

| Value | Years | Meaning |
| --- | --- | --- |
| `ncses_code_list` | 2001–2025 | An NCSES list published for that period |
| `ncses_retrospective` | 1972–2000 | NCSES's 2001 guide, applied by NCSES to files back to 1972 |

A third value, `carried_back`, was planned. It is not needed, because no name comes from a later period's list.

**Which name within a period:** the latest one. Earlier titles go in the rationale, such as "Neuroscience" for 950 before 2011. **Code 416** becomes "Super Intelligence, informatics, and computer and information science topics", with the name used at collection in the rationale.

**In the panels:** `field_broad` and `field_name_basis` are new columns. `scope_note` stays in the crosswalk.

**The join must use the year.** The v4.0.1 defect in HERD came from joining a year-ranged crosswalk without its years. The duplicate-key check from package A stops the build if this happens. The map is also checked for gaps and overlaps.

**Count matching is retired.** `etl/build_gss_field_code_map.py` builds the map from the staged lists, and stops if a code in use has no name.

## 7. Adding 2007 to the methods note

The GSS methods note names three discontinuities: 1984–87, 2014 and 2017. 2007 becomes the fourth, with its own report.

| Step | Graduate students | Change |
| --- | ---: | ---: |
| 2006 | 597,643 | |
| 2007old, NCSES's estimate under the 2006 method | 607,823 | +10,180 |
| 2007new, as collected | 619,499 | +11,676 |

| | 2006 | 2007old | 2007new |
| --- | ---: | ---: | ---: |
| Science | 363,246 | 372,120 | 384,523 |
| Engineering | 123,041 | 130,255 | 131,676 |
| Health | 111,356 | 105,448 | 103,300 |

**What the +11,676 is made of:** 14,567 students in the three newly eligible fields, less a net 2,891 elsewhere. NCSES says some students in the new fields had been reported under other fields before.

**A limit to state plainly.** The +10,180 is not clean growth. NCSES built 2007old from units still reporting in 2007, so programs made ineligible that year appear to be missing from it already. Nursing falls by 4,099 and other health by 2,899 between 2006 and 2007old. This is our reading of the figures, not an NCSES statement. It means the method change is larger than 11,676, by an amount that cannot be measured from these tables.

**Rule for readers:** compare 2006 with 2007old, and 2007new with later years. Do not compare 2006 with the panel's 2007.

Draft paragraph for the note:

> **In 2007 the survey changed its fields, and more than half of that year's apparent growth is the change.** Graduate enrollment rises by 21,856 from 2006 to 2007 in the panel. NCSES published 2007 both ways: 10,180 of the rise appears under the old method, and 11,676 comes from the new one, mainly from adding communication, family and consumer sciences, and multidisciplinary studies. Architecture left civil engineering and neuroscience left neurology for codes of their own. Many master's programs in nursing and therapy stopped counting, so health falls while science rises.

The figure `gss_frame_instability.png` gets a 2007 marker, and `gss_boundary_decomposition.png` gets a 2007 bar.

**Found in passing: the 1984–87 explanation looks wrong.** The note calls 1984–87 a "frame contraction" in which about 190 institutions left and came back. NCSES's technical notes say master's-granting institutions were **sampled** in those years, and enrollment was adjusted to estimate the full total. The panel carries those estimates as rows such as "Unsampled Public Masters". See decision 3.

## 8. What changes in the data

- **Row counts and values:** none. Field labels change, and two columns are added.
- **Anyone filtering on `field_fine` across 2007, 2017 or 2020 will see breaks.** They were always in the data. `gss_code` is unchanged.

## 9. Files that would change

| File | Change |
| --- | --- |
| `data/reference/gss/gss_code_lists.csv` | New: every list in section 2, transcribed, with source, page and URL |
| `data/reference/gss/gss_2007_bridge.csv` | New: 2006, 2007old and 2007new by field, from NSF 10-307 |
| `data/reference/gss/` and its MANIFEST | Adds the 2001 guide, the 2006 form, 2020 Tables A-17 and A-18b, 2025 Tables 1-14, A-5 and A-6, and the archived 2016 and 2017 pages |
| `etl/build_gss_field_code_map.py` | Rewritten to read the staged lists |
| `crosswalks/gss/field_code_map.csv` | 444 rows, new columns |
| `etl/build_gss_{race,support,pd_nfr}.py` | Join on code and year; add the two columns |
| `data/harmonized/gss_{race,support,pd_nfr}.parquet`, MANIFEST | Rebuilt |
| `etl/spikes/gss/gss_2025_anchor_verify.py` | Adds the field checks in section 3 |
| `validation/reports/gss/gss_field_names.md` | New: receipt, changed names, and the jump list |
| `validation/reports/gss/gss_boundary_2007_decomposition.md` | New: section 7 |
| `docs/methods_notes/gss/reconstructive_harmonization_gss.md` | 2007 added; the "provisional" caveat replaced |
| `etl/spikes/gss/gss_methods_figures.py` and two figures | 2007 added |
| `README.md`, `.zenodo.json`, `CITATION.cff` | The caveat, in the v4.2.0 documentation pass |

**Not changed:** HERD and Federal S&E Support files, `CLAUDE.md`, and the GSS column maps.

**The three large reports are not stored in the repo.** NSF 10-307, 13-314 and 13-331 total 22 MB. The manifest records their URLs and SHA-256, and the tables used are transcribed.

## 10. Checks before it is done

- [x] Every code in use has a name, a broad field and a basis in every year.
- [x] No gap or overlap in the map's periods.
- [x] All published field figures match, from the committed script. (1,757 at build: hematology and the 2007 fields were added to the 1,745 in section 3.)
- [x] All package A anchors still match.
- [x] Apart from the field columns, all three panels are identical to package A.
- [x] Every row cites its source list, and every code in section 4 has a scope note.
- [x] The transcribed lists were checked against the source a second time.
- [x] 2006, 2007old and 2007new add up in the 2007 report.
- [x] Two builds are byte-identical, and text files pass the validity gate.

## 11. Decisions for the Maintainer

1. **Basis values.** Two values, `ncses_code_list` and `ncses_retrospective`, with no carried-back names?
2. **Sources.** Accept the Internet Archive copy of NSF 10-307, and store transcribed tables in place of the three large reports?
3. **1984–87.** Correct the "frame contraction" explanation in this package, or as a separate one? *Recommended: separate.* It needs its own look at the estimated rows, and at how they affect institution counts and matching.

Already approved: names by period, `field_broad`, and the first set of downloads.
