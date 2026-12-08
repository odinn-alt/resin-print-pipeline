#!/usr/bin/env python3
"""Sanity-check an AI-generated mesh before it goes anywhere near the slicer.

    python checkmesh.py out.glb [more.glb ...]

Catches the Blackwell silent-corruption failure first (a finished-looking file made of
thousands of disconnected fragments), then reports the things that decide whether the
mesh can be printed at 32 mm: watertightness, component count, and - the one that
actually bites - how thin the thin parts are once scaled down.

Printer facts this is checking against (measured on Odinn's Mars 5, see
MD/Resin Print Pipeline - Verified Process.md section 2b):
  - nothing closer than ~0.3 mm stays separate
  - 0.4 mm support tips hold at 2.4 s exposure
"""
import sys, os

try:
    import trimesh
    import numpy as np
except ImportError:
    sys.exit("needs trimesh + numpy:  pip install trimesh numpy")

FRAGMENT_ALARM = 100      # >= this many components means the CuMesh/sm_120 bug, not a model
MIN_FEATURE_MM = 0.30     # measured separation limit
SAFE_FEATURE_MM = 1.50    # require this at 50 mm so it survives the scale down
TARGET_MM = 32.0          # heroic-scale miniature
JUDGE_MM = 50.0           # generators default to roughly this size


def check(path):
    print(f"\n=== {os.path.basename(path)}")
    scene_or_mesh = trimesh.load(path, force='scene')
    meshes = list(scene_or_mesh.geometry.values()) if hasattr(scene_or_mesh, 'geometry') else [scene_or_mesh]
    mesh = trimesh.util.concatenate(meshes) if len(meshes) > 1 else meshes[0]

    verdict = []
    comps = mesh.split(only_watertight=False)
    n = len(comps)
    print(f"  triangles         {len(mesh.faces):,}")
    print(f"  components        {n}")
    if n >= FRAGMENT_ALARM:
        print(f"  !! {n} disconnected pieces - this is the sm_120 CuMesh corruption, NOT a usable mesh.")
        print(f"     Expect 1-5. Regenerate, or use the marching-cubes bypass. Stop here.")
        return False

    # size of each component relative to the biggest, to spot dust vs real parts
    if n > 1:
        vols = sorted((abs(c.volume) if c.is_volume else c.area) for c in comps)
        print(f"  dust pieces       {sum(1 for v in vols if v < vols[-1] * 1e-4)} (under 0.01% of the largest)")

    print(f"  watertight        {mesh.is_watertight}")
    if not mesh.is_watertight:
        try:
            print(f"  open edges        {len(trimesh.repair.broken_faces(mesh))} broken faces")
        except Exception:
            pass
        verdict.append("not watertight - run Make Manifold in Blender before slicing")
    print(f"  normals consistent {mesh.is_winding_consistent}")
    if not mesh.is_winding_consistent:
        verdict.append("inconsistent normals - Recalculate Normals in Blender")

    ext = mesh.extents
    longest = float(max(ext))
    print(f"  bounding box      {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} (file units, meaningless - generators normalise)")

    # thickness: sample the inscribed-sphere radius at a sample of surface points,
    # scaled as if the longest axis were JUDGE_MM
    k = JUDGE_MM / longest if longest else 1.0
    try:
        pts, _ = trimesh.sample.sample_surface(mesh, 4000)
        prox = trimesh.proximity.ProximityQuery(mesh)
        sdf = prox.signed_distance(pts + mesh.face_normals[
            prox.vertex(pts)[1] if False else np.zeros(len(pts), dtype=int)] * 0)  # placeholder, see below
    except Exception:
        sdf = None

    # simpler, more robust thinness proxy: distance from each sampled point to the
    # nearest point on a *different* part of the surface, via a voxel skeleton is
    # overkill - use the mesh's own inscribed radius through ray casting instead.
    try:
        pts, fid = trimesh.sample.sample_surface(mesh, 2000)
        normals = mesh.face_normals[fid]
        origins = pts - normals * 1e-4          # step just inside the surface
        hits = mesh.ray.intersects_location(origins, -normals, multiple_hits=False)
        if len(hits[0]):
            thick = np.linalg.norm(hits[0] - origins[hits[1]], axis=1) * k
            thick = thick[thick > 1e-6]
            if len(thick):
                p1 = float(np.percentile(thick, 1))
                p5 = float(np.percentile(thick, 5))
                print(f"  thickness @ {JUDGE_MM:.0f}mm   1st pct {p1:.2f} mm, 5th pct {p5:.2f} mm, median {np.median(thick):.2f} mm")
                at_target = p1 * TARGET_MM / JUDGE_MM
                print(f"  that 1st pct at {TARGET_MM:.0f}mm -> {at_target:.2f} mm  (printer floor {MIN_FEATURE_MM:.2f} mm)")
                if p1 < SAFE_FEATURE_MM:
                    verdict.append(
                        f"thinnest 1% is {p1:.2f} mm at {JUDGE_MM:.0f}mm; thicken to {SAFE_FEATURE_MM:.1f} mm "
                        f"or print bigger - at {TARGET_MM:.0f}mm it lands at {at_target:.2f} mm")
    except Exception as e:
        print(f"  thickness         (could not measure: {e})")

    print(f"  volume ok         {mesh.is_volume}")
    if verdict:
        print("  --- fix before printing:")
        for v in verdict:
            print(f"      - {v}")
    else:
        print("  --- clean: watertight, consistent, no thin-feature warnings")
    return True


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for p in sys.argv[1:]:
        try:
            check(p)
        except Exception as e:
            print(f"\n=== {os.path.basename(p)}\n  FAILED to load: {e}")
