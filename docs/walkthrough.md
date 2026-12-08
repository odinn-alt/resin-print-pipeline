# Walkthrough: from an unboxed printer to a verified, logged first print

Last followed: not yet end to end in one sitting. Written 2026-12-08 from the process doc and
the print log, which record how the setup was actually built from August to September 2026.
Steps 3 (Python part), 8 and 9 were run on 2026-12-08.

Machine: ELEGOO Mars 5 (standard). Other printers need their own numbers: the byte offsets in
step 7 are for ELEGOO `.goo` files, and the exposure must be found again for every resin.

Each step ends with a **Check**. If it fails, stop there.

## 1. Space and safety

Put the printer in a ventilated enclosure that vents outside. Nitrile gloves and eye protection
whenever resin is open. Resin and rinse water never go down a drain: leave the water in the sun
until the resin cures, filter it, bin the solids.

**Check:** with the enclosure fan on, a tissue held at the hose outlet moves, and there is a
labelled jug for used rinse water.

## 2. Machine dry checks

Follow [First Session Checklist](../MD/First%20Session%20Checklist.md) (it was written for an
open-box unit): set the space, unbox and inventory, remove every shipping restraint, then let
the power-on self-check run untouched and note the firmware version.

**Check:** every item on the checklist ticked, and the self-check finished without an error.

## 3. Software

- Lychee Slicer 7.6 (the free tier is enough).
- Blender 4.x, for the scripts that run inside it (`blender -b --python TOOLS/<script>.py -- <args>`).
- Python 3 with three packages for the rest:

```powershell
py -3 -m pip install trimesh numpy scipy
py -3 -c "import trimesh, numpy, scipy; print('ok')"
blender --version
```

Set Lychee to the right machine: **Mars 5, not Mars 5 Ultra**. The profiles differ and the wrong
one prints with the wrong timings. [Software Setup and Links](../MD/Software%20Setup%20%26%20Links.md)
has the details.

**Check:** the Python line prints `ok`, Blender prints a version, and Lychee's printer list shows
"Mars 5".

## 4. Find the exposure for your resin

Print an exposure bracket: the same test sliced at several exposures
([Cones of Calibration plan](../MD/Cones%20of%20Calibration%20V3%20-%20Mars%205%20Slicing%20Plan.md)),
and read it with [Exposure Test: How to Read](../MD/Exposure%20Test%20-%20How%20to%20Read.md).

**Check:** one exposure gives the finest feature that is still separate and solid. Write it into
section 2 of the [Verified Process](../MD/Resin%20Print%20Pipeline%20-%20Verified%20Process.md).
That doc is the only place the profile lives. For ELEGOO Water-Washable 2.0 Ceramic Grey this
came out at 2.4 s at 50 µm.

## 5. Prep the model

```powershell
py -3 TOOLS/checkmesh.py model.stl
```

Repair only by rotating, moving and dropping debris shells (`TOOLS/dropdebris.py`). Never remesh
or boolean a downloaded model to quiet a slicer warning. A presupported model keeps its
fragments: they are the supports.

**Check:** `checkmesh.py` again after any change. The shell and fragment counts did not go up,
and no feature you want to keep is under 0.30 mm.

## 6. Orient and support

Follow sections 6 to 8 of the Verified Process: find the model's native upright first, build a
true 45 degree lean, choose the rotation for the whole plate, compute the peak cross-section
area, then support with the settings in section 8.

**Check:** the lean is measured, not eyeballed, and the plate's peak cross-section area is
written down (it goes into the log).

## 7. Slice and byte-check

Slice in Lychee, save the `.goo`, then read the settings back out of the file. Verified Process
section 3 has the byte offsets of the header and of the per-layer table;
`LOG/goo_islands.py` decodes the same layer table. Check every normal layer, not only the header.

**Check:** exposure, lift distance, lift speed and waits in the file match section 2 on every
normal layer. If one does not, the slicer has reverted the profile: fix it and slice again.

## 8. Island check

```powershell
py -3 -X utf8 LOG/goo_islands.py path\to\plate.goo
```

**Check:** the last line reads `GATE: PASS`. On `GATE: FAIL` it lists each floating region with
its height and position: add supports there and go back to step 7.

## 9. Log it before it prints

Append one line to `LOG/print-log.jsonl` with `"outcome": "queued"`, the settings from step 7
and the geometry from step 6. The schema and the allowed words are in the
[log README](../LOG/README.md).

```powershell
py -3 LOG/analyze.py
```

**Check:** the new print appears under "BACKFILL NEEDED". It stays there until step 10.

## 10. Print, post-process, write the outcome back

Print, then post-process by section 9 of the Verified Process: wash 3 to 4 minutes, take the
supports off while the print is still green, dry fully, cure 2 to 4 minutes a side. Then append a second line with the same `id`, the real `outcome`,
a `failure_mode` from the list if it failed, the symptom in `notes`, and `"supersedes": true`.

**Check:** `py -3 LOG/analyze.py` no longer lists the print as queued, and its outcome counts
toward the totals at the top.

## Optional: make a model from an image

[CUSTOM/README.md](../CUSTOM/README.md) covers the local image-to-3D path: ComfyUI with TRELLIS.2
or Pixal3D, `TOOLS/run3d.py` to drive it, then `fixdepth.py` and `printprep.py`. Read the
[research report](../MD/research/local-image-to-3d/report.md) first for what these models can
and cannot print.

**Check:** `TOOLS/checkmesh.py` on the raw mesh shows one main shell, not thousands of fragments
(a known silent failure on some GPUs).
