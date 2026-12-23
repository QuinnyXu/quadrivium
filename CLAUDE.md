# quadrivium — Project Anchors

This file is auto-loaded by Claude Code at session start. It carries the locked decisions for the quadrivium open-source data infrastructure project. The agents (`skipper`, `vision`) are portable across projects; the project-specific anchors live here.

When an agent invokes, treat everything below as background context they share. Agents should reference these anchors by section name when defending a decision (e.g., *"per CLAUDE.md §4 codeset-extension policy, empirically-surfaced undocumented codes default to exclude + footnote"*).

---

## 0. Agent team — scales with project stage

Quadrivium uses a stage-scaled agent team. The current team is intentionally lean; lenses are added when their concern earns a slot.

- **Stage 1 (current — open datasets):** Skipper (engineering) + Vision (strategy). Audience is the self-selecting cold reader (data journalist, IR director, scholar) who arrives at the deposit via search or citation — README clarity and methods-note voice are owned by the Maintainer at this stage with Skipper / Vision review.
- **Stage 2 (planned — platform):** + audience-design agent. When quadrivium becomes a platform with users (e.g., a public query interface or dashboard), the audience-design problem becomes genuine and earns a dedicated lens.
- **Stage 3 (planned — commercial analytics):** + possible additional lens (product / customer-development) if the commercial surface requires it. TBD when Stage 3 work earns the slot.

Agent definitions live under `.claude/agents/` and are gitignored as personal working tools (see §10).

---

## 1. Project mission

Quadrivium harmonizes U.S. higher-education survey data into reproducible analytical panels that a cold reader can use without misreading the methodological discontinuities in the underlying data.

**Current scope.** NSF HERD (Higher Education Research and Development survey), FY 1972–2025. The financial panel (`data/harmonized/herd_panel.parquet`) covers FY 1975–2025 field-level R&D expenditure data across the 2010 instrument redesign; the personnel sibling (`data/harmonized/herd_personnel.parquet`) covers Q15 headcount + Q16 FTE for FY 2022–2025; the Q4/Q5 attribute sibling (`data/harmonized/herd_panel_attributes.parquet`) carries medical-school and clinical-trials share / value columns.

**Roadmap.** The **Federal S&E Support module** (institution-level federal S&E funding to individual higher-education institutions, drawn from the Survey of Federal Science and Engineering Support to Universities, Colleges, and Nonprofit Institutions) — the funding-IN counterpart to HERD — shipped as **v2.0** (FY2020–2023 Table 12 slice); re-based to the full FY1971–2023 NCSES Build Table series at **v3.0** and extended to FY2024 in v4.2 (see *The analytical thread* below). **Dataset #3, NSF GSS** (Survey of Graduate Students and Postdoctorates in S&E), the human-capital / Tier-1 face of the funding→productivity thread, shipped as **v4.0** and covers 1972–2025 since v4.2 — **GSS-first**. SED was reopened on 2026-12-22 for a one-table test, because NCSES lists doctorates by institution; no build until the test passes. **Dataset #4 is the IPEDS IC snapshot** — the authoritative-identity spine backfill for the class-(a) NULL-UNITID tier — sequenced *after* GSS rather than before it. This **inverts the prior roadmap ordering** (IPEDS was sequenced ahead of GSS); the divergence from the principal's initial A-then-B lean and its evidentiary basis are recorded in `seeds/overrides.md` §12 (2026-05-31). **IPEDS #4 is the next dataset** (`docs/dataset_plan_post_herd_fy2025.md`). Other NCSES surveys follow as the contribution-process matures. Each migration applies the Reconstructive Harmonization methodology to that survey's discontinuities; the schema and validation patterns adapt to the survey's structure, the methodology does not.

**The analytical thread.** Quadrivium's datasets compose around one organizing picture — *where research funding comes from, where it lands, and what it produces* — three faces joined on the institution-year. HERD covers expenditure-OUT (R&D spent, by institution / field / source class). The Federal S&E Support module covers funding-IN, completing the funding-IN ↔ expenditure-OUT join on the HERD institution-year hub. The obligation-vs-expenditure seam between them (federal-FY commitments vs. institution-FY spending) is itself a Reconstructive Harmonization clause-(b) decomposition object, not a free join.

**Productivity scope (near-term = funding-conversion efficiency).** "Productivity" is scoped by what the harmonizable survey data can actually carry, as a tiered ladder — and the deposit claims only the near-term tier:

- **Near-term — funding-conversion efficiency.** The obligation-to-expenditure gap (committed dollars vs. spent dollars), a byproduct of joining funding-IN to expenditure-OUT on the hub. This is the only productivity face the harmonizable data supports today, and the deposit claims no more.
- **Shipped as dataset #3 (Tier 1) — human-capital productivity.** PhDs produced / researchers trained per research dollar (NSF GSS — GSS-first); NCSES-native, shared keyspace. GSS counts people enrolled and employed, not PhDs awarded; PhD counts need SED. SED was reopened on 2026-12-22 for a one-table test, because NCSES lists doctorates by institution; no build until the test passes.
- **Deferred (Tier 3) — output productivity.** What dollars actually *produce* (publications, citations, patents). Out of near-term scope: it requires non-survey data with incompatible licensing (Web of Science collides with the CC-BY-4.0 data posture) or a separate entity-resolution build (USPTO, NIH RePORTER). Named so the boundary is explicit; **the deposit does not measure output productivity.**

**Three-stage trajectory.** Stage 1 (current) is open-source harmonization of survey datasets. Stage 2 is a platform on top of the harmonized data (interactive query, comparative panels). Stage 3 is commercial analytics built on the platform. Stages 2 and 3 are not built now; they are the durable framing of where the project goes, recorded here so scope decisions can be evaluated against the trajectory rather than the current step alone.

## 2. Methodology — Reconstructive Harmonization

Quadrivium's methodological signature, owned-term:

> "Reconstructive Harmonization is the methodological signature of this program. We take operational data that has methodological discontinuities — era boundaries in survey instruments, encoding shifts, taxonomy redesigns, infrastructure changes — and:
>
> (a) reconstruct what each era can support on its own terms (rules, crosswalks, validated reconstructions);
>
> (b) decompose what crossing the discontinuity actually involves into named, quantified components (real growth, definitional change, population expansion, residual unmeasurables);
>
> (c) publish both the reconstruction and the decomposition with sufficient documentation that a cold reader can use either without misreading the discontinuity.
>
> Reconstructive Harmonization is not a bridge. It is the discipline of making operational data legible across discontinuities by being precise about what is reconstructible, what is decomposable, and what remains unmeasurable."

The HERD methods note (`docs/methods_notes/reconstructive_harmonization.md`) applies the methodology to the 2010 HERD era boundary. The era-B reconstruction rule (clause (a)) lives in `crosswalks/era_b_reconstruction_rule.yaml`. The four-driver decomposition of the 2008→2011 institution-total residual (clause (b)) is in `validation/reports/era_reconciliation_2008_2011.md` plus the three diagnostic reports. Future dataset migrations carry the same methodology forward.

## 3. Technical stack and reproducibility contract

- **Python 3.12.10 + DuckDB + Parquet.** `uv` 0.11.8 with `pyproject.toml` + committed `uv.lock`.
- **Runtime deps** (exact only): `duckdb==1.5.2`, `pypdf==6.10.2`.
- **Dev group `charts`** (exact only): `matplotlib==3.9.2`. For methods-note figures, not deposit runtime.
- **Dev group `dev`** (exact only): `pytest==8.3.3`. For test runs when tests exist.
- Lockfile covers all groups and is a deposit artifact.

**Reproducibility contract.** A deposit consumer reproducing the harmonized panel installs runtime deps only (`uv sync`). A consumer reproducing the methods-note figures installs the `charts` group additionally (`uv sync --group charts`). A consumer running tests installs the `dev` group.

```bash
uv sync
uv run etl/acquire_herd_2020_repair.py       # one-time FY 2020 CSV repair (acquisition)
uv run python etl/build_herd_panel.py        # rebuild financial + attribute parquets
uv run python etl/build_herd_personnel.py    # rebuild personnel parquet
```

Raw NSF HERD zips live in `data/raw/herd/` (gitignored, SHA-256s tracked in `data/raw/MANIFEST.md`). The loader extracts on read. Harmonized outputs land in `data/harmonized/`. NCSES reference PDFs in `data/reference/` carry their own MANIFEST.

**Cold-reader contract.** A reader with the lockfile, the raw zips named in `data/raw/MANIFEST.md`, and the NCSES reference PDFs in `data/reference/` reaches the same harmonized parquet bit-equivalently (modulo parquet writer determinism on a fixed input-and-code-version pair).

**Acquisition-format lock (HD 3.1, locked).** Source tables that arrive as `xlsx` are converted **once, at acquisition, to CSV** — not read as `xlsx` at runtime. (The v3.0 re-based Federal S&E Support source arrived **CSV-native**, so no conversion was needed there; the lock governs any future `xlsx`-arriving source.) Reading `xlsx` through DuckDB's `excel` extension would trigger an **unpinned runtime extension fetch**, which is not genuinely dependency-free in the reproducibility sense and would break the §3 deps-pinning posture. The lock: one-time `xlsx`→`csv` conversion at acquisition, with a **PDF audit sibling** retained alongside the CSV as the human-readable provenance check. This keeps the deposit runtime to the genuinely-pinned deps (`duckdb`, `pypdf`) and preserves the cold-reader contract above.

## 4. Schema and era-handling locks

### Long-format schema
```
institution_id, institution_name, ncses_inst_id, ipeds_unitid, inst_name_long,
year, era,
discipline_coarse, discipline_fine,
expenditure_type, source_class, form_type,
value, unit, value_type,
quality_flag, source_questionnaire_no, source_file, notes
```

See `docs/methods_notes/herd_panel_etl_scoping.md` §1 for the full column-by-column spec.

### Era handling
- **Era A** (1972–2009): 20-column raw schema, `fice` ID only, no IPEDS UNITID. Era-B-only columns NULL.
- **Era B** (2010–2025): 23-column raw schema, adds `inst_id` + `ncses_inst_id` + `ipeds_unitid`.
- **Era boundary at 2010**, data-validated against the per-year question-structure profile in `docs/herd_question_structure_by_year.csv`. No transitional years observed.
- **Field-level longitudinal panel: 1975–2025 (51 years).** 1972 carries only Capital expenditures and Source questions; 1973–1974 emit a Guide-undocumented `status='c'` code on field-level `column='Total'` rows (see §4 codeset-extension policy). 1972–1974 are preserved in raw deposit artifacts but excluded from field-level analyses via the `PANEL_FIRST_YEAR=1975` floor in `etl/build_herd_panel.py`.

### Era-B-internal reconstruction rule
The 2010 redesign fragmented era-A's single field-level question into multiple era-B source-class questions (Q9 federal + Q11 nonfederal). The reconstruction primitive:

```
all_source_total(field, year) = Q9.Total(field, year) + Q11.Total(field, year)
for every year 2010–2025
```

The rule is era-B-internal (it recovers era-B all-source totals within era B). It is NOT a bridge across the era boundary. The full rule with FY24 Guide anchors lives in `crosswalks/era_b_reconstruction_rule.yaml`.

### 2010 era-boundary decomposition (clause (b))
The deposit ships two parallel reconstructed series (era-A 1975–2009 direct, era-B-reconstructed 2010–2025 via the rule above) plus the methods-note decomposition characterizing the boundary itself. The 2008→2011 institution-total residual decomposes into:

- **Real growth** (~26% national, FY2008→FY2011, current dollars; diagnostic 3).
- **Definitional change at the boundary** — era-B totals include items era-A totals didn't (FY24 Guide page 14 names clinical trials and training grants).
- **Cohort expansion** — the all-institutions national pool grew from 690 → 912 institutions FY2008→FY2011.
- **Bounded unmeasurable residual** — training-grants dollars are HERD-unmeasurable as a separable component.

See `validation/reports/era_reconciliation_2008_2011.md` and the three diagnostic reports for the full decomposition.

### Codeset-extension policy (locked)

The W4 NULL-handling lock defines a four-value `quality_flag` enum (`reported`, `imputed`, `estimated`, `unspecified_zero`) anchored to FY24 Guide pages 8 / 10 / 23 / 25. Extensions to the codeset require either (a) a Guide-documented semantic anchor (FY24 Guide or a cited NCSES methodology document), or (b) panel review with explicit documented semantic anchor. Empirical surfacing of an undocumented status code in raw HERD data is not, by itself, sufficient grounds for codeset extension; the disposition default for empirically-surfaced undocumented codes is exclusion of affected rows from the harmonized panel with methods-note footnote, pending review.

**In practice.**

- **Case-folding inside the locked codeset is mechanical, not extension.** Pre-1990 raw files emit status codes in mixed case (`'I'` / `'E'` alongside `'i'` / `'e'`); the build's CASE expression uses `UPPER(status) IN ('I','E','U')`. Methods-note one-liner discloses the fold.
- **Genuinely-new status codes default to exclude + footnote.** FY 1973–1974 `status='c'` rows are excluded from the field-level panel via the `PANEL_FIRST_YEAR=1975` floor. Raw zips remain in `data/raw/herd/` as deposit artifacts.
- **GSS gives `estimated` its own anchor (2026-12-22).** In the GSS panels, `estimated` marks NCSES's 1984–87 estimates for master's institutions it did not sample (10,291 rows; source: NSF 13-331, Technical Notes). `reported` in GSS means as published by NCSES, which includes imputed answers its files do not mark.
- **Empirical scope adjustments to existing enum values do NOT require codeset extension treatment.** The era-B `status='u'` characterization (~4,000 rows, 106 institutions, retired FY 2023+) is documented as empirical scope, not as a codeset change.

See `validation/reports/era_a_status_codeset_findings.md` and `validation/reports/herd_null_characterization_findings.md` for the empirical anchors.

### Cross-survey institution-identity spine (HD 3.1 addendum, locked)

The cross-survey join spine (`crosswalks/_shared/`, §10) is a **Reconstructive Harmonization clause-(a) reconstruction object** in its own right — not a free join. HD 3.1's Table-12 slice shared **no native key** with HERD, so the dataset-#2 MVP spine reconstructed identity **by name**. The **v3.0 re-base superseded this**: the full NCSES Build Table export carries a **native IPEDS UnitID across all years** (54 since v4.2), so the spine pivoted from name-reconstruction to a **native-UNITID-keyed join** (FY2024 dollar-join 78.0% at v4.2, vs the 73.1% name-spine; FY2023 was 78.4% at v3.0 and 78.5% at v4.1, and is 78.0% since NCSES removed three Nebraska UNITIDs), keeping a name layer only to **offer** (not write) HERD era-B NULL-UNITID backfill candidates — Seam-B-gated, deferred to IPEDS #4. Name-matching is retired for FedSupport↔IPEDS.

- **Canonical key: IPEDS UNITID.** The spine resolves every participating institution to UNITID as the canonical identifier. Aliases carried for matching: `ncses_inst_id`, and `name`+`state`.
- **UNITID-canonical ≠ UNITID-complete on the HERD side.** HERD carries `ipeds_unitid` only in era B (2010–2025); era-A rows (1972–2009) carry `fice` only and have UNITID NULL (per the era-handling locks above). The spine's HERD side therefore has an **era-A UNITID coverage gap**. **Dataset #2 now spans FY1971–2024 and carries native UNITID throughout on the FedSupport side**; the constraint is **HERD-side** — the join is UNITID-clean only for **2010–2024 (HERD era-B)**, while **pre-2010 FedSupport years await HERD era-A identity (the IPEDS #4 deliverable)**.
- **Exception: 8 reviewed UNITIDs (2026-12-22).** HERD backfill stays offer-only and gated to IPEDS #4, except for 8 institutions the Maintainer accepted early. They live in `crosswalks/_shared/herd_unitid_resolutions.csv` and the spine's `resolved_*` / `resolution_*` columns, matched on HERD `institution_id`, never on name. HERD's native `ipeds_unitid` is never written. The receipt publishes native and resolved rates side by side (FY2024 dollars 78.0% → 83.8%; FY2023 78.0% → 83.6%). The headline counts a UNITID HERD used in any year since 2010; a join by institution and year gets the same-year rate (FY2024 75.8% → 81.6%). A match is not equal scope: rows marked `herd_broader` do not support obligation-to-spending ratios without adjustment. See `seeds/overrides.md` (2026-12-22).
- **Exception: Nebraska, linked by name (2026-12-23).** From FY2023 both surveys merge Lincoln, the Medical Center and Central Administration into one record with no UNITID. `crosswalks/_shared/record_links_without_unitid.csv` links HERD 102130 to the federal name. No UNITID is restored or assigned, and the link is a separate line in the receipt (FY2024 84.2%), never in the headline. See `seeds/overrides.md` (2026-12-23).
- **Clause-(c) match-rate receipt — two distinct numbers.** The spine publishes its unmatched residual as a clause-(c) receipt, reported as **two separate match rates: an institution-match rate AND a dollar-match rate.** These are different numbers and must not collapse into one — the match can cover, say, 80% of institutions but 97% of dollars (or the reverse). The **dollar-match rate is the one that matters most for the funding-IN ↔ expenditure-OUT analytical thread** (§1). Both rates are published; the unmatched residual is surfaced, not hidden.
- **Scope.** The spine is scoped to the active-survey set (HERD + Federal S&E Support), not a comprehensive identity-over-time registry; that stays deferred to the IPEDS cycle (§10). Per-row `decision_rationale` (§6) on every spine row; match-rate receipt validates against §5 ground truth.

## 5. Validation ground truth

- NSF HERD published all-institution totals. Current vintage: **NSF 27-308** (FY 2025), checked by `etl/spikes/herd_fy2025_anchor_verify.py`.
- **NCSES Data Table 26 (NSF 27-308)** — anchor for personnel reconciliation. FY2025 headcount = 1,098,601; FTEs = 546,899. FY2022–2025 match by plain sum, with no filter. This replaces the NSF 26-304 values and the standard-form filter.
- NSF Science & Engineering Indicators for engineering subsets.
- ASEE *Engineering by the Numbers* for engineering-specific cross-checks.

Validation reports live in `validation/reports/`. Every harmonized artifact ships with a validation report against at least one published-ground-truth anchor.

## 6. Crosswalks are most of the methods note

- `crosswalks/discipline_coarse.csv`, `discipline_fine.csv` — discipline taxonomy crosswalks (era-A row labels → coarse buckets; era-B row labels → coarse and fine).
- `crosswalks/question_map.csv` — era × questionnaire_no × question text → canonical question label crosswalk.
- `crosswalks/era_b_reconstruction_rule.yaml` — the era-B-internal reconstruction rule + quality-flag propagation ordering + Stage 9 consumer contract.
- `crosswalks/_harvest/era_a_row_labels.csv`, `era_b_row_labels.csv` — verbatim raw-label harvest, the empirical anchor for the discipline crosswalks.

Every crosswalk row carries a `decision_rationale` column. Treat each row as a methods-note sentence.

## 7. HD 2.1 dispositions (locked)

Six methodological locks for the canonical question-mapping crosswalk + reconstruction-rule build (`docs/hd_2_1_scoping.md`):

1. **Q14 (capitalized R&D equipment) excluded from the all-source summation rule.** Maps to a parallel `expenditure_type='r&d_equipment'` row, mirroring era-A Item 3. FY24 Guide page 6 ("the *portion of* their federal and nonfederal R&D expenditures...") is dispositive — Q14 is a slice of Q9+Q11 dollars; including it double-counts.
2. **Q4 (medical school) and Q5 (clinical trials) excluded as carve-outs.** Travel as institution-year attribute flags (`med_school_share`, `clinical_trials_share`) in `data/harmonized/herd_panel_attributes.parquet`, not separate rows in the main panel.
3. **ARRA build assumption: case (a) within-federal.** The FY24 Guide's "removed and all subsequent questions were renumbered" phrasing (page 4) is consistent with case (a) within-federal breakdown.
4. **HD 2.1.b residual test — shape and thresholds.** Top-10 institutions (by FY 2008 R&D volume) × 7 coarse buckets, FY 2009 era-A direct vs. FY 2010 era-B reconstructed. Reopen triggers: median residual >5% on any bucket OR any single cell >15%. Pre-documented W5-class definitional-drift cells (Environmental→Geosciences canonical) footnoted as known drift.
5. **Residual band sourcing — Path B (empirical / descriptive).** Methods note treats the band as descriptive: "we built the rule, here are the residuals, here is the acceptance band and why." Path A (external referent) would activate if a published NSF/NCSES residual tolerance surfaces post-deposit.
6. **HD 2.1.b hard sequencing gate.** Downstream HD 2.1 sub-tasks do not lock until 2.1.b passes. The verdict was REOPEN; the four-bar decomposition (clause (b)) is the resolution.

## 8. HD 2.4 dispositions (locked)

Selected locks from the HD 2.4 sub-action sprint (full audit trail in `PANEL_SKIPPER.md` §8):

- **W1 — Q14 era-boundary spike.** Equipment-series footnote queued for the methods note; sign-consistent (40/40 populated cells > 0), magnitude-stable (9/10 institutions in [0.5, 2.0] ratio band; Pennsylvania outlier at 2.56× reverting). Documented at `validation/reports/equipment_era_boundary_findings.md`.
- **W4 NULL-handling lock (empirical re-characterization 2026-05-10 PM).** Four-value `quality_flag` enum locked; least-good-flag-wins propagation ordering (`unspecified_zero < estimated < imputed < reported`); three-tier corrected baseline for `status='u'` assertion (era-A NOT expected; era-B 2010–2022 allowed per ~4,000-row characterization; era-B 2023+ NOT expected per FY 2023+ retirement evidence). See `validation/reports/herd_null_characterization_findings.md`.
- **HD 2.4.g substrate-shape lock (Vision Branch III verdict 2026-05-21).** FY 2024 era-B-internal cohort-anchored verification grid (58 substantive cells, not 60 nominal — UCSF Engineering structurally absent) replaces the original 240-cell four-spot-year nominal grid. Historical-vintage anchors (FY 2017 / FY 2010 / FY 2008) deferred per the Branch III scope-shape resolution; era-boundary characterization absorbed entirely into the HD 2.1.b decomposition.
- **HD 2.4 sampling methodology lesson (locked 2026-05-10 PM).** Spike sampling for empirical characterization of cross-temporal NCSES encoding patterns defaults to era-wide coverage; three-spot-year sampling is reserved for spikes whose kill condition does not depend on cross-temporal completeness.

## 9. Methods-note voice (locked)

Methods notes are written for the cold deposit reader (journalist, scholar, senior administrator), not the build-side reader. Machine-readable artifacts (YAML, CSVs) are sources of truth and live in appendices; the prose body translates into reader-native language.

**Lead-anchor convention.**
1. Problem visualization (e.g., the question-count cliff chart from HD 1.5).
2. Contribution equation OR contribution-decomposition (named, sized components — e.g., the four-bar decomposition of the 2008→2011 institution-total residual). The form adapts to what the contribution is.
3. Validation receipt (e.g., the residual analysis result).

**Cold-reader test for slot 2.** The chart's caption sentence must contain the surprise and at least one number. *"We decomposed it"* without a number fails. Captions that lead with the finding and let the methodology trail in the body pass.

**Receipt/headline split.** Headline-level claims lead with the surprise and a number, no caveats. Receipt-level defense (additivity caveats, fixed-cohort vs. national-pool distinctions, methodological footnotes, citations) lives in the methods-note body and appendices.

## 10. Repo conventions

```
quadrivium/
├── CLAUDE.md                    # this file
├── README.md                    # public-facing entry point
├── LICENSE                      # MIT (code)
├── LICENSE-DATA.md              # CC-BY-4.0 (data)
├── data/
│   ├── raw/                     # gitignored; MANIFEST.md tracked, SHA-256s
│   ├── harmonized/              # canonical parquets
│   └── reference/               # NSF / NCSES source PDFs; MANIFEST.md tracked
├── crosswalks/                  # CSVs and YAML with decision_rationale columns
├── etl/                         # loaders, builders, spikes/
├── docs/                        # methods notes, scoping, source_documents/
├── validation/                  # reports/, profile/
├── seeds/
│   ├── research-seeds.md        # HD-relevant research seeds; methodology continuity
│   └── overrides.md             # override log
├── PANEL_*.md                   # panel review outputs by topic
└── MEMORY.md                    # auto-memory index (accumulates across sessions)
```

Agent definitions, local Claude Code state, and personal working files live under `.claude/` and are gitignored. Raw HERD zips, `__pycache__/`, `.venv/`, IDE configs, and `*.duckdb` are also gitignored. The repo carries deposit-quality artifacts; personal working-environment configuration is not tracked.

**Multi-survey structure (locked at dataset #2).** Quadrivium stays **one repo** — the methodology and this CLAUDE.md doctrine are the shared assets. Each dataset gets a **per-survey subtree** namespaced by survey slug (HERD's existing artifacts are the `herd` namespace; the Federal S&E Support module is `fedsupport`):

```
data/harmonized/<survey>_*.parquet     # filename-prefix namespace (as HERD already uses)
crosswalks/<survey>/...
crosswalks/_shared/...                 # cross-survey infrastructure
validation/reports/<survey>/...
docs/methods_notes/<survey>/...
```

Cross-survey infrastructure lives under **`crosswalks/_shared/`** — most importantly the institution-identity crosswalk (the cross-survey join spine), a clean **database-level artifact** belonging to the integrated database (not to any single survey), deposited under the one concept DOI. The identity spine is scoped to the **active-survey set** (currently HERD + Federal S&E Support), not a comprehensive registry; institution-identity-over-time as a full reconstruction object (mergers, renames, ID reassignment across decades) is deferred to the IPEDS cycle, when the registry must become comprehensive.

**One database, one concept DOI (locked 2026-05-30; overturns Decision B).** The whole integrated database is **one Zenodo deposit under one concept DOI (`10.5281/zenodo.20404785`)** — the citable unit is the **integrated harmonized database, not any single survey** (*"Quadrivium v1.2 (DOI: …)"* is the correct citation form). Each GitHub release mints a **version DOI** under that single concept DOI via the standard Zenodo GitHub integration; datasets are **subtrees within the one deposit**, and adding a survey is a new **version** of the database, not a new deposit. Tags may carry a dataset slug for readability (e.g. `v3.0.0-fedsupport`) but are versions of the one database. The per-version `.zenodo.json` title/description **must be updated to the integrated-database identity *before* each release tag** — the GitHub integration full-replaces published metadata from `.zenodo.json` at tag time, and the version DOI's metadata is permanent (the one irreversible step). This **overturns Decision B** (concept-DOI-per-dataset); the override and its reasoning are logged in `seeds/overrides.md`. The per-survey **subtree** structure above is unaffected — only the DOI-per-survey scheme is reversed. The canonical cross-survey join-key hierarchy is recorded in §4 (the cross-survey institution-identity spine addendum: UNITID canonical, with `ncses_inst_id` and name+state aliases), landed with the HD 3.1 / HD 3.2 dataset-#2 evidence. The HERD-crosswalk migration (flat `crosswalks/*.csv` → `crosswalks/herd/`) happens **with** the first `fedsupport` crosswalk landing, not as a standalone churn commit — tying the path-move to a moment the read paths in `etl/build_herd_panel.py` are already being touched; the harmonized parquets need no move (HERD already uses the filename-prefix namespace).

## 11. License posture

- **Code:** MIT (see `LICENSE`).
- **Data:** CC-BY-4.0 (see `LICENSE-DATA.md`).

External contributors who want to propose a crosswalk amendment or methodology extension should open a GitHub issue with the proposed change, the empirical anchor (which raw HERD year and file, or which published NSF document), and the `decision_rationale` they would add. The issue-based proposal flow is documented in `CONTRIBUTING.md` (landed at the HERD public release — trajectory-Stage-1, §1). A platform-stage (trajectory-Stage-2) revision will add pull-request contribution mechanics when the platform makes direct contribution a routine flow.

## 12. Override log

When the Maintainer overrides an agent verdict, log it in `seeds/overrides.md` with one paragraph: what was proposed, what was overridden, the reasoning, and the kill condition that would prove the override wrong. Periodic panel reviews check overrides against outcomes.
