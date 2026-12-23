# GSS field names — validation report

Date: 2026-12-22. Scope: `crosswalks/gss/field_code_map.csv` and the field columns of the three GSS panels.

## Result

Every row in the three panels has a field name from an NCSES document, in every year. Before this change, up to 34% of graduate students (2016) and 43% of postdocs had none. No row count or value changed.

| Published field series (`etl/spikes/gss/gss_2025_anchor_verify.py`) | Years | Figures | Match |
| --- | --- | ---: | ---: |
| Detailed fields (NSF 10-307) | 2001–2007 | 558 | 558 |
| Engineering fields and health groups (NSF 13-314, Tables 1 and 3) | 1975–2010 | 580 | 580 |
| Science broad fields (NSF 27-303, Table 1-14) | 1975–2025 | 466 | 466 |
| Science, engineering and health (NSF 27-303, Table 1-1) | 1975–2025 | 153 | 153 |

The last two are summed from the panel's own `field_broad` and `field_coarse`, so they test the assignments as well as the counts.

## What changed

- **One name per code and period.** NCSES changed its field list in 2007, 2017 and 2020. The map has 444 rows for 131 codes. The panels join on code and year.
- **`field_broad`** is new: NCSES's broad field in that period.
- **`field_name_basis`** is new. `ncses_code_list` (2001–2025) means NCSES published the list for that period. `ncses_retrospective` (1972–2000) means the name comes from NCSES's 2001 guide, which applies its codes to the files from 1972.
- **`scope_note`** in the crosswalk says what else a code covered. The panels do not carry it.
- **Count matching is retired.** The earlier names were inferred by matching 2023 totals. All 91 were right for 2020–2025.

## Read this before comparing a field across years

Codes kept their numbers when their content changed. The largest cases:

- **2007:** architecture left 105 (civil engineering). Neuroscience left 707 (neurology). Many master's programs in nursing (719) and other health (722) stopped counting.
- **2020:** computer engineering left 106. Two parts each left 411 and 412. Counseling psychology left 804.
- **1988:** almost all psychology is in 801 before this year.

The crosswalk has a scope note on 127 of its 444 rows.

## Names that changed

Compared with the names in v4.1.0, ignoring case and commas. "Newly named" codes had no name before.

| Period | Codes | Unchanged | Newly named | Changed |
| --- | ---: | ---: | ---: | ---: |
| 1972–2006 | 79 | 21 | 33 | 25 |
| 2007–2016 | 84 | 29 | 37 | 18 |
| 2017–2019 | 94 | 58 | 29 | 7 |
| 2020–2025 | 108 | 87 | 17 | 4 |

| Period | Code | Name in v4.1.0 | Name now |
| --- | --- | --- | --- |
| 1972–2006 | 101 | Aerospace, aeronautical, and astronautical engineering | Aerospace engineering |
| 1972–2006 | 106 | Electrical, electronics, and communications engineering | Electrical engineering |
| 1972–2006 | 107 | Engineering mechanics, physics, and science | Engineering science and engineering physics |
| 1972–2006 | 108 | Industrial and manufacturing engineering | Industrial/manufacturing engineering |
| 1972–2006 | 201 | Astronomy and astrophysics | Astronomy |
| 1972–2006 | 301 | Atmospheric sciences and meteorology | Atmospheric sciences |
| 1972–2006 | 302 | Geological and earth sciences | Geosciences |
| 1972–2006 | 303 | Ocean and marine sciences | Ocean sciences |
| 1972–2006 | 606 | Botany and plant biology | Botany |
| 1972–2006 | 611 | Microbiological sciences and immunology | Microbiology, immunology, and virology |
| 1972–2006 | 612 | Nutrition science | Nutrition |
| 1972–2006 | 613 | Pathology and experimental pathology | Pathology |
| 1972–2006 | 614 | Pharmacology and toxicology | Pharmacology |
| 1972–2006 | 616 | Zoology and animal biology | Zoology |
| 1972–2006 | 617 | Biological and biomedical sciences nec | Biosciences nec |
| 1972–2006 | 712 | Public health | Preventive medicine and community health |
| 1972–2006 | 719 | Nursing science | Nursing |
| 1972–2006 | 722 | Other health nec | Health related nec |
| 1972–2006 | 801 | Psychology, general | Psychology, combined |
| 1972–2006 | 901 | Agricultural and natural resource economics | Agricultural economics |
| 1972–2006 | 902 | Anthropology | Anthropology (cultural and social) |
| 1972–2006 | 903 | Economics (except agricultural and natural resource) | Economics |
| 1972–2006 | 904 | Geography and cartography | Geography |
| 1972–2006 | 907 | Political science and government | Political science/public administration |
| 1972–2006 | 908 | Sociology and population studies | Sociology |
| 2007–2016 | 101 | Aerospace, aeronautical, and astronautical engineering | Aerospace engineering |
| 2007–2016 | 106 | Electrical, electronics, and communications engineering | Electrical engineering |
| 2007–2016 | 107 | Engineering mechanics, physics, and science | Engineering science, mechanics and physics |
| 2007–2016 | 301 | Atmospheric sciences and meteorology | Atmospheric sciences |
| 2007–2016 | 302 | Geological and earth sciences | Geosciences |
| 2007–2016 | 303 | Ocean and marine sciences | Ocean sciences |
| 2007–2016 | 611 | Microbiological sciences and immunology | Microbiology, immunology, and virology |
| 2007–2016 | 612 | Nutrition science | Nutrition |
| 2007–2016 | 613 | Pathology and experimental pathology | Pathology |
| 2007–2016 | 616 | Zoology and animal biology | Zoology |
| 2007–2016 | 617 | Biological and biomedical sciences nec | Biosciences nec |
| 2007–2016 | 712 | Public health | Preventive medicine and community health |
| 2007–2016 | 722 | Other health nec | Health-related nec |
| 2007–2016 | 901 | Agricultural and natural resource economics | Agricultural economics |
| 2007–2016 | 903 | Economics (except agricultural and natural resource) | Economics |
| 2007–2016 | 904 | Geography and cartography | Geography |
| 2007–2016 | 908 | Sociology and population studies | Sociology |
| 2007–2016 | 980 | Multidisciplinary and interdisciplinary sciences nec | Multidisciplinary and interdisciplinary studies |
| 2017–2019 | 411 | Computer and information sciences | Computer and information science |
| 2017–2019 | 412 | Computer and information sciences nec | Computer and information science nec |
| 2017–2019 | 804 | Applied psychology | Counseling and applied psychology |
| 2017–2019 | 901 | Agricultural and natural resource economics | Agricultural economics |
| 2017–2019 | 903 | Economics (except agricultural and natural resource) | Economics (except agricultural) |
| 2017–2019 | 908 | Sociology and population studies | Sociology |
| 2017–2019 | 980 | Multidisciplinary and interdisciplinary sciences nec | Multidisciplinary and interdisciplinary studies |
| 2020–2025 | 411 | Computer and information sciences | Computer and information sciences, general |
| 2020–2025 | 416 | Artificial intelligence, informatics, and computer and information science topics | Super Intelligence, informatics, and computer and information science topics |
| 2020–2025 | 722 | Other health nec | Health-related nec |
| 2020–2025 | 916 | Area, ethnic, cultural, gender, and group studies | Area, ethnic, culture, gender, and group studies |

Code 416 was collected as "Artificial intelligence, informatics, and computer and information science topics". NCSES has since renamed it.

## Large one-year jumps before 2017

### Graduate students

Changes of at least 25% and 300 students, or a code appearing or vanishing with at least 100. There are 78: 39 in 1973–1975, when NCSES was still adding fields and institutions; 3 in 1988 (psychology); 7 in 2007; and 29 in other years. Of those 29, 9 are documented by NCSES.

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

### Postdocs

Changes of at least 25% and 100 people, from 1980. There are 67.

- **2010 (10):** NCSES expanded the postdoc questions that year and says it cannot tell growth from better reporting. Codes 114, 304, 401, 604, 610, 711, 712, 717, 950, 980.
- **2007 field change (10):** 304, 703, 708, 801, 950, 980 in 2007, and the new codes 950 and 980 in the years after.
- **Not explained (47):** the largest are 717 (Clinical medicine nec) in 1998, 2,410 → 3,332; 617 (Biosciences nec) in 2003, 620 → 1,255, and 2004, 1,255 → 1,824; and 613 (Pathology) in 2000, 1,321 → 1,757. The full list: 103 in 2003 and 2009; 104 in 1988 and 2002; 106 in 1991, 1997 and 2002; 109 in 1991; 110 in 2009; 114 in 2016; 304 in 2000 and 2006; 605 in 2000; 607 in 1981, 1983 and 1990; 613 in 2000; 617 in 1984, 1994, 1997, 2000, 2002, 2003 and 2004; 702 in 1985 and 1997; 703 in 1992, 1998 and 2001; 704 in 2009; 708 in 2000; 711 in 1981; 712 in 2001; 715 in 1990 and 2006; 716 in 1989; 717 in 1981 and 1998; 718 in 1982 and 1994; 722 in 2009, 2011 and 2012; 801 in 1988; 802 in 1988; 903 in 1981; 907 in 2011.

## Sources

Transcribed in `data/reference/gss/gss_code_lists.csv`, with page and URL for each list. The published figures are in `gss_2007_bridge.csv` and `nsf13314_tables_1_3.csv` in the same folder. The 2007 report (NSF 10-307) was read from the Internet Archive, because NCSES's own archive does not have it. In that PDF the hematology row is printed with broken spacing; the values were read from the digits and agree with the subtotals.
