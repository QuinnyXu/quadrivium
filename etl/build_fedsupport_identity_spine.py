"""
etl/build_fedsupport_identity_spine.py — cross-survey institution-identity
spine (v3.0 re-base: UNITID-keyed, native-UNITID join).

The MVP reconstructed FedSupport↔IPEDS identity by name-matching (73.1% FY2023
dollar-match ceiling). The full-series Build Table export carries a **native
IPEDS UnitID**, so name-reconstruction is RETIRED for FedSupport↔IPEDS
(re-base decision (c), authorized 2026-06-01). This build:

  1. JOIN RECEIPT (RH clause-(c), two numbers) — joins the FedSupport
     higher-ed universe to HERD era-B on the NATIVE UNITID and reports the
     institution-match and dollar-match rates (FY2024, with FY2023 beside it),
     each counted two ways: HERD used the UNITID in any era-B year (headline),
     or in the same year (what a join by institution and year returns).
  2. SPINE (authoritative alias) — crosswalks/_shared/institution_identity.csv:
     one row per distinct FedSupport higher-ed UNITID, the NCSES authoritative
     name alias, and whether it joins to a HERD era-B UNITID.
  3. HERD-BACKFILL OFFER (offer-only, Seam-B-gated, gated to IPEDS #4) —
     crosswalks/_shared/herd_unitid_backfill_offer.csv: HERD era-B institutions
     that carry a NULL ipeds_unitid (the §6.3 canonical-not-complete gap, e.g.
     Johns Hopkins) matched by name to a FedSupport native UNITID, OFFERED as a
     candidate. Multi-campus (system-vs-campus grain, Seam B) candidates are
     FLAGGED and NOT offered. **Per the ratified offer-only disposition, these
     are NOT written into the HERD panel — the actual backfill is an IPEDS #4
     deliverable; this file only surfaces what the join would reach.**
  4. REVIEWED RESOLUTIONS (2026-12-22, docs/resolved_unitids_scope.md) —
     crosswalks/_shared/herd_unitid_resolutions.csv lists 8 HERD institutions
     whose UNITID the Maintainer accepted ahead of IPEDS #4. They are matched on
     HERD institution_id, never on name (names change between years), and land
     in the resolved_* / resolution_* spine columns. HERD's own ipeds_unitid
     and every parquet stay unchanged; native and resolved rates are both
     published.
  5. RECORD LINK WITHOUT A UNITID (2026-12-23, docs/fedsupport/fss_fy2024_scope.md)
     — crosswalks/_shared/record_links_without_unitid.csv links HERD record
     102130 to the federal name for the merged Nebraska record. Neither survey
     gives it a UNITID, so none is assigned. It is a separate line in the
     receipt and never part of the headline rates.

Reads:
  crosswalks/_shared/herd_unitid_resolutions.csv        (reviewed, hand-maintained)
  crosswalks/_shared/record_links_without_unitid.csv    (reviewed, hand-maintained)
  data/harmonized/gss_race.parquet                      (graduate headcount match)
  data/harmonized/fedsupport_institution_year.parquet  (higher-ed, matched UNITID)
  data/harmonized/fedsupport_obligations.parquet        (higher-ed $, all rows)
  data/harmonized/herd_panel.parquet                    (era-B UNITID join target)

Reproducibility (§3): deterministic — sorted outputs, documented tiebreaks,
generator-emitted receipt (Option A). Two-build SHA stable.

Author: Skipper, 2026-06-02 (v3.0 re-base).
"""

from __future__ import annotations

import csv as _csv
import io
import re
import sys
from collections import defaultdict
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from etl._load_fedsupport import write_text_clean  # noqa: E402

FS_INSTYEAR = ROOT / "data" / "harmonized" / "fedsupport_institution_year.parquet"
FS_LONG = ROOT / "data" / "harmonized" / "fedsupport_obligations.parquet"
HERD_PARQUET = ROOT / "data" / "harmonized" / "herd_panel.parquet"
SPINE_OUT = ROOT / "crosswalks" / "_shared" / "institution_identity.csv"
BACKFILL_OUT = ROOT / "crosswalks" / "_shared" / "herd_unitid_backfill_offer.csv"
RECORD_LINKS = ROOT / "crosswalks" / "_shared" / "record_links_without_unitid.csv"
RESOLUTIONS = ROOT / "crosswalks" / "_shared" / "herd_unitid_resolutions.csv"
GSS_PARQUET = ROOT / "data" / "harmonized" / "gss_race.parquet"
RECEIPT = (ROOT / "validation" / "reports" / "fedsupport"
           / "identity_spine_match_rate.md")

# Published higher-ed totals (Table 12), the denominators. First is the headline.
RATE_ANCHORS = {2024: 46_854_308, 2023: 48_961_658}
HEADLINE_FY = 2024
GSS_YEAR = 2025
RESOLUTION_SCOPES = {"comparable", "herd_broader"}

# --------------------------------------------------------------------------
# Name normalizer — retained ONLY for the HERD-backfill OFFER (HERD-NULL rows
# carry no UNITID, so the offer must name-match HERD→FedSupport). It is NOT
# used for FedSupport↔IPEDS identity, which is native. Flat token-set with
# city folded in; collisions (>1 UNITID) are Seam-B and left UNOFFERED.
# --------------------------------------------------------------------------
_ABBREV = [
    (r"\bU\.\s*", "university "), (r"\bUniv\.?\b", "university"),
    (r"\bColl\.?\b", "college"), (r"\bC\.\s*", "college "),
    (r"\bInst\.?\b", "institute"), (r"\bTech\.?\b", "technology"),
    (r"\bTechnol\.?\b", "technology"), (r"\bSt\.\s*", "saint "),
    (r"\bA&M\b", "a m"), (r"\bSci\.?\b", "science"), (r"\bMed\.?\b", "medical"),
    (r"\bCtr\.?\b", "center"), (r"\bN\.\s*", "north "), (r"\bS\.\s*", "south "),
    (r"\bE\.\s*", "east "), (r"\bW\.\s*", "west "),
]
_STOP = {"of", "the", "at", "in", "and"}
_LOCATOR = {"campus", "the"}


def _expand(s: str) -> str:
    out = " " + s + " "
    for pat, rep in _ABBREV:
        out = re.sub(pat, rep, out, flags=re.IGNORECASE)
    return out.strip()


def flat_key(name: str) -> frozenset:
    s = re.sub(r",\s*The\b", "", name.strip(), flags=re.IGNORECASE)
    s = _expand(s.replace("-", " ").replace(",", " "))
    s = s.lower().replace("&", " and ")
    s = re.sub(r"[^\w\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return frozenset(t for t in s.split() if t not in _STOP and t not in _LOCATOR)


def read_resolutions() -> list[dict]:
    with RESOLUTIONS.open("r", encoding="utf-8", newline="") as fh:
        return list(_csv.DictReader(fh))


RESOLUTION_COLUMNS = ["resolved_herd_institution_id", "resolved_herd_name",
                      "resolution_method", "resolution_scope",
                      "resolution_rationale"]


def resolution_columns(res: dict | None, latest_name: dict[str, str]) -> dict:
    """The five spine columns; blank unless this UNITID was resolved."""
    if res is None:
        return dict.fromkeys(RESOLUTION_COLUMNS, "")
    hid = res["herd_institution_id"]
    return dict(zip(RESOLUTION_COLUMNS, (
        hid, latest_name[hid], res["resolution_method"],
        res["resolution_scope"], res["decision_rationale"])))


def check_resolutions(rows: list[dict], herd_ids: dict[str, dict],
                      herd_uids: set[str], fs_uids: set[str]) -> None:
    """Stop the build if a reviewed resolution is unsafe to apply.

    `herd_ids` maps each era-B HERD institution_id to its name variants and
    the native UNITIDs it carries."""
    seen_ids: set[str] = set()
    seen_uids: set[str] = set()
    for r in rows:
        hid, uid = r["herd_institution_id"], r["resolved_unitid"]
        if hid not in herd_ids:
            raise ValueError(f"resolution {hid}: not a HERD era-B institution_id")
        if r["herd_inst_name_long"] not in herd_ids[hid]["names"]:
            raise ValueError(f"resolution {hid}: name is not one HERD uses for this ID")
        if herd_ids[hid]["uids"]:
            raise ValueError(f"resolution {hid}: HERD already carries a native UNITID")
        if uid in herd_uids:
            raise ValueError(f"resolution {hid}: UNITID {uid} belongs to another HERD institution")
        if uid not in fs_uids:
            raise ValueError(f"resolution {hid}: UNITID {uid} is not in the spine")
        if hid in seen_ids or uid in seen_uids:
            raise ValueError(f"resolution {hid}: duplicate HERD ID or UNITID")
        if r["resolution_scope"] not in RESOLUTION_SCOPES:
            raise ValueError(f"resolution {hid}: unknown scope {r['resolution_scope']!r}")
        if not r["resolution_method"].strip() or not r["decision_rationale"].strip():
            raise ValueError(f"resolution {hid}: empty method or rationale")
        seen_ids.add(hid)
        seen_uids.add(uid)


def check_offer_file(offer_rows: list[dict], resolutions: list[dict],
                     herd_ids: dict[str, dict]) -> None:
    """Every HERD name variant of a resolved institution must be marked."""
    status = {(o["herd_institution_id"], o["herd_inst_name_long"]): o["offer_status"]
              for o in offer_rows}
    for r in resolutions:
        hid = r["herd_institution_id"]
        for nm in herd_ids[hid]["names"]:
            if status.get((hid, nm)) != "resolved":
                raise ValueError(f"offer file: {hid} {nm!r} is not marked resolved")


def match_rates(con, uids: set[str]) -> dict:
    """FedSupport dollar and GSS graduate-headcount match for a UNITID set."""
    con.execute("CREATE OR REPLACE TEMP TABLE _uids (u VARCHAR)")
    con.executemany("INSERT INTO _uids VALUES (?)", [[u] for u in sorted(uids)])
    fed = dict(con.execute(
        f"""SELECT fiscal_year, SUM(total_se_kusd)
            FROM read_parquet('{FS_INSTYEAR.as_posix()}')
            WHERE fiscal_year IN (2010, 2023, 2024)
              AND CAST(ipeds_unitid AS VARCHAR) IN (SELECT u FROM _uids)
            GROUP BY 1""").fetchall())
    # full_time + part_time only: full_time_first_year is already inside
    # full_time, so adding it would count those students twice.
    gss_total, gss_hit = con.execute(
        f"""SELECT SUM(value),
                   SUM(value) FILTER (WHERE unitid IN (SELECT u FROM _uids))
            FROM read_parquet('{GSS_PARQUET.as_posix()}')
            WHERE year = {GSS_YEAR} AND degree_level = 'all_grad'
              AND gender = 'total' AND race = 'all_races'
              AND enrollment_status IN ('full_time', 'part_time')""").fetchone()
    return {"fed": fed, "gss_total": gss_total, "gss_hit": gss_hit}


def read_record_links(con, herd: str) -> list[dict]:
    """Reviewed links between records that carry no UNITID in either survey.

    Stops the build if either record gains a UNITID or its name disappears."""
    with RECORD_LINKS.open("r", encoding="utf-8", newline="") as fh:
        links = list(_csv.DictReader(fh))
    for k in links:
        hid, first = k["herd_institution_id"], int(k["valid_from_year"])
        got = con.execute(
            f"""SELECT MIN(year), MAX(year), COUNT(ipeds_unitid),
                       BOOL_AND(inst_name_long = ?)
                FROM read_parquet('{herd}') WHERE institution_id = ?""",
            [k["herd_inst_name_long"], hid]).fetchone()
        if got[0] != first or got[2] or not got[3]:
            raise ValueError(f"record link {hid}: HERD record changed: {got}")
        dollars = {}
        for fy, uids, d in con.execute(
            f"""SELECT fiscal_year, COUNT(ipeds_unitid), SUM(obligations_kusd)
                FROM read_parquet('{FS_LONG.as_posix()}')
                WHERE institution_name_raw = ? AND fiscal_year >= ?
                  AND institution_type IN ('Academic institution', 'Academic consortium')
                GROUP BY 1""", [k["fedsupport_name"], first]).fetchall():
            if uids:
                raise ValueError(f"record link {hid}: federal rows carry a UNITID in FY{fy}")
            dollars[fy] = d
        missing = [fy for fy in RATE_ANCHORS if fy >= first and fy not in dollars]
        if missing:
            raise ValueError(f"record link {hid}: federal name missing in {missing}")
        if not k["decision_rationale"].strip():
            raise ValueError(f"record link {hid}: empty rationale")
        k["dollars"] = dollars
    return links


def main() -> int:
    con = duckdb.connect()
    print("=" * 72)
    print("v3.0 re-base — UNITID-keyed cross-survey identity spine")
    print("=" * 72)

    fsiy = FS_INSTYEAR.as_posix()
    fslong = FS_LONG.as_posix()
    herd = HERD_PARQUET.as_posix()

    # --- HERD era-B join target: non-null UNITID set + names; NULL-unitid names ---
    herd_uids = set(r[0] for r in con.execute(
        f"SELECT DISTINCT ipeds_unitid FROM read_parquet('{herd}') "
        "WHERE era='B' AND ipeds_unitid IS NOT NULL").fetchall())
    herd_name_by_uid = {}
    for uid, nm, n in con.execute(
        f"""SELECT ipeds_unitid, inst_name_long, COUNT(*) n
            FROM read_parquet('{herd}')
            WHERE era='B' AND ipeds_unitid IS NOT NULL AND inst_name_long IS NOT NULL
            GROUP BY ipeds_unitid, inst_name_long""").fetchall():
        herd_name_by_uid.setdefault(uid, []).append((nm, n))
    # deterministic alias: most-frequent era-B display name, then alphabetical.
    herd_alias = {uid: sorted(c, key=lambda x: (-x[1], x[0]))[0][0]
                  for uid, c in herd_name_by_uid.items()}
    # HERD era-B names that carry NULL unitid on EVERY row (the §6.3 gap).
    herd_null_names = [r[0] for r in con.execute(
        f"""SELECT DISTINCT inst_name_long FROM read_parquet('{herd}') a
            WHERE era='B' AND inst_name_long IS NOT NULL
              AND NOT EXISTS (SELECT 1 FROM read_parquet('{herd}') b
                 WHERE b.era='B' AND b.inst_name_long=a.inst_name_long
                   AND b.ipeds_unitid IS NOT NULL)""").fetchall()]
    herd_ids: dict[str, dict] = {}
    for hid, nm, uid, last in con.execute(
        f"""SELECT institution_id, inst_name_long, ipeds_unitid, MAX(year)
            FROM read_parquet('{herd}') WHERE era='B' AND inst_name_long IS NOT NULL
            GROUP BY 1, 2, 3""").fetchall():
        e = herd_ids.setdefault(hid, {"names": {}, "uids": set()})
        e["names"][nm] = max(last, e["names"].get(nm, 0))
        if uid is not None:
            e["uids"].add(uid)
    ids_by_name = defaultdict(set)
    for hid, e in herd_ids.items():
        for nm in e["names"]:
            ids_by_name[nm].add(hid)
    print(f"  HERD era-B non-null UNITIDs: {len(herd_uids):,}")
    print(f"  HERD era-B NULL-on-every-row names (§6.3 gap): {len(herd_null_names)}")

    # --- FedSupport higher-ed UNITID universe (native) ---
    fs_uids = set(str(r[0]) for r in con.execute(
        f"SELECT DISTINCT ipeds_unitid FROM read_parquet('{fsiy}')").fetchall())
    # authoritative alias: name in the most-recent fiscal year, tie alphabetical.
    fs_alias = {}
    fs_state = {}
    fs_years = defaultdict(set)
    for uid, fy, nm, st in con.execute(
        f"SELECT ipeds_unitid, fiscal_year, institution_name, state "
        f"FROM read_parquet('{fsiy}')").fetchall():
        fs_years[str(uid)].add(fy)
    for uid, nm, st in con.execute(
        f"""SELECT ipeds_unitid, institution_name, state FROM (
              SELECT ipeds_unitid, institution_name, state, fiscal_year,
                ROW_NUMBER() OVER (PARTITION BY ipeds_unitid
                  ORDER BY fiscal_year DESC, institution_name ASC) rn
              FROM read_parquet('{fsiy}'))
            WHERE rn=1""").fetchall():
        fs_alias[str(uid)] = nm
        fs_state[str(uid)] = st
    print(f"  FedSupport higher-ed distinct native UNITIDs: {len(fs_uids):,}")

    # --- (4) REVIEWED RESOLUTIONS: matched on HERD institution_id, never on name ---
    resolutions = read_resolutions()
    check_resolutions(resolutions, herd_ids, herd_uids, fs_uids)
    res_by_uid = {r["resolved_unitid"]: r for r in resolutions}
    res_hids = {r["herd_institution_id"] for r in resolutions}
    latest_name = {h: sorted(herd_ids[h]["names"].items(), key=lambda x: (-x[1], x[0]))[0][0]
                   for h in res_hids}
    print(f"  reviewed resolutions: {len(resolutions)}")

    # --- (1) JOIN RECEIPT: native-UNITID FedSupport↔HERD ---
    matched_uids = fs_uids & herd_uids
    inst_rate = len(matched_uids) / len(fs_uids) if fs_uids else 0.0
    totals = {fy: con.execute(
        f"SELECT SUM(total_se_kusd) FROM read_parquet('{fsiy}') "
        f"WHERE fiscal_year={fy}").fetchone()[0] for fy in RATE_ANCHORS}
    anchor = RATE_ANCHORS[HEADLINE_FY]
    links = read_record_links(con, herd)

    # --- (3) HERD-BACKFILL OFFER (name-match HERD-NULL → FedSupport native UNITID) ---
    # FedSupport flat-key -> set(native unitid) over the higher-ed universe.
    fs_flat = defaultdict(set)
    for uid in fs_uids:
        fs_flat[flat_key(fs_alias[uid])].add(uid)
    backfill_rows = []
    offer_single = 0
    offer_seamb = 0
    offer_none = 0
    # HERD-NULL dollars recoverable by the offer (uplift ceiling): we measure
    # on the FedSupport side — headline-year dollars on the offered UNITIDs
    # that are NOT currently in HERD (so the join would gain them).
    offered_uids = set()
    for hid in sorted(res_hids):
        res = next(r for r in resolutions if r["herd_institution_id"] == hid)
        for nm in sorted(herd_ids[hid]["names"]):
            backfill_rows.append({
                "herd_inst_name_long": nm,
                "offered_ipeds_unitid": res["resolved_unitid"],
                "fedsupport_name": fs_alias[res["resolved_unitid"]],
                "state": fs_state.get(res["resolved_unitid"], ""),
                "offer_status": "resolved",
                "decision_rationale": (
                    "Reviewed and accepted 2026-12-22, matched on HERD "
                    "institution_id. Rationale in herd_unitid_resolutions.csv. "
                    "NOT written into the HERD panel."),
                "herd_institution_id": hid,
            })
    open_names = [nm for nm in sorted(herd_null_names) if not ids_by_name[nm] & res_hids]
    for nm in open_names:
        fk = flat_key(nm)
        cands = fs_flat.get(fk, set())
        if len(cands) == 1:
            uid = next(iter(cands))
            offer_single += 1
            offered_uids.add(uid)
            backfill_rows.append({
                "herd_inst_name_long": nm,
                "offered_ipeds_unitid": uid,
                "fedsupport_name": fs_alias[uid],
                "state": fs_state.get(uid, ""),
                "offer_status": "single_candidate",
                "decision_rationale": (
                    "HERD era-B row carries NULL ipeds_unitid (canonical-not-"
                    "complete, scoping §6.3); name flat-key matches exactly ONE "
                    "FedSupport native UNITID. OFFER-ONLY — gated to IPEDS #4, "
                    "NOT written into the HERD panel (re-base decision (c))."),
                "herd_institution_id": "; ".join(sorted(ids_by_name[nm])),
            })
        elif len(cands) > 1:
            offer_seamb += 1
            backfill_rows.append({
                "herd_inst_name_long": nm,
                "offered_ipeds_unitid": "",
                "fedsupport_name": "; ".join(sorted(fs_alias[c] for c in cands)),
                "state": "",
                "offer_status": "seam_b_multi_campus_unoffered",
                "decision_rationale": (
                    "name flat-key matches >1 FedSupport native UNITID "
                    "(system-vs-campus grain, Seam B); NO campus pick made — "
                    "UNOFFERED, deferred to HD 3.6 / IPEDS #4."),
                "herd_institution_id": "; ".join(sorted(ids_by_name[nm])),
            })
        else:
            offer_none += 1
    # uplift: headline-year FedSupport dollars on single-candidate offered UNITIDs not in HERD.
    uplift = 0.0
    if offered_uids:
        ol = ",".join("'%s'" % u for u in sorted(offered_uids - herd_uids))
        if ol:
            uplift = con.execute(
                f"""SELECT SUM(total_se_kusd) FROM read_parquet('{fsiy}')
                    WHERE fiscal_year={HEADLINE_FY} AND ipeds_unitid IN ({ol})""").fetchone()[0] or 0.0
    all_uids = herd_uids | set(res_by_uid)
    native, resolved = match_rates(con, herd_uids), match_rates(con, all_uids)
    same_year = {}
    for yr in sorted({*RATE_ANCHORS, GSS_YEAR}):
        yu = set(r[0] for r in con.execute(
            f"SELECT DISTINCT ipeds_unitid FROM read_parquet('{herd}') "
            f"WHERE year={yr} AND ipeds_unitid IS NOT NULL").fetchall())
        ru = {r["resolved_unitid"] for r in resolutions
              if con.execute(f"SELECT COUNT(*) FROM read_parquet('{herd}') "
                             "WHERE institution_id=? AND year=?",
                             [r["herd_institution_id"], yr]).fetchone()[0]}
        same_year[yr] = (match_rates(con, yu), match_rates(con, yu | ru))
    fed2010_total = con.execute(
        f"""SELECT SUM(obligations_kusd) FROM read_parquet('{fslong}')
            WHERE fiscal_year=2010 AND institution_type IN
              ('Academic institution', 'Academic consortium')""").fetchone()[0]
    resolved_rate = resolved["fed"][HEADLINE_FY] / anchor
    ceiling = resolved_rate + uplift / anchor
    print("\n--- (1) NATIVE-UNITID JOIN RECEIPT ---")
    print(f"  institution match: {len(matched_uids):,}/{len(fs_uids):,} = {inst_rate:.1%}")
    for fy, anc in RATE_ANCHORS.items():
        sa, sb = same_year[fy]
        ln = sum(k["dollars"].get(fy, 0) for k in links)
        print(f"  FY{fy} dollars: native {native['fed'][fy]/anc:.1%}, resolved "
              f"{resolved['fed'][fy]/anc:.1%}, with record link "
              f"{(resolved['fed'][fy]+ln)/anc:.1%}; same year "
              f"{sa['fed'][fy]/anc:.1%}, {sb['fed'][fy]/anc:.1%}")
    print(f"  GSS {GSS_YEAR}: {native['gss_hit']/native['gss_total']:.1%} -> "
          f"{resolved['gss_hit']/resolved['gss_total']:.1%}")
    print(f"\n--- (3) HERD-BACKFILL OFFER (offer-only, gated to IPEDS #4) ---")
    print(f"  single-candidate offers: {offer_single}   Seam-B unoffered: {offer_seamb}"
          f"   no FedSupport match: {offer_none}")
    print(f"  FY{HEADLINE_FY} uplift if offers backfilled into HERD: +{uplift:,.0f} kUSD "
          f"(+{uplift/anchor:.1%}) -> ceiling {ceiling:.1%}")

    # --- (2) WRITE SPINE CSV (UNITID-keyed authoritative alias) ---
    SPINE_OUT.parent.mkdir(parents=True, exist_ok=True)
    spine_rows = []
    for uid in sorted(fs_uids, key=lambda u: int(u)):
        joins = uid in herd_uids
        spine_rows.append({
            "ipeds_unitid": uid,
            "fedsupport_name": fs_alias[uid],
            "state": fs_state.get(uid, ""),
            "fedsupport_years": f"{min(fs_years[uid])}-{max(fs_years[uid])}",
            "joins_herd_erab": "yes" if joins else "no",
            "herd_inst_name_long": herd_alias.get(uid, ""),
            "match_basis": "native_unitid",
            "decision_rationale": (
                "FedSupport native IPEDS UnitID (NCSES-assigned); "
                + ("joins HERD era-B on UNITID" if joins
                   else "no HERD era-B row carries this UNITID "
                        "(NSF-funded institution outside the HERD UNITID set "
                        "or HERD-side NULL — see backfill offer)")),
            **resolution_columns(res_by_uid.get(uid), latest_name),
        })
    fields = ["ipeds_unitid", "fedsupport_name", "state", "fedsupport_years",
              "joins_herd_erab", "herd_inst_name_long", "match_basis",
              "decision_rationale", *RESOLUTION_COLUMNS]
    _sio = io.StringIO()
    w = _csv.DictWriter(_sio, fieldnames=fields, lineterminator="\n")
    w.writeheader()
    w.writerows(spine_rows)
    write_text_clean(SPINE_OUT, _sio.getvalue())
    print(f"\n  wrote {SPINE_OUT.name} ({len(spine_rows)} UNITID rows)")

    # backfill offer CSV (sorted: single-candidate first by name, then seam-b)
    bfields = ["herd_inst_name_long", "offered_ipeds_unitid", "fedsupport_name",
               "state", "offer_status", "decision_rationale",
               "herd_institution_id"]
    check_offer_file(backfill_rows, resolutions, herd_ids)
    backfill_rows.sort(key=lambda r: (r["offer_status"], r["herd_inst_name_long"]))
    _sio2 = io.StringIO()
    w = _csv.DictWriter(_sio2, fieldnames=bfields, lineterminator="\n")
    w.writeheader()
    w.writerows(backfill_rows)
    write_text_clean(BACKFILL_OUT, _sio2.getvalue())
    print(f"  wrote {BACKFILL_OUT.name} ({len(backfill_rows)} HERD-NULL rows)")

    receipt = {
        "n_fs_uids": len(fs_uids), "n_herd_uids": len(herd_uids),
        "matched_uids": len(matched_uids), "inst_rate": inst_rate,
        "totals": totals, "links": links,
        "offer_single": offer_single, "offer_seamb": offer_seamb,
        "offer_none": offer_none, "uplift": uplift, "ceiling": ceiling,
        "n_open": len(open_names), "resolutions": resolutions,
        "latest_name": latest_name, "native": native, "resolved": resolved,
        "same_year": same_year, "fed2010_total": fed2010_total,
        "resolved_inst": len(fs_uids & all_uids), "resolved_rate": resolved_rate,
    }
    _write_receipt(receipt, backfill_rows)
    return 0


def _write_receipt(r, backfill_rows) -> None:
    """Generator-emitted clause-(c) receipt (Option A — data-derived figures
    templated; editorial voice as literals; rebuild byte-stable)."""
    A = []
    a = A.append
    pct = lambda x, y: f"{x / y:.1%}"  # noqa: E731
    n, z, sy = r["native"], r["resolved"], r["same_year"]
    k = len(r["resolutions"])
    fy, anc = HEADLINE_FY, RATE_ANCHORS[HEADLINE_FY]
    a("# FedSupport ↔ HERD identity-spine match-rate receipt")
    a("")
    a("Generated by `etl/build_fedsupport_identity_spine.py` (deterministic).")
    a("")
    a("Spine: `crosswalks/_shared/institution_identity.csv`. "
      "Backfill offer: `crosswalks/_shared/herd_unitid_backfill_offer.csv`. "
      "Denominators, the published higher-education totals: "
      + ", ".join(f"FY{y} **${v:,}K**" for y, v in RATE_ANCHORS.items()) + ".")
    a("")
    a("> **Which FY2023 rate is current.** Up to 2026-12-22 this receipt gave "
      "78.5%, or 84.0% with the resolutions, for FY2023. NCSES then removed three "
      "Nebraska UnitIDs from FY2023 (section 1), and the rates below replace "
      "those. The first version of this module matched by name and reached 73.1%.")
    a("")
    a("## 0. Match rates")
    a("")
    a("| Share of federal dollars matched to HERD | Native UNITID | "
      f"With the {k} reviewed resolutions |")
    a("|---|---:|---:|")
    for y, v in RATE_ANCHORS.items():
        sa, sb = sy[y]
        a(f"| **FY{y}, headline** | **{pct(n['fed'][y], v)}** | "
          f"**{pct(z['fed'][y], v)}** |")
        a(f"| FY{y}, same year | {pct(sa['fed'][y], v)} | {pct(sb['fed'][y], v)} |")
    a("")
    a("**The headline counts a UNITID that HERD used in any year since 2010; a "
      "join by institution and year gets the same-year rate.**")
    a("")
    ga, gb = sy[GSS_YEAR]
    a("| Other measures | Native UNITID | With the resolutions |")
    a("|---|---:|---:|")
    a(f"| Institutions, all years ({r['matched_uids']:,} and {r['resolved_inst']:,} of "
      f"{r['n_fs_uids']:,}) | {r['inst_rate']:.1%} | "
      f"{pct(r['resolved_inst'], r['n_fs_uids'])} |")
    a(f"| Federal dollars, FY2010 | {pct(n['fed'][2010], r['fed2010_total'])} | "
      f"{pct(z['fed'][2010], r['fed2010_total'])} |")
    a(f"| GSS graduate students, {GSS_YEAR}, headline | "
      f"{pct(n['gss_hit'], n['gss_total'])} | {pct(z['gss_hit'], z['gss_total'])} |")
    a(f"| GSS graduate students, {GSS_YEAR}, same year | "
      f"{pct(ga['gss_hit'], ga['gss_total'])} | {pct(gb['gss_hit'], gb['gss_total'])} |")
    a("")
    a(f"HERD carries **{r['n_herd_uids']:,}** UNITIDs from 2010 on. The GSS base is "
      f"full-time plus part-time graduate students ({n['gss_total']:,.0f}). "
      "First-year full-time students are already in the full-time count and are "
      "not added again.")
    a("")
    a(f"### The {k} reviewed resolutions")
    a("")
    a(f"On 2026-12-22 the Maintainer accepted UNITIDs for {k} HERD institutions "
      "that carry none. They are matched on HERD `institution_id` and recorded in "
      "`crosswalks/_shared/herd_unitid_resolutions.csv` and the spine's "
      "`resolved_*` / `resolution_*` columns. HERD's own `ipeds_unitid` is "
      f"unchanged. All {k} were rechecked against FY2024 on 2026-12-23.")
    a("")
    a("A match identifies the institution. It does not mean equal scope: do not "
      "compute obligation-to-spending ratios for `herd_broader` rows without "
      "adjustment.")
    a("")
    a("| HERD ID | Institution | UNITID | Scope |")
    a("|---|---|---:|---|")
    for q in sorted(r["resolutions"], key=lambda q: q["herd_institution_id"]):
        a(f"| {q['herd_institution_id']} | {r['latest_name'][q['herd_institution_id']]} | "
          f"{q['resolved_unitid']} | `{q['resolution_scope']}` |")
    a("")
    a("## 1. Nebraska: linked by name, with no UNITID")
    a("")
    a("From FY2023 the University of Nebraska's Lincoln campus, Medical Center and "
      "Central Administration are one record in both surveys, and neither survey "
      "gives it a UNITID. NCSES's previous export still split most of FY2023 across "
      "the three old UNITIDs; the current one does not. We do not restore them or "
      "assign one. `crosswalks/_shared/record_links_without_unitid.csv` links the "
      "two records by name.")
    a("")
    a("| Record link | HERD ID | " + " | ".join(f"FY{y} $K" for y in RATE_ANCHORS) + " |")
    a("|---|---|" + "---:|" * len(RATE_ANCHORS))
    for q in r["links"]:
        a(f"| {q['fedsupport_name']} | {q['herd_institution_id']} | "
          + " | ".join(f"{q['dollars'].get(y, 0):,.0f}" for y in RATE_ANCHORS) + " |")
    a("")
    linked = {y: sum(q["dollars"].get(y, 0) for q in r["links"]) for y in RATE_ANCHORS}
    a("**Counting this link too, the matched share is "
      + " and ".join(f"{pct(z['fed'][y] + linked[y], v)} for FY{y}"
                     for y, v in RATE_ANCHORS.items())
      + "** (same year: "
      + " and ".join(f"{pct(sy[y][1]['fed'][y] + linked[y], v)}"
                     for y, v in RATE_ANCHORS.items())
      + "). It is not part of the headline.")
    a("")
    a("The merged record is not in `fedsupport_institution_year.parquet`, which "
      "holds only rows with a UNITID. Take it from `fedsupport_obligations.parquet`.")
    a("")
    a("## 2. Where the unmatched dollars are")
    a("")
    no_uid = 1 - r["totals"][fy] / anc
    a(f"With the resolutions, {1 - r['resolved_rate']:.1%} of FY{fy} dollars are "
      "still unmatched, on two sides:")
    a("")
    a(f"- **Federal side, {no_uid:.1%}:** rows NCSES marks `No match`, with no "
      "UNITID to join on. This includes the Nebraska record.")
    a(f"- **HERD side, {1 - r['resolved_rate'] - no_uid:.1%}:** rows whose UNITID "
      "no HERD institution carries from 2010 on. Before the resolutions this was "
      f"{1 - n['fed'][fy] / anc - no_uid:.1%}.")
    a("")
    a("**Correction (2026-12-22).** Earlier versions of this receipt said Johns "
      "Hopkins, Ohio State, Texas A&M, Cincinnati and Connecticut could not be "
      "resolved because FedSupport lists each under multiple campus UNITIDs. The "
      "rows support that only for Texas A&M and Connecticut. For Johns Hopkins, "
      "Ohio State and Cincinnati the second UNITID has 4, 17 and 1 rows in "
      "the whole file, none in FY2023 or FY2024. All five are now resolved to the "
      "main campus, with scope differences stated in the rationale. Which campuses "
      "belong to which HERD record remains an IPEDS #4 question (Seam B).")
    a("")
    a("## 3. Backfill offers, not applied")
    a("")
    a(f"Leaving out the resolved institutions, **{r['n_open']}** HERD era-B names "
      f"carry NULL `ipeds_unitid` on every row: **{r['offer_single']}** match exactly "
      f"one FedSupport native UNITID (offered), **{r['offer_seamb']}** match multiple "
      "campus UNITIDs (Seam B — UNOFFERED, no forced pick), "
      f"**{r['offer_none']}** have no FedSupport higher-ed match. **These offers are "
      "NOT written into the HERD panel** — they record what the join would reach "
      "once the IPEDS #4 cycle resolves HERD's UNITIDs. Resolved institutions stay "
      "in the offer file, one row per HERD name, with the status `resolved`.")
    a("")
    a(f"Accepting the remaining single-candidate offers too would raise the FY{fy} "
      f"headline rate from **{r['resolved_rate']:.1%}** to **{r['ceiling']:.1%}** "
      f"(${r['uplift']:,.0f}K).")
    a("")
    a("First single-candidate offers, by name:")
    a("")
    a("| HERD name (NULL UNITID) | Offered UNITID | FedSupport name |")
    a("|---|---|---|")
    singles = [b for b in backfill_rows if b["offer_status"] == "single_candidate"]
    for b in singles[:12]:
        a(f"| {b['herd_inst_name_long']} | {b['offered_ipeds_unitid']} | "
          f"{b['fedsupport_name']} |")
    a("")
    a("## 4. Scope")
    a("")
    a("The FedSupport join uses native UNITIDs. Names are used only for the offers "
      "above and the reviewed Nebraska link. The spine covers the active surveys; "
      "identity over time and the system-to-campus hierarchy (Seam B) belong to "
      "the IPEDS cycle.")
    write_text_clean(RECEIPT, "\n".join(A) + "\n")
    print(f"  wrote {RECEIPT}")


if __name__ == "__main__":
    sys.exit(main())
