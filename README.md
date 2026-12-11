# resin-print-pipeline

![Printer](https://img.shields.io/badge/printer-ELEGOO_Mars_5-555)
![Slicer](https://img.shields.io/badge/slicer-Lychee_7.6-6a5acd)
![Python](https://img.shields.io/badge/tools-Python_%2B_Blender-3776ab)
![Agents](https://img.shields.io/badge/agents-Claude_Code_%2B_Codex-d97757)

A resin miniature printing workflow where nothing is assumed: the profile is read back out of
the sliced file's bytes, every print is logged before it starts, and a script says what the log
can and cannot prove. Two AI agents (Claude Code and ChatGPT Codex) work in the same folder and
coordinate through the log.

Hardware: ELEGOO Mars 5 (standard), Mercury Plus V2 wash and cure, ventilated enclosure; an RTX
5070 Ti for local image-to-3D.

## The pipeline

```mermaid
flowchart LR
  A["1. Get a model<br/>IMPORTS/ or CUSTOM/"] --> B["2. Prep<br/>TOOLS/"]
  B --> C["3. Slice<br/>Lychee"]
  C --> V{"byte check<br/>+ island check"}
  V -- pass --> L["4. Log 'queued'<br/>LOG/print-log.jsonl"]
  V -- fail --> C
  L --> P["5. Print"] --> O["log the outcome"]
  O --> AN["LOG/analyze.py"]
```

Each step's folder has a `CONTEXT.md` that says what to read, what to do and how to check it:
[IMPORTS](IMPORTS/CONTEXT.md), [CUSTOM](CUSTOM/CONTEXT.md), [TOOLS](TOOLS/CONTEXT.md),
[GOO](GOO/CONTEXT.md), [LOG](LOG/CONTEXT.md).

## The interesting parts

- **The file is the evidence, not the UI.** The slicer silently reverted the resin profile after
  a restart. Now every `.goo` is decoded and the exposure and lift values are checked on every
  layer, not just the header ([Verified Process](MD/Resin%20Print%20Pipeline%20-%20Verified%20Process.md) section 3).
- **Island check from the sliced file.** [`LOG/goo_islands.py`](LOG/goo_islands.py) decodes each
  layer image from the `.goo` and finds cured regions with nothing under them, which would cure
  onto the film instead of the model. A plate with any is sent back for supports.
- **A log built to be analysed.** [`LOG/print-log.jsonl`](LOG/print-log.jsonl): one JSON line per
  print, append-only, a fixed vocabulary for outcomes and failure modes, so two agents can write
  it at once. [`LOG/analyze.py`](LOG/analyze.py) reports which settings separate successes from
  failures and warns when the sample is too small to mean anything.
- **Mesh repair with guards.** Remeshing to "fix" a downloaded model once shattered it from 4
  shells to 124. Repairs are now only rotate, move and drop debris; booleans are allowed only as
  design (kitbash), with a shell count and a volume check after each one
  ([`TOOLS/kitbash.py`](TOOLS/kitbash.py), [`TOOLS/checkmesh.py`](TOOLS/checkmesh.py)).
- **Local image-to-3D.** TRELLIS.2 and Pixal3D in ComfyUI on a 16 GB card, driven over its HTTP
  API ([`TOOLS/run3d.py`](TOOLS/run3d.py)), with a research report on what these models can and
  cannot print ([report](MD/research/local-image-to-3d/report.md)).

## The numbers (2026-12-08)

From `py -3 LOG/analyze.py`:

| Measure | Value |
|---|---|
| Prints logged (2026-08-28 to 2026-09-26) | 61 |
| With a recorded outcome | 16: 5 success, 6 partial, 5 failed |
| Still `queued` (outcome never written back) | 45 |
| Settings that separate success from failure | peak cross-section area and models per plate (on 16 prints: hypotheses, not findings) |
| Normal exposure, verified by bracket | 2.4 s at 50 µm |

The 45 unresolved prints are the biggest gap: each one is a print that taught nothing. Writing
the outcome back is the first rule in the [log README](LOG/README.md).

## What is here, and what is not

| Here | Not here |
|---|---|
| `TOOLS/` mesh and AI scripts, `LOG/` the log and its tools, `MD/` every doc, step `CONTEXT.md` files | Models and sliced files (other people's sculpts), the vendor's PDF manual, the ComfyUI install, personal design work |

This repo is generated from the private working folder by
[`export/export_public.py`](export/export_public.py), which removes local paths and refuses to
write if anything private is left. Do not edit `TOOLS/`, `LOG/`, `MD/` or the step folders here.

## Start here

- [Parts list](docs/parts.md): every piece of hardware, consumable and program, with exact models.
- [Walkthrough](docs/walkthrough.md): from an unboxed printer to a verified, logged first print.
- [Wiki](docs/wiki/README.md): history, architecture, decisions and what went wrong.
- [Docs index](docs/README.md): every doc in `MD/`.

Built by Odinn with Claude Code and ChatGPT Codex. The folder layout follows the
[workspace-system](https://github.com/odinn-alt/workspace-system) method.

## License

Code, scripts and config: [MIT](LICENSE). Written docs: [CC BY 4.0](LICENSE-docs).
