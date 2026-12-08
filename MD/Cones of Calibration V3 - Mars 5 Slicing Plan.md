# Cones of Calibration V3 — Mars 5 Slicing Plan

**Source:** TableFlip Foundry, https://www.tableflipfoundry.com/3d-printing/the-cones-of-calibration-v3/
Downloaded free, no login. Original Printables listing (V1) is by J0kers, CC BY-ND 4.0.

**Do NOT use** the Printables "Cones of Calibration V3 — R_E_R_F Exposure Finder" by BThunder.
That is a remix arranged for the **Anycubic Photon Mono M5S Pro** build plate and assumes
Chitubox R_E_R_F mode with `Mirror = LCD_mirror`. Wrong plate size, wrong firmware convention.
Our four-file bracket does the same job on the Mars 5 with no firmware feature needed.

---

## What's in the download

| File | X × Y × Z (mm) | Tris | Fits 143.43 × 89.6 × 150? |
|---|---|---|---|
| `V3 Cones of Calibration 3.32.stl` | 44.13 × 19.06 × 10.00 | 1,131,660 | Yes — uses 31% of X, 21% of Y |
| `Puck The Adventurer v3\V3 Puck.stl` | 24.39 × 17.37 × 32.40 | 973,776 | Yes |
| `...\V3 Puck _supported.stl` | 30.51 × 30.56 × 37.52 | 1,021,380 | Yes |
| `...\V3 Puck_Base.stl` | 24.56 × 24.56 × 4.16 | 253,994 | Yes |
| `...\V3 Puck_Base_supported.stl` | 30.50 × 27.49 × 18.38 | 287,022 | Yes |

Also included: `.lys` Lychee project files for the supported Puck parts. They will open in
Lychee 7.6.6 but carry **whatever printer profile the author saved them with** — reset the
printer to **Mars 5** before slicing or the plate size and pixel pitch will be wrong.

---

## Orientation — this is the part that breaks if you follow the miniature rules

The cones print **flat on the plate, no tilt, no supports.** The model carries its own raft;
the guide's 6 mm height check is measured from the bottom of that raft.

This is a deliberate exception to the 20–45° tilt rule in `Mars 5 Master Guide.md` §5. That rule
is for miniatures. Tilting the cones changes the cross-sectional area per layer and invalidates
every dimensional check on the part.

- Flat on plate, centred.
- No auto-supports. No added raft — it has one.
- **Anti-aliasing OFF.** AA smooths edges and masks exposure error, which is the whole point of
  the test. Turn it on only after the exposure number is locked.
- Author's note says to put the long side on the Y axis. On a 143.43 × 89.6 plate the part fits
  either way with room to spare. *[Unverified]* — I could not confirm which axis the Mars 5's
  tilting vat releases about, so I can't tell you whether Y actually reduces peel force here.
  If you want to settle it, run the first bracket file long-side-on-Y and don't change it
  between files. Consistency across the four prints matters more than the absolute choice.

---

## The four bracket files

Change **only normal exposure.** Everything else stays at factory default so the four prints
differ in exactly one variable.

| Setting | Value | Change between files? |
|---|---|---|
| Layer height | 0.05 mm | No |
| Bottom exposure | 32 s | No |
| Bottom layers | 2 | No |
| Transition layers | default | No |
| Wait before cure | 0.5 s | No |
| Lift | 2 + 3 mm @ 75 + 230 mm/min | No |
| Retract | 3 + 2 mm @ 230 + 75 mm/min | No |
| Anti-aliasing | OFF | No |
| **Normal exposure** | **1.6 / 1.9 / 2.2 / 2.5 s** | **Yes — one per file** |

Export four `.goo` files. Suggested names so you can't mix them up at the printer:

```
cones_1.6s.goo
cones_1.9s.goo
cones_2.2s.goo
cones_2.5s.goo
```

Confirm the extension is `.goo`. If Lychee gives you `.ctb`, the printer profile is wrong.

### Estimated print time per file

10.00 mm ÷ 0.05 mm = **200 layers**. Per normal layer: exposure + 0.5 s wait + ~4.76 s of
two-stage lift and retract travel (2 mm ÷ 75 mm/min = 1.60 s, 3 mm ÷ 230 mm/min = 0.78 s, mirrored
on retract).

- @ 1.6 s → ~24 min
- @ 2.5 s → ~27 min

Add a few minutes because the first 50 layers run slow in firmware. **Budget ~30 min per file,
~2 hours for the full bracket.** These are my arithmetic from the default motion settings — treat
Lychee's own estimate as authoritative.

---

## Reading the results

Five checks, roughly in order of how much they tell you:

1. **Cones.** Success side should print complete; failure side should collapse. Watch the index
   cones marked `+` and `–` — they appear on both sides, so if those agree the test is valid and
   not a random fluke.
2. **Attunement Block.** 6 mm wide and 6 mm tall (raft bottom to block top), by calipers.
   Over-target = overexposed, under-target = underexposed.
3. **Ale into Mug.** Should slide in. Too tight = overexposed. Rattling loose = underexposed.
4. **Sword of Truth.** Should fit the Monster Skull but **not** the fail holes in the Attunement
   Block. Sword fits the fail holes = underexposed.
5. **Gap test.** Visual read on fine-detail reproduction.

Correct exposure gives crisp cone tips **and** open holes at the same time. Adjust in 0.1–0.3 s
steps from whichever bracket file came closest.

### Clear resin makes this harder to read

Per the cheat sheet: translucent resin scatters light and hides the surface detail you're trying
to judge. Two things help — dry the part completely before judging, and hold it against a matte
dark background under raking light rather than looking through it. Calipers and the fit tests are
more trustworthy than your eyes on clear resin, so weight checks 2–4 over check 1.

### If all four read underexposed

The downward bracket assumes clear resin cures faster than pigmented, which is the right
starting premise — but plenty of water-washable resins are slow-curing regardless of colour. If
1.6 through 2.5 all show missing cone tips and a sword that fits the fail holes, extend upward:
**2.8 / 3.1 s.** Don't conclude the resin is bad until you've tried above the default.

---

## After the bracket passes

Print **Puck the Adventurer** at the winning exposure. His supports were tuned by the author to
match the cones, so he's a real-world confirmation rather than another abstract test. Use the
pre-supported STL or the `.lys` — after switching the profile to Mars 5.

Then record the winner in `04 Print Log\Print Log.md`: resin brand, colour, batch, room temp, and
the exposure. Re-verify with a single cones print when you open a new bottle, change season, or
change layer height.
