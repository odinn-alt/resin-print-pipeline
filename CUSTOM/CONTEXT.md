# CUSTOM - models made here (pipeline step 1)

One job: make a printable model that didn't come as a finished kit (image-to-3D, kitbash, sculpt).

## Inputs
- Reference (every run): `README.md` (one folder per model, and the image-to-3D pipeline)
- Reference (every run): `../MD/research/local-image-to-3d/report.md` (what local AI models can and can't print)
- Working (this run): the source image or the parts to kitbash
- Tools: `../TOOLS/` (`run3d.py`, `printprep.py`, `fixdepth.py`, `kitbash.py`, `checkmesh.py`)

Do NOT load: other models' folders, `../AI/ComfyUI/` internals.

## Process
1. If the source image or parts are missing, stop and say which.
2. Make `CUSTOM/<model_name>/` and follow `README.md`: generate (or cut and join), fix depth, scale to size.
3. After every boolean: count shells and fragments before and after, and check the volume (`../TOOLS/checkmesh.py`).

## Outputs
- In `CUSTOM/<model_name>/`: the source, the raw mesh, the fixed STL at size, previews, and `notes.md`.
- The sliced file goes to `../GOO/Ready/` and gets logged like any other print.

## Check
`../TOOLS/checkmesh.py` on the final STL: fragment count did not explode; thin features at or above the 0.30 mm floor. `notes.md` says what is wrong with the model and what to watch when printing.
