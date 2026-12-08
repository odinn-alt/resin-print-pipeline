# Print Log System

Shared by **Claude Code** and **ChatGPT Codex**. Both agents read and write the same files.
The point is to stop re-solving the same failure and to make each print teach us something.

---

## Files

| File | What it is |
|---|---|
| `print-log.jsonl` | **The log.** One JSON object per line, one line per print attempt. Append-only. |
| `analyze.py` | Reads the log and prints what we can and cannot conclude. Run it before changing anything. |
| `README.md` | This file — schema and rules. |

**Why JSONL:** two agents can append at the same time without merge conflicts, and it's directly
analysable. Never rewrite or reorder existing lines. To correct a record, append a new line with the
same `id` and `"supersedes": true`.

---

## The five rules

1. **Every print gets a line — before it goes on the printer.** Log it at slice time with
   `"outcome": "queued"`. A file that was never logged does not exist.
2. **Update the outcome the moment you know it.** Append a corrected line (same `id`,
   `"supersedes": true`). An unresolved `queued` older than a day is a hole in the data.
3. **Change ONE thing per print when diagnosing.** If you change orientation *and* supports *and*
   exposure, a success teaches you nothing. Record what you changed in `changed_vs_previous`.
4. **Use the controlled vocabulary** for `outcome` and `failure_mode`. Free text in those fields
   makes the log unanalysable. Put the nuance in `notes`.
5. **Symptom, not guess.** `failure_mode: "slash"` plus `notes: "clean horizontal break ~60% up
   the torso on 3 of 4 models"` is useful. `"bad supports"` is not.

---

## Schema

```jsonc
{
  "id": "2026-09-09-002",         // date + sequence. Unique. Reuse only to supersede.
  "date": "2026-09-09",           // local date of the PRINT (not the slice)
  "agent": "claude" | "codex" | "odinn",   // who created this record
  "file": "Terminator_Bases_RETRY_TRUE45.goo",
  "models": ["terminator_a", "terminator_b"],
  "resin": "ELEGOO WW 2.0 Ceramic Grey",
  "room_temp_c": 25,              // null if not measured — say so rather than guessing
  "vat_filtered": true,           // did you filter before this print?

  "settings": {                   // byte-verified from the .goo, not copied from the UI
    "layer_mm": 0.05,
    "exposure_s": 2.4,
    "bottom_exposure_s": 25,
    "bottom_layers": 4,
    "lift_dist_mm": 2.0,
    "lift_speed": 50,
    "wait_before_cure_s": 2,
    "wait_after_lift_s": 3,
    "bottom_lift_speed": 40
  },

  "geometry": {
    "lean_deg": 45.0,             // from TRUE vertical, Kabsch-verified. null if unmeasured.
    "peak_area_mm2": 751.3,       // combined across every model on the plate
    "models_on_plate": 4,
    "layers": 1115,
    "plate_mm": [125.9, 72.7, 55.75]
  },

  "supports": {
    "preset": "Medium", "tip_mm": 0.40, "density": "Low",
    "bracing": false, "count": null
  },

  "verified": {                   // §3 of the process doc
    "bytes_checked": true,
    "collapsed_layers": 0,
    "mesh_fragments": 0
  },

  "outcome": "success",
  "failure_mode": null,
  "changed_vs_previous": ["lift 70->50 mm/min"],
  "notes": "",
  "supersedes": false
}
```

### `outcome` — pick exactly one

| Value | Meaning |
|---|---|
| `queued` | Sliced and logged, not yet printed |
| `success` | Came off the plate intact and usable |
| `partial` | Printed, but something is unusable — say which part in `notes` |
| `failed` | Not usable |
| `abandoned` | Cancelled mid-print, or never printed. Say why. |

### `failure_mode` — pick exactly one (null on success)

| Value | Symptom |
|---|---|
| `slash` | Clean horizontal break through the piece — layer separation |
| `missing_parts` | A limb/weapon absent or detached from the model |
| `supports_only` | Supports printed, model absent — it tore off the tips |
| `disc_on_film` | Flat slab cured to the FEP, nothing on the plate |
| `nothing_printed` | Empty plate, empty film |
| `warp` | Printed but curled/bent, usually thin flat parts |
| `broke_on_removal` | Survived printing, broke during support removal |
| `debris_in_vat` | Loose cured fragments |
| `poor_detail` | Printed but soft/blurred/over-cured detail |
| `layer_shift` | Visible offset between layer bands |
| `other` | Anything else — describe fully in `notes` |

---

## Workflow

**At slice time**
1. Byte-verify the `.goo` (§3 of `MD/Resin Print Pipeline - Verified Process.md`).
2. Append a line with `"outcome": "queued"` and the real measured numbers.
3. Only then copy to the USB.

**After the print**
4. Append a corrected line: same `id`, `"supersedes": true`, real `outcome` and `failure_mode`.
5. Photograph failures. Note *where* on the model it failed — height matters, it points at peel force.

**Before changing anything**
6. Run `python analyze.py`. It will tell you which variables actually differ between successes and
   failures, and which are constant and therefore cannot explain the difference.

---

## Folders follow the log, not the other way round

`python file_by_outcome.py` reads the log and files every `.goo` into the folder matching its
recorded outcome. Dry run by default; `--apply` performs the moves. It only ever MOVES, never deletes.

```
GOO/Ready/              queued - not yet printed, or outcome not recorded
GOO/Printed/Success/    outcome == success
GOO/Printed/Partial/    outcome == partial
GOO/Printed/Failed/     outcome == failed
GOO/Printed/Abandoned/  outcome == abandoned
GOO/Scenes/             .lys scenes and _autosave folders (never in Ready)
```

**A file only leaves `Ready/` once its outcome is in the log.** That is deliberate: it makes the
backlog of unrecorded prints physically visible. If `Ready/` is full of things you have already
printed, the log is behind.

## File hygiene (this has already bitten us)

`GOO/Ready/` had 40+ mixed files including `.lys` scenes, `_autosave` folders and superseded goos.
That is how the wrong file gets printed.

- `GOO/Ready/` holds **only `.goo` files that are verified and intended to print.**
- `.lys` scenes and `_autosave` folders belong beside their source models, not in `Ready`.
- The moment a print finishes, move the goo to `GOO/Printed/` (or `GOO/Printed/Superseded/`).
- Remove superseded files from the USB stick as well.
- Naming: `<subject>_<key-variable>.goo`, e.g. `4marines_TRUE45.goo`. Avoid `FINAL`, `RETRY`,
  `FIXED` — they stop meaning anything by the third one. The log carries the history, not the filename.

---

## Coordinating two agents

- **The log is the shared state.** Read it before starting; append when you finish.
- Put your name in `agent`. If you spot a contradiction with the other agent's record, append a new
  line with `notes` explaining, don't edit theirs.
- The process doc (`MD/Resin Print Pipeline - Verified Process.md`) holds *settled* knowledge.
  Only promote something into it once the log shows evidence — and cite the print `id`s.
- If you're about to spend more than ~15 minutes on something, check the log for whether it's already
  been tried and failed.
