#!/usr/bin/env python3
"""Drop fragment shells too small to print, which otherwise end up loose in the vat.

    python dropdebris.py in.stl out.stl [--min-mm 0.30] [--dry-run]

A loose fragment is not a harmless extra: it cures as a chip on the film and the next
layer presses the plate onto it, which is how LCDs crack. Anything whose bounding box
is smaller than the printer's measured feature floor cannot print as an object at all,
so it is only debris.

Shells that are small but above the floor are KEPT and listed - multi-part sculpts
legitimately carry separate studs, cables and blades as their own overlapping solids,
and those slice fine.
"""
import argparse
import numpy as np, trimesh

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out", nargs="?")
ap.add_argument("--min-mm", type=float, default=0.30,
                help="drop shells whose bounding-box diagonal is under this (printer floor)")
ap.add_argument("--dry-run", action="store_true")
a = ap.parse_args()

m = trimesh.load(a.src)
parts = m.split(only_watertight=False)
rows = []
for p in parts:
    lo, hi = p.bounds
    rows.append((float(np.linalg.norm(hi - lo)), len(p.vertices), p))
rows.sort(key=lambda r: -r[0])

keep = [r for r in rows if r[0] >= a.min_mm]
drop = [r for r in rows if r[0] < a.min_mm]
print(f"{a.src}")
print(f"  {len(m.faces):,} faces, {len(parts)} shells")
print(f"  keeping {len(keep)}: largest {rows[0][0]:.1f} mm, smallest kept {keep[-1][0]:.3f} mm"
      if keep else "  nothing to keep?!")
if drop:
    print(f"  dropping {len(drop)} debris shell(s) under {a.min_mm} mm:")
    for d, nv, _ in drop[:12]:
        print(f"      {d:7.4f} mm across, {nv} vertices")
    if len(drop) > 12:
        print(f"      ... and {len(drop)-12} more")
else:
    print(f"  no shells under {a.min_mm} mm - nothing to drop")

if a.dry_run or not a.out:
    raise SystemExit(0)
out = trimesh.util.concatenate([r[2] for r in keep]) if len(keep) > 1 else keep[0][2]
out.export(a.out)
print(f"  -> {len(out.faces):,} faces, {len(out.split(only_watertight=False))} shells")
print("WROTE", a.out)
