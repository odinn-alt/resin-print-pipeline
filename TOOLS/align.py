#!/usr/bin/env python3
"""Square a sculpt up to the axes, so left and right mean something.

    python align.py model.stl out.stl [--height MM] [--band 0.62 1.0] [--range 60]

Downloaded STLs are exported at whatever angle the sculptor left them at, so "the left
shoulder" is not simply -x and a part placed on one side cannot be mirrored to the other.
This finds the yaw that makes the model most nearly mirror-symmetric about x=0, applies
it, then centres and sits it on z=0 - the same frame gridview.py and kitbash.py use.

Only a band of the model is used for the search (by default the top 38%), because a
walking pose is deliberately asymmetric from the waist down while the torso, collar,
helmet and backpack above it are not.
"""
import argparse, sys
import numpy as np, trimesh
from scipy.spatial import cKDTree

ap = argparse.ArgumentParser()
ap.add_argument("mesh"); ap.add_argument("out")
ap.add_argument("--height", type=float, help="also scale to this height, mm")
ap.add_argument("--band", type=float, nargs=2, default=[0.62, 1.0],
                help="fraction of height to judge symmetry over")
ap.add_argument("--range", type=float, default=60.0, help="yaw search range, degrees")
ap.add_argument("--samples", type=int, default=6000)
a = ap.parse_args()

m = trimesh.load(a.mesh)
lo, hi = m.bounds
if a.height:
    m.apply_scale(a.height / (hi[2] - lo[2]))
    lo, hi = m.bounds
m.apply_translation([-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]])
lo, hi = m.bounds
h = hi[2]

pts, _ = trimesh.sample.sample_surface(m, a.samples * 4)
band = pts[(pts[:, 2] >= a.band[0] * h) & (pts[:, 2] <= a.band[1] * h)]
if len(band) < 200:
    sys.exit("the chosen band holds almost no surface - widen --band")
band = band[np.random.default_rng(0).choice(len(band), min(a.samples, len(band)), replace=False)]
print(f"judging symmetry on {len(band)} points between z {a.band[0]*h:.1f} and {a.band[1]*h:.1f} mm")


def err(deg):
    t = np.radians(deg)
    c, s = np.cos(t), np.sin(t)
    p = band.copy()
    x = p[:, 0] * c - p[:, 1] * s
    y = p[:, 0] * s + p[:, 1] * c
    x = x - x.mean()
    q = np.column_stack([x, y, p[:, 2]])
    mir = q.copy(); mir[:, 0] *= -1
    d, _ = cKDTree(q).query(mir)
    return d.mean()


best, lo_d, hi_d, step = None, -a.range, a.range, 2.0
while step >= 0.05:
    cand = np.arange(lo_d, hi_d + 1e-9, step)
    scores = [(err(d), d) for d in cand]
    e, best = min(scores)
    lo_d, hi_d, step = best - step, best + step, step / 4
print(f"best yaw {best:+.2f} deg, mean mirror error {e:.3f} mm "
      f"(was {err(0.0):.3f} mm unrotated)")

m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(best), [0, 0, 1]))
lo, hi = m.bounds
# centre x on the symmetry plane found above; keep y/z as the honest bounding box
band2 = trimesh.sample.sample_surface(m, a.samples)[0]
band2 = band2[(band2[:, 2] >= a.band[0] * h) & (band2[:, 2] <= a.band[1] * h)]
m.apply_translation([-band2[:, 0].mean(), -(lo[1] + hi[1]) / 2, -lo[2]])
lo, hi = m.bounds
print(f"out: x {lo[0]:7.2f}..{hi[0]:6.2f}  y {lo[1]:7.2f}..{hi[1]:6.2f}  z {lo[2]:.2f}..{hi[2]:.2f}")
m.export(a.out)
print("WROTE", a.out)
