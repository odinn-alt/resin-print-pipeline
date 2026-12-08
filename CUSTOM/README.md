# CUSTOM — models we made ourselves

Anything generated, kitbashed or sculpted here rather than downloaded as a finished kit.
Downloaded sculpts stay in `IMPORTS/`; sliced files still go to `GOO/Ready` and get logged in
`LOG/print-log.jsonl` exactly like everything else — this folder is the *source*, not the queue.

## One folder per model

```
CUSTOM/<model_name>/
    source_image.jpg            what it was generated from (or the sketch/reference)
    <name>_<model>_raw.glb      straight out of the generator, before any fixing
    <name>_depthfixed_38mm.stl  corrected and scaled, ready for support work
    *.png                       previews (front / side / back)
    notes.md                    what was done, what is wrong with it, what to watch when printing
```

## The pipeline that produced these

Local, free, no subscription. ComfyUI 0.43 with Microsoft's **TRELLIS.2** and TencentARC's
**Pixal3D** (both MIT), running on the RTX 5070 Ti. Tools live in `../TOOLS/`:

| Tool | Does |
|---|---|
| `run3d.py` | image → mesh, geometry only (no texture branch), via the local ComfyUI API |
| `checkmesh.py` | **run this on every generation.** Component count, watertightness, normals, and thin-feature thickness measured against the printer's real 0.3 mm floor |
| `fixdepth.py` | corrects the front-to-back squash single-image generation always has, then sets real-world size |
| `rendermesh.py` | front/side/back previews of a GLB or STL |
| `measure.py` | bounding box and depth/width ratio — use a real sculpt to get the target ratio |
| `render_ref.py` | clean square black-background view for multi-view conditioning |

ComfyUI itself is in `../AI/ComfyUI` (server: `venv\Scripts\python.exe main.py`, then
`python TOOLS/run3d.py <image> --model trellis2 --res 1024 [--qef]`). Put input images in
`AI/ComfyUI/input/`. Use `--qef` for hard-surface subjects (armour, panels, machines); leave it
off for organic ones, where it makes creases jagged.

## What this technology is and is not good for

Measured, not guessed (see `../MD/research/local-image-to-3d/report.md`):

- **Good**: 50–75 mm display pieces, busts, chunky organic shapes, terrain, bases, custom bits.
- **Bad at 28–32 mm**: thin blades, antennae, panel lines, lettering, readable faces. AI thin
  features land around 0.2 mm at that scale, below what the resin holds.
- **Always invented**: anything the source photo could not see. A front-only photo gives a
  plausible but fictional back.
- **Always squashed**: single-image generation under-extrudes depth. Measure a real model of the
  same kind and correct it with `fixdepth.py` before printing.

**Rule of thumb:** generate and judge at 50 mm, require ≥1.5 mm on anything that must survive,
then scale down. `checkmesh.py` prints both numbers for you.
