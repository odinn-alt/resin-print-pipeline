# GOO - sliced files (pipeline steps 3 and 5)

One job: hold sliced `.goo` files, from ready-to-print to printed.

## Inputs
- Reference (every run): `../MD/Resin Print Pipeline - Verified Process.md` sections 2, 3 and 8 (the profile, the byte check, Lychee's traps)
- Working (this run): the prepped STL from `../IMPORTS/`, `../CUSTOM/` or `../MY BUILDS/`

Do NOT load: `Printed/` and `Archive/` (old slices), `.lys` scenes other than this model's.

## Process
1. If the STL or the process doc is missing, stop and say which.
2. Slice in Lychee (Mars 5 profile, not Ultra). Save the scene in `Scenes/`, the `.goo` in `Ready/`.
3. Byte-verify the `.goo` (process doc section 3), on every normal layer, not just the header.
4. Append a `queued` line to `../LOG/print-log.jsonl`, then copy to the USB.
5. After the print: move the `.goo` to `Printed/` (or `Archive/Superseded/`) and delete superseded files from the USB.

## Outputs
- `Ready/<subject>_<key-variable>.goo` (no FINAL / RETRY / FIXED; the log carries the history).
- After printing, the same file in `Printed/`.

## Check
The byte check shows the profile's values on every normal layer, and a `queued` log line exists before the file reaches the USB. `../LOG/file_by_outcome.py` can re-file `.goo`s by logged outcome (it finds this folder from its own location).
