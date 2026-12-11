# resin-print-pipeline: map

Public showcase of a resin miniature printing workflow. **Everything here is public.** The
working folder (models, sliced files, personal designs) stays private.

| Path | What |
|---|---|
| `README.md` | Front page: pipeline, interesting parts, numbers |
| `LICENSE`, `LICENSE-docs` | MIT for code, scripts and config; CC BY 4.0 for written docs |
| `.github/workflows/gitleaks.yml` | Secret scan of the full history on every push and pull request; false positives go in `.gitleaksignore` |
| `.gitleaksignore` | Fingerprints of the two checked false positives (an error message in the research notes) |
| `IMPORTS/`, `CUSTOM/`, `GOO/`, `TOOLS/`, `LOG/` | Pipeline steps; each has a `CONTEXT.md`. Generated |
| `MD/` | Every process doc and the image-to-3D research. Generated |
| `export/export_public.py` | `py -3 export/export_public.py <private print folder>`; rebuilds the generated folders, leak-checks |
| `docs/walkthrough.md` | Unboxed printer to a verified, logged first print |
| `docs/parts.md` | Parts list: exact models, why, what was not bought. No prices |
| `docs/wiki/`, `docs/worklog/` | Six-page wiki, monthly worklog |
| `docs/README.md` | Index of the docs in `MD/` |

## Test

```
py -3 export/export_public.py "<private print folder>"
py -3 LOG/analyze.py
```

The exporter must end with "leak check passed"; `git status` then shows only intended changes.

## Rules

- Never edit generated folders here. Change the private folder, re-export.
- No models, `.goo` files, vendor manuals, or the private design folders. No purchase prices.
- The process doc (`MD/Resin Print Pipeline - Verified Process.md`) is the one home for the
  profile and print facts. Other docs link to it.
- No em dashes in new docs. Commits use the GitHub noreply email.
