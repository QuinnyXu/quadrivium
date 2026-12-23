"""etl/build_gss_institution_id_changes.py — where GSS institution IDs change.

``gss_institution_id`` is NCSES's own number. It is not permanent: institutions
are renumbered, merge, or come back to the survey under a new number. This lists
every UNITID that appears under more than one GSS institution ID in 1972-2025.

  renumbered           the new ID starts the year after the old one ends
  returned_new_id      as above, after one or more years out of the survey
  moved_to_existing    the new ID was already in use: a merger, or a campus
                       reported under a parent
  separated            the new ID was not used before, and the old ID continues for
                       other campuses
  split                the UNITID passes to two IDs in the same year
  shared               both IDs carry the UNITID in at least one same year

Output: crosswalks/gss/institution_id_changes.csv.

    uv run python etl/build_gss_institution_id_changes.py
"""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from etl.acquire_gss import RECORD_COUNTS  # noqa: E402

CSV_DIR = ROOT / "data" / "raw" / "gss" / "csv"
OUT = ROOT / "crosswalks" / "gss" / "institution_id_changes.csv"
FIELDS = ["unitid", "change", "old_gss_institution_id", "old_name", "old_first_year",
          "old_last_year", "new_gss_institution_id", "new_name", "new_first_year",
          "new_last_year", "decision_rationale"]
WHY = {
    "renumbered": "Same UNITID, new ID the following year, and the new ID was not used before.",
    "returned_new_id": "Same UNITID, absent for at least one year, then listed under an ID not used before.",
    "moved_to_existing": "The UNITID moved to an ID already used by another institution: a merger, or a campus reported under a parent.",
    "separated": "The UNITID left a parent institution, whose ID continues, for an ID not used before.",
    "split": "The institution closed and its schools passed to two other institutions in the same year.",
    "shared": "Both IDs carry this UNITID in at least one same year, so they were separate reporters.",
}


def main() -> int:
    years: dict = defaultdict(set)      # (unitid, id) -> years
    names: dict = {}                    # (unitid, id) -> (year, name), latest
    id_first: dict = {}                 # id -> first year in use
    id_last: dict = {}                  # id -> last year in use
    for year in RECORD_COUNTS:
        with (CSV_DIR / f"gss{year}_race.csv").open(encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                iid, uid = r["institution_id"], r["UNITID"]
                id_first.setdefault(iid, year)
                id_last[iid] = year
                if uid != "999999":
                    years[uid, iid].add(year)
                    names[uid, iid] = r["Institution_Name"].strip()
    by_uid = defaultdict(list)
    for (uid, iid), ys in years.items():
        by_uid[uid].append((min(ys), max(ys), iid))
    rows = []
    for uid, spans in sorted(by_uid.items()):
        spans.sort()
        for k, (old, new) in enumerate(zip(spans, spans[1:])):
            if k and old[0] == new[0]:
                old = spans[k - 1]
            starts = [s[0] for s in spans]
            if starts.count(new[0]) > 1 and new[0] != starts[0]:
                kind = "split"
            elif years[uid, old[2]] & years[uid, new[2]]:
                kind = "shared"
            elif id_first[new[2]] < new[0]:
                kind = "moved_to_existing"
            elif id_last[old[2]] >= new[0]:
                kind = "separated"
            else:
                kind = "renumbered" if new[0] == old[1] + 1 else "returned_new_id"
            rows.append(dict(zip(FIELDS, (
                uid, kind, old[2], names[uid, old[2]], old[0], old[1],
                new[2], names[uid, new[2]], new[0], new[1], WHY[kind]))))
    with OUT.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    counts = {k: sum(r["change"] == k for r in rows) for k in WHY}
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(rows)} changes, "
          f"{len({r['unitid'] for r in rows})} UNITIDs; {counts}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
