# Dataset plan after HERD FY 2025: updates and additions

- **Date:** 2026-12-22
- **Status:** approved by the co-owner (Maintainer) on 2026-12-22; ready to dispatch
- **Baseline:** local working folder at v4.1.0
- **Audience:** the Code team (orchestrator, Skipper, Vision)

This is a plan. No code, data, doctrine or metadata was changed when it was written.

## 1. Approved decisions

| # | Decision | Approved | Effect on existing doctrine |
| --- | --- | --- | --- |
| 1 | Resolve 8 HERD UNITIDs now, in new spine columns | Yes | Amends CLAUDE.md §4: HERD backfill no longer waits for IPEDS for these 8 |
| 2 | Reopen the Survey of Earned Doctorates (SED), test only | Yes | Amends CLAUDE.md §1 "SED deferred as person-grain". A build still needs the gate in package F to pass |
| 3 | Start IPEDS with institution identity only | Yes | Finance and Human Resources are decided after v5.0.0 |
| 4 | Ship packages A–D together as v4.2.0 | Yes | If the federal export is delayed, ship A, C and D without B |

Decisions 1 and 2 change recorded positions, so log them under CLAUDE.md §12. Draft entries are in section 8.

Approval covers building the packages. Pushing, tagging and minting a DOI stay with the Maintainer, under `docs/release_runbook.md`.

## 2. Order of work

| Package | Release | Depends on | Can start |
| --- | --- | --- | --- |
| A. GSS Fall 2025 | v4.2.0 | None | Now |
| B. Federal S&E Support FY 2024 | v4.2.0 | A person to run the export | Now |
| C. GSS field names | v4.2.0 | NCSES technical tables | Now |
| D. Resolved UNITIDs | v4.2.0 | None | Now; rerun the receipt after B |
| E. IPEDS institution identity | v5.0.0 | D | After v4.2.0 |
| F. SED test, then build | v6.0.0 | Build needs E | Test now |
| G. Research Facilities | v7.0.0 | E and the January release | After 2027-01-12 |

F and G take their version numbers in the order they ship. If the SED gate fails, G becomes v6.0.0.

## 3. Packages for v4.2.0

### A. GSS Fall 2025

**Task:** extend `gss_support`, `gss_race` and `gss_pd_nfr` from 2024 to 2025.

- NCSES released the data on 2026-11-18 (NSF 27-303) and reports no major changes. Public use files are listed for 1972–2025.
- Hash any reissued earlier-year files against `data/raw/MANIFEST.md`. If they differ, itemize the changes as the HERD FY 2025 report did.

**Correct the 2024 explanation.** `docs/methods_notes/gss/reconstructive_harmonization_gss.md` says the FY 2024 institution dip is a "still-collecting cycle" and calls coverage preliminary. NCSES gives a different cause: an eligibility review removed 53 institutions, which held 0.8% of 2023 graduate students.

- In the panel, 56 UNITIDs present in 2023 are absent in 2024. They held 7,382 graduate students, or 0.9%.
- Rewrite the paragraph as a named frame change and add a short 2023–2024 decomposition. Reconcile 56 against NCSES's 53.
- NCSES also says the 2024 public files include the removed institutions. The panel does not show them, so check whether the build drops their rows.

**Done when**

- [ ] The 2025 graduate total equals 796,304 (published in NSF 27-307).
- [ ] The 2024 total still equals 818,078, which the current panel reproduces.
- [ ] Postdoc and nonfaculty researcher totals match the 2025 tables.
- [ ] The 2024 paragraph is corrected and the decomposition is published.

### B. Federal S&E Support FY 2024

**Task:** replace the FY 1971–2023 export with a full FY 1971–2024 export, then rebuild both parquets.

- NCSES released the data on 2026-06-24 (NSF 26-320).
- **Manual step:** export from `ncsesdata.nsf.gov/builder/fss`. A person will probably have to run it. Use the same 10 columns as the current file and record the access date, query and SHA-256.
- Export every year, not only FY 2024. NCSES corrects earlier years and says to use only the latest publication.
- Record the FY 2024 imputation (three DOD offices, one DOE office). The Library of Congress did not respond.

**Done when**

- [ ] FY 2024 higher-education obligations match the published table within rounding (about $46.9B, down 4.3%).
- [ ] FY 1971–2023 revisions are itemized by year.
- [ ] The coverage receipt and match-rate receipt are regenerated.

### C. GSS field names

**Task:** replace count-matched names with documented ones, and fill older codes where a document exists.

| Years | Graduate headcount without a field name |
| --- | ---: |
| 1972 | 16% |
| 2016 (highest) | 34% |
| 2017–2019 | 11% |
| 2020–2024 | 0% |

- **Current codes:** Table A-6 on the 2025 GSS page maps codes to fields. Table A-5 maps CIP codes to GSS codes.
- **Older codes:** the page points to 2020 technical tables A-17, A-18a and A-18b, and to the 2017 technical notes.
- Leave a code NULL if no NCSES document names it. Do not infer names.

**Done when**

- [ ] Every named code cites a table in `decision_rationale`.
- [ ] Any count-matched name that proves wrong is listed in the release notes.
- [ ] The remaining gap is published by year.
- [ ] "Provisional" is removed only for confirmed codes, in every file that carries the caveat.

### D. Resolved UNITIDs

**Why:** in FY 2025, 36 HERD institutions have no UNITID. They hold $15.3B, or 12.3% of R&D. Eight can be resolved from UNITIDs already in the other two panels.

| HERD `institution_id` | Institution | Proposed UNITID | FY 2025 R&D ($M) | Check before accepting |
| --- | --- | ---: | ---: | --- |
| 029977 | Johns Hopkins University | 162928 | 4,531 | Second UNITID has 4 federal rows, none in FY 2023 |
| 008802 | Ohio State University | 204796 | 1,677 | Second UNITID has 17 rows, the last in 2014 |
| 003632 | Texas A&M, College Station and Health Science Center | 228723 | 1,433 | Several UNITIDs; HERD includes the Health Science Center |
| 353086 | Vanderbilt University and Medical Center | 221999 | 1,404 | HERD includes the medical center |
| 008805 | University of Cincinnati | 201885 | 738 | Second UNITID has 1 row |
| 008718 | University of Connecticut | 129020 | 481 | A real second UNITID (243762) had $76M in FY 2023 |
| 022635 | Scripps Research Institute | 435338 | 450 | GSS uses the 999999 sentinel in all 11 years it appears, so this helps only the federal join |
| 003210 | Oregon State University | 209542 | 395 | None found |

Expected effect, computed from the v4.1.0 parquets:

| Measure | Today | With the 8 |
| --- | ---: | ---: |
| Federal dollars matched to HERD, FY 2023 | 78.5% | 84.0% |
| Federal dollars matched to HERD, FY 2010 | 80.2% | 88.9% |
| GSS graduate headcount matched to HERD, 2024 | 91.8% | 97.0% |

*Corrected 2026-12-22: the GSS row first read 91.9% and 97.1%, which counted first-year full-time students twice.*

*Later rates: NCSES's FY 2024 release lowered the FY 2023 figures. Current rates are in `validation/reports/fedsupport/identity_spine_match_rate.md`.*

**Rules**

- Add columns such as `resolved_unitid`, `resolution_method` and `decision_rationale` to the shared spine. Names are the team's choice.
- Never write into HERD's `ipeds_unitid`.
- Where HERD covers more than the UNITID does, state that in the rationale. A match does not mean equal scope.
- Correct `identity_spine_match_rate.md` §1 through its generator. It calls these institutions multi-campus, which the rows do not support for Johns Hopkins, Ohio State or Cincinnati.

**Done when**

- [ ] All 8 rows are accepted or rejected with a rationale.
- [ ] Institution and dollar match rates are republished, before and after.
- [ ] `herd_panel.parquet` is byte-identical to v4.1.0.

### Documentation corrections for v4.2.0

- [ ] README: the deposit ships eight harmonized parquets, not three.
- [ ] CLAUDE.md §1: GSS shipped in v4.0.0; it is not the next action.
- [ ] CLAUDE.md §4: HERD UNITID coverage runs to 2025, not 2024.
- [ ] README, `.zenodo.json`, `CITATION.cff`: new year ranges and version, before the tag.

CLAUDE.md edits are doctrine. Show the Maintainer the diff before committing.

## 4. Package E: IPEDS institution identity (v5.0.0)

**Scope:** the yearly directory only: UNITID, name, state, OPEID, control, level, openings, closures and mergers.

**Jobs, in order**

1. Confirm or reject the 8 resolved UNITIDs.
2. Resolve or explain the other 28 institutions with no UNITID.
3. Document system and campus relationships, starting with Maryland, Colorado, Nebraska, Texas A&M and Connecticut.
4. Extend HERD identity before 2010.

**Head start on job 4.** Carrying each native UNITID back through HERD's own institution ID covers 75–80% of R&D dollars in every year from 1975 to 2009.

- Most large gaps are "all campuses" records: Michigan, Penn State, Minnesota, Purdue, Indiana and Rutgers.
- Vanderbilt changes ID (003535 before 2010, 353086 after), so it will not carry back automatically.
- Label carried-back links as inferred until IPEDS confirms them.

**Sources:** the 2025–26 fall files are provisional (2026-07-28). The 2024–25 fall files are final (2026-09-08). Prefer final files and pin the vintage. Confirm the system, merger and UEI columns in the data dictionary first.

**Done when**

- [ ] All 36 institutions are resolved or have a published reason.
- [ ] Pre-2010 links are confirmed, rejected or left inferred, with dollar coverage by year.
- [ ] A pre-2010 join between HERD and Federal S&E Support is published with both match rates.

**Not in scope:** Finance, Human Resources, enrollment, student aid.

## 5. Package F: Survey of Earned Doctorates

**Why it was reopened:** the NCSES data explorer lists "Doctorate Recipients by Institution" for 1958–2025. The repo deferred SED as person-level data.

**Step 1, test only (approved).** Export one institution table from `ncsesdata.nsf.gov/builder/sed` and report:

- whether it carries a UNITID or only names
- whether institution by field is available
- the share of cells and doctorates suppressed
- the share of doctorates that match the spine

**Gate:** at least 95% of doctorates match by institution, and suppression does not prevent institution totals. The 95% threshold is proposed here, not taken from doctrine. If the gate fails, stop and report.

**Step 2, build (only if the gate passes).** Reconcile national totals by year. Treat the 2021 field taxonomy change as a decomposition object. Never fill suppressed cells.

**Fallback:** IPEDS Completions. It carries UNITID but defines doctorates differently, so it needs its own approval.

Use public tables only. Do not use SED restricted data.

## 6. Package G: Science and Engineering Research Facilities

- FY 2025 is scheduled for 2027-01-12. The survey runs every two years.
- FY 2023 covered 602 institutions with at least $1M in R&D, using HERD as the frame.
- Public files start at FY 2003. NCSES advises against field comparisons with years before FY 2007.
- Check first which institution ID the files carry.
- Keep the gaps between survey years. Do not interpolate.

**Done when**

- [ ] FY 2025 published totals match.
- [ ] Frame and field changes are documented.
- [ ] The match rate to HERD is published.

## 7. Rules for every package

- Start with a scope note and wait for Maintainer sign-off before new loader or schema work.
- Test for duplicate rows at the declared grain. The v4.0.1 defect passed every total check.
- Set a minimum institution count per file. The truncated FY 2020 HERD file raised no error.
- Compare earlier years with the previous build and publish the differences.
- Run the determinism and text-validity gates in the release runbook.
- Convert xlsx once, at acquisition (CLAUDE.md §3). Add no runtime dependency.
- Update Zenodo metadata before the tag. It is permanent.

**Held for later:** NIH ExPORTER (best next candidate, after IPEDS), OpenAlex (now CC0, so the licensing objection no longer applies), Federal Funds for R&D, and the FFRDC R&D Survey. Carnegie designations are a lookup only, once reuse terms are confirmed.

**Declined:** IPEDS enrollment and student aid, the Survey of Doctorate Recipients, and the National Survey of College Graduates.

## 8. Draft entries for `seeds/overrides.md`

For the Maintainer to review; not yet applied.

> **2026-12-22 — HERD UNITID backfill: partial release from the IPEDS gate.**
> *Previous position:* backfill is offer-only and waits for IPEDS (#4), because the large institutions are multi-campus.
> *Decision (Maintainer):* resolve 8 institutions now, in new spine columns. HERD's native column stays unchanged.
> *Reasoning:* row counts show one dominant UNITID for most of the 8. FY 2023 dollar match rises from 78.5% to 84.0%.
> *Kill condition:* IPEDS identity work shows that any of the 8 maps to the wrong institution. Withdraw that row and review the method.

> **2026-12-22 — SED reopened for a test.**
> *Previous position:* SED is deferred because it is person-grain and does not join the spine.
> *Decision (Maintainer):* run a one-table test. No build is authorized until the gate passes.
> *Reasoning:* the NCSES data explorer lists public counts by institution for 1958–2025.
> *Kill condition:* fewer than 95% of doctorates match by institution, or suppression prevents institution totals.

## 9. Check before starting

- **GitHub and Zenodo were not reviewed.** Confirm that this folder matches the public v4.1.0 release.
- **No new source file was downloaded.** Layouts for GSS 2025, SED and Facilities are unconfirmed.
- **The SED listing was seen in search results only.** The explorer page did not load.

## 10. Sources

Agency pages were read in December 2026. Join figures were computed from the v4.1.0 parquets.

- [NCSES release schedule](https://ncses.nsf.gov/schedule-of-release-dates)
- [GSS 2025](https://ncses.nsf.gov/surveys/graduate-students-postdoctorates-s-e/2025) and [NSF 27-307](https://ncses.nsf.gov/pubs/nsf27307)
- [Federal S&E Support FY 2024](https://ncses.nsf.gov/surveys/federal-support-survey)
- [SED 2025](https://ncses.nsf.gov/surveys/earned-doctorates/2025)
- [Research Facilities FY 2023](https://ncses.nsf.gov/surveys/science-engineering-research-facilities/2023)
- [IPEDS release schedule](https://nces.ed.gov/ipeds/survey-components/data-release-schedule)
- [OpenAlex snapshot](https://help.openalex.org/access/snapshot/)
