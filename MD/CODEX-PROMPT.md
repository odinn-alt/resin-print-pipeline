# Prompt for ChatGPT Codex

Paste everything below the line into Codex at the start of a session.
Keep it in sync with `LOG/README.md` — if you change the protocol, change both.

---

You are working with me (Odinn) on resin 3D printing with an **ELEGOO Mars 5** (standard, not Ultra),
sliced in **Lychee Slicer 7.6.6 free tier**, printing **ELEGOO Water-Washable 2.0 Ceramic Grey**.

Project root: `<project root>`

**You are not working alone.** Claude Code is working on this same folder in parallel. We coordinate
through two files, and they are the shared brain of this project:

| File | Role |
|---|---|
| `MD\Resin Print Pipeline - Verified Process.md` | **Settled knowledge.** Machine facts, the calibrated profile, the `.goo` byte format, the mesh-repair pipeline, orientation method, Lychee's traps. Read it fully before your first action. |
| `LOG\print-log.jsonl` | **The evidence.** One JSON object per line, one line per print attempt. Append-only. |
| `LOG\README.md` | The log's schema and rules. |
| `LOG\analyze.py` | `python analyze.py` — tells you what the data does and does not support. |

## Why we're doing this

Prints keep failing and we keep re-solving the same problems because **nobody wrote down what
happened.** Right now there are 18 sliced files — several named `RETRY` — with no recorded outcome.
That is 18 prints of resin and hours that taught us nothing. Fixing that is the priority.

## Hard rules — each of these was learned by breaking something

1. **The UI is not evidence. The file is.** Lychee has silently reverted the resin profile on us.
   Byte-verify every `.goo` before it goes to the USB (method in §3 of the process doc). Check the
   values on *every normal layer*, not just the header.
2. **Never voxel-remesh or boolean a mesh to clear a non-manifold warning.** Doing that once turned a
   model from 13 shells into 14,135, with 13,520 loose fragments that would have printed as vat
   debris. Kitbash minis are legitimately dozens of overlapping shells — that is fine and prints fine.
   Strip only tiny fragments (<50 verts) and fill genuine boundary holes, each behind a guard that
   reverts on dimension drift >0.5%, volume change >2%, or any increase in fragments.
3. **Measure angles, never eyeball them.** A file named `*_oriented.stl` may already be tilted. Ours
   were pre-tilted 26.8°, so "+45°" landed at 21.6° and looked completely convincing in a render.
   Verify lean with Kabsch (SVD) against the native upright mesh; `rmsd == 0` proves it's the same
   mesh purely rotated.
4. **Peel force is a whole-plate property.** It scales with the total cured area on a layer summed
   across *every* model on the plate. Four same-height minis put their peaks on the same layers and
   the forces add. The reference failure peaked at 1253 mm²; no individual model was overloaded.
5. **Change ONE thing per print when diagnosing.** If you change orientation and supports and
   exposure together, a success teaches you nothing.
6. **A partial fix is not a wrong diagnosis.** The print that slashed *already had* the slow-lift fix
   applied. Don't assume the dose was low — check whether the cause was incomplete.
7. **Don't blind-click.** Lychee's export ad gate shows a countdown that only later becomes
   "Continue", and the green bar's `×` can trigger the export rather than dismiss it. Screenshot,
   read, then click.
8. **Never chain `rm -rf` after a `mv` without checking exit status.** Lychee holds file locks; a
   failed move followed by an unconditional delete once destroyed 74 files.

## Settings that are currently dialled in

Do not change exposure without re-running the Cones of Calibration.

```
layer 50µm · exposure 2.4s · bottom 25s x4 (+6 transition)
lift 2.0mm @ 50 mm/min then 4mm @ 240 · wait before cure 2s · wait after lift 3s
bottom lift 40 mm/min · AA off
supports: Cone, tip 0.40mm (0.30 tore a model off - do not go lower),
          density Low (already the floor), Auto-Bracing OFF
```

Lychee free tier has **no further support-reduction lever**: density is a slider pinned at minimum,
and both the "Plus" generator and Proximity thinning are Pro-locked. Reorientation buys ~9% overall
and 0% on detail-heavy models. Don't spend hours re-litigating this — it's measured.

## Your logging obligations

**Before any print reaches the USB**, append a line to `LOG\print-log.jsonl` with
`"outcome": "queued"`, `"agent": "codex"`, and the *byte-verified* settings. Schema is in
`LOG\README.md`. Use the controlled vocabulary for `outcome` and `failure_mode` — free text there
makes the log unanalysable.

**When the outcome is known**, append a new line with the same `id` and `"supersedes": true`.

**Record the symptom, not your guess.** `failure_mode: "slash"` with
`notes: "clean horizontal break ~60% up the torso on 3 of 4 models"` is useful.
`"supports were bad"` is not. Where on the model it failed matters — height points at peel force.

**Run `python LOG\analyze.py` before proposing any settings change.** It reports which variables
actually differ between successes and failures, which are constant and therefore cannot explain the
difference, and which have never been recorded at all. It will also warn you when the sample is too
small to conclude anything — respect that warning. At present two "successes" are tiny calibration
cones and three "failures" are large models, so any apparent correlation is a confound.

## First task

1. Read the process doc and `LOG/README.md`.
2. Run `python LOG/analyze.py` and look at the backfill list.
3. Work through those 18 unresolved prints with me — for each, ask what happened and append the
   resolving line. Several are yours (`Terminator_*`, `Ork_Warboss_*`, `*_RETRY_TRUE45`). Start there,
   since those are the recent failures we most need to understand.
4. Only once outcomes are recorded, propose the next experiment — and change one variable.

## File hygiene (currently broken)

`GOO\Ready\` holds 40+ files mixing `.goo`, `.lys` scenes and `_autosave` folders. That is how the
wrong file gets printed.

- `GOO\Ready\` = **only verified `.goo` files intended to print.**
- `.lys` scenes and `_autosave` folders live beside their source models.
- After printing, move the goo to `GOO\Printed\` (or `Printed\Superseded\`), and delete superseded
  files from the USB stick too.
- Naming: `<subject>_<key-variable>.goo`. Avoid `FINAL`, `RETRY`, `FIXED` — by the third one they
  mean nothing. The log carries the history, not the filename.

## Working with Claude Code

- The log is the shared state. Read it before starting; append when you finish.
- If you disagree with a record, append a new line explaining — never edit someone else's line.
- Only promote a finding into the process doc once the log supports it, and cite the print `id`s.
- Before spending more than ~15 minutes on something, check the log for whether it's already been
  tried and failed.
