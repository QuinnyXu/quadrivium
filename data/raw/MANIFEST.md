# `data/raw/` Manifest

Generated: 2026-04-29 (Skipper, HD 1.1).
Companion to `data/raw/INVENTORY.md`. The inventory describes shape; this
manifest records bit-exact provenance.

## What is here, what is not

`data/raw/` is **gitignored**. Only `INVENTORY.md` and this `MANIFEST.md` are
tracked. The raw payload (`data/raw/herd/`) lives on disk locally and on the
deposit; it is not in git.

To rebuild from scratch:

1. Obtain `NSF_HERD.zip` (SHA-256 below) from the upstream NSF distribution.
2. Extract the 53 nested year zips and the FY24 Guide PDF directly into
   `data/raw/herd/` (flat layout — no subfolders).
3. Verify with `data/raw/herd/_checksums.txt`:
   `sha256sum -c _checksums.txt` (Linux/macOS) or
   `Get-FileHash -Algorithm SHA256` per file (Windows).

## Decision: zips, not extracted CSVs

We staged the 53 NSF-distributed year **zips** (not the unpacked CSVs). Two
reasons:

1. **Provenance.** The zip is the bit-identical artifact NSF shipped. A cold
   reader checksumming against this manifest gets exactly what NSF
   distributed; an extracted CSV would have line-ending and encoding
   ambiguity that no checksum can survive cleanly across OSes.
2. **Loader extracts on read.** `etl/_load.py` (HD 1.2) opens the year zip,
   reads the CSV member into DuckDB / pandas, and never writes the CSV to
   disk. No extracted-CSV cache, no drift between cache and zip.

The SAS7BDAT members inside each zip are ignored by the loader (CSV is
authoritative; SAS is fallback only and has not been needed).

## Source archive

| SHA-256 | Bytes | File |
|---------|-------|------|
| `f752db19ccb61c9fd72c27558c41a17a0a8a638c4f82918064c0b65c948c5c7c` | 99,597,912 | `NSF_HERD.zip` (project root, not under `data/raw/`) |

`NSF_HERD.zip` lives at the repo root for now and is also gitignored. It is
the upstream bundle from which the 53 year zips were extracted; keeping it
around lets us re-stage from a single artifact if `data/raw/herd/` is lost.

## Staged files — `data/raw/herd/` (standard-form)

56 files total: 54 standard-form year zips (1972-2025) + the FY24 and FY25 Guide PDFs.
Aggregate size on disk: ~150 MB. Short-form zips ship under
`data/raw/herd/short_form/` — see the parallel section below.

Authoritative checksum list: `data/raw/herd/_checksums.txt` (also
gitignored — the source of truth for the hashes is this manifest, the txt
file is a regenerable convenience for `sha256sum -c`).

| SHA-256 | Bytes | File |
|---------|-------|------|
| `f4d2384ee5be72c297b39f866ab0765748c93a616b51be2f64d770fc44170455` | 399,786 | `Guide To Herd Data Files FY24.pdf` |
| `1bf3a68d369f71ca1a923477bda9bab2e97a816dae178b1a06218c6fd4485f84` | 409,520 | `Guide To Herd Data Files FY25.pdf` |
| `8a412b79f4e66e63680a8729a8089a1a88228a09a1d9afe48de681c1395c79f9` | 177,658 | `higher_education_r_and_d_1972.zip` |
| `526f04dc39def1976bd386e13d477aee69528d3bc9bcd05ac9afb40baaa11094` | 347,766 | `higher_education_r_and_d_1973.zip` |
| `135bf96d20510f0f7d108966c8d8a413bdbee21e7232e831362889913d6ef10e` | 328,087 | `higher_education_r_and_d_1974.zip` |
| `c5dc555f3e54b0755c42e1a5e457154522e67932688c7f78847007659ad79757` | 305,683 | `higher_education_r_and_d_1975.zip` |
| `b9576aa811e16e0ccba53a6214ba9c42e3dac91bed36d3f27091a08e2be3a400` | 316,250 | `higher_education_r_and_d_1976.zip` |
| `7f3425fe4cb3a3bc635b37e28fd56bea33c4574369069594039fd504e31f6c3f` | 307,908 | `higher_education_r_and_d_1977.zip` |
| `b029a75a9c56a5fb7a8e481da2e00c6aa4f601425bdeb265c5d194c87d1ae5e0` | 144,201 | `higher_education_r_and_d_1978.zip` |
| `e1e11238f70cc6c6995f906f2442a7b80e91cdc87405106229239a76fb4ee63d` | 363,650 | `higher_education_r_and_d_1979.zip` |
| `42823f4fe2a2b271716877715b9fc0bc7064a0e9db5fae2450294cf17e9854bb` | 456,325 | `higher_education_r_and_d_1980.zip` |
| `f92461e691e9c74ecf0caf161278a84bb9bc7f8da190a3c39e42bd0aa485a004` | 710,999 | `higher_education_r_and_d_1981.zip` |
| `327df4a524f1fafab836663b06671def686d462feed58aa679f0f3072fa1af57` | 696,971 | `higher_education_r_and_d_1982.zip` |
| `13d0ba09dafd14f6fcfeb6b6adb04939b44e2658cd13a6bc054583fdb9862e27` | 701,344 | `higher_education_r_and_d_1983.zip` |
| `104cd2bfb0bc01304d3f6ce9d0499905121a8114382457fc9dd9e32bf3a44a0b` | 776,778 | `higher_education_r_and_d_1984.zip` |
| `dda960147a17aad8f609a48d47b95b5e9557472e34814c81242b1e60c2b99efa` | 799,036 | `higher_education_r_and_d_1985.zip` |
| `86b68b06ddce44bbaa894de1a42b56433965a505e2897857f284546b1e819722` | 824,588 | `higher_education_r_and_d_1986.zip` |
| `d4a323b9ff14891ccd7683d37130f66de8bce9bb7d2b58a349f149537fa9f517` | 742,973 | `higher_education_r_and_d_1987.zip` |
| `45b18bbbcd0a61cb1def23903fb0355b65b6696c6be4a3b660fa2beebb7e0d85` | 593,423 | `higher_education_r_and_d_1988.zip` |
| `3b1a30de27c6b45daadcc147d0c70828f99a576bbe17671eca0e2adf8abab64e` | 726,800 | `higher_education_r_and_d_1989.zip` |
| `8be343704b0ccbae86a32a5b09edcf1547a022a2b7a4ae2764901da7de37065f` | 659,779 | `higher_education_r_and_d_1990.zip` |
| `382fc6f963f58e00cee9fd536afbf586750970c2699e4dd792ad55dbe27f41c7` | 668,377 | `higher_education_r_and_d_1991.zip` |
| `690a09194becbe04d5105ddc3d2c11fa7026e86eaa29484ad92e5ef6953cd358` | 664,137 | `higher_education_r_and_d_1992.zip` |
| `af29fac11572b4700d3fda299d2c5d2376e7268dc8c9c04b35036a75b986bf48` | 620,206 | `higher_education_r_and_d_1993.zip` |
| `d879e10fc4651fb1f8484e7a97d6256f18161f5d00fa7c7161de83b5ffee33f0` | 735,437 | `higher_education_r_and_d_1994.zip` |
| `85885aaa37d2485165079d2d2d1f0f5ce1dfac40dccd51cc37152e1152ca95b7` | 786,447 | `higher_education_r_and_d_1995.zip` |
| `c703b9a315ed9baf246e6ab38814296946eeab049e64fa676272035553127db6` | 764,484 | `higher_education_r_and_d_1996.zip` |
| `14fa43dd604d91b344aa93a4e042e04ea2ecd912ebec18cee376de8d2de37053` | 781,973 | `higher_education_r_and_d_1997.zip` |
| `5ecc315c950a0d43f5f2a597aeaa14370efb8981e11392d873dfd525e54be7e3` | 758,666 | `higher_education_r_and_d_1998.zip` |
| `e7b1869599b0a6c3582be8f9f630f260250cba5b602f76fd1a00911be20c9225` | 740,332 | `higher_education_r_and_d_1999.zip` |
| `673d9ba80b7a954ef4c5945a668f64aae222877a2285cbdb831aae2fb73db7ed` | 785,307 | `higher_education_r_and_d_2000.zip` |
| `2f04f54b3088684de6e14c346090f964d09643593681ffd49dec2296b828e724` | 798,388 | `higher_education_r_and_d_2001.zip` |
| `90e130a5dee333c1a8a37f9ffb04bc063d0b9bfc534a36ccefb2240d4d917efe` | 780,345 | `higher_education_r_and_d_2002.zip` |
| `ac9f70d01730e3c8444d9d7b482bd7b49b6cf3a9afa5c380d14f355f5de5bb53` | 1,331,750 | `higher_education_r_and_d_2003.zip` |
| `414e91fd3c1f45d3ebdf080bfd9eb8e71b17f84328eff72a1d63ec572c9af965` | 1,368,108 | `higher_education_r_and_d_2004.zip` |
| `83f7a2adb35e6f278f118c23fdc532de5660a51b770a2a1be746c00afdc5d8d3` | 1,379,552 | `higher_education_r_and_d_2005.zip` |
| `f3ff78fb9b0ee40ab029de8c4e793930887d7f99fcce8a6a5898333f2f82a092` | 1,371,724 | `higher_education_r_and_d_2006.zip` |
| `ceb6e8975f97e8a29ea7bcab07fcb40d68920b6d9301681932971a5556a51e0b` | 1,381,506 | `higher_education_r_and_d_2007.zip` |
| `e23f8d3b558dd544dd4c085d426f39dfb6341036073015ad2d0f3d56121f5891` | 1,416,570 | `higher_education_r_and_d_2008.zip` |
| `b395b6601d11370d96e003f61d94ddd0fcda989056d5eae492333b815bd99e9a` | 1,443,276 | `higher_education_r_and_d_2009.zip` |
| `6881c4d3e9a70ffc5a6121fdaa901972c872ceb0f18ccfdb17936f3fa4075ba3` | 6,411,528 | `higher_education_r_and_d_2010.zip` |
| `2dac8c78587aa5a131a8574de75d44b4b79d59c02c191e2db4d35e40e7b56e1d` | 7,229,433 | `higher_education_r_and_d_2011.zip` |
| `310eabf8b5233f7436426f9f340757b454ef55f1372922f2ce61ff8db62e950e` | 6,519,862 | `higher_education_r_and_d_2012.zip` |
| `20bb23f92e0a9bc54a62732fd08778fc336c85e823c45ee8aa3e3b12b4506242` | 6,392,597 | `higher_education_r_and_d_2013.zip` |
| `8b80c2175c0a65ad3009f6a184252cda1b939c8e9660a623e53359e5fca148e8` | 6,374,450 | `higher_education_r_and_d_2014.zip` |
| `90dddf78903174cf17182dd0324a3091fc2ea1ade87e87c1275bb2c1993a103b` | 6,400,516 | `higher_education_r_and_d_2015.zip` |
| `92486721bdd899a8ef736805bd12776333172c4e14b766c072cdf10d58648913` | 6,498,240 | `higher_education_r_and_d_2016.zip` |
| `760fe0cb4dbb5c1ad4cc3f6d8f68a2aec624a335bf9025dcd857ddf378cbb12d` | 6,687,575 | `higher_education_r_and_d_2017.zip` |
| `4243fee2e0e0fb0c46a880a2d6ff2b13ee00dcd240e2c1fcd018c9b8e6e42caa` | 6,689,242 | `higher_education_r_and_d_2018.zip` |
| `7340ade4d181f39db2276967efec361f7b085af15e97fbedccb09977a5a06ebe` | 6,770,312 | `higher_education_r_and_d_2019.zip` |
| `d95fcb8c33aebacb84f178e6afd43a1c12cd1d8e720aac88a1b849d8464fde48` | 4,558,007 | `higher_education_r_and_d_2020.zip` |
| `ddcb09264b2fda0fdd8bc3438a25aba9602de38b3990aa7c62dd8fced74f02bd` | 6,755,276 | `higher_education_r_and_d_2021.zip` |
| `a24d73e9e600d9e58d042e65f228980462b54a4d8167f0a503308ab5ad2708d9` | 7,014,180 | `higher_education_r_and_d_2022.zip` |
| `d9b1885945764a94115cbc188d2d69acb8d4969efbf8d5a821937dda02804205` | 7,307,547 | `higher_education_r_and_d_2023.zip` |
| `50b311eb598d2932319b3e76025dfdf059c5fe0aea98d65a2143f85e4ba664b3` | 7,471,308 | `higher_education_r_and_d_2024.zip` |
| `af1a742aa14de2bfe26d7f788e901941f01c07afbd40ce25a124f04ffed44f90` | 7,595,432 | `higher_education_r_and_d_2025.zip` |

## Staged files — `data/raw/herd/short_form/` (short-form, FY 2012–2025)

14 short-form year zips (FY 2012–2025). The short-form public-use files
publish institutions below the FY 2024 Guide page 8 short-form-respondent
threshold (institutions reporting < $1M R&D in the prior fiscal year). The
short-form question structure is a strict subset of the standard-form
instrument; for the financial panel, only Short Form Q2 (`Expenditures
by major field and source` in raw HERD CSVs; `Short form: R&D expenditures
by major R&D field` in FY 2024 Guide canonical form) carries field-level
disaggregation. Aggregate size on disk: ~2 MB.

Staging context. Local stage of short-form files added at HD 2.4.b round
1 (2026-05-10) per Vision verdict Category Short-Form-Q2 Option (b)
locked by maintainer — original scoping doc §9.1 anticipated short-form
inclusion at HD 2.4 but did not stage the files; HD 2.4.b round 1
surfaced the gap (probe
`etl/spikes/probe_short_form_structure.py`) and the maintainer staged the
13 files locally rather than deferring Short Form Q2 to a follow-up round.

Schema. Each short-form CSV is 21 columns:

```
inst_id, year, ncses_inst_id, ipeds_unitid, hbcu_flag, med_sch_flag,
hhe_flag, toi_code, hdg_code, toc_code, inst_name_long, inst_city,
inst_state_code, inst_zip, questionnaire_no, question, row, column,
data, status, othinfo
```

This is the era-B standard-form 23-column schema minus `othinfo_s` and
`standardized_agency_names`. `etl/_load.py:read_herd_short_form_csv`
projects the short-form CSV into the same `UNIFIED_COLS` schema the
standard-form loader emits, with the two missing era-B columns NULL.

| SHA-256 | Bytes | File |
|---------|-------|------|
| `4269af90242d172336c1d98bfae4933c95baea71c2d0e82cc485b2005cfda355` | 165,790 | `short_form/higher_education_r_and_d_2012_short.zip` |
| `960069e5f56a7a8e01e650f8aead4e08e1fec0923721787a32391ea1b3fe9a17` | 153,328 | `short_form/higher_education_r_and_d_2013_short.zip` |
| `929df5b8ff4192b76e00a43f09d42dd88d99bd737cb98e58b24ae4bb2627c242` | 162,942 | `short_form/higher_education_r_and_d_2014_short.zip` |
| `4819c234b0df0e23464b324abafec55ecbafdc4b505ef6d23e25cbe2ec3118c9` | 164,975 | `short_form/higher_education_r_and_d_2015_short.zip` |
| `50d1f1d922ccc5ed20f57a8d028eeba42bcba9940a07fdf285ec4735bc39db4f` | 165,925 | `short_form/higher_education_r_and_d_2016_short.zip` |
| `62b01c1dd2cb16d2fa58215a0c374b555277f3e985b990702f8fa47d878a0287` | 158,969 | `short_form/higher_education_r_and_d_2017_short.zip` |
| `1d9ae78927ca1fb3603e54d350db5ce6c4eb7dc3bf9e1b0cd979b9c0102c08a1` | 170,273 | `short_form/higher_education_r_and_d_2018_short.zip` |
| `36984343eced8aa5586170daf1e19cc636259a8c2eac213b6be496bc70d11823` | 170,844 | `short_form/higher_education_r_and_d_2019_short.zip` |
| `7184bc16b8e2822e534cb72c0f176fae9963e5c8603aaa38f7feb3d91a512dae` | 163,318 | `short_form/higher_education_r_and_d_2020_short.zip` |
| `93b44dfdddbdae856d82e94acb1fa7628f379d0124d42518c337c332692135d3` | 163,500 | `short_form/higher_education_r_and_d_2021_short.zip` |
| `6511685ec669373b9cb06ce42482e0b315f3c1667d32d01e4b50767a3ea91789` | 169,209 | `short_form/higher_education_r_and_d_2022_short.zip` |
| `d49e2ec00e5dd53dd57ad9a4a4ca9422ba943da8f8789d2e54183ce7ade5f9db` | 156,312 | `short_form/higher_education_r_and_d_2023_short.zip` |
| `f3ac08aa7600fa00c25f738b8763364347ad29577f4a68714cfa4453a0932d30` | 154,490 | `short_form/higher_education_r_and_d_2024_short.zip` |
| `4f57d3cc87d49900d50a2857658c98b16059c78134803fd16b38e7fe2d4a8ac8` | 152,572 | `short_form/higher_education_r_and_d_2025_short.zip` |

Inside each zip: `short{year}.csv` plus `short{year}.sas7bdat`. The
CSV member is the canonical source for the loader; the SAS file is
fallback only.

## FY 2025 update — NCSES reissue of FY 2010–2024 (staged 2026-12-22)

FY 2025 was added from the NCSES public-use page
(`https://ncses.nsf.gov/explore-data/microdata/higher-education-research-development`;
files at `https://ncses.nsf.gov/821/assets/0/files/{file}`). With that release
NCSES also reissued 23 earlier zips (member timestamps 2026-09-29). The tables
in this manifest pin the reissued files. FY 1972–2009 and five short-form years
(2012, 2013, 2015, 2017, 2018) are byte-identical to the previous staging. The
`NSF_HERD.zip` bundle above holds the *previous* vintage and no longer
reproduces the current panel for FY 2012 onward.

**FY 2020 standard-form CSV is defective upstream.** The `herd2020.csv` member
of the reissued zip is truncated (6,387 rows, 15 institutions, Alabama to
Arizona). The `herd2020.sas7bdat` member is complete (242,141 rows). The SAS
fallback is used for this year only: `uv run etl/acquire_herd_2020_repair.py`
converts it once to the CSV below, after checking that the truncated CSV is an
exact prefix of it. `etl/_load.py` reads that file and now also rejects any
era-B standard-form year with fewer than 500 institutions.

| SHA-256 | Bytes | File |
|---------|-------|------|
| `75f360b3df22b7e83ea9d85dbf386f3698e67b6a15698aed2881506fd232917b` | 45,033,862 | `repaired/herd2020.csv` |

Superseded hashes, for identifying files staged before the reissue:

| Superseded SHA-256 | Bytes | File |
|---------|-------|------|
| `e2ccc2338ef86d39aefbc5fc3f138caf14d6d4dc0cbf12713386f2a2dc9c9615` | 6,417,489 | `higher_education_r_and_d_2010.zip` |
| `7b73c1f0beb7c4f29a3114cfcff6d3ef53933a945743a9890eb15b1a9d1cb884` | 7,233,335 | `higher_education_r_and_d_2011.zip` |
| `05cc7fdd41f5f31ef6bc58bcdc903f1d14182b945a6d983cb25b3598cab911aa` | 6,531,835 | `higher_education_r_and_d_2012.zip` |
| `ec403c2d009a9fb9dc51f625ae5d743e6a5b2fea5b44efa43a81a78495d94da0` | 6,402,365 | `higher_education_r_and_d_2013.zip` |
| `33dd4b5da5adf0a76c09801aad2abdc34e80ee1c58171ccf6c41836c36bb2f78` | 6,379,067 | `higher_education_r_and_d_2014.zip` |
| `4a5b7ef5b2332fdc0d345e36ce0a2e02090e731d472a6c177d2b74c9acda14f1` | 6,413,775 | `higher_education_r_and_d_2015.zip` |
| `87fb649b0a62950fdcafa761cfd8ac372d8b5df133b1d8179f831b5ea606c980` | 6,018,732 | `higher_education_r_and_d_2016.zip` |
| `a9ee7eae3067455c78c6ea4ff1eed9784aa6b02fa06f60219c9eec0c15814d68` | 6,199,181 | `higher_education_r_and_d_2017.zip` |
| `30f1ccab76713ec0bb899e7eb16f43eed622389b67b414f0623bbbf79f12fb2d` | 6,198,286 | `higher_education_r_and_d_2018.zip` |
| `f73beb48d111051b12d28070842ad4dc94f9d98d95aea3d5ebbc03d719fbc69c` | 6,271,033 | `higher_education_r_and_d_2019.zip` |
| `cb0c928daaf9c2160c932fad4f80089c74a2965b223b7b27835914b1b0a999e6` | 6,265,848 | `higher_education_r_and_d_2020.zip` |
| `bee103cc6a9c07c210e5b4f8117ac18d32b22ffb652c577727d7f39fdeaacc70` | 6,251,852 | `higher_education_r_and_d_2021.zip` |
| `2edf8ce0175b6ad486b4367633dc04f5a2f1400a247cbb41c8b8b002ecea4064` | 6,505,657 | `higher_education_r_and_d_2022.zip` |
| `7cd64fe7f74a598a5a18d66bd0f338c5f75f3984864a045af52615a06178fb1d` | 6,775,654 | `higher_education_r_and_d_2023.zip` |
| `d1fc1df5efe4a6ddf9b333857e36cfc6e28a8eac9430984aa0fadd4968b43f1b` | 7,467,540 | `higher_education_r_and_d_2024.zip` |
| `18a26ed2b5cd6198041c639308d661ec9fc196f3a8076d5318217a66417cc9e2` | 163,258 | `short_form/higher_education_r_and_d_2014_short.zip` |
| `6f23651188750e5132826483e4bf06c242df96c5f6f43095c2e3cd3bfa2ac1ca` | 165,947 | `short_form/higher_education_r_and_d_2016_short.zip` |
| `f733b02f976e86f8bed60779daef621023971c21fabd829b00e3730f6a100fe8` | 170,921 | `short_form/higher_education_r_and_d_2019_short.zip` |
| `820a9704879512e180e40e0b46eb7c6307da240649227fa4724f1ee017698261` | 163,729 | `short_form/higher_education_r_and_d_2020_short.zip` |
| `b920874bf295e6c5bf0e9de7a9df4a285c02a612eac9590e284e440e0a1085be` | 163,813 | `short_form/higher_education_r_and_d_2021_short.zip` |
| `f53bb7dee5a8d9df0805da90d7634373b793e046cbdd1b9010bcfaf266e9e369` | 169,519 | `short_form/higher_education_r_and_d_2022_short.zip` |
| `11a719246b5450882286a76858237212fa0c672b0e1a7aac89a8c087018dd455` | 156,747 | `short_form/higher_education_r_and_d_2023_short.zip` |
| `2315d3777e2e40e05d46f7fb91ef9a59d8101ebeaa8538f0bc9a3330ba0d78ec` | 157,193 | `short_form/higher_education_r_and_d_2024_short.zip` |

## Staged files — `data/raw/fedsupport/` (Federal S&E Support, dataset #2)

### Full-series Build Table export, FY1971–FY2024 (PRIMARY SOURCE since v4.2)

Staged: 2026-12-22 (Maintainer), from `https://ncsesdata.nsf.gov/builder/fss`,
downloaded 2026-12-22 16:58 EST. Query: every filter set to "all", current
dollars. 442,736 rows, 10 columns, 54 contiguous fiscal years. Same layout as the
June export below, which it replaces. `etl/_load_fedsupport.py` reads the CSV and
stops if the rows or years differ. FY2024 is checked against NSF 26-320, Table 12,
by `etl/spikes/fedsupport_fy2024_anchor_verify.py`. Changes NCSES made before
FY2024 are listed in `docs/fedsupport/fss_fy2024_prior_year_changes.csv`.

To stage it, extract the CSV from the zip into `data/raw/fedsupport/`. Only one
`ncses_table_raw_data_FSS_*.csv` may be there.

| SHA-256 | Bytes | File | Role |
|---------|-------|------|------|
| `3c178d2b4e80cf9a7ff4b9d83b33e6067fc72416d59c30559664e32a5de4175f` | 91,861,112 | `ncses_table_srv_data_FSS_2026-12-22T21_58_46Z.zip` | source archive (contains the CSV + txt) |
| `fec1cba1dbccf3eeb3a0b358426eabc951b56cfde3e1cb8664bda39210f4e98c` | 91,860,018 | `ncses_table_raw_data_FSS_2026-12-22T21_58_46Z.csv` | **deposit build input** (extracted) |
| `23964bdccda2f00c61f9d3dfeb7a576cbd9fbb76e5ca66c962e8e5a26d39825d` | 772 | `table-description-FSS.txt` | query description |

### Superseded: full-series Build Table export, FY1971–FY2023 (v3.0.0 to v4.1.0)

Staged: 2026-06-01 (maintainer). The deposit build source from v3.0.0 to v4.1.0 was the
**full-series NCSES Build Table export** — 53 contiguous fiscal years
(FY1971–FY2023), 434,547 long rows, dimensions `Year × Federal Department ×
Federal Agency × Broad Category × Detailed Category × Institution × IPEDS UnitID
× Detailed Institution Type × State → Fed Obligations for S&E` (kUSD, current $).
It is a clean RFC-4180 CSV (CSV-native — §3 satisfied without xlsx→CSV
conversion); `etl/_load_fedsupport.py` reads it via `read_csv_auto`. This export
**supersedes** the four FY2020–FY2023 Table 12 slices (re-base decision (b),
`docs/fedsupport_rebase_scope.md`), which are retained below as **audit
siblings**. The export reconciles to every published Table 12 higher-ed anchor
within sum-rounding (`validation/reports/fedsupport/anchor_reconciliation.md`).

`data/raw/fedsupport/` is **gitignored** (payload); these MANIFEST entries are
tracked. The CSV ships inside the staged `.zip`; the query-definition JSON and
the table-description txt are retained as provenance siblings.

| SHA-256 | Bytes | File | Role |
|---------|-------|------|------|
| `3cab4ebe3d472ba4a1a8d23c1ecccc423ff027cc8c2e77738c63025b22fd9536` | 90,133,450 | `ncses_table_srv_data_FSS_2026-06-01T04_05_16Z.zip` | source archive (contains the CSV + txt) |
| `796a55c325e51724cd5313e408fdefd5e57ba6f2552002bd10f030f856aae6c8` | 90,132,415 | `ncses_table_raw_data_FSS_2026-06-01T04_05_16Z.csv` | build input through v4.1.0 (extracted) |
| `22766c781db82cf8bf0539b4aa6286eba5fef4cc07a802f5801a16ee18131312` | 496,777 | `ncses_cust_table_FSS_2026-06-01T04_05_57Z.json` | query-definition provenance sibling |
| `07c3e89ebe3ffd3046c9f5318a1f0bb23dc22317a382f2e3658a532194bf781e` | 713 | `table-description-FSS.txt` | table-description provenance sibling |

### MVP Table 12 slices (FY2020–FY2023) — now AUDIT SIBLINGS

Generated: 2026-05-29 (Skipper, HD 3.2 MVP). Mirrors the HERD zip-provenance
model with one difference: the deposit artifact is a **CSV**, not the source
xlsx. NSF publishes Federal S&E Support Table 12 as **xlsx** (+ PDF + ZIP);
the locked acquisition contract (CLAUDE.md §3) converts xlsx→CSV **once at
acquisition** (DuckDB `excel` extension, a one-time step) and stages the CSV
as the artifact the loader reads via `read_csv_auto`. The §3 no-runtime-
extension lock binds the deposit **build path**, not the one-time conversion;
this keeps the cold-reader reproducibility contract intact (no runtime
extension fetch, no build-time network dependency).

`data/raw/fedsupport/` is **gitignored** (payload); these MANIFEST entries
are tracked. The PDF **audit sibling** per year lives in `data/reference/`
(see `data/reference/MANIFEST.md`) as the human-readable provenance anchor,
mirroring the FY24 Guide PDF and the Table-26 anchors.

**Survey:** NSF *Survey of Federal Science and Engineering Support to
Universities, Colleges, and Nonprofit Institutions*. Table 12 = higher-ed
institution-level federal obligations by state / institution / type of
activity (higher-ed-ONLY; nonprofit lives in separate tables — do NOT
free-sum, HD 3.1 §2). Report numbers: FY2020 NSF 22-342, FY2021 NSF 24-311,
FY2022 NSF 24-326, FY2023 NSF 25-339.

The deposit artifact (CSV) — what the loader reads:

| SHA-256 | Bytes | File |
|---------|-------|------|
| `3c68f81bf24558ae0529d08e339df39dc7da2706223863709c876ff963b3f45b` | 57,944 | `nsf22342-tab012-FY2020.csv` |
| `bd4f0de02f7bf7f0b0ce267d1602250019ada9fcd42ad6703f0166ac6f3d853d` | 63,101 | `nsf24311-tab012-FY2021.csv` |
| `a56b3ba42304bc51aa1e58de24d5948bf897c756861cdeb9cb4e3feee576376b` | 63,554 | `nsf24326-tab012-FY2022.csv` |
| `309f3d11705d9a39304e9802100938a05db89c791c63b347e60dfa288786affa` | 64,093 | `nsf25339-tab012-FY2023.csv` |

Source-of-record (xlsx) provenance — NOT staged as a deposit artifact (kept
under gitignored spike scratch); recorded so a future session can re-fetch
the same upstream xlsx, re-convert, and confirm the CSV. URLs follow the
stable pattern `https://ncses.nsf.gov/pubs/{report}/assets/data-tables/tables/{report}-tab012.xlsx`:

| xlsx SHA-256 | Bytes | Report (xlsx) | gate cross-check |
|---------|-------|------|------|
| `e4fb34bff7a0b78d9531d08f507112159e7cdd56bfa3229685a8055d68503663` | 77,170 | nsf22342 (FY2020) | == HD 3.1 §7 |
| `364f0f85d7af1f083db67d16bc00096847c1b5f9160b22c25f531d65523140e8` | 77,318 | nsf24311 (FY2021) | == HD 3.1 §7 |
| `98f2b3601b49c8054173fe7aa8c0993e54781d7fd2050915ebae2adfb89d8b1b` | 77,858 | nsf24326 (FY2022) | new (HD 3.1 had no FY2022) |
| `dea92dcecb94ba72333c5dd39b6a8b4c0046124b9e135bea01a30ac94c5b73c7` | 79,443 | nsf25339 (FY2023) | == HD 3.1 §7 (re-verified) |

xlsx→CSV conversion (one-time, at acquisition):

```powershell
# DuckDB excel extension; read the full A1:G1200 range (the A1 title band
# makes the extension auto-detect a 1-col sheet otherwise — HD 3.2 §8.1) and
# COPY to a headerless CSV the loader reads via read_csv_auto.
duckdb -c "INSTALL excel; LOAD excel;
COPY (SELECT * FROM read_xlsx('{report}-tab012.xlsx', header=false,
  all_varchar=true, range='A1:G1200', stop_at_empty=false))
TO '{report}-tab012-FY{year}.csv' (HEADER false, QUOTE '\"');"
```

## Staged files — `data/raw/gss/` (GSS, dataset #3)

54 per-year zips FY1972–2025 from NSF/NCSES — the **Survey of Graduate
Students and Postdoctorates in Science and Engineering (GSS)**, dataset #3
(ratified `seeds/overrides.md` 2026-05-31; gate `docs/gss/hd_4_1_gate_findings.md`).
Each zip carries `gssYYYY_Code.xlsx` (the 3-sheet wide tabulation —
Race / Support / PD_NFR, one row per institution × field, native IPEDS
`UNITID`) + `gssYYYY_code.sas7bdat` (the microdata sibling) + the NCSES user
guide. `etl/acquire_gss.py` selects the data workbook by name, because the 2025
zip also carries a guide workbook, and stops if a year does not match the NCSES
record counts.

**§3 acquisition-format decision (HD 4.1, ratified 2026-06-02 — XLSX
authoritative).** Neither member loads under the pinned runtime
(`duckdb` + `pypdf`). Per the §3 acquisition-format lock the **XLSX is
converted once, at acquisition, to CSV** by `etl/acquire_gss.py` — a
**stdlib-only** reader (xlsx = zip + XML), zero new dependency; the runtime
stays `duckdb` + `pypdf`. The `sas7bdat` is retained, **unread**, as the
provenance/audit sibling (a valid 64-bit SAS file; exact SAS↔XLSX row
reconciliation via `pyreadstat` is a one-time acquisition cross-check, never a
build dependency). This sets the pattern for every future NCSES SAS+XLSX-zip
survey (incl. SED).

The SHA-256s below pin the **as-downloaded zips** — the bit-exact NCSES
artifacts a cold reader re-stages and checksums. Converted CSVs land
gitignored at `data/raw/gss/csv/gssYYYY_<sheet>.csv` as **generated,
regenerable intermediates** (UTF-8/LF, A1 two-build-deterministic — confirmed
2026-06-02); they are not separately pinned here (the zip + the deterministic
converter reproduce them).

| SHA-256 | Bytes | File |
|---------|-------|------|
| `5b8584e7ae06a2ee0ef1ea7499f7d9e3bdd77b05753138c0be1afd03a5777e7d` | 2,655,484 | `graduate_students_postdocs_1972.zip` |
| `aa8715ed84c552e51651c8bf4bd3316ab22eaf5746e7371eda6b26a2b1e78112` | 3,051,021 | `graduate_students_postdocs_1973.zip` |
| `2dcd00bb21477c8bdf352a0de90ac955fc9683c571f2dafd9887433052c57273` | 3,304,264 | `graduate_students_postdocs_1974.zip` |
| `b4bec3b0eed4bf5155ffc16132a7f8596b2527a4a506d12d84f5c47d1257326c` | 3,729,032 | `graduate_students_postdocs_1975.zip` |
| `31c28a364c33ff2cd5e052dccbd7b60a08c68cf39cfb16313c853a2ba120ed36` | 3,826,941 | `graduate_students_postdocs_1976.zip` |
| `053729f813ac078ac1e3c4dbd12391c410cce3e5c5dce435dcbb12219b5eabfd` | 4,003,647 | `graduate_students_postdocs_1977.zip` |
| `38f1225772c929b9330bef8c126ad1639253bac8e530bface1b1dbd3054942f1` | 2,619,746 | `graduate_students_postdocs_1978.zip` |
| `7afb0bcda29003f0e06d85a6d50a1895394403c2f63b89636098e58fd7938f3b` | 4,391,320 | `graduate_students_postdocs_1979.zip` |
| `6d84c660d184280d3f070fa2c717a5958755d444ca34356aa95280773fd643b9` | 4,819,542 | `graduate_students_postdocs_1980.zip` |
| `fd808b6290081ffdc308ff44aac02c6310e545f2c1b37822366cbb21afeeb6ea` | 4,828,191 | `graduate_students_postdocs_1981.zip` |
| `7cea3e63b3cd534ca8e943719ea5c266254bc57744955c71266cf414daf3254e` | 4,822,737 | `graduate_students_postdocs_1982.zip` |
| `ce2910ccac60cc71acbe53a042a7d2d9113b1af776b54e62cb2101f942673d86` | 4,881,977 | `graduate_students_postdocs_1983.zip` |
| `3782ffff6aaa90263a972022e8aa49964736e8cf5a0f078adf2274cd4c4fa2fb` | 4,599,632 | `graduate_students_postdocs_1984.zip` |
| `41ff0745c18d07e653b31b0193e4ebcb8ad1c69ad799f374c5437d9e2e887a3f` | 4,644,376 | `graduate_students_postdocs_1985.zip` |
| `ad34c15960a98ac9bb2aae9c4adf0f2330801cda48ae086be670689be5c0a1c6` | 4,684,575 | `graduate_students_postdocs_1986.zip` |
| `54a465e2d4d48a4edb9361fb8cf72bf05c91d2e9be2c490c07a3ffa143682b60` | 4,733,879 | `graduate_students_postdocs_1987.zip` |
| `69c1f65de606a8e884816af07d4eb6ebea387b8b250a3587169a71f611b11cd0` | 5,130,180 | `graduate_students_postdocs_1988.zip` |
| `8d2b412fe3d417a5dc10efdee18e492d9a7c52f960287c186730a44fd6b72e9d` | 5,196,427 | `graduate_students_postdocs_1989.zip` |
| `5cabcaf97dcac5281f144eef7bb60a8382ea71fe85bec1fed329e5506cd08a0a` | 5,257,593 | `graduate_students_postdocs_1990.zip` |
| `553ad772c6ca977194ae0cdaf7fe55479028c041eeec23a64cdafb12c7915490` | 5,357,460 | `graduate_students_postdocs_1991.zip` |
| `0d7da07d75188944991104bd5c0156cdf19a3fd4c534d0156a73eb5b1b56a96a` | 5,458,430 | `graduate_students_postdocs_1992.zip` |
| `f907bdc65f3e63fc734ef4b27681a6153396ae019c7f82dfa8b9b4af338969be` | 5,849,905 | `graduate_students_postdocs_1993.zip` |
| `9c8698877a861cfe4740ed3fcf687cf3328e93d6c95ae7794dd7b55eef08b3f7` | 6,240,483 | `graduate_students_postdocs_1994.zip` |
| `1fb546247035666204190eadcf497945264ffd90144c0833d59d952ce8272499` | 6,257,203 | `graduate_students_postdocs_1995.zip` |
| `e75cd8accc37aa702cbebf8c0fb6906b885a3c8ce3fa51ffd3e86a030e882233` | 6,295,568 | `graduate_students_postdocs_1996.zip` |
| `643d158d29c3bc91d8e64569f11b30c94fc5f94bef362016a8f9432b13a90ef0` | 6,307,300 | `graduate_students_postdocs_1997.zip` |
| `427fdfa71b76d67e326b50a888b83efb128fe5c4f4e30c95fafee49fa7e51b8d` | 6,313,447 | `graduate_students_postdocs_1998.zip` |
| `86786c19a037bcc07746e8c686acc939b9af091f61aebb07ad2bfe2c0fa409f8` | 6,650,761 | `graduate_students_postdocs_1999.zip` |
| `8cb60f70697b2e71337da2bf11616c5617a49e8543f0f6d7e27c9f393d66bf09` | 6,759,904 | `graduate_students_postdocs_2000.zip` |
| `6e099319b38aa5250f8e1746b1c8238b922dff58e3d049f87b6d6513c92cd712` | 6,800,294 | `graduate_students_postdocs_2001.zip` |
| `dbac2b252070963c193df71fe6d408a81b4f67c0e7dd27414ea9c3431fb810c2` | 6,912,955 | `graduate_students_postdocs_2002.zip` |
| `040fd2b14e8e90d7ee128877538c9733e2cdf0b63706526d9b045e3486243be7` | 6,997,479 | `graduate_students_postdocs_2003.zip` |
| `0d68a9499daacd5cf5337f5348dcb8ed89be81a618a2f0ec4da14e17278cb0e6` | 6,985,623 | `graduate_students_postdocs_2004.zip` |
| `85e53dd779eb023e88051167a808adb0975a786b6723cf13809d83ce71495ee7` | 6,992,378 | `graduate_students_postdocs_2005.zip` |
| `58f9a13807c10d8983d8ac95f6a8b0cbf047a4f3af45338f28ca17f8d31bfeb1` | 7,051,711 | `graduate_students_postdocs_2006.zip` |
| `994ae425977e95a407e7d4730af41fec872bb8f4e7226faa5eaee87543469d92` | 7,290,457 | `graduate_students_postdocs_2007.zip` |
| `acb97df66d37e9c6677f344dbde599984d8de92144b6971646bc56785ecff75d` | 7,424,685 | `graduate_students_postdocs_2008.zip` |
| `0877649604ef413e8c95e343a649c3b81dcebe1c63fff16a835fa284f60d9f40` | 7,527,944 | `graduate_students_postdocs_2009.zip` |
| `01621bdd278a6c1c4c8d6650cfc41c8d0be96c2696a1e9e968602684554ef66c` | 8,676,941 | `graduate_students_postdocs_2010.zip` |
| `dc931de0b7775186b2b8261f75023af3ec34feb462e05d832bada726ae0f0ae3` | 8,667,530 | `graduate_students_postdocs_2011.zip` |
| `470181eaf801d045765223e3d18dd0074ebc4a3db2f720b4424b81cf41e16760` | 8,732,339 | `graduate_students_postdocs_2012.zip` |
| `bad2ae3e0f13f4b9abbc0a59e568a3971cb3e0f4fbf71b68caa71806145acf7d` | 8,747,100 | `graduate_students_postdocs_2013.zip` |
| `0970dd1a9df92aeb0a6ea0b29bd63416d7a64a7334aea9260bdc6687273318e4` | 9,060,077 | `graduate_students_postdocs_2014.zip` |
| `c8d04b5629b9499ac3926999c0f06310381c1e7e72d292ddf38e471b8c968b01` | 9,165,036 | `graduate_students_postdocs_2015.zip` |
| `997d29c7c89595dead4403284cb58e71b59a8289515184941aad1137de6881e4` | 14,580,366 | `graduate_students_postdocs_2016.zip` |
| `a302306352f13fcd4028956c2a9cc7e5b356edb83713fa2ba8d48d2c682968af` | 25,526,810 | `graduate_students_postdocs_2017.zip` |
| `1d19f9128d5d6f1994640b070c89e77f6aff64daf9e2cad69bb2704d64454d01` | 26,200,443 | `graduate_students_postdocs_2018.zip` |
| `fcaf4198e2573c74ca59bbdbaab1bd290a03a9f803e7edbacbd0534fa87fa56b` | 16,366,617 | `graduate_students_postdocs_2019.zip` |
| `4833053ed0ccf83bdcc6d3c81a7d8fa2bcfc56240b17a206f2b3ae2a2fa3ff3e` | 17,141,271 | `graduate_students_postdocs_2020.zip` |
| `9fd2640963a30ad77132d9ec03899712266381a1f01e264fbf9486dad7fa1139` | 17,405,938 | `graduate_students_postdocs_2021.zip` |
| `dc1eaea3df1dc8149978fdafecffb6bcc5e216cc45500481341a5ea4d900b924` | 17,628,501 | `graduate_students_postdocs_2022.zip` |
| `138bcc31f5756f060267aaa041735a4002e10492fc675d4871644b320b44c286` | 17,323,762 | `graduate_students_postdocs_2023.zip` |
| `d316b9b8daddcf5d9e865a00bbe1524bc7467c060b155fc27c05b867bc008f24` | 18,135,609 | `graduate_students_postdocs_2024.zip` |
| `653bcc8be52e01620c9d600b5260d6812ede51ec1020173d81be9275264045eb` | 19,508,241 | `graduate_students_postdocs_2025.zip` |

**Why every hash changed (2026-12-22).** In October 2026 NCSES added the same
four files to each zip: a new user guide and its appendices. The data did not
change. Removing those files and restoring the zip directory gives back the
earlier hash exactly for 52 of the 53 years. The 2023 zip was repackaged, so its
earlier hash cannot be recovered; its workbook rebuilds the v4.1.0 panels byte
for byte, but its `sas7bdat` could not be compared with the original. The zips
as first downloaded had these hashes:

| SHA-256 (before October 2026) | Bytes | File |
|---------|-------|------|
| `428a82b8111f1e64fb53083f6611a7891f3e6d3ccbc448cb340d69bca8b10d98` | 1,682,692 | `graduate_students_postdocs_1972.zip` |
| `ec3c46388f2d509b3d452334514e9d8b628123bc5decd48660e6c1249ee8da92` | 2,078,229 | `graduate_students_postdocs_1973.zip` |
| `75021c6c532ba669c43da62ec3f684bdad078c0053d95c892bef983dc1e6317a` | 2,331,472 | `graduate_students_postdocs_1974.zip` |
| `b1d597125ba5e7c03d67e6367443b9193b19c95efb06a3c53d4fd10313931516` | 2,756,240 | `graduate_students_postdocs_1975.zip` |
| `cd04d2ef19389f13cd213361e23b154c625005a195b0461bd54cab0375181f69` | 2,854,149 | `graduate_students_postdocs_1976.zip` |
| `4815b2c24fb78ff0c1c9ee571e33b8259e15120350bc8854d6f9877c84488e0b` | 3,030,855 | `graduate_students_postdocs_1977.zip` |
| `6838bad218b0cfb00d12e4b7066f97bb92c5ff7e7adfc046f561f7c1a123b153` | 1,646,954 | `graduate_students_postdocs_1978.zip` |
| `08df0db1ab4c56177bfe56bca1f92c909865889d61e5166c3b47f44d4132cc04` | 3,418,528 | `graduate_students_postdocs_1979.zip` |
| `b95471b521ea197e2859a6b4b4f583313fc0f0035b1d65fe77976efeb80a1bee` | 3,846,750 | `graduate_students_postdocs_1980.zip` |
| `664464a8c3359e8f7620f9d22afa8622cb852c0b96a53fadc4bb06e1fbd4da81` | 3,855,399 | `graduate_students_postdocs_1981.zip` |
| `c758fdc3e5994613a600247999c26b816d16af11c77a3ab05bcf241632de82bd` | 3,849,945 | `graduate_students_postdocs_1982.zip` |
| `5606be112b824f57de71de0d891aeb24c56bcf61a9b0c8e5240014b566d6ed2a` | 3,909,185 | `graduate_students_postdocs_1983.zip` |
| `716658a4dda4ad4bd9fb0604b457553fd42d61ed6e0c2820846e23331304aa25` | 3,626,840 | `graduate_students_postdocs_1984.zip` |
| `6fc6aa3ce7561ace312aeb73191554acf8324442e3e8a83311ac18b1d77fa5cd` | 3,671,584 | `graduate_students_postdocs_1985.zip` |
| `db4660dfa903debf1070e771a9f4e5f7f95f8387215aef87e2108e07c5877de6` | 3,711,783 | `graduate_students_postdocs_1986.zip` |
| `8fde48c2314850d42272f07e84a97ba3137c1a34a4cc2472ceca678ebbe36ed4` | 3,761,087 | `graduate_students_postdocs_1987.zip` |
| `a8b1a0724b3bdd3ed12bfc246adea31feb962adead9aee3ca9a55a221d664d1f` | 4,157,388 | `graduate_students_postdocs_1988.zip` |
| `ac9a6f7f802bc14194b3cf1656b4c86bafecd0c5dbcd6210d7e8257a076894cd` | 4,223,635 | `graduate_students_postdocs_1989.zip` |
| `4672f4800d31fa9cf186d46080ceb750166badd3c0e5e8fa3141bd454c56d9c5` | 4,284,801 | `graduate_students_postdocs_1990.zip` |
| `d23618b8553f523f508f80ea713abf2b1eab84a2f9a2bd9afc4b09d7caeebfe6` | 4,384,668 | `graduate_students_postdocs_1991.zip` |
| `5327847bdcfc29ed04a593f14fca9267d3e12dfdc0d68447dbe57b0bbf2048e2` | 4,485,638 | `graduate_students_postdocs_1992.zip` |
| `a356998472aaa9d287321d848a5ab3aee83f5c79600b5eb6bf51ded1407a3863` | 4,877,113 | `graduate_students_postdocs_1993.zip` |
| `85c26d8a1003e5ac0ef363f0e4697ba341fbf0af26862a5e2d771be9b58cd2db` | 5,267,691 | `graduate_students_postdocs_1994.zip` |
| `84ebfc25b93981c6b536eabc7087a3d7d2ea4205b565ce9e81185e4df4856123` | 5,284,411 | `graduate_students_postdocs_1995.zip` |
| `f4a2162269609f573b78bc2edc7527813168b396652c2c73b8d8fb4fd729bf66` | 5,322,776 | `graduate_students_postdocs_1996.zip` |
| `9838f916e9189e66a2d551220211494fdcfd87572fbf2bc70057e8504fd72712` | 5,334,508 | `graduate_students_postdocs_1997.zip` |
| `88d11a83d4e6d97c761a525cd5629f893f1af62b3bcbe99a70b592928c1d8708` | 5,340,655 | `graduate_students_postdocs_1998.zip` |
| `4f9c7831c96961177e2f20062c2a7037479a065025e6274917c792a1f13ba75e` | 5,677,969 | `graduate_students_postdocs_1999.zip` |
| `d39ab2aae3899f33a284109f680ad7ef700540008d341dd925f7360d588651ee` | 5,787,112 | `graduate_students_postdocs_2000.zip` |
| `af26267db48d8f0eff4f798f260db3bb75057d4dbfb08cd0beca9c67b0909311` | 5,827,502 | `graduate_students_postdocs_2001.zip` |
| `651f4bf950aa1389c2d2454bcdeef91a0175e68c883b0ce4a9b3d14b27114b5f` | 5,940,163 | `graduate_students_postdocs_2002.zip` |
| `2ef4c74da995129a599a34f58a9761f2297f0e06057a4d1965fb09dfdac89644` | 6,024,687 | `graduate_students_postdocs_2003.zip` |
| `6e885ad704e18e7b3dcb6af1d0da04153605e87fd52bf143f9b41beb75ff9b46` | 6,012,831 | `graduate_students_postdocs_2004.zip` |
| `229833f7af9d592717d6e38255dbcf04d00154f22ba83c6de67f6a11fe4cb2a7` | 6,019,586 | `graduate_students_postdocs_2005.zip` |
| `d84fce1c33ac11851c67e8652c32005bd8eee74fec23c1f58e1473f73fd781ea` | 6,078,919 | `graduate_students_postdocs_2006.zip` |
| `9f3d0a4cd80f13623a058fb30bc488e39d8c520438715d03140fc87cc98c027a` | 6,317,665 | `graduate_students_postdocs_2007.zip` |
| `fd91136ba53dfcdbbdf75fad9bd6ccd5559e4566ed9f38c3fa106366a6fc59d0` | 6,451,893 | `graduate_students_postdocs_2008.zip` |
| `25337375e1514720c8360f58d6e19a034e0e22dc487d4ba865dd574e2b173333` | 6,555,152 | `graduate_students_postdocs_2009.zip` |
| `c11c6b80bc71129d7868612d57fd5267ab60ac9a770c0fcdf5746179b78fcba0` | 7,704,149 | `graduate_students_postdocs_2010.zip` |
| `6019fd57764390d50765a92c1b14cd558bf7c0e975415bb1bad605f352c56ceb` | 7,694,738 | `graduate_students_postdocs_2011.zip` |
| `7b393a89d2dda6e3b4d2ef4703bf65b560909036c9d96cc7a0ff5e2490a8709d` | 7,759,507 | `graduate_students_postdocs_2012.zip` |
| `f35322070e0842acd0f56e09005989482369731b757138797bbc0a1148bd1e8d` | 7,774,268 | `graduate_students_postdocs_2013.zip` |
| `b9df8b83a62c83b9be6ac88eb0f22aca020e080754ab40c36b78b16ed7d4ba85` | 8,087,285 | `graduate_students_postdocs_2014.zip` |
| `2f8d84d5efe57cb19dc448708babf1dc0f22f4d54528005da3b7c23bef854f24` | 8,192,244 | `graduate_students_postdocs_2015.zip` |
| `a968662492dd75bf4d67aa9d29390401bcad6ce48fe50416977ce442885a4c60` | 13,607,574 | `graduate_students_postdocs_2016.zip` |
| `1ef2407fb65d3d770281de1bd5d7510de3823e99d70f08e66ab9932c47b58bf0` | 24,554,018 | `graduate_students_postdocs_2017.zip` |
| `d2704d1fe417fb6483664532b859c2dca3f91bc5de8555a034870dff4c077791` | 25,227,651 | `graduate_students_postdocs_2018.zip` |
| `555e6cc047fc08cae8089daa3169c3f113645817a49f99ac103bfd9fbb6e43e4` | 15,393,825 | `graduate_students_postdocs_2019.zip` |
| `d828d4fa661f075687257e35ed4fc4e930e9c26af63128274a089a4ac37d1628` | 16,168,479 | `graduate_students_postdocs_2020.zip` |
| `b5e2b0e1d18ddb17edcec7e0ba9ab5dfcb4e658ec02e8fbc76d78003797d17de` | 16,433,146 | `graduate_students_postdocs_2021.zip` |
| `874b0eade39f11d1eff24db2ffb869ad8a4c00b247ab856b8d6c599841a0a71c` | 16,655,709 | `graduate_students_postdocs_2022.zip` |
| `585aa6ad7274608453b7eba8f37dcb4966fe42eb0a02290e827062b0c36047d7` | 16,350,970 | `graduate_students_postdocs_2023.zip` |
| `75f7deea78e7648c055d801980d8c0979613603940c09f4a0f1d71157ef8b7ef` | 17,162,817 | `graduate_students_postdocs_2024.zip` |

## Regeneration

To recompute the checksum list (Windows PowerShell):

```powershell
Get-ChildItem data/raw/herd/ | Sort-Object Name | ForEach-Object {
  $h = (Get-FileHash -Algorithm SHA256 $_.FullName).Hash.ToLower()
  "{0}  {1}  {2}" -f $h, $_.Length, $_.Name
} | Set-Content -Encoding utf8 data/raw/herd/_checksums.txt
```

POSIX:

```bash
cd data/raw/herd && sha256sum -- * > _checksums.txt
```

If a recomputed hash diverges from this manifest, the staged file has
drifted from the NSF distribution — re-extract from `NSF_HERD.zip` and
verify against the source-archive hash above before continuing.
