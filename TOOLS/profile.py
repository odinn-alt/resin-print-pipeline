#!/usr/bin/env python3
"""Horizontal cross-section profile of a mesh, to find the neck / waist for kitbashing.

    python profile.py model.stl [--steps 40] [--column 0.30]

Prints, for each Z slice: the full cross-section area, and the area inside a central
column (fraction of the model's width). A helmet or head sits in that central column
while shoulder pads do not, so the neck shows up as the narrow waist of the column
profile even when the shoulders are much wider than the head.
"""
import sys, argparse, os
import numpy as np, trimesh

def load(p):
    s = trimesh.load(p, force='scene')
    ms = list(s.geometry.values()) if hasattr(s, 'geometry') else [s]
    return trimesh.util.concatenate(ms) if len(ms) > 1 else ms[0]

ap = argparse.ArgumentParser()
ap.add_argument("mesh"); ap.add_argument("--steps", type=int, default=40)
ap.add_argument("--column", type=float, default=0.30)
a = ap.parse_args()

m = load(a.mesh)
lo, hi = m.bounds
ext = hi - lo
print(f"{os.path.basename(a.mesh)}  {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f}")
cx, cy = (lo[0]+hi[0])/2, (lo[1]+hi[1])/2
rad = max(ext[0], ext[1]) * a.column / 2
print(f"central column radius {rad:.2f} (={a.column:.0%} of width)\n")
print(f"{'z':>7} {'%h':>5} {'width':>7} {'deep':>7} {'col_w':>7} {'parts':>5}")
for i in range(1, a.steps):
    z = lo[2] + ext[2] * i / a.steps
    sec = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    if sec is None:
        print(f"{z:7.2f} {100*i/a.steps:4.0f}%  (empty)"); continue
    v = np.asarray(sec.vertices)
    w, d = np.ptp(v[:, 0]), np.ptp(v[:, 1])
    inside = v[np.hypot(v[:, 0] - cx, v[:, 1] - cy) <= rad]
    colw = np.ptp(inside[:, 0]) if len(inside) else 0.0
    print(f"{z:7.2f} {100*i/a.steps:4.0f}% {w:7.2f} {d:7.2f} {colw:7.2f} {len(sec.entities):5d}")
