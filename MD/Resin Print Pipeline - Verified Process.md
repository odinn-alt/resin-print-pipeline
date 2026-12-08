# Resin Print Pipeline — Verified Process

ELEGOO Mars 5 (standard, **not** Ultra) · Lychee Slicer 7.6.6 free tier · ELEGOO Water-Washable 2.0, Ceramic Grey

Written 7 Sep 2026 after diagnosing and fixing the 4-Space-Marine plate. Every number below was
measured or byte-verified, not assumed. Where something is a heuristic rather than a measurement,
it says so.

---

## 1. Machine facts

| | |
|---|---|
| Build volume | **143.43 × 89.6 × 150 mm** |
| LCD | 6.6" mono 4K, 4098 × 2560 |
| XY pixel | 0.035 mm (35 µm) → **1 px = 0.001225 mm²** |
| Transfer | USB only, no WiFi |
| Release | Tilted vat; release speed fixed in firmware |
| Quirk | First ~50 layers always run slow regardless of profile |

---

## 2. The calibrated profile (current, verified in the file)

Do not change exposure without re-running the exposure bracket (§2b).

| Parameter | Value |
|---|---|
| Layer height | 50 µm |
| **Normal exposure** | **2.4 s** |
| Bottom exposure | 25 s × 4 layers, 6 transition layers |
| Normal lift | **2.0 mm @ 50 mm/min**, then 4 mm @ 240 mm/min |
| Normal retract | 5 mm @ 240, then 1 mm @ 60 mm/min |
| Wait before cure | **2 s** |
| Wait after lift | **3 s** |
| Bottom lift | **40 mm/min**, then 120 |
| Light intensity | 100 % |
| Anti-aliasing | Off (calibration was done with it off — changing it shifts effective exposure) |

**Why two-stage lift matters.** Stage 1 is the actual peel. If it's too short the model is still
stuck to the film when stage 2 accelerates to 240 mm/min. 1 mm was not enough; 2 mm is.

**ELEGOO's own spec is 75 mm/min lift.** Lychee's stock profile ships 120. Never trust the UI here —
see §3.

## 2b. 2.4 s is confirmed — and the resolution limit it exposes

**Evidence:** exposure bracket 1.8 / 2.1 / 2.4 / 2.7 s, printed 2026-09-20, ids `2026-09-16-028`
through `-031`. Identical test piece each time, exposure the only variable. The earlier Cones run
(`2026-08-28-001/002`) only compared 2.0 vs 2.4 by eye and could not see over-exposure at all.

| Exposure | Support-tip bridges held (0.5/0.4/0.3 mm tips) | Smallest gap still open |
|---|---|---|
| 1.8 s | 0 of 3 | not read |
| 2.1 s | 1 of 3 | not read |
| **2.4 s** | **2 of 3** | **0.3 mm** (walls and pins) |
| 2.7 s | 1 of 3 (two tore off mid-print onto the FEP) | 0.5 mm — 0.3 mm bonded shut |

2.4 s holds support tips best and bleeds least of the ones that hold. **Keep 2.4 s.**

**The limit this measures: nothing closer than ~0.3 mm stays separate.** That is about 2 screen
pixels lower than the geometry suggests, and it is a property of resin + screen, not of the profile.
So:

- **Supports closer than ~0.3 mm WILL bond into a solid wall at any usable exposure.** That is what
  happened on the Judiciar's back (`2026-09-15-001`), twice. The fix is support *spacing*, never
  exposure, and never "add more supports".
- Any modelled gap or slot under ~0.3 mm will print closed. Do not promise detail below it.

**Test-piece geometry** is `scratchpad/exptest.py`; how to read it is
`MD/Exposure Test - How to Read.md`. Re-run the bracket if the resin, the screen or the room
temperature regime changes.

**Side finding — flat slabs curl.** All four test slabs (62 × 36 × 1.5 mm, printed flat on the plate,
no raft) came off visibly banana-warped. Expect the same on wide thin flat parts; it is a reason to
inspect the flat-base plates for curl before adopting the flat-base rule.

---

## 3. Byte-verifying a `.goo` — do this before every print

Lychee has silently reverted the resin profile on us. The UI is not evidence. The file is.

### Header offsets (big-endian floats)

```
195336  normal exposure (s)
195369  bottom exposure (s)
195389  lift speed (mm/min)
```

### Layer table (the real check)

Starts at byte **195477**. Each layer is:

```
uint16   pause flag
float32 × 15   pausePosZ, z, exposure, lightOffDelay, waitAfterCure, waitAfterLift,
               waitBeforeCure, liftDist, liftSpeed, secLiftDist, secLiftSpeed,
               retractDist, retractSpeed, secRetractDist, secRetractSpeed
uint16   light PWM
2 bytes  delimiter 0x0D 0x0A
uint32   data size
N bytes  RLE image data
2 bytes  delimiter
```

Walk it and assert:

- layer count and z-range match what Lychee claimed
- `liftSpeed` / `waitBeforeCure` etc. are the intended values **on every normal layer**, not just the header
- **no collapsed layers** — flag a layer whose data size is < 55 % of **both** the layer immediately
  before and the layer immediately after it. Zero collapsed layers means the slicer output is clean
  and any failure is physical.
  *Do not* compare against a wide neighbourhood median: that falsely flags step changes. It flagged a
  good presupported plate (Castellax, 16 Sep) because the last raft layer sits just before the support
  lattice doubles the data size — the median got dragged up and a normal layer looked like a dropout.

A verified-good file looks like:

```
1115 layers · z 0.05..55.75 mm · step 0.0500
exposures {2.4, 6.17, 9.93, 13.7, 17.47, 21.23, 25.0}   <- proper bottom ramp
NORMAL 1106: liftDist 2.0  liftSpeed 50.0  waitBeforeCure 2.0  waitAfterLift 3.0
BOTTOM 7:    liftSpeed 40.0/50.0
collapsed layers: 0
```

**Caveat on the collapse scan:** it catches whole-layer failures. A defect affecting one model on a
4-up plate only drops that layer ~25 %, under the threshold. It is not a substitute for checking the mesh.

---

## 4. Failure diagnosis — what actually causes what

Established by elimination on real failures, not guessed.

| Symptom | Cause | Fix |
|---|---|---|
| Clean horizontal **slash** through the piece | Peel force at the layer of maximum **combined** cross-section | Tilt, decorrelate peaks, slow stage-1 lift |
| Leg / part **detached or missing** | Loose mesh fragments, or shells that never connect | Strip fragments, fill holes (§5) |
| Print **broke during support removal** | Removed after UV curing | Remove **green** (§9) |
| Model tears off tips mid-print, supports survive | Tips too thin (0.30 mm) | 0.40 mm minimum |
| Supports impossible to dig out | Auto-Bracing on | Bracing **off** |
| Disc cured to the FEP | Under-exposed bottom / plate not levelled | Re-level, 25 s bottom |

### The lesson that cost the most time

**Peel force scales with the total cured area on a layer, summed across every model on the plate.**
Four minis of similar height put their peaks on the same layers and the forces add. The failed
4-marine plate peaked at **1253 mm²**. No single model was overloaded — the plate was.

Also: the failed print **already had** the slow-lift fix (70 mm/min, 2 s wait) and split anyway. Speed
alone is not sufficient. Do not stop at one fix.

---

## 5. Mesh prep — with guards

Downloaded kitbash minis are commonly dozens of overlapping shells with open interior boundaries.
That is normal and prints fine. What is *not* fine is loose fragments.

### The standing rule

> **Never voxel-remesh or boolean a mesh just to clear a non-manifold warning.**
> A remesh once turned a Dominator track from 13 shells into 14,135 (13,520 tiny fragments) — it
> would have printed as vat debris. Verify by counting, always.

### Pipeline

1. **Audit**: count shells, tiny fragments (< 50 verts), boundary edges (edges with exactly 1 face),
   over-connected edges (> 2 faces), volume, bounding box.
2. **Strip tiny fragments** — delete connected components under 50 vertices. These are the specks that
   print as debris. Guard: **volume must not drop more than 1 %.**
3. **Fill holes** — `bmesh.ops.holes_fill` on boundary edges only, then **triangulate** (it emits
   n-gons, which breaks any `foreach_get("vertices", …)` on a `P*3` array), then recalc normals.
   Guards: boundary count must decrease, fragments must not increase, dimension drift < 0.5 %,
   volume change < 2 %. **Revert if any guard fails.**
4. Leave residual interior boundaries alone. Lychee will warn; ignore it.

### ⚠ Never strip fragments from a PRESUPPORTED model

Step 2 is for kitbash minis only. On an author-presupported file, the sub-50-vertex components are the
**raft contact pads** — low-poly by design. The C'Tan Nightbringer (16 Sep) had 491 of them: every one in the
bottom 5mm, median size 8.5mm, none on the model itself. Stripping them would have cut every support off
the build plate.

Before stripping on any file, check *where* the fragments are: if they cluster in the lowest few mm and are
millimetres across, they are raft pads — leave them. Debris is sub-millimetre and scattered through the model.

Presupported files also carry hundreds to thousands of shells (the support lattice) and overlapping geometry.
Cross-section peel estimates on them count overlaps twice, so treat those numbers as upper bounds.

Real results from this set:

| | fragments | boundary edges |
|---|---|---|
| assault_intercessor | 0 → 0 | 0 → 0 |
| primaris_chaplain | 0 → 0 | 0 → 0 |
| primaris_judiciar | **24 → 0** | 4002 → 2483 |
| primaris_techmarine | **73 → 0** | 118 → 10 |

### Volume is not translation-invariant on an open mesh

`bmesh.calc_volume(signed=True)` on a mesh with holes changes when you **move** the mesh. The judiciar
appeared to lose 9.29 % of its volume purely from being placed on the plate. Centre both meshes at
their centroid before comparing, or use rotation/translation-invariant measures instead:

- max radius from centroid
- ratios of the covariance eigenvalues (pure shape, no units)

Those two confirmed zero distortion (drift ≤ 0.13 %) where the volume metric lied.

---

## 6. Orientation — get this right or everything downstream is wrong

### Always establish the native upright orientation first

A file named `*_oriented.stl` from a previous session may already be tilted. Ours were pre-tilted
**26.8°** (23.2° for the techmarine). Applying "+45°" to them landed at **21.6°** from true vertical,
not 45°. This was invisible by eye — the render looked leaned-back and convincing.

**Verify with Kabsch**, not by looking:

1. Load the native (sculptor's) file and the final file.
2. If vertex counts match, centre both and solve for the rotation via SVD (`H = Aᵀ·B`, `R = V·diag(1,1,det)·Uᵀ`).
3. `rmsd == 0.0000` proves it's the same mesh, purely rotated.
4. Lean = angle between `R·[0,0,1]` and `[0,0,1]`.

If vertex counts differ (because you stripped fragments), Kabsch against the *pre-edit* file instead
and compose with the rotation you applied.

### Building a true 45°

From the **native** mesh, apply `Rx(45°) · Rz(φ)`. The lean is then exactly 45° for any φ.
`φ` is a free parameter — spinning the figure around before tipping it. Use it.

### Choose φ jointly, not per model

Minimising each model's own peak independently gave **873.6 mm²** combined. Searching all four
together (18 angles each, precomputed profiles, brute-force over 18⁴) gave **751.3 mm²** — a further
14 %, free. The win comes from putting each figure's peak at a *different height*.

A post-tilt `Rz` for packing changes neither the lean nor the cross-sectional areas — those are
invariant under rotation about Z. Pack freely.

### Computing cross-section area exactly

For a closed, consistently-oriented mesh, slice at height z and sum over the cut segments:

```
area = ½ · Σ (x₁·y₂ − x₂·y₁)
```

Orient each segment so its direction `d` satisfies `d · (−n_y, n_x) > 0`, where `n` is the triangle's
outward normal. No loop assembly needed. Vectorises cleanly; ~0.2 s for a 450k-triangle mesh.

### What orientation will *not* fix

Support count. Measured across 18 orientations at 45°: down-facing area dropped 20–24 % for two
models, **1 % for the judiciar and 0 % for the techmarine.** A figure covered in servo-arms, cables
and hoses has downward-facing surface from every angle. Total gain was 9 %. Don't burn time here.

---

## 7. Plate packing

Search Z-rotation per model (0–175° in 5° steps) plus a two-row shelf assignment, maximising the
tighter of the two slacks. Keep-outs: **3 mm** from the plate edge, **6 mm** between models (supports
need the room).

Axis-aligned placement alone said four minis wouldn't fit. Allowing per-model Z rotation packed them
into **125.9 × 72.7 mm** of a 143.43 × 89.6 plate with **11.2 mm** to spare. Always search rotations
before concluding something doesn't fit.

### Lychee re-centres objects on import

It ignores baked-in world positions, and "Original File Position" and "Arrange All" both leave models
intersecting. **Fix: merge the plate into a single binary STL.** Concatenating triangle payloads and
rewriting the 80-byte header + `uint32` count is trivial, and Lychee then cannot break the layout.
One object also supports fine.

---

## 8. Lychee workflow and its traps

| Trap | Handling |
|---|---|
| Resin profile silently reverts | Byte-verify the goo (§3). Never trust the dialog. |
| Ad gate before export | It shows a **countdown** (e.g. "13 s") that becomes **Continue**. Screenshot and read it — **never blind-click**. Clicking the green bar's `×` can trigger the export instead of dismissing it. |
| Panel layout shifts | Selecting an object inserts the Object Editor block, pushing Move/Arrange **down ~248 px**. Re-locate buttons after any selection change. |
| Import dialog path length | Four quoted paths in one filename field silently truncates. **Import one file at a time.** |
| Generate button greyed | Nothing is selected. Ctrl+A first — density label turns white when live. |
| `Supports Density` | A **slider already pinned at minimum** ("Low"). There is nothing below it. |
| Pro-locked | "Plus" auto-support generator, Proximity thinning, support Import/Export, hollowing. |
| `Custom ▾` | Only Override/Reset preset. No angle threshold, no density. |

### Support settings that work

```
Shape         Cone
Tip diameter  0.40 mm     <- 0.30 caused the Starman to tear off; do not go lower
Tip length    3.00 mm
Diameter      1.30 mm
Preset        Medium
Density       Low          (the floor)
Auto-Bracing  OFF          (bracing is what makes supports undiggable)
Auto-Parent   on
Auto-Lift     on
```

### Island detector

Area filtering is the useful knob. On this plate: **1034 islands at 0.00 mm² → 5 at 0.50 mm².**
The 1029 that vanished were sub-threshold interior artefacts from overlapping kitbash shells — they
sit *inside* solid material and need nothing. Don't panic at a four-figure island count on a kitbash.

---

## 9. Post-processing

1. Drain on the plate, then wash **3–4 min**.
2. **Remove supports now, while the print is green.** Cured water-washable resin is brittle; green
   resin is rubbery and supports peel off. This is the single biggest fix for snapped swords and
   antennae, and it costs nothing.
3. Cut through the **middle of the strut**, not at the contact point, then twist the stub off.
   Delicate parts first.
4. UV cure **2–4 min per side**. Water-washable over-cures easily — 3 min was already plenty.
5. Rinse water is toxic waste. Cure it in sunlight until the sludge solidifies, then bin the solid.

---

## 10. Pre-print physical checklist

- [ ] **Filter the vat** — a failed print leaves cured fragments that will wreck the next one
- [ ] Room temperature near **25 °C** (40 °C caused a failure; resin viscosity and cure both shift)
- [ ] Shake the resin bottle, pour through a filter
- [ ] Build plate levelled and locked
- [ ] FEP clean and taut — repeated failures with cured slabs scraped off will damage it
- [ ] Correct `.goo` on the USB, and **remove superseded files from the stick** so the wrong one can't be picked

---

## 11. Standing rules

### Hard gates for every supported miniature plate

**Do not export or copy a `.goo` to USB until every gate below passes.**

- [ ] **Orientation:** establish the native upright mesh first, then measure a **40-45° lean from
  true vertical; default to 45°**. A small secondary bias is allowed to separate cross-section
  peaks, but it must not turn the detailed front toward the plate.
- [ ] **Face-up proof:** inspect from above and from a low three-quarter angle. Faces, chests,
  weapon faces and other presentation detail must point away from the build plate. Primary support
  contacts belong on backs, undersides, boot soles and other hidden surfaces. If the armored back is
  uppermost while the face is hidden underneath, stop and reverse the tilt before generating supports.
- [ ] **Peel motion:** normal lift is **2.0 mm @ 50 mm/min, then 4 mm @ 240 mm/min**, with **2 s
  wait before cure** and **3 s wait after lift**. Bottom lift is **3 mm @ 40, then 3 mm @ 120**.
  Treat any different sliced metadata as a failed preflight.
- [ ] **Supports:** Cone, Medium, **0.40 mm tip**, 3.00 mm tip length, 1.30 mm shaft, **Low
  density**, Auto-Bracing **OFF**, Auto-Parent on, Auto-Lift on. Never accept blanket support
  contacts on faces, chests, blades or other delicate presentation surfaces.
- [ ] **Support spacing:** no two support shafts closer than **1 mm** surface-to-surface. Below
  ~0.3 mm they cure into one solid wall (§2b) — a large cross-section that both drags on peel and
  is impossible to clean off. Check dense clusters (cloaks, backpacks, between legs) by eye after
  auto-support and delete the crowded ones rather than adding more.
- [ ] **Final validation:** byte-check every layer. Required result: **0 checksum errors, 0 pixel
  errors, 0 Z errors and 0 collapsed layers**, with the calibrated exposure and motion metadata
  present on every applicable layer.

1. **Verify at the byte level.** UI state is not evidence.
2. **Never remesh/boolean to clear a warning.** Count shells and fragments before and after; revert on regression.
3. **Guard every destructive mesh op** with dimension-drift, volume and fragment checks.
4. **Never chain `rm -rf` after a `mv`** without checking exit status — and close Lychee before moving files (it holds locks). This deleted 74 files once.
5. **Measure the angle, don't eyeball it.** A convincing render proved nothing; Kabsch caught a 23° error.
6. **Peel force is a whole-plate property.** Always sum the profiles.
7. Don't blind-click through ad gates or dialogs. Screenshot, read, then click.
8. When a fix doesn't fully work, don't assume the diagnosis was right and the dose was low. The
   slow-lift fix was already applied to the print that failed.

---

## 12. Reference: the 4-marine plate (worked example)

Native upright heights — all consistent Primaris scale, and bases are the correct GW sizes
(intercessor 32 mm, others 40 mm, all 3.00 mm tall):

| | native height | own peak | φ |
|---|---|---|---|
| assault_intercessor | 45.7 mm | 177.1 mm² | 40° |
| primaris_chaplain | 43.4 mm | 205.6 mm² | 20° |
| primaris_judiciar | 42.8 mm | 314.8 mm² | 40° |
| primaris_techmarine | 44.3 mm | 225.5 mm² | 40° |

Result: `4marines_TRUE45.goo` — 1115 layers, 55.75 mm tall, ~4 h 13 m, **751 mm² peak (−40 % vs the
plate that slashed)**, 0 collapsed layers, 21.0 ml of model.

### Scale-checking against a reference

minicompare.info renders at exactly **4 px/mm** on screen and its source assets are **10 px/mm**, so
`height_mm = opaqueHeightPx / 10` straight off the asset. Measure the *opaque* bounding box, not the
image box.

**But total silhouette height is not a scale test.** The reference Interrogator Chaplain measures
55.2 mm — with a crozius raised ~12 mm above its head. Compare like poses, or compare base diameters,
which are exact standards.
