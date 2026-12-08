# Overview

## What it does

Turns downloaded or generated 3D models into resin prints of tabletop miniatures (about 32 mm
scale), with a check at each step and a log that records every attempt. The goal is not more
prints; it is that each print teaches something, so the same failure is not solved twice.

## Where it runs

A Windows PC (Lychee, Blender, Python, ComfyUI on an RTX 5070 Ti), an ELEGOO Mars 5 resin
printer in a vented enclosure, and an ELEGOO Mercury Plus V2 for wash and cure.

## Status (2026-12-08)

| Part | State |
|---|---|
| Calibrated profile | 2.4 s at 50 µm for ELEGOO Water-Washable 2.0 Ceramic Grey, verified by bracket |
| Print log | 61 prints, 16 with an outcome; 45 still `queued` (outcome never written back) |
| Byte check and island check | In use since September 2026 |
| Image-to-3D | TRELLIS.2 and Pixal3D running locally; geometry only |
| Printing | No prints logged since 2026-09-26 |

## Who does what

| Who | Part |
|---|---|
| Odinn | Runs the printer, picks models, physical post-processing, decides what changes |
| Claude Code | Most docs and tools, mesh prep, slicing plans, 62 of the log lines |
| ChatGPT Codex | Base plates and support passes in September, 9 of the log lines |
