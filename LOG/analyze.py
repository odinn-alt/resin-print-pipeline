#!/usr/bin/env python3
"""
Read print-log.jsonl and report what the data does and does not support.

    python analyze.py            # full report
    python analyze.py --gaps     # only the backfill list

Deliberately conservative: it will tell you when there is not enough data to
conclude anything rather than inventing a pattern. Run it BEFORE changing settings.
"""
import json, os, sys
from collections import Counter, defaultdict

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "print-log.jsonl")

def load():
    """Later lines with the same id supersede earlier ones."""
    recs = {}
    order = []
    with open(LOG, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("//"):
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError as e:
                print(f"  !! line {n} is not valid JSON ({e}) - fix it, the log must stay parseable")
                continue
            if r["id"] not in recs:
                order.append(r["id"])
            recs[r["id"]] = r
    return [recs[i] for i in order]

def get(r, path, default=None):
    cur = r
    for k in path.split("."):
        if not isinstance(cur, dict) or k not in cur:
            return default
        cur = cur[k]
    if isinstance(cur, list):          # keep values hashable for set comparisons
        return tuple(cur)
    return cur

FIELDS = [
    "settings.exposure_s", "settings.bottom_exposure_s", "settings.lift_speed",
    "settings.lift_dist_mm", "settings.wait_before_cure_s", "settings.wait_after_lift_s",
    "settings.bottom_lift_speed",
    "geometry.lean_deg", "geometry.peak_area_mm2", "geometry.models_on_plate",
    "supports.tip_mm", "supports.density", "supports.bracing",
    "room_temp_c", "vat_filtered", "verified.collapsed_layers",
]

def main():
    recs = load()
    gaps_only = "--gaps" in sys.argv

    done = [r for r in recs if r["outcome"] in ("success", "partial", "failed")]
    queued = [r for r in recs if r["outcome"] == "queued"]
    good = [r for r in done if r["outcome"] == "success"]
    bad = [r for r in done if r["outcome"] == "failed"]

    print("=" * 72)
    print(f"PRINT LOG  -  {len(recs)} records, {len(done)} with a known outcome")
    print("=" * 72)
    print("  " + ", ".join(f"{k}={v}" for k, v in Counter(r["outcome"] for r in recs).items()))

    if not gaps_only and done:
        print(f"\n  success rate on known outcomes: {len(good)}/{len(done)}"
              f" ({100*len(good)/len(done):.0f}%)")

    # ---- failure modes -------------------------------------------------
    if bad and not gaps_only:
        print("\nFAILURE MODES SEEN")
        for mode, n in Counter(r["failure_mode"] for r in bad).most_common():
            print(f"  {n:>2}x  {mode}")
            for r in bad:
                if r["failure_mode"] == mode:
                    print(f"        {r['id']}  {r['file']}")

    # ---- what can actually be concluded --------------------------------
    if not gaps_only:
        print("\nWHAT THE DATA SUPPORTS")
        if len(good) < 2 or len(bad) < 2:
            print(f"  Not enough resolved prints to correlate anything")
            print(f"  ({len(good)} success, {len(bad)} failed - need >=2 of each).")
            print("  Backfill outcomes before drawing conclusions.")
        else:
            if len(good) < 5 or len(bad) < 5:
                print(f"  !! CAUTION: only {len(good)} success / {len(bad)} failed.")
                print("     At this sample size any 'separation' below is probably a CONFOUND,")
                print("     not a cause. Check whether the two groups differ in kind (calibration")
                print("     test vs real model, 1 model vs 4, small vs tall) before believing it.")
                print("     Treat these as hypotheses to test, never as conclusions.\n")
            informative = False
            for fld in FIELDS:
                gv = {get(r, fld) for r in good if get(r, fld) is not None}
                bv = {get(r, fld) for r in bad if get(r, fld) is not None}
                if not gv or not bv:
                    continue
                if gv == bv:
                    continue
                if gv & bv:
                    note = "overlaps - not decisive"
                else:
                    note = "SEPARATES success from failure"
                    informative = True
                print(f"  {fld:<34} ok={sorted(gv, key=str)}  bad={sorted(bv, key=str)}   <- {note}")
            if not informative:
                print("  No field cleanly separates success from failure yet.")

        # ---- constants -------------------------------------------------
        print("\nCONSTANT ACROSS ALL RESOLVED PRINTS  (cannot explain the DIFFERENCE)")
        print("  (a constant can still be wrong for everything - it just can't explain variance)")
        for fld in FIELDS:
            vals = {get(r, fld) for r in done if get(r, fld) is not None}
            if len(vals) == 1 and len(done) > 1:
                print(f"  {fld:<34} always {list(vals)[0]}")

        # ---- never varied ----------------------------------------------
        print("\nNEVER RECORDED  (blind spots - start measuring these)")
        for fld in FIELDS:
            if not any(get(r, fld) is not None for r in recs):
                print(f"  {fld}")

    # ---- gaps ----------------------------------------------------------
    print(f"\nBACKFILL NEEDED  ({len(queued)} prints with no recorded outcome)")
    for r in queued:
        print(f"  {r['id']}  {r['agent']:<7} {r['file']}")
    if queued:
        print("\n  Each of these is a print we paid resin and hours for and learned nothing from.")
        print("  Append a line with the same id and \"supersedes\": true to resolve one.")

if __name__ == "__main__":
    main()
