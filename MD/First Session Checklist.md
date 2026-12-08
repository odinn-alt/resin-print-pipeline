# First Session Checklist

**Governing rule: no resin today.** This unit is open-box. Every check below is dry, and the
return window effectively closes the moment resin enters the vat. Verify the hardware is good
*first*, then print.

Bonus: because none of this involves resin, you can do all of it before the goggles arrive.

---

## Phase 0 — Set the space (15 min)

- [ ] Printer on a **stable, vibration-free surface**. Not a wobbly table, not a shared desk
      you'll lean on. The Mars 5 levels itself with a *force sensor* — vibration during
      self-check miscalibrates it, and that's the #1 cause of phantom errors on this machine.
- [ ] Printer inside the YOOPAI enclosure, exhaust hose run to the window and **secured**.
- [ ] Enclosure fan tested — hold a tissue at the intake, confirm it pulls.
- [ ] Room at **25–30 °C** (manual's spec). Cold is the root cause of leveling failures,
      adhesion failures, and brittle prints all at once.
- [ ] No direct sunlight on the machine — UV cures resin in the vat.
- [ ] Nitrile gloves on before touching anything, even dry.

---

## Phase 1 — Unbox & inventory (10 min)

Check against the manual's packing list:

- [ ] Mars 5 printer
- [ ] Build plate
- [ ] Resin tank
- [ ] USB flash drive *(contains the SatelLite installer + pre-sliced test models)*
- [ ] Scraper
- [ ] Funnel
- [ ] Mask, gloves
- [ ] Backup screws
- [ ] Tool kit
- [ ] Power adapter
- [ ] User manual

Open-box units are the ones most likely to be missing the funnel, scraper, or USB stick.
Missing pieces = grounds to return now, not after you've printed.

- [ ] Remove **all** protective films, foam blocks, and shipping restraints.

---

## Phase 2 — The open-box verification (30 min) ← the important part

### 2a. Power on and watch

- [ ] Power on. Let the **self-check run untouched** — do not lean on the table, do not
      bump the machine. Watch for error prompts.
- [ ] Note the **firmware version** in the settings/info screen. Current as of Mar 2025 is
      **V2.2.29**. Older is fine for now; update later from the USB stick if you like.

### 2b. Release film usage counter ← best open-box tell

- [ ] Find the accumulated release-film usage count on the **device self-check page**.
- [ ] **Near zero** = genuinely just opened, never really used. Good.
- [ ] **Thousands of cycles** = the previous owner printed a lot. Not necessarily bad, but
      it means the film and LCD have hours on them, and you should expect to replace the
      film sooner. Factor into whether you keep it.

### 2c. LCD exposure test ← the one defect that actually matters

A dead or dying LCD is the single failure that makes an open-box unit not worth keeping,
and it's invisible until you light the screen up.

- [ ] Remove the resin tank so the bare screen is exposed.
- [ ] Lay a plain sheet of **white paper** flat over the LCD.
- [ ] From the touchscreen menu, run the **exposure / screen test** (look under Tools or
      Settings — the exact menu label varies by firmware).
- [ ] The lit area should be **uniformly bright violet across the whole rectangle**.
- [ ] Look for: **dark specks or patches** (dead pixels — won't cure, leaves holes in prints),
      **bright spots that stay on** (stuck pixels — cure stray strings into every print), or
      **uneven brightness/dim corners** (aging backlight → inconsistent results by plate region).
- [ ] Any of the above on an open-box unit = **return it**. Don't try to live with it.

### 2d. Physical inspection

- [ ] **Screen protector** — the Mars 5 ships with a factory PET film on the LCD. Confirm
      it's present (look for the film edge), clean, and free of scratches, bubbles, or cured
      resin spots. Replace if fouled.
- [ ] **Release film in the vat** — should be clear, taut, and unscratched. Whitened,
      scratched, or slack = replace before printing.
- [ ] **Vat interior** — check for cured resin residue from a previous owner. Any hard chunk
      left in there can crack the LCD on the first print.
- [ ] **Build plate** — insert into the connecting block, press the handle down, confirm it
      locks solidly. Surface should be clean, no burrs or dings.
- [ ] **Z-axis** — listen as it moves during self-check. Smooth and quiet is right; grinding
      or squealing means it wants lubrication (or has a problem).

---

## Phase 3 — Mercury Plus dry test (5 min)

Also open-box, also worth verifying before you trust it with a print.

- [ ] Wash mode: rotor spins (run it dry only briefly).
- [ ] Cure mode: UV lights come on **and** the turntable rotates.
- [ ] Lid present and undamaged — it's your UV shield.
- [ ] Wash bucket and basket both present, no cracks.

---

## Phase 4 — Software, at the PC (30 min)

Can be done in parallel with the above, or while waiting on supplies.

- [ ] Install **ELEGOO SatelLite** from the included USB stick. (Blender and Lychee are
      already installed.)
- [ ] Select **ELEGOO Mars 5** as the printer — **not Mars 5 Ultra.** Different resolution,
      different build volume. This is the most consequential dropdown in the pipeline.
- [ ] Download the **Cones of Calibration V3** STL (Printables login required) into
      `01 Models\Calibration Tests`.
- [ ] Slice the cones at **1.6 / 1.9 / 2.2 / 2.5 s** — four separate files. Clear resin needs
      *less* exposure than the 2.5s default, so we bracket downward.
- [ ] Confirm the export is a **`.goo`** file. Wrong extension = wrong printer profile.
- [ ] Copy all four to the USB stick.

---

## Phase 5 — Before the first pour (do not skip)

Only once Phases 0–4 pass clean:

- [ ] Splash goggles on hand
- [ ] Silicone mat down under the working area
- [ ] Two labeled water jugs ready (dirty rinse / clean rinse)
- [ ] Paper towels, funnel, and a sealable waste bin within reach
- [ ] Resin bottle **shaken thoroughly** — pigment settles, and unmixed resin calibrates wrong
- [ ] Resin at room temp, 25 °C+

Then: fill the vat between **⅓ and the MAX line**, cover, and run the first cone print.

---

## Stop-and-return triggers

Don't rationalize any of these on an open-box unit:

| Finding | Verdict |
|---|---|
| Dead/stuck pixels or uneven brightness on LCD test | Return |
| Cured resin fused inside the vat | Return, or budget a new vat |
| Z-axis grinds or binds | Return |
| Build plate won't lock or is visibly bent | Return |
| Film counter in the tens of thousands | Judgment call — expect consumables sooner |
| Missing USB stick / scraper / funnel | Request the parts, or return |
