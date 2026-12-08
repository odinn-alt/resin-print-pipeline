# LOG - the print log (pipeline step 4)

One job: record every print attempt so each print teaches something. Shared with Codex.

## Inputs
- Reference (every run): `README.md` (schema, controlled vocabulary, the five rules)
- Working (this run): `print-log.jsonl`

Do NOT load: `print-log.jsonl` into a chat whole when it grows long; run `analyze.py` instead.

## Process
1. If `print-log.jsonl` is missing, stop and say so.
2. Before a print reaches the USB, append a line with `"outcome": "queued"` and the byte-verified settings.
3. When the outcome is known, append a new line with the same `id` and `"supersedes": true`. Never rewrite or reorder lines.
4. Before proposing any settings change, run `python analyze.py` and respect its small-sample warnings.

## Outputs
- New lines in `print-log.jsonl`.

## Check
`python analyze.py` runs cleanly and lists no `queued` line older than a day; every new line uses the controlled vocabulary for `outcome` and `failure_mode`.
