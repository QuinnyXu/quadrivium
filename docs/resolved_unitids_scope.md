# Scope note: resolved UNITIDs for 8 HERD institutions (package D)

- **Date:** 2026-12-22
- **Status:** approved by the Maintainer on 2026-12-22, with three additions (section 9).
- **Plan:** `docs/dataset_plan_post_herd_fy2025.md` §3 D (commit `109c3ec`)
- **Data tested:** the v4.1.0 parquets in `data/harmonized/`

## 1. Recommendation

Accept all 8 UNITIDs: 3 as they stand and 5 with a grain note. Reject none.

The match rises as the plan expects: FY 2023 federal dollars go from 78.5% to 84.0%. For the 5 with a grain note, the match identifies the institution but does not make the dollars comparable. At Texas A&M, the matched UNITID carries only 22% of the FY 2023 federal dollars listed under the institution's related names.

*Later rates: NCSES's FY 2024 release lowered the FY 2023 figures. Current rates are in `validation/reports/fedsupport/identity_spine_match_rate.md`.*

## 2. The 8 institutions

None of the 8 UNITIDs is already used by another HERD institution, and all 8 are in the spine today with `joins_herd_erab = no`.

"Share under this UNITID" is the FY 2023 federal obligations carried by the proposed UNITID, divided by all obligations listed for the same institution, including rows NCSES marks `No match`. "R&D ratio" is FY 2023 federal R&D obligations under the UNITID divided by HERD federal R&D spending. For comparison, the 122 already-matched institutions with at least $100M of HERD federal R&D have a median ratio of 72%, and half of them fall between 56% and 81%.

| HERD ID | Institution | UNITID | Share under this UNITID | R&D ratio | Verdict |
| --- | --- | ---: | ---: | ---: | --- |
| 003210 | Oregon State University | 209542 | 100% | 88% | **Accept** |
| 022635 | Scripps Research Institute | 435338 | 100% | 76% | **Accept** |
| 008802 | Ohio State University | 204796 | 98% | 56% | **Accept** |
| 029977 | Johns Hopkins University | 162928 | 63% | 39% | **Needs a grain note** |
| 008718 | University of Connecticut | 129020 | 67% | 59% | **Needs a grain note** |
| 008805 | University of Cincinnati | 201885 | 100% | 29% | **Needs a grain note** |
| 353086 | Vanderbilt University and Medical Center | 221999 | 27% | 21% | **Needs a grain note** |
| 003632 | Texas A&M, College Station and Health Science Center | 228723 | 22% | 12% | **Needs a grain note** |

### Texas A&M (003632 → 228723)

- **HERD's scope changed in FY 2013.** Through FY 2012, HERD listed the Health Science Center separately (ID 032064, UNITID 223214, $83M in FY 2012). From FY 2013 it is part of 003632. HERD's Galveston record (ID 330037, UNITID 228714) also ends in FY 2012; the files do not say where it went.
- **Federal dollars are spread over several records.** In FY 2023, 228723 carries $75.7M. Another $234.8M is under the same name with no UNITID, $25.4M is under the System Office (228732), and $2.2M is under 223214 and 228714.
- **223214 and 228714 already count as matched**, because HERD carried them before FY 2013.
- **`herd_broader` rests on the FY 2013 change.** For FY 2010–2012 HERD's record had a narrower scope, without the Health Science Center.
- **Verdict:** 228723 is the right main campus, and the only Texas A&M ID GSS uses for College Station. Do not compute obligation-to-spending ratios from it.

### Connecticut (008718 → 129020)

- **The second UNITID is real.** 243762 carried $76.2M in FY 2023, mostly from health agencies, and has appeared every year since 1992.
- **HERD covers both.** HERD has one Connecticut record, and 31% of its FY 2023 R&D ($121M) is in the medical school. With both UNITIDs, the R&D ratio is 87%.
- **GSS** reports all of Connecticut under 129020, so that join is not affected.
- **Verdict:** accept 129020 as the main ID and name 243762 in the rationale. See decision 2 in section 7.

### Vanderbilt (353086 → 221999)

- **The federal data splits from FY 2018.** Through FY 2017 every Vanderbilt dollar is under 221999. From FY 2018 most NIH funding sits under the same name with no UNITID, except in FY 2019, when nearly everything is back under 221999. In FY 2023, $459.8M has no UNITID, against $172.7M under 221999.
- **HERD covers the university and the medical center together** from FY 2010, and 52% of FY 2023 R&D is in the medical school. With both federal pieces, the R&D ratio is 80%.
- **Verdict:** accept. The federal series under this UNITID drops in FY 2018 and again in FY 2020 because of the split, so do not read those drops as funding cuts.
- HERD's earlier Vanderbilt ID (003535, through FY 2009) is outside this package.

### Johns Hopkins and Cincinnati

The plan did not flag these two for scope, but the data does.

- **Johns Hopkins:** from FY 2016 to FY 2023, $585M–$1,095M a year is listed under the same name with no UNITID. In FY 2023, NASA and the Department of Defense account for nearly all of it. That pattern fits the Applied Physics Laboratory, but the file does not name it. With those rows, the R&D ratio is 62%. The second UNITID (163611) has 4 rows and $0.9M in total, so it does not make the match ambiguous.
- **Cincinnati:** the 29% ratio is low for a match with no missing rows. Cincinnati Children's Hospital Medical Center is a separate nonprofit record with $176.5M in FY 2023. HERD may count some of that research, which would bring the ratio to about 74%, but the files do not confirm it. The second UNITID (201946) has 1 row, in 2022, for $0.5M.

### Limits of this evidence

- The UNITIDs come from NCSES's own assignments in the Federal S&E Support and GSS files. They have not been checked against IPEDS. Package E does that.
- GSS supports 7 of the 8. It lists Scripps under the placeholder 999999, so Scripps helps only the federal join.

## 3. Match rates

| Measure | Plan: today → with 8 | Reproduced | Result |
| --- | ---: | ---: | --- |
| Federal dollars, FY 2023 | 78.5% → 84.0% | 78.46% → 84.01% | Same |
| Federal dollars, FY 2010 | 80.2% → 88.9% | 80.22% → 88.95% | Same, given rounding |
| Federal institutions, all years | not given | 38.6% → 38.9% | 1,034 → 1,042 of 2,679 |
| GSS graduate headcount, 2024 | 91.9% → 97.1% | **91.75% → 97.04%** | **Plan corrected, see below** |

### Why the GSS figures differ

The plan's query counted first-year full-time students twice. GSS reports them as a separate line, but they are already in the full-time total. Including that line gives a denominator of 1,011,678 and reproduces the plan's 91.9% → 97.1% exactly. The correct base is full-time plus part-time, 818,078, which gives 91.8% → 97.0%. The plan is corrected in the same commit as this note.

### One caution about both measures

The existing receipt counts a UNITID as matched if HERD carries it in **any** year from FY 2010 on. Requiring the **same** year gives lower figures: 76.4% → 81.9% for FY 2023 federal dollars, and 89.5% → 94.8% for 2024 GSS headcount. The gain is about the same. I propose keeping the current definition as the headline and printing the same-year figure beside it.

## 4. Design

**The plan suggested adding `resolved_unitid` to the spine. That needs a small change.** The spine has one row per UNITID, so the column would only repeat its key. HERD institutions without a UNITID have no row there at all. Two pieces are needed instead.

**1. A new reviewed input file, one row per HERD institution:** `crosswalks/_shared/herd_unitid_resolutions.csv`

| Column | Content |
| --- | --- |
| `herd_institution_id` | HERD ID, such as `029977` |
| `herd_inst_name_long` | Latest HERD name |
| `resolved_unitid` | The accepted UNITID |
| `resolution_method` | `reviewed_ncses_assignment` for all 8 |
| `resolution_scope` | `comparable` or `herd_broader` |
| `valid_from_year` | 2010 for all 8 |
| `other_unitids` | Related UNITIDs that are not mapped, such as `243762` |
| `decision_rationale` | Evidence and any grain note |

**2. Five new columns at the end of the spine,** filled only on the 8 matching rows:

- `resolved_herd_institution_id`
- `resolved_herd_name`
- `resolution_method`
- `resolution_scope`
- `resolution_rationale`

The existing 8 spine columns keep their current values. In particular, `joins_herd_erab` stays `no` for these rows, because it describes HERD's own column. Native and resolved matches therefore stay distinguishable.

**Cincinnati** would be `herd_broader`, with the rationale saying that this is suspected, not confirmed.

**The build stops if:**

- a listed HERD institution has a UNITID of its own in any year from FY 2010
- a resolved UNITID is used by another HERD institution, is missing from the spine, or appears twice
- a rationale is empty
- any HERD name variant of the 8 is missing from the offer file or not marked `resolved`

**Type mismatch to document:** `ipeds_unitid` is text in HERD and a number in both Federal S&E Support parquets. GSS `unitid` is text. Joins need a cast. This package does not change those types.

## 5. Files that would change

| File | Change |
| --- | --- |
| `crosswalks/_shared/herd_unitid_resolutions.csv` | New: the 8 reviewed decisions |
| `etl/build_fedsupport_identity_spine.py` | Reads the new file, runs the checks, adds the columns and new receipt sections |
| `crosswalks/_shared/institution_identity.csv` | Rebuilt: 5 new columns, same 2,679 rows |
| `crosswalks/_shared/herd_unitid_backfill_offer.csv` | Rebuilt: every name variant of the 8 gets the status `resolved`; HERD ID added |
| `validation/reports/fedsupport/identity_spine_match_rate.md` | Rebuilt: before and after rates, GSS rate, corrected §1 |
| `docs/methods_notes/fedsupport/discontinuities.md` | Updates 78.4% and the multi-campus sentence |
| `CLAUDE.md` §4 | Records the exception. Diff shown to the Maintainer before commit |
| `seeds/overrides.md` | The entry in section 8, once approved |

**Correction to §1 of the receipt.** It says five institutions have no single clear UNITID. That holds for Texas A&M and Connecticut. For Johns Hopkins, Ohio State and Cincinnati, the second UNITID has 4, 17 and 1 rows, none in FY 2023.

**Files that must not change**

- All 8 parquets. `herd_panel.parquet` must keep the v4.1.0 SHA-256, `f50f8c87714be657414e1c8985ef2483ec5d64da328b5fd6a22c24fdbc42230b`.
- HERD's `ipeds_unitid` column. The generator only reads the HERD panel.
- `etl/build_herd_panel.py`, `etl/build_herd_personnel.py` and the GSS builders.

README, `.zenodo.json` and `CITATION.cff` change once for v4.2.0, not in this package.

## 6. Checks before it is done

- [x] All 8 rows carry a verdict and a rationale.
- [x] Existing spine columns are identical for all 2,679 rows.
- [x] All 8 parquet hashes match `data/harmonized/MANIFEST.md`.
- [x] Native rates are unchanged at 38.6% and 78.5%. Resolved rates are 38.9% and 84.0%.
- [x] GSS 2024 is 91.8% → 97.0% on a total of 818,078.
- [x] Each build check fails when given a deliberately bad row.
- [x] Two builds are byte-identical, and the text files pass the runbook's validity gate.
- [ ] The receipt is rerun after package B, because the federal file will change.

## 7. Decisions for the Maintainer

All five were approved as recommended on 2026-12-22.

1. **Verdicts.** Accept the 8 as marked in section 2?
2. **Second UNITIDs.** Leave Connecticut's 243762 and Texas A&M's System Office (228732) unmapped, and name them in the rationale? *Recommended.* Which campuses belong to which HERD record is package E's question. Mapping 243762 now would add 0.16 points.
3. **Design.** Use the new input file plus five spine columns in place of a `resolved_unitid` column in the spine?
4. **GSS figure.** Publish 91.8% → 97.0% in place of the plan's 91.9% → 97.1%?
5. **Override entry.** Approve the text below?

## 8. Draft entry for `seeds/overrides.md`

Approved for `seeds/overrides.md`. This replaces the first draft in section 8 of the plan.

> - **2026-12-22 — HERD UNITID backfill: 8 institutions released from the IPEDS gate.**
>   - *Position overridden:* the 2026-06-02 disposition that backfill is offer-only and waits for IPEDS (#4), because the large institutions with no UNITID are multi-campus.
>   - *Decision (Maintainer):* resolve 8 institutions now, in `crosswalks/_shared/herd_unitid_resolutions.csv` and new spine columns. HERD's `ipeds_unitid` and every parquet stay unchanged. The other 28 institutions still wait for IPEDS.
>   - *Reasoning:* the multi-campus reading does not hold for Johns Hopkins, Ohio State or Cincinnati, whose second UNITIDs have 4, 17 and 1 rows. It does hold for Texas A&M and Connecticut, which are resolved to the main campus with a grain note. FY 2023 federal dollar match rises from 78.5% to 84.0%.
>   - *Limit:* a match identifies the institution, not equal scope. Five of the 8 are marked `herd_broader` and should not be used for obligation-to-spending ratios without adjustment.
>   - *Kill condition:* IPEDS identity work shows that any of the 8 maps to the wrong institution. Withdraw that row and review the method for the rest.

## 9. Additions at sign-off

1. **Match on HERD institution ID, not name.** The offer file is keyed by name, and names change between years. From FY 2010 the 8 institutions have 11 names: Texas A&M has three, Ohio State has two and the rest have one. Vanderbilt and two of the Texas A&M names were not in the file. All 11 are now listed and marked `resolved`, and the build checks this.
2. **Date the Texas A&M scope note.** The rationale says that `herd_broader` rests on the FY 2013 change and that FY 2010–2012 had a narrower scope.
3. **Correct the GSS figure** to 91.8% → 97.0%, here and in the plan.
