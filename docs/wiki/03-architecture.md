# Architecture

## Steps and folders

```mermaid
flowchart LR
  I["IMPORTS/<br/>downloaded kits"] --> T
  C["CUSTOM/<br/>image-to-3D, kitbash"] --> T
  T["TOOLS/<br/>measure, prep, check"] --> S["Lychee"]
  S --> G["GOO/Ready/<br/>byte + island checked"]
  G --> L["LOG/print-log.jsonl<br/>queued"]
  L --> P["printer"] --> L2["LOG: outcome"]
  L2 --> A["LOG/analyze.py"]
  L2 --> F["LOG/file_by_outcome.py<br/>GOO/Printed/&lt;outcome&gt;"]
```

| Folder | Holds | Public here |
|---|---|---|
| `IMPORTS/` | downloaded sculpts | contract only |
| `CUSTOM/` | models made here, one folder each | contract and pipeline README |
| `TOOLS/` | 15 Python scripts (10 run inside Blender) | yes |
| `GOO/` | sliced files: `Ready/`, `Printed/<outcome>/`, `Archive/` | contract only |
| `LOG/` | the log, `analyze.py`, `file_by_outcome.py`, `goo_islands.py` | yes |
| `MD/` | process docs, research | yes, minus the vendor manual |

## Two agents, one log

Claude Code and ChatGPT Codex both work in the folder. They do not talk to each other; they
share files. The process doc holds settled knowledge and is read in full before any print work.
The log holds evidence. It is JSON Lines and append-only: two agents can add lines at the same
time without a merge conflict, and a correction is a new line with the same `id` and
`"supersedes": true`, so nothing is ever rewritten. Codex gets the same rules through a prompt
file ([`MD/CODEX-PROMPT.md`](../../MD/CODEX-PROMPT.md)) kept in step with the log README.

## The checks

| Check | Where | Catches |
|---|---|---|
| Shell and fragment count before and after | `TOOLS/checkmesh.py`, `dropdebris.py` | a repair or boolean that shattered the mesh; AI meshes made of thousands of fragments |
| Volume after each boolean | `TOOLS/kitbash.py` | Blender's exact solver failing silently and returning the cutter |
| Settings in the bytes, every layer | process doc section 3 | the slicer reverting the profile after a restart |
| Islands in the layer images | `LOG/goo_islands.py` | regions that cure onto the film instead of the model |
| Queued line before the USB | `LOG/` rules | prints that happen and teach nothing |
| What the data supports | `LOG/analyze.py` | conclusions drawn from too few prints |

## Publishing

`export/export_public.py` copies a fixed list of files from the private folder into this repo,
replaces the absolute folder path, removes purchase prices, and refuses to write if a home path,
email, private IP, key or a private design name survives.
