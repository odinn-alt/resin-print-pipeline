# Decisions and lessons

Every hard rule here was learned by breaking something. The full reasoning is in the
[Verified Process](../../MD/Resin%20Print%20Pipeline%20-%20Verified%20Process.md); this page is
the short list with the reason.

## Decisions

| Decision | Why | Instead of |
|---|---|---|
| Trust the `.goo` bytes, not the slicer screen | Lychee reverted the resin profile after a restart with no warning | Checking the settings panel |
| Log before printing, outcome after | A print with no outcome teaches nothing; 45 of 61 are still in that state | Logging only failures, or from memory |
| JSON Lines, append-only, controlled vocabulary | Two agents write at once; free text cannot be counted | A Markdown table (the early log) |
| `analyze.py` warns when the sample is small | With 16 resolved prints any "pattern" is more likely a confound (a test cone vs a full plate) | Reading trends off the log by eye |
| Repairs only rotate, move and drop debris | A voxel remesh turned 4 shells into 124; a boolean union as repair went from 13 to 28 | Remesh or union to silence a slicer warning |
| Booleans allowed as design, with two checks | A kitbash head swap needs them; the risk is in repairing broken meshes, not cutting a clean one | A blanket ban |
| Measure lean angles; plan rotation for the whole plate | Peel force depends on the plate's total cross-section per layer | Eyeballed 45 degree tilts per model |
| Change one thing per print when diagnosing | Changing three settings and succeeding teaches nothing | Fixing everything at once |
| File names say what the file is, not its history | `FINAL_2`, `RETRY` and `FIXED` piled up; the log holds the history | Suffixes |
| Run image-to-3D natively in ComfyUI, not in a container | By 2026-08-31 TRELLIS.2 and Pixal3D were built into ComfyUI with no compiled CUDA extensions, which removed the problem a container would solve | Docker first |

## Lessons

- **"Slash" failures were peel force, summed across the plate.** Clean horizontal breaks came
  from the layer with the largest combined cross-section: four minis of similar height put their
  peaks on the same layers and the forces added (the failed plate peaked at 1253 mm²). No single
  model was overloaded. The failed print already had the slower lift and split anyway: the fix
  was tilting, offsetting the peaks and the slow lift together.
- **A presupported model's small shells are its supports.** Stripping "fragments" from one
  removes the supports.
- **Volume is not reliable on an open mesh.** Move it and the number changes; check watertight
  first.
- **Lychee re-centres objects on import,** which broke planned plate layouts.
- **Remove supports while the print is green.** Cured water-washable resin is brittle; most
  snapped swords and antennae came from removing supports after curing.
- **The tools rotted quietly.** On 2026-12-08 `analyze.py` crashed partway through its report
  once the log held both single exposures and exposure lists; nobody had run it since September.
  A tool that is not run is not a check.
