# GSS 2006 → 2007: the field change

Date: 2026-12-22. Figures: NSF 10-307, transcribed in `data/reference/gss/gss_2007_bridge.csv`. The panel's 2006 and 2007 values match them for every code (`etl/spikes/gss/gss_2025_anchor_verify.py`).

## Result

Graduate enrollment rises by 21,856 from 2006 to 2007 in the panel. More than half of that, 11,676, is the change of method.

| Step | Graduate students | Change |
| --- | ---: | ---: |
| 2006 | 597,643 | |
| "2007old": NCSES's estimate under the 2006 method | 607,823 | +10,180 |
| "2007new": as collected, and as in the panel | 619,499 | +11,676 |

| | 2006 | 2007old | 2007new |
| --- | ---: | ---: | ---: |
| Science | 363,246 | 372,120 | 384,523 |
| Engineering | 123,041 | 130,255 | 131,676 |
| Health | 111,356 | 105,448 | 103,300 |

**Rule for readers:** compare 2006 with 2007old, and 2007new with later years.

## What the +11,676 is made of

| Component | Graduate students |
| --- | ---: |
| Communication (930), newly eligible | +7,303 |
| Multidisciplinary studies (980), newly eligible | +4,484 |
| Family and consumer sciences (920), newly eligible | +2,780 |
| Net change in all other fields | −2,891 |
| **Total** | **+11,676** |

NCSES says some students in the new fields had been reported under other fields before, which fits the loss elsewhere. Institutions joining or leaving are not the cause. Of the whole 21,856 rise, those present in both years account for +22,197, and entries and exits for −341.

## What changed

NCSES redesigned the survey and reviewed its fields. The report lists 34 programs made ineligible (Exhibit 2), 24 fields whose master's students no longer count (Exhibit 1), and 13 programs moved to another code (Exhibit 3).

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

## Limits

- **2007old probably understates the old method.** NCSES built it from units still reporting in 2007. Programs made ineligible that year appear to be missing from it already: nursing falls by 4,099 and other health by 2,899 between 2006 and 2007old. This is our reading of the figures, not an NCSES statement. It means the +10,180 is not clean growth, and the change of method is larger than 11,676 by an amount these tables cannot show.
- Before 2007, coordinators could not easily change a unit's code. Some moves in 2007 correct older coding.
