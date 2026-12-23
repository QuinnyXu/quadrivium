# Federal S&E Support — methodological discontinuities (FY1971–FY2024)

*Reconstructive Harmonization applied to the NSF Survey of Federal Science and
Engineering Support to Universities, Colleges, and Nonprofit Institutions
(Federal S&E Support), full-series Build Table export.*

This note is written for the cold reader who wants to use the 54-year
funding-IN series — federal S&E obligations to individual institutions — and
join it to HERD's expenditure-OUT panel without misreading what changes across
five decades. Machine-readable receipts are the sources of truth and live in
`validation/reports/fedsupport/`; this prose translates them.

## The series, and the one thing a reader must not do

The Federal S&E Support module is **$2.3B (FY1971) → $46.9B (FY2024)**, down 4.3% from $49.0B in FY2023, of
federal S&E obligations to higher-education institutions, one row per
`year × department × agency × broad/detailed activity × institution × type ×
state`, carrying a **native IPEDS UnitID**. The dollars are on a **federal
fiscal-year obligation basis** — *not* the institution reporting-year
expenditure basis HERD uses. The funding-IN ↔ expenditure-OUT join is therefore
not a free same-year join; the timing seam is a decomposition object (HD 3.6
Seam A), and every row carries an FY-basis flag so the gap is never read as
funding-conversion efficiency.

## Contribution-decomposition: what crosses each discontinuity

This note names and sizes six discontinuities. None is a coverage *defect*;
each is a documented break a reader can use either side of.

**1. Identity is native and near-complete — there is no name-only era.**
The Build Table carries a native IPEDS UnitID across all 54 years, so the MVP's
name-reconstruction is retired. On the join universe (academic institutions +
academic consortia), **UNITID covers 90.1–97.7% of dollars each year
through FY2015 and 89.0–90.2% from FY2016** — no early-era collapse. The join residual has two
sides. In FY2024, 10.6% of dollars are rows NCSES marks `No match`, with no UNITID
to join on. The rest is **HERD-side**, mainly institutions whose HERD era-B row carries a NULL `ipeds_unitid`
(scoping §6.3). FedSupport→HERD joins on the native UNITID at **78.0% of FY2024
dollars**, and at **83.8%** with the 8 UNITIDs reviewed and accepted on 2026-12-22
(Johns Hopkins, Ohio State, Texas A&M, Vanderbilt, Cincinnati, Connecticut,
Scripps, Oregon State).

| Federal dollars matched to HERD | Native UNITID | With the 8 |
|---|---:|---:|
| **FY2024, headline** | **78.0%** | **83.8%** |
| FY2024, same year | 75.8% | 81.6% |
| **FY2023, headline** | **78.0%** | **83.6%** |
| FY2023, same year | 76.4% | 81.9% |

**The headline counts a UNITID that HERD used in any year since 2010; a join by
institution and year gets the same-year rate.** Versions of this note before v4.2.0
gave higher FY2023 rates; point 5 explains the change.

A match identifies the institution, not equal scope: five of the 8 are marked
`herd_broader`, and Texas A&M and Connecticut appear under several campus UNITIDs
on the FedSupport side. The rest of the HERD-side gap is gated to the IPEDS cycle
(dataset #4). Decisions: `crosswalks/_shared/herd_unitid_resolutions.csv`. Receipt:
`identity_spine_match_rate.md`.

> **A correction worth stating plainly.** An earlier scope pass reported
> early-era coverage at ~65% with a cliff at FY1998/99. That was a **universe
> artifact** — it counted FFRDCs (whose UNITID is "not applicable" by design)
> in the denominator. On the join universe the early era is well-covered
> (90.1–96.8%); the FFRDC boundary is real but belongs to the FFRDC universe
> (point 2). Caught by an independent recompute on the correct universe; see
> `coverage_discontinuity.md` and `seeds/overrides.md`.

**2. The FFRDC reporting boundary (FY1998/99) — a separate universe.**
University-administered FFRDCs (national labs like APL, JPL, Lincoln Lab) were
reported in this survey's academic universe through **FY1998** — ~**29% of
(academic + FFRDC) dollars in FY1971**, declining to ~19% by FY1998 — then
**drop out entirely from FY1999**. This is a real structural break, but it is an
FFRDC-universe event: FFRDCs are not IPEDS institutions and are excluded from
the HERD join by design. We carry them in the long artifact (institution type =
`Academic FFRDC` / `Nonprofit FFRDC`, UNITID status = `na_ffrdc`) so the break
is visible and quantified, not silently mixed into the higher-ed series.

**3. Two modest coverage steps, decomposed (not population growth).**
Within the join universe, dollar coverage steps **97.0% → 93.5% at FY2008/09**
and **93.3% → 89.5% at FY2015/16**. Both are driven by *continuing*
institutions, not new entrants (new institutions contribute <$5K of each
~$1.3–1.5B unmatched-dollar increase):
- **FY2008/09** coincides with the **ARRA surge ($28.6B → $35.9B)**. The drop is
  ARRA dollars flowing into *pre-existing* system-level `no_match` attributions
  (U. Michigan, Pittsburgh, Rutgers — Seam-B system rows), **not** new
  unmatched recipients. ARRA is a dollar amplifier of the existing Seam-B set.
- **FY2015/16** is a **back-assignment vintage**: 21 continuing institutions
  recoded matched → no-match, **Johns Hopkins alone (~$1.1B) ≈ 87% of the step.**

This mirrors the HERD 2008→2011 four-driver decomposition (real growth /
definitional / population / residual): here the live drivers are real growth
(ARRA) and back-assignment vintage; population expansion is nil.

**4. Roster and taxonomy churn across 54 years.**
Departments come and go — defunct: Office of Economic Opportunity (1971–74),
Labor (→2017), Housing & Urban Development (→2019); new: Education (1980→),
Homeland Security (2003→), Justice (1996→). The **broad activity split is
era-invariant** (two values — *Research and development* vs *S&E support
activities* — across all 54 years), which is what lets us isolate the
like-for-like R&D-obligations counterpart to HERD federal R&D expenditure;
the *detailed* activity taxonomy does shift (e.g. *Other support for S&E*
retired after FY2020; the DOD detail split in FY1994). Raw department / agency /
detailed-category labels are preserved verbatim in the long artifact.

**5. Nebraska became one record in FY2023, with no UNITID.**
After a realignment on 22 June 2023, the Lincoln campus, the Medical Center and
Central Administration report together in both surveys. Neither survey gives the
merged record a UNITID, and NCSES removed the three old ones from FY2023 in the
export used here. That is **$238.2M in FY2023 and $203.3M in FY2024** that a UNITID
join misses, and it explains the whole fall in the FY2023 match rate, from 78.5% to
78.0% (84.0% to 83.6% with the 8).

- **To join the merged record**, use the reviewed link in
  `crosswalks/_shared/record_links_without_unitid.csv` (HERD ID 102130). Counting it,
  the match is **84.2% in FY2024 and 84.1% in FY2023**. It is not in the headline.
- **To compare with FY2022 and earlier**, add the three former records. Under
  UNITID 181428, the federal file names the Medical Center "U. Nebraska, Omaha".
  The Omaha campus has the same name under UNITID 181394, so select by UNITID.
  Central Administration also has rows with no UNITID in FY2017–FY2022;
  select it by name.
- The merged record is not in `fedsupport_institution_year.parquet`, which holds
  only rows with a UNITID.

**6. Defense money moved between agencies in FY2021–FY2023.**
In the FY2024 release NCSES moved **$147.1M from "Department of Defense, other" to the
Air Force**: $42.9M in FY2021, $31.4M in FY2022 and $72.8M in FY2023, at 15
institutions. Its notes do not mention the change. Air Force and "other" figures for
those years therefore differ from v4.1.0. Defense totals do not, beyond $1K of
rounding per institution.

## Smaller things to know

- **FY2024 includes imputed data.** NCSES imputed three Defense offices and one
  Energy office from each institution's share in the previous survey. It does not
  name them or mark the rows, so we cannot flag them. The Library of Congress did not
  report.
- **One state label is wrong for one institution.** NCSES renamed "Trust Territory of
  the Pacific Islands" to "Northern Mariana Islands" in 101 rows. We keep its label,
  but 13 of those rows (FY1977–FY1986) are the College of Micronesia-FSM, which is in
  the Federated States of Micronesia, an independent country.
- Every changed row before FY2024 is listed in
  `docs/fedsupport/fss_fy2024_prior_year_changes.csv`.

## Validation receipt

The full-series export **reconciles to the published higher-ed Table 12
grand-total anchors** (academic + consortium): FY2024 **$46,854,364K vs
$46,854,308K (+56, +0.000%)**, with all 1,125 institutions within $4K; FY2020–FY2023 within sum-of-rounded-rows
tolerance (≤0.009%). The export therefore supersedes the four FY2020–FY2023
Table 12 slices, which are retained as audit siblings. Both harmonized parquets
rebuild bit-identically (two-build SHA, §3). Receipts:
`anchor_reconciliation` (the overlap and full series), `identity_spine_match_rate`
(join), `coverage_discontinuity` (the corrected per-year coverage and its
decomposition).
