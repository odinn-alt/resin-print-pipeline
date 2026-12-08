# Exposure Test - How to Read

Purpose: find the exposure that forms fine detail **without** light bleed fusing supports together.
Earlier calibration (Cones, 2026-08-28) only compared 2.0s vs 2.4s by eye, and cones only reveal
under-exposure. This test measures both directions.

## The four files (identical geometry, only exposure differs)

| File | Normal exposure | ID bumps on the right edge |
|---|---|---|
| `ExposureTest_1.8s.goo` | 1.8 s | 1 |
| `ExposureTest_2.1s.goo` | 2.1 s | 2 |
| `ExposureTest_2.4s.goo` | 2.4 s (current profile) | 3 |
| `ExposureTest_2.7s.goo` | 2.7 s | 4 |

Everything else is the calibrated profile: 50 µm, 25 s × 4 bottom layers, lift 2.0 mm @ 50 mm/min,
wait-before-cure 2 s, wait-after-lift 3 s, AA off. Byte-verified per layer.

**Before each print, write down the room temperature.** Stir the vat. Wash and cure all four the
same way. Count the bumps to tell them apart - mark the underside with a pen once off the plate.

## Layout (looking down, bumps on the right, tall post at the back-right corner)

```
 back
 +--------------------------------------------------------------+
 | A walls   B pins   C thin pins    D bridges          E  [post]|
 | |  |      o  o     o   o          ====(tip 0.3)====           |
 | |  |      o  o     o   o                              .       |
 | ...       ...      ...            ====(tip 0.4)====   .       |
 | |  |      o  o     o   o                              .       |
 | |  |      o  o     o   o          ====(tip 0.5)====           |
 +--------------------------------------------------------------+
 front
```

Rows run **front to back**. Front row = the easiest case.

### A - wall pairs (left): does light bleed fill a gap?
Pairs of 1 mm walls, 7 mm tall. Gap between them, front to back:
**1.5, 1.0, 0.75, 0.5, 0.3, 0.2 mm**.
Hold it up to a light. Record the **smallest gap you can still see light through along its full height.**

### B - pin pairs: the same test at support-shaft scale
Pairs of 1.0 mm pins, same gaps front to back: **1.5, 1.0, 0.75, 0.5, 0.3, 0.2 mm**.
Record the **smallest gap where the two pins are still separate** (not webbed together).

### C - thin pins: finest detail that forms
Two identical columns, 6 mm tall. Diameter front to back:
**1.0, 0.8, 0.6, 0.5, 0.4, 0.3, 0.25, 0.2 mm**.
Record the **thinnest pin that formed to full height in BOTH columns.**

### D - bridges: do support tips hold?
A bar held 5 mm up on three cone supports. Tip diameter, front to back: **0.5, 0.4, 0.3 mm**.
Record which bars are **present and attached**. Our supports use 0.4 mm tips.

## Scoring sheet (fill one row per print)

| Exposure | Room °C | A: smallest open gap | B: smallest separate gap | C: thinnest full pin | D: bars present (0.5/0.4/0.3) | Notes |
|---|---|---|---|---|---|---|
| 1.8 s | | | | | | |
| 2.1 s | | | | | | |
| 2.4 s | | | | | | |
| 2.7 s | | | | | | |

## How to choose

- Under-exposure shows as thin pins (C) missing and bridges (D) falling.
- Over-exposure shows as gaps (A, B) closing up.
- **Pick the lowest exposure where the 0.4 mm bridge holds and the thin pins reach the same size as
  the next exposure up.** Going higher than that only buys bleed.
- If the best result is at either end (1.8 or 2.7), the answer is outside the bracket - run another
  bracket past that end before changing the profile.
- Log all four outcomes in `LOG/print-log.jsonl` (ids 2026-09-16-0xx, one per file) with the numbers
  above in `notes`, then update §2 of the process doc and re-slice anything in `GOO/Ready`.
