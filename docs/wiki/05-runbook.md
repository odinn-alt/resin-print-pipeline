# Runbook

Building the setup from nothing is the [walkthrough](../walkthrough.md). This page is for a
setup that already works.

## Before every print

```powershell
py -3 TOOLS/checkmesh.py model.stl
py -3 -X utf8 LOG/goo_islands.py GOO\Ready\plate.goo
py -3 LOG/analyze.py
```

Then byte-check the `.goo` (Verified Process section 3), append the `queued` line, copy to USB.

## After every print

Append the outcome line (same `id`, `"supersedes": true`). Then file the sliced files by outcome:

```powershell
py -3 LOG/file_by_outcome.py           # dry run: shows what would move
py -3 LOG/file_by_outcome.py --apply   # moves; never deletes
```

## When a print fails

1. Write the symptom in the log with a `failure_mode` from the list, before guessing a cause.
2. Read Verified Process section 4 (what causes what).
3. Change one thing, log it in `changed_vs_previous`, print again.

## Maintenance

Machine maintenance schedule and troubleshooting: [Mars 5 Master Guide](../../MD/Mars%205%20Master%20Guide.md).

## Update this public repo

```powershell
py -3 export/export_public.py "<private print folder>"
git status
```

If it refuses, it names the file and line. Fix the source (or add a rule to `transform()`), run
it again, review the diff, commit.
