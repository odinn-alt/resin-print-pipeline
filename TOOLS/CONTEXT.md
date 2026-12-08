# TOOLS - mesh and AI scripts (pipeline step 2)

One job: hold the scripts that measure, fix, orient, kitbash and generate models.

## Inputs
- Reference (every run): `../MD/Resin Print Pipeline - Verified Process.md` section 5 (mesh prep and its guards)
- Working (this run): the STL or image being worked on, from `../IMPORTS/`, `../CUSTOM/` or `../MY BUILDS/`

Do NOT load: the scripts not needed for the job.

## The scripts
| Script | Does |
|---|---|
| `measure.py`, `gridview.py`, `profile.py`, `proportions.py` | measure a model |
| `checkmesh.py`, `dropdebris.py` | count shells and fragments; drop debris under the 0.30 mm floor |
| `align.py`, `printprep.py` | square a sculpt to the axes; turn a raw generation into a solid at size |
| `kitbash.py`, `assemble.py` | head swaps via a bored socket; place modular kit parts |
| `run3d.py`, `fixdepth.py`, `headshot.py` | image to mesh through the local ComfyUI; fix depth; head crops |
| `render_ref.py`, `rendermesh.py` | preview renders |

## Process
1. If the input model is missing, stop and say so.
2. Run the script for the job (Blender ones as `blender -b --python <script>.py -- <args>`; usage is at the top of each file).
3. Repairs: only rotate, translate and drop debris. Never remesh or boolean to clear a slicer warning.

## Outputs
- The processed STL, written beside its source with a suffix (never over the original).

## Check
`checkmesh.py` before and after: shell and fragment counts did not explode, and after any boolean the volume changed by no more than the cutter holds.
