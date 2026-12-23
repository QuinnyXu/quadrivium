# Reconstructive Harmonization of the NSF GSS — methods note

*How the Survey of Graduate Students and Postdoctorates in Science and Engineering
(GSS) becomes a 54-year institution-year panel you can read across its
discontinuities — and how it joins the funding data already in this database.*

This note is for the cold reader: a data journalist, an institutional-research
director, a scholar who arrived here from a citation. It explains what the
harmonized GSS layer is, where the underlying survey breaks, what we did about each
break, and exactly how far to trust the result. Machine-readable artifacts (the
column crosswalks, the field-code map, the per-panel validation reports) are the
sources of truth and live in the appendix; this is the prose translation.

---

## 1. The problem: a survey that keeps changing its own shape

The GSS is an annual census of U.S. institutions granting research master's or
doctorates in science, engineering, and health. It is the richest institution-level
record of **who is being trained in research, and who pays for it** — but across 54
years it has repeatedly changed *which institutions it covers* and *what it counts*.

![GSS frame instability](figures/gss_frame_instability.png)

**Four discontinuities punctuate FY1972–2025.** The surveyed institution count
(orange) is not stable. It falls by about 200 in 1984 and recovers in 1988, because
NCSES sampled master's institutions in those years; it jumps by ~140 in 2014. In 2007
the survey changed which fields it counts; and in 2017 a full instrument
redesign drops measured enrollment 5.2% in a single year. A reader who differences
two GSS numbers across any of these lines, unaware, will mistake a survey change for
a real one. The rest of this note is about making that impossible.

**In 2007 the survey changed its fields, and more than half of that year's apparent
growth is the change.** Graduate enrollment rises by 21,856 from 2006 to 2007 in the
panel. NCSES published 2007 both ways: 10,180 of the rise appears under the old
method, and 11,676 comes from the new one, mainly from adding communication, family
and consumer sciences, and multidisciplinary studies. Architecture left civil
engineering and neuroscience left neurology for codes of their own. Many master's
programs in nursing and therapy stopped counting, so health falls while science
rises. Details: `validation/reports/gss/gss_boundary_2007_decomposition.md`.

**2024 is a small, named frame change, not late data.** Before the 2024 survey,
NCSES reviewed 198 institutions with six or fewer units and removed 53 that no
longer offered research-based programs ([NSF 25-346](https://ncses.nsf.gov/pubs/nsf25346)).
They held 6,909 graduate students in 2023, or 0.8% of the total. Two more
institutions left for other reasons. Total enrollment looks flat from 2023 to 2024
(818,095 to 818,078), but at continuing institutions it grew by about 7,300, or
0.9%. To compare the two years, leave the 53 out of 2023; NCSES lists them in the
2024 public use file, where `f_2023adj = 0` means removed. Earlier versions of this
note called 2024 a "still-collecting cycle" with preliminary coverage. That was
wrong. Details: `validation/reports/gss/gss_boundary_2024_decomposition.md`.

## 2. What the harmonized GSS layer is

Three long-format panels, FY1972–2025, each keyed on the **native IPEDS UnitID**
the survey already carries, in every year — unlike HERD, which has none before 2010. A
few institutions share a placeholder (§6):

| Panel | What it carries | Rows |
|---|---|---|
| `gss_support` | full-time graduate students by **support mechanism × federal agency × federal/nonfederal** | 11.5M |
| `gss_race` | graduate students by enrollment-status × degree-level × gender × race | 13.5M |
| `gss_pd_nfr` | postdocs + non-faculty researchers (support, demographics, degree, citizenship) | 4.4M |

The grain is `unitid × year × field × …`; an omitted cell is a structural zero (the
survey reports a complete grid). `gss_support` is the **funding-of-human-capital
face**: it names, for each institution and field, how many full-time graduate
students are supported by NIH, NSF, DOD, DOE, USDA, NASA — the same federal agencies
HERD and FedSupport already track.

## 3. Reconstructive Harmonization: the four discontinuities, decomposed

Our method is not to bridge the breaks but to be precise about them: **reconstruct**
each era on its own terms (a), **decompose** what crossing the break involves into
named, sized components (b), and **publish what remains unmeasurable** (c). Each of
the four GSS discontinuities gets its own decomposition report (appendix); the
finding is that they are **different kinds of break**, and the figure says so.

![GSS boundary decomposition](figures/gss_boundary_decomposition.png)

**The 2017 redesign moved the count from *within* institutions, not *across* them:
of the −35,713 net, −34,254 is the same 708 institutions counting differently (definitional-dominated at the redesign — bounded 5–8%, the exact real-vs-definitional split inseparable; see clause-(c)) and only −1,459 is which institutions were
surveyed.** The 2016→2017
drop is the survey changing what it counts (and adding a master's/doctoral split that
is purely additive — post-2017 all-grad equals masters + doctoral exactly). By
contrast, **in 1984–87 the survey was a sample**: NCSES surveyed every doctoral
institution but only some master's institutions, and estimated the rest. The 200
institutions not surveyed in 1984 had held 23,201 students, and the estimate that
replaces them is 23,491. Institutions surveyed in both years grew by 3,802, or 1.0%. And **2014 is a genuine expansion** (+19,215 real growth plus 147
new, mostly small institutions). **2007 is a change of fields inside the same
institutions**: they account for all of the rise, and 11,676 of it is new fields and new
rules. The cold reader's rule follows directly: the
national enrollment series is safe across 1984–87, but the 2017 line must not be
differenced without the 5% definitional step, 2006 must be compared with NCSES's
"2007old" and not with the panel's 2007, and institution-level work in 1984–87 must
leave out the estimated rows (`quality_flag = 'estimated'`) and treat a missing
master's institution as not sampled, never as zero.

What stays **unmeasurable (c)** is stated, not hidden: at 2017 the genuine-vs-
definitional split inside the fixed cohort cannot be separated without an external
referent (we bound the redesign's effect at 5–8% of the count basis); at 1984–87 the
estimates cannot be assigned to institutions or states; at 2014 a ≤10,621 "large-leaver"
term may be UNITID reassignment rather than true exit.

## 4. Validation: the panel reproduces published NSF totals exactly

Every panel reconciles to the published NCSES tables for GSS 2023 (NSF 25-317) and
GSS 2025 (NSF 27-303), staged and SHA-pinned as ground truth.

![GSS validation receipt](figures/gss_validation_receipt.png)

**The harmonized panel reproduces published federal graduate-support counts for all
51 years (FY1975–2025) with zero mismatches** — the blue line sits exactly on the
published orange. The 2023 cross-sections reconcile cell-for-cell too: federal
support by agency (NIH 23,172 / NSF 21,209 / …), the source split, the mechanism
split (`gss_support` vs Tables 1-6/1-7/1-8); total/FT/PT/sex/master's/doctoral
enrollment (`gss_race` vs Tables 4-3/1-2a); and postdoc totals, source, and
federal-by-agency (`gss_pd_nfr` vs Tables 1-9b/3-2/3-4). This exact agreement is also
what validates the project's acquisition decision — that the published XLSX
tabulation, read with the standard library and no new dependency, *is* the
authoritative source. For 2025, all 386 published figures compared match: graduate
students, postdocs and nonfaculty researchers for every published year, and the 2025
postdoc cross-sections (`validation/reports/gss/gss_2025_update.md`).

## 5. How GSS composes with HERD and FedSupport

GSS is the third face of one organizing picture — *where research funding comes from,
where it lands, and what it produces*. HERD records R&D **expenditure-out** by
institution and field; FedSupport records federal S&E **funding-in**; GSS records the
**people** that funding trains — federally-supported graduate students and postdocs,
by the same agencies, on the same **institution-year hub** (native UnitID, the
canonical key for all three). A reader can now ask, for a given institution and year,
how federal R&D dollars, federal S&E obligations, and federally-supported researchers
move together — the near-term funding-conversion question this database was built to
support.

## 6. Honest disclosure (clause (c))

- **Field names come from NCSES code lists, by period:** 1972–2006, 2007–2016, 2017–2019
  and 2020–2025. `field_fine` is the detailed field, `field_broad` NCSES's broad field
  in that period, and `field_coarse` Science, Engineering or Health. For 1972–2000 the
  names come from a guide NCSES wrote in 2001 for the files back to 1972, and are
  marked `ncses_retrospective` in `field_name_basis`. Earlier releases called these
  names provisional; they are now confirmed or replaced
  (`validation/reports/gss/gss_field_names.md`).
- **The same code can mean different things in different years.** Computer engineering
  left code 106 in 2020, and architecture left 105 in 2007. Check `scope_note` in the
  field-code map before comparing a field across 2007, 2017 or 2020.
- **1984–87 was described wrongly in v4.0.0 through v4.1.0.** Those releases called it a
  "frame contraction" and marked 10,291 rows of NCSES estimates as `reported`. The
  estimates are now `estimated`; no value changed. Keep them for national totals, which
  are about 6% too low without them. Leave them out of anything by institution or
  state. Details: `validation/reports/gss/gss_boundary_1984_decomposition.md`.
- **`reported` means "as published by NCSES".** NCSES fills in missing answers every year,
  and the public files do not mark which. For 1978 it did not survey master's
  institutions at all; 220 of the 224 figures equal the average of 1977 and 1979.
- **Not every institution has a UnitID.** 32 real institutions, most of them closed,
  share the placeholder 999999. Count institutions with `gss_institution_id`.
- **`gss_institution_id` is not permanent.** It is NCSES's own number, and it changes.
  University of Maryland went from 726 to 3025 in 2024 with the same UnitIDs. We found
  54 such changes across 51 UnitIDs; 28 are institutions that left the survey and came
  back under a new number, most of them in 2014. Follow an institution by UnitID, and
  check `crosswalks/gss/institution_id_changes.csv`.
- **The boundary residuals** (§3) are bounded, not eliminated.
- **`gss_pd_nfr` carries overlapping marginal tables**, each tagged `measure_group`;
  sum within a group, never across (the support and demographic marginals
  independently total the same 65,850 postdocs — a built-in consistency check).

## Appendix — machine-readable sources of truth

- Column crosswalks: `crosswalks/gss/{support,race,pd_nfr}_column_map.csv`
  (every source column → canonical tuple, with `decision_rationale`).
- Field-code map, by code and period: `crosswalks/gss/field_code_map.csv`; sources: `data/reference/gss/gss_code_lists.csv`.
- Per-panel validation (incl. the §5 anchor receipts): `validation/reports/gss/gss_{support,race,pd_nfr}_validation.md`.
- Boundary decompositions: `validation/reports/gss/gss_boundary_{2017,1984,2007,2014,2024}_decomposition.md`.
- Institution ID changes: `crosswalks/gss/institution_id_changes.csv`, from `etl/build_gss_institution_id_changes.py`.
- Builders: `etl/acquire_gss.py`, `etl/build_gss_*_column_map.py`, `etl/build_gss_{support,race,pd_nfr}.py`, `etl/build_gss_field_code_map.py`; figures `etl/spikes/gss/gss_methods_figures.py` (charts dev-group).
- FY 2025 receipt: `validation/reports/gss/gss_2025_update.md`; check: `etl/spikes/gss/gss_2025_anchor_verify.py`.
- Published ground truth: NSF 25-317 and NSF 27-303 tables, SHA-pinned in `data/reference/MANIFEST.md`.
