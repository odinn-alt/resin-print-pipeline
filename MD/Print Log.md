# Print Log

One row per print. The point is that when something works you can repeat it, and when something
fails you can tell whether you've seen it before.

## Dialed-in resin profiles

Fill this in as you calibrate each new resin. These are the numbers worth protecting.

| Resin (brand / type / color) | Layer height | Normal exposure | Bottom exposure | Bottom layers | Lift speed | Notes |
|---|---|---|---|---|---|---|
| **ELEGOO Water Washable 2.0, Ceramic Grey — CURRENT, in vat (confirmed Aug 28)** | 0.05mm | _testing 2.0 / 2.4 / 2.8 / 3.2 — official window is 2.5–3.0, expect winner 2.4/2.8_ | 25s ×4 + 6 transition (Lychee official; ELEGOO says 25–30s ✓) | 4 | Lychee official (1+4mm @ 120+240) | Bracket sliced Aug 28. **Wash: WATER, 2–4 min max** (absorbs water — no long soaks), dry fully, cure 2–4 min. Rinse water = toxic, jug + sun-cure. ⚠ Lychee profile left at 3.2s — set to winner. Brittle family: fine for cones/terrain/toad, not thin mini parts |
| Gray ABS-like (future purchase) | 0.05mm | ? | ? | ? | | Recalibrate from scratch — numbers never carry over between resins |

## Prints

| Date | Model | Resin | Layer | Exposure | Orient | Result | Notes |
|---|---|---|---|---|---|---|---|
| 2026-08-28 | ELEGOO test rook (boxed USB, pre-sliced) | Alcohol-wash grey standard | — | ELEGOO defaults | as sliced | **Failed** | Flat disc cured to film, nothing on plate = bottom layers never gripped. Adhesion/leveling failure, not exposure. Room was **40°C** (spec: 25–30) — rules out cold-resin false-leveling. Suspects: plate protective film / dirty plate / plate not fully seated / disturbed self-check. Recovery: drained + filtered resin, film inspected. **RESOLVED Aug 28 evening** — after physical checklist (plate wipe, seating, hands-off self-check, fan on): next print stuck to plate correctly. |
| 2026-08-28 | Cones of Calibration V3 @ 2.0s | ELEGOO WW 2.0 Ceramic Grey | 0.05mm | 2.0s / 25s×4 | flat, no supports | **Success (adhesion)** | First successful print on the machine. Read: success cones formed (tallest tips touch ceiling), failure cones collapsed correctly, sword fits skull end-to-end, ball slight friction in mug. Verdict: 2.0s ≈ dialed, whisker warm. Cured 3min. **2.0s adopted as working exposure.** |
| 2026-08-28 | **Tug pair (face_side + face_front, 72mm, 15° bow-up)** | ELEGOO WW 2.0 Ceramic Grey | 0.05mm | 2.0s / 25s×4 | 15° pitch, ~110 auto supports each (Medium/Normal + bracing), auto-lift 5mm | _queued_ | `tug_pair_15deg_2.0s.goo` (12.97MB, 946 layers, **1h 58min**, ~70ml). Both variants one plate. Sliced via UI automation. Supports land on flat bottom + stern; both brand-mark side faces clean. |

**Result** = Success / Partial / Failed.
When it fails, write the symptom, not the guess — "fine details missing" beats "bad settings."
The symptom table in `06 Reference\Resin Printing Cheat Sheet.md` maps symptoms to causes.

**Correction / update Aug 28 late evening:** cones_2.4s printed and read **genuinely better than
2.0s** side-by-side → **WINNER: 2.4s** (matches ELEGOO's official 2.5–3.0 window edge). Lychee
profile set to 2.4s. Tug plate re-laid-out: perpendicular, opposite plate sides (face_front along
X left, face_side yawed 90° along Y right, both 15° bow-up, supports intact). New file:
`tug_pair_v2_perpendicular_2.4s.goo` (15.01MB, **2h 4min**) — **PRINT THIS ONE.**
`tug_pair_15deg_2.0s.goo` is superseded (old exposure, old layout) — do not print.

---

## Dominator tank (Aug 29 2026) — multi-plate build

**⚠ Mesh-repair lesson learned the hard way.** Lychee flagged topology errors on the Dominator
parts (42,085 non-manifold edges on the hull, 1,031 per track). I "fixed" them in Blender with a
voxel remesh — which **shattered the meshes**:

| File | Original | After my voxel remesh |
|---|---|---|
| Bodyhollow | 4 shells, 0 tiny fragments | 124 shells, **116 tiny fragments** |
| trackshollow001 | 13 shells, 3 tiny | 14,135 shells, **13,520 tiny fragments** |

Those fragments would have printed as loose debris in the vat — an LCD-cracking hazard. The first
`dominator_body_2.4s.goo` was sliced from the damaged hull and has been **deleted**.

**Rule going forward: do NOT voxel-remesh a model to clear non-manifold warnings.** Minor
non-manifold edges slice fine (slicers use even-odd fill). Verify any repair by counting shells and
tiny fragments before/after. Lychee's "topology errors" warning on this model is expected and safe.

### Plates sliced from the ORIGINAL, unmodified STLs (both verified 2.4s in file bytes)

| Plate | File | Contents | Orientation | Supports | Time |
|---|---|---|---|---|---|
| A | `dominator_A_hull_2.4s.goo` (80.6 MB) | Bodyhollow | Z90 + 20° pitch, 115.3×65.4×65.5mm | 440 + 70 island, 1595 bracings | **3h 04m** |
| B | `dominator_B_tracks_2.4s.goo` (55.8 MB) | both track sections, 11.4mm apart | Z90 + 15° pitch, 120.4×76.7×58.9mm | 938 + 335 island, 863 bracings | **2h 47m** |

Plate layouts were computed in Blender (rotate + translate only, no mesh edits) and exported as
`platA_hull.stl` / `platB_tracks.stl`, both verified to match the originals' topology exactly.

### Plate C — SLICED (full swappable loadout chosen)

`dominator_C_accessories_2.4s.goo` (13.8 MB) — **1h 05m**, 127.4 × 70.0 × 19.1 mm, 2 rows,
20° tilt on every part, 252 supports + 100 island, 47 bracings. Verified 2.4s in file bytes.

All 12 accessory parts, so every weapon option can be magnet-swapped on one tank:
`Mainturret`, `Frontbubbleturret`, `backbubbleturret`, `Fronthatch`, `Backhatch`,
`TwinHB`, `TwinHeavyflamer`, `Twin-Multi-melta`, `Stormbolter` ×2, `HB` ×2.

**Buy for assembly: 4mm × 2mm round magnets** (bubble turret mounts) + superglue.
License: CC BY-NC-SA (sirslamb, Thingiverse 4871934) — personal use, no selling.

## Dominator print order (total ~6h 56m, ~all three plates)

| # | File | Time |
|---|---|---|
| 1 | `dominator_C_accessories_2.4s.goo` | 1h 05m |
| 2 | `dominator_B_tracks_2.4s.goo` | 2h 47m |
| 3 | `dominator_A_hull_2.4s.goo` | 3h 04m |

Start with C — shortest, and it proves the settings on this model before committing 3 hours.

---

## Dominator RE-DO after track failure (Aug 29 2026)

**What failed:** `dominator_B_tracks_2.4s.goo` printed with (a) identical splits through the
fleur-de-lis on BOTH tracks and (b) supports grown into the outer-face crevices. Plate C
(accessories) printed fine on the same machine/exposure, so exposure and the printer are fine.

**Cause I'm certain about — my orientation was wrong.** I stood the shell parts on edge with
their faces vertical, so auto-support reached through the open inner face into the cavities and
onto the show face. Bubble turrets had the same problem (supports inside the domes).

**Cause I'm NOT certain about — the splits.** Two candidates, both consistent with the photos:
1. Slicing voids where the model's overlapping sub-shells hit even-odd fill
2. A one-off bad layer band during that print (both tracks sat at the same Z on one plate)

The flat re-orientation completely remaps which geometry sits at which print height, so the
reprint is the experiment: split reappears in a NEW spot = geometry (cut the part at that seam);
comes out clean = it was a one-off.

**Boolean union was tried and rejected** — EXACT solver made it worse (13 shells → 28, tiny
fragments 3 → 9). Same family of mistake as the voxel remesh. Originals left untouched; only
rotate/translate + dropping sub-50-vertex debris shells.

### New plates — all verified 2.4s / 25s bottom in file bytes

| File | Contents | Orientation | Supports | Time |
|---|---|---|---|---|
| `dominator_trackA_flat_2.4s.goo` (26.4 MB) | track 1 | **flat, outer face UP**, 12° tilt | ~475 | **1h 41m** |
| `dominator_trackB_flat_2.4s.goo` (27.8 MB) | track 2 | flat, outer face UP, 12° tilt | 475 + 165 island | **1h 29m** |
| `dominator_hull_flat_2.4s.goo` (76.2 MB) | hull | **open underside DOWN**, 10° tilt | 364 + 43 island | **3h 22m**, 81.6 ml |

Flat orientation means the two tracks no longer fit on one plate (121 mm needed vs 89.6 available)
— one track per plate now. Supports land on the glue face / inside cavities / bottom rim only.

**Print order: trackA first.** It's the shortest and it answers both open questions at once.

### Gotcha for future UI automation
Long paths typed into the Windows save dialog get truncated by SendKeys — the hull saved as
`02 Sliced - R.goo` in the folder root instead of its intended name. Always verify the produced
filename after saving, and prefer typing just the filename when the dialog is already in the
right folder.

---

## Support settings fix (Aug 30 2026) — the actual cause of the cracking

**Odinn's report:** flat-orientation trackA printed with the outer face CLEAN (orientation fix
worked) but "way too many supports… the piece is literally cracking just trying to take the
supports off," plus a split at the middle road wheel.

**Diagnosis: one cause, not two.** I left supports at **Medium + Auto-Bracing ON**, which built a
rigid scaffold cage welded to a brittle water-washable part. Removal force had to go somewhere and
went into the thinnest cross-section — the wall between the road wheels. That's the split.

### Settings changed (Medium → Light, bracing off)

| | Before | After |
|---|---|---|
| Preset | Medium | **Light** |
| Tip diameter | 0.60 mm | **0.30 mm** |
| Tip length | 3.00 mm | 2.00 mm |
| Support diameter | 1.30 mm | 1.00 mm |
| Auto-Bracing | **ON (571 bracings)** | **OFF (0)** |

Support *count* went slightly up (475 → 522 on trackA) because thin supports need more points —
but **total contact area dropped ~73%** (522×0.30² = 47 vs 475×0.60² = 171), and the bracing cage
is gone entirely. Contact area and rigidity are what resist removal, not the count.

Note: the "Supports Density" slider would not take a new value via UI automation — it stayed on
Normal through two attempts. Light preset alone did the work.

### Current files — all verified 2.4s / 25s bottom in file bytes

| File | Supports | Size | vs heavy version |
|---|---|---|---|
| `dominator_trackA_light_2.4s.goo` | 522 + 165 island, 0 bracing | 22.7 MB | was 26.4 MB |
| `dominator_trackB_light_2.4s.goo` | 481 + 162 island, 0 bracing | 23.5 MB | was 27.8 MB |
| `dominator_hull_light_2.4s.goo` | 363 + 43 island, 0 bracing | 63.9 MB | was 76.2 MB |

Heavy-support versions moved to `03 Printed\superseded\`.

### Removal technique that matters as much as the settings
1. **Remove supports BEFORE curing** — uncured resin is far more forgiving; cured water-washable
   is the most brittle family we have.
2. Warm water (or a hairdryer on low) softens the part first.
3. Work from the middle of the raft outward; **twist supports off, don't pull straight up**.
4. If a section resists, cut the support column with flush cutters rather than forcing the joint.

**If the wheel split STILL appears with light supports removed pre-cure**, it's genuinely the mesh
and the next step is cutting the part at that seam in Blender — not another support tweak.

---

## THE SPLIT — root cause found (Aug 30 2026)

Three prints split. My earlier "removal stress" answer was wrong, and the clue that disproves it
was in the very first failure: **both tracks on that plate split in the SAME PLACE.** Two separate
parts, one plate, identical failure height. Removal damage cannot do that. A bad *layer* can.

**Root cause: layer separation from excessive peel force.** Lychee's "Default (official)" Mars 5
profile runs the first-stage lift at **120 mm/min**; ELEGOO's own spec for this machine is
**75 mm/min**. That first stage is the moment the cured layer peels off the film. Running it 60%
too fast concentrates force at whatever has the **largest cross-sectional area** on that layer:

| Print | Orientation | Split location | = largest cross-section? |
|---|---|---|---|
| Tracks v1 | vertical | fleur-de-lis roundel | YES — biggest solid disc |
| TrackA v2 | flat | road wheels | YES — thickest mass |

The split location moved when the orientation moved, tracking the widest cross-section both times.
That is the peel-force signature, not random failure.

`Wait After Lift = 0s` compounded it — no pause for resin to flow back under the part, so the next
layer forms partly starved.

### Profile change (applies to ALL future prints on this profile)

| Setting | Was | Now |
|---|---|---|
| Normal lift speed, stage 1 | 120 mm/min | **70 mm/min** |
| Wait After Lift | 0 s | **2 s** |

Cost: hull went 3h21m → **4h12m**. Worth it.

### FINAL files — every one byte-verified

All three confirmed at offset 195389 = `70` (slow lift) and 195336 = `2.4` (exposure):

| File | Supports | Size |
|---|---|---|
| `dominator_trackA_FINAL_2.4s.goo` | 522 + 165 island, 0 bracing | 22.7 MB |
| `dominator_trackB_FINAL_2.4s.goo` | 481 + 162 island, 0 bracing | 23.5 MB |
| `dominator_hull_FINAL_2.4s.goo` | 363 + 43 island, 0 bracing | 63.9 MB |

⚠ **Restarting Lychee silently reverts the resin profile to stock (120 mm/min).** This bit once —
two track files were sliced fast-lift before the byte check caught it. Always re-verify offset
195389 after any Lychee restart.

**If a split STILL appears with slow lift**, the remaining candidate is the mesh itself, and the
fix is cutting the part at that seam in Blender.
