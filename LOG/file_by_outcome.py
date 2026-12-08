#!/usr/bin/env python3
"""
File every sliced .goo into a folder that matches its recorded outcome in print-log.jsonl.

    python file_by_outcome.py            # dry run - shows what WOULD move
    python file_by_outcome.py --apply    # actually move

Layout:
    GOO/Ready/              queued - not yet printed, or outcome unknown
    GOO/Printed/Success/    outcome == success
    GOO/Printed/Partial/    outcome == partial
    GOO/Printed/Failed/     outcome == failed
    GOO/Printed/Abandoned/  outcome == abandoned

Only MOVES. Never deletes. If a destination file already exists it is left alone and reported.
The log is the source of truth: to move a file, resolve its outcome in the log, then re-run.
"""
import json, os, shutil, sys

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "GOO")
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "print-log.jsonl")
DEST = {
    "success":   os.path.join(ROOT, "Printed", "Success"),
    "partial":   os.path.join(ROOT, "Printed", "Partial"),
    "failed":    os.path.join(ROOT, "Printed", "Failed"),
    "abandoned": os.path.join(ROOT, "Printed", "Abandoned"),
}
SEARCH = [
    os.path.join(ROOT, "Ready"),
    os.path.join(ROOT, "Archive", "Failed"),
    os.path.join(ROOT, "Archive", "Superseded"),
    os.path.join(ROOT, "Printed"),
]

def load():
    """Later lines with the same id supersede earlier ones."""
    recs, order = {}, []
    with open(LOG, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            if r["id"] not in order_seen(recs):
                order.append(r["id"])
            recs[r["id"]] = r
    return [recs[i] for i in order]

def order_seen(d):
    return d

def find_file(name):
    for d in SEARCH:
        p = os.path.join(d, name)
        if os.path.isfile(p):
            return p
        # also look one level down (Printed/Success etc.)
        if os.path.isdir(d):
            for sub in os.listdir(d):
                q = os.path.join(d, sub, name)
                if os.path.isfile(q):
                    return q
    return None

def main():
    apply = "--apply" in sys.argv
    recs = load()
    moved = skipped = missing = staying = 0
    print("=" * 70)
    print("DRY RUN - nothing will move. Re-run with --apply to do it." if not apply
          else "APPLYING - moving files to match recorded outcomes.")
    print("=" * 70)
    for r in recs:
        out = r.get("outcome")
        name = r.get("file")
        if not name or not name.endswith(".goo"):
            continue
        if out not in DEST:
            staying += 1
            continue
        src = find_file(name)
        if not src:
            print(f"  MISSING   {name}   (logged {out}, file not on disk)")
            missing += 1
            continue
        dst_dir = DEST[out]
        dst = os.path.join(dst_dir, name)
        if os.path.abspath(src) == os.path.abspath(dst):
            continue
        if os.path.exists(dst):
            print(f"  SKIP      {name}   (already in {out.title()})")
            skipped += 1
            continue
        rel = os.path.relpath(src, ROOT)
        print(f"  {out.upper():<9} {name}\n            from {rel}")
        if apply:
            os.makedirs(dst_dir, exist_ok=True)
            shutil.move(src, dst)
        moved += 1
    print()
    print(f"  {moved} to move, {skipped} already filed, {missing} logged but not on disk")
    print(f"  {staying} still queued / unresolved - these stay in Ready/")
    if not apply and moved:
        print("\n  re-run with --apply to perform the moves")

if __name__ == "__main__":
    main()
