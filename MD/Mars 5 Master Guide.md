# ELEGOO Mars 5 Master Guide

Everything known about this specific machine, compiled Aug 25 2026 from the official user
manual (archived in this folder), ELEGOO's wiki and download center, AmeraLabs' professional
calibration guides, hands-on reviews, and community troubleshooting lore. Source quality is
flagged throughout: **[Manual]** = ELEGOO's official Mars 5 manual (authoritative),
**[Pro]** = professional/expert source, **[Community]** = aggregated user experience,
**[Unverified]** = single source, plausible but not confirmed.

---

## 1. Your exact machine, and what makes it unusual

Mars 5 (standard, NOT Ultra). The differences matter because most search results and YouTube
videos are about the Ultra and will mislead you.

| Spec | Mars 5 (yours) | Mars 5 Ultra (not yours) |
|---|---|---|
| LCD | 6.6" mono 4K, **4098 × 2560 px** | 7" mono 9K |
| XY resolution | 35 μm | 18 μm |
| Build volume | 143.43 × 89.6 × 150 mm | 153 × 77 × 165 mm |
| Z accuracy | 0.02 mm | — |
| Light source | COB, 405 nm | COB + camera |
| OS / firmware | EL3D-3.0.1 | different |
| Screen | 3.5" resistive touchscreen | larger, capacitive |
| Connectivity | **USB only, no WiFi** | WiFi + camera + AI detection |
| Max speed | 70 mm/h | 150 mm/h |
| Camera / AI | None — mechanical sensors instead | Yes |

**[Manual]** Three machine behaviors that aren't obvious and that reviews got wrong:

1. **The tank uses a tilted-release motion.** The vat tilts to peel the print off the film,
   rather than relying purely on a straight vertical pull. Consequences: the printing area is
   *not* fully sealed (resin can migrate — see maintenance), lift settings are two-stage
   (that's why defaults read "2+3 mm" and "75+230 mm/min"), and film tension matters more
   than on a plain-peel machine.
2. **Release speed is fixed in firmware.** Two modes exist (fast/slow), and *the first 50
   layers always run slow* regardless of mode. You cannot make early layers faster; don't
   try. Your slicer settings change exposure and waits, not the peel motion itself.
3. **Self-leveling is force-based.** The plate presses down until a mechanical force sensor
   registers contact — there are no leveling screws at all. This is why resin temperature
   matters *for leveling, not just curing*: cold, thick resin can cushion the plate's descent
   and register as "contact" slightly early. **[Community]** If first layers fail in a cold
   room, warm the resin and rerun self-check before touching anything else.

The same sensor suite does **residue detection** (a cured chunk in the vat aborts the print
before it cracks the LCD) and **resin-level detection** (errors if below ⅓ tank or above
MAX). These fire during the pre-print self-check. **[Manual]** Do not touch or bump the
machine during any self-check — vibration miscalibrates the sensors, and most phantom
"residue detected" errors are exactly this. A vibration-free table is a print-quality
upgrade on this machine, not a nicety.

**Release film counter:** the machine counts film usage and reminds you at ~60,000 release
cycles. After replacing film, reset it: self-check page → refresh button. **[Manual]**

**LCD lifespan:** ~2,000 hours. Everything that protects it (filtering resin, cleaning
drips, gentle scraping) is protecting the single most expensive consumable. **[Manual]**

**Firmware:** current version as of Mar 2025 is **V2.2.29** —
<https://elegoo-downloads.oss-us-west-1.aliyuncs.com/firmwares/MARS%205/Mars%205%20-V2.2.29-20250318-V5.zip>.
An open-box unit may be older. Check the version on the touchscreen (Settings/Info); to
update, put the firmware file on the USB stick and select it on the printer.

---

## 2. The file pipeline

```
STL/3MF  →  slicer with "ELEGOO Mars 5" profile  →  .goo file  →  USB stick  →  touchscreen → print
```

- **Format: `.goo`** — ELEGOO's open format for this generation. SatelLite exports it by
  default; Lychee (6.2.0+, Jul 2024) and CHITUBOX both carry a Mars 5 profile that outputs
  it. After your first slice, glance at the extension to confirm the profile is right.
- **The profile must say "Mars 5", not "Mars 5 Ultra".** Different resolution, different
  build volume, different format variant. This is the most consequential dropdown in the
  whole pipeline.
- **USB stick:** use the ELEGOO one from the box first — it also carries the SatelLite
  installer and pre-sliced test models. Format replacements FAT32. **[Community]** Failing,
  half-corrupted USB sticks are one of the most common "mystery failure" causes in resin
  printing: symptoms include prints stopping at the same layer, doubled/ghosted features,
  and supports that end mid-column. A $6 name-brand stick is a legitimate troubleshooting
  step. Keep two.
- **No WiFi on this machine** — SDCP/network transfer articles you'll find are about the
  Ultra. USB is the only road.

**In the box** **[Manual]**: build plate, resin tank, USB stick (with SatelLite + test
models), mask, gloves, scraper, funnel, backup screws, tool kit, adapter, manual. Open-box:
verify all present, especially funnel and scraper.

---

## 3. Factory default parameters (SatelLite, Mars 5 profile)

Straight from the manual — these are the numbers the machine was tuned around. **[Manual]**

| Parameter | Default | Notes |
|---|---|---|
| Layer height | 0.05 mm | range 0.01–0.2; thicker layers need longer exposure |
| Bottom layer count | 2 | low because self-leveling is accurate; raise to 3–5 if adhesion is marginal |
| Transition layers | (present) | eases the jump from bottom to normal exposure |
| Bottom exposure | **32 s** | |
| Normal exposure | **2.5 s** | your calibration starting point |
| Wait before cure | 0.5 s | the anti-blooming rest; raise to 1–2 s for viscous/cold resin |
| Wait before lift | 0 s | |
| Wait after lift | 0 s | |
| Lift distance | 2 + 3 mm | two-stage, tilt then lift |
| Lift speed | 75 + 230 mm/min | slow tear-away, then fast travel |
| Retract speed | 230 + 75 mm/min | mirror of lift |
| Print mode | Static | leave it; other modes trade reliability for speed |
| Resin density (cost calc) | 1.15 g/ml | for the slicer's resin-cost estimate |

**Reading the two-stage numbers:** first number = the delicate phase near the film (slow,
short), second = travel (fast, long). If you ever import a generic profile and see a single
huge lift speed, it's wrong for this machine.

**Anti-aliasing** **[Pro]**: start OFF while calibrating (it masks exposure errors). Once
dialed, AA 2 + blur 2 + gray 0 is the community-standard smoothing recipe for minis.
Evaluate on a printed model, not the slice preview.

---

## 4. Calibration protocol — do this before any real model

Exposure is resin-specific, bottle-batch-specific, and temperature-specific. The number on
the bottle is a *seed*, not a *setting*. **[Pro — AmeraLabs methodology]**

1. **Environment first:** resin and room at 25–30 °C (manual's number; AmeraLabs says
   20–28 °C works). Below ~20 °C, everything degrades at once: leveling, adhesion, detail.
   Shake the bottle well; pigment settles.
2. **Seed values:** resin maker's Mars 5 row if they publish one; otherwise the machine
   defaults above (2.5 s @ 0.05 mm is a sane seed for most standard grey resins on this
   LCD).
3. **Print a calibration part** (Cones of Calibration or AmeraLabs Town) at the seed value.
4. **Bracket:** reprint at ±10–20% (e.g. 2.0 / 2.3 / 2.5 / 2.8 s). Small parts = fast
   prints; the whole bracket is an evening.
5. **Judge:** under-exposed = missing fine tips, thin positive features, holes too big,
   parts detaching. Over-exposed = bloated features, closed holes, mushy detail, elephant
   foot. Correct = crisp tips AND open holes simultaneously.
6. **Bottom exposure:** default 32 s ≈ 13× normal, conservative on purpose. If prints
   weld to the plate, drop toward 25 s or print on a raft. If they detach, raise it or add
   bottom layers. Mono-LCD guidance is 5–8× normal + safety margin. **[Pro]**
7. **Record the winner** in `04 Print Log\Print Log.md` (resin brand + color + batch +
   temp), and save it as a named profile in the slicer. Re-verify with a one-cone print
   when you open a new bottle, change season, or change layer height.

**Layer height tradeoffs** **[Pro]**: 0.05 mm is the miniature standard. 0.03 gives
marginally smoother curves at ~1.7× print time; 0.1 is for terrain where speed beats
finesse. Exposure scales with layer height — recalibrate when you change it.

---

## 5. Supports and orientation for miniatures

**[Pro + Community consensus]**

- **Tilt 20–45°** off the plate. Never flat (suction + layer lines across every surface),
  never perfectly vertical (weak cross-sections, tall print).
- **Face away from the plate**, supports land on the back/underside. Support scars on a
  cloak are invisible; on a face they're fatal.
- **Islands are the #1 mini-killer:** any part that begins mid-air (fingertips, sword tips,
  chin of a lowered head) needs its own support or it stays in the vat. Lychee flags
  islands in red — fix every one before slicing, every time.
- **Density:** heavy supports on load-bearing zones (base, feet, thick armor), light/medium
  tips elsewhere; more small supports beat few thick ones for scar quality. Auto-support
  at ~75% then hand-audit is the standard workflow. **[Community — Goonhammer]**
- **Support removal is a settings gauge:** if you're constantly clipping hard-fused
  supports, tips are too thick or the model's over-exposed. Well-tuned supports peel by
  hand, warm. Remove supports BEFORE curing (soft resin = clean peel, no dents); cure
  makes everything brittle. Warm water softens stubborn ones. **[Pro]**
- **Don't hollow 28 mm minis.** Hollow busts/terrain/anything big: 2.5–3 mm walls, ≥2
  drain holes 3 mm+, positioned so neither faces straight down. Undrained hollows =
  suction cups = mid-print detachment, and trapped liquid resin cracks the model weeks
  later. UVtools can detect suction cups in a sliced file. **[Pro]**
- **Raft/base plate on** for small-footprint models; protects the model when you scrape it
  off.

---

## 6. Wash & cure — Mercury Plus 2.0 specifics

From the Mercury Plus 2.0 manual. **[Manual — Mercury]**

**Numbers:** wash volume ≤ **3000 ml line**; max wash size 124×90×110 mm (with plate) /
131×90×220 mm (without); cure chamber Φ140×165 mm; 405 nm "8+8" LEDs; timer 0–30 min.

**Wash:** model goes in the **basket, never loose in the bucket** (the spinning rotor will
chew a loose model). Your Mars 5 build plate can go straight in plate-and-all — skipping
plate removal before washing is tidier. 3–4 min in IPA for minis; big/complex pieces up to
~6. Then **dry completely** — air or cool hairdryer. Water after IPA = white residue.
Curing wet = tacky, white-bloomed, or cracked surface.

**Cure:** on the turntable, lid ON (it's your UV shield — never lift mid-cure). Manual's
guidance: **~2 min for models under 30 mm diameter**, longer for complex/large. Minis:
2–4 min total is plenty. **Yellowing = over-cured** (manual says this explicitly), and
over-curing is also what makes thin parts snap. Brittleness is almost always a post-cure
sin, not a printing sin.

**IPA management:** manual claims 30+ reuse cycles. Let dirty IPA settle ~10 h, decant the
clear top into a second container, sun-cure the sludge and bin it. Manual wants ≥95%
alcohol; **[Community]** 91% works fine with slightly longer wash times — our budget call
stands, just don't shorten washes. Two-bath washing (dirty first, clean second) doubles
effective IPA life and finishes cleaner.

**[Community]** There's even a printable adapter for holding the Mars 5 plate on the
Mercury (Printables model 1055131) — evidence this exact pairing is common.

---

## 7. Troubleshooting encyclopedia

Merged from AmeraLabs' professional guide **[Pro]** + the Mars 5 manual FAQ **[Manual]** +
community reports. Ordered by how often each actually happens to new operators.

### Nothing on the plate, cured sheet in vat
Bottom exposure too low / plate leveling registered early (cold resin) / film worn.
→ Warm resin to 25 °C+, rerun self-check untouched, raise bottom exposure or layers,
inspect film. **Always fish the sheet out and filter the resin before reprinting** — the
next print will grind debris into the LCD. (Manual is emphatic on this.)

### Print detached mid-print
Suction cups (hollow without drains) / too few supports / large flat cross-sections
parallel to plate / worn film. → Tilt the model, add drains, audit supports, check film.

### "Residue detected" error but the vat looks clean
Sensor miscalibration from touching/vibrating during self-check, or tank/plate not seated.
→ Reseat both, rerun self-check hands-off. Persisting: filter the resin — the sensor feels
things you can't see. **[Manual]**

### Resin level errors
Below ⅓ tank or above MAX, or the job needs more resin than is loaded. The mechanical
sensor checks at print start. Fill to ~½–⅔ for typical mini plates. **[Manual]**

### Fine details missing / thin parts vanish
Under-exposure → recalibrate up 10–20%. If only in one plate region: uneven film wear or
LCD aging — rotate model placement between prints.

### Details mushy, holes closed, model bloated
Over-exposure → down 10–20%. Also check for light bleed: AA off while diagnosing.

### Layer lines / banding (regular)
Z-axis: lubricate lead screw (manual: every 2–3 months), check plate and tank are torqued
down. (Regular loud *pop* each layer is normal film peel, not a fault.)

### Banding (irregular) / "peel chatter"
Film tension or wear → replace film. On a tilt-release machine loose film flexes twice per
layer; film state matters more here than on plain-peel printers.

### Random thin strings / a vertical hole clean through the model
Classic dead-pixel signatures (always-on pixel = strings; always-off = holes). Dry-run
test: paper on the LCD, run exposure test, look for dark specks / bright points. Marker
over a stuck-on pixel is the community band-aid; screen replacement is the fix.

### Prints stop at the same height every time / ghost doubles
Corrupt file or dying USB stick → reslice, second stick. This one wastes more evenings
than any hardware fault. **[Community]**

### Sticky surface after cure
Under-washed, or dried badly, or cured wet. Rewash in clean IPA, dry fully, recure.

### White chalky patches
IPA dried on the surface (wasn't fully evaporated pre-cure) or water contamination.

### Cracks appearing weeks later
Trapped liquid resin inside a hollow, or water-washable resin + humidity. Drain holes and
interior curing prevent it.

### Skin rash / sore throat
Stop. Resin sensitization is cumulative and permanent — the reaction gets worse with each
exposure, never better. Gloves every time, enclosure fan on, and if a rash appears, no
resin contact until resolved and stricter PPE after. **[Pro]**

---

## 8. Maintenance schedule

| Interval | Task | Source |
|---|---|---|
| Every print | Wipe plate clean before & after; check film for clouding/scratches; filter resin back to bottle if pausing 48 h+ | [Manual] |
| Weekly-ish | Check Mylar screen tape for drips/damage — the tape is NOT airtight, resin creep kills screens | [Manual] |
| Every 2–3 months | Lubricate Z-axis lead screw (sooner if it sings) | [Manual] |
| On prompt (~60k cycles) or 100–150 print-hours | Replace release film; reset counter via self-check → refresh | [Manual] / [Unverified: hours figure] |
| ~2,000 h LCD | Screen is a consumable; budget for eventual replacement | [Manual] |
| Each session | Zip enclosure, fan on, IPA closed, gloves on | house rules |

**Film replacement discipline:** the manual's trigger conditions are whitened, scratched,
or inelastic film — any one alone justifies replacement. Keep 2–3 spares (already on the
equipment list).

---

## 9. Environment

- **25–30 °C while printing** [Manual]. Cold is the root of a startling share of "broken
  printer" reports: leveling errors, adhesion failures, brittle supports, missing details
  — all four from one cause. In winter, warm the resin bottle in warm (not hot) water
  before pouring.
- The extension port next to the USB jack accepts ELEGOO's **mini heater** accessory —
  the sanctioned fix if the office runs cold. Cheaper than reprints. [Manual]
- Dry room, no direct sunlight on the machine (UV cures the vat), dust-free as practical.
- Vibration-free surface — the force sensors make this machine unusually sensitive to
  wobbly tables. [Manual + Community]

---

## 10. Known unknowns & flagged claims

Honesty section — things I could not verify or where sources conflict:

- **Reddit was inaccessible** from this environment (blocked at navigation and search).
  The community knowledge here is aggregated second-hand via sites that digest forum/Reddit
  consensus (Goonhammer, AmeraLabs, dedicated review sites). A live crawl of
  r/ElegooMars5 / r/resinprinting threads would add real-world failure anecdotes for this
  exact model; redo when access exists.
- **TheIndustrialMaker's Mars 5 page** offers hyper-specific numbers (film resonant
  frequency in Hz, 875 N peel force, ±0.02 mm feeler-gauge tolerances, G-code recalibration
  sequences). Some align with the manual (temperature, cold-resin leveling); the precise
  figures smell machine-generated and are **[Unverified]** — treat as hypotheses, not spec.
- **Exact .goo sub-variant** for Mars 5 vs other ELEGOO models: not documented publicly;
  practically irrelevant because the slicer profile handles it. Verify the extension on
  first slice.
- **Official ELEGOO resin settings sheet** (per-resin, per-printer XLSX) is behind a 403;
  if you download it manually from elegoo.com's blog ("ELEGOO Printers Resin Setting
  Sheet"), drop it in `05 Software\Profiles & Presets`.

---

## 11. Quick-start ritual (the whole pipeline, condensed)

1. Room + resin at 25 °C+. Shake bottle. Gloves on, enclosure ready, fan on.
2. Power on → hands off during self-check.
3. Slice: Mars 5 profile → orient 20–45° → audit islands → supports → raft → export `.goo`.
4. USB in, pick file, confirm resin between ⅓ and MAX, cover on, print.
5. First 50 layers run slow — normal.
6. Done: let it drip 5–10 min tilted, then plate straight into Mercury basket → 3–4 min
   IPA → dry fully → peel supports warm → cure 2–4 min under lid.
7. Sun-cure everything contaminated; bin it. IPA back in sealed bucket. Wipe the plate.
8. Log the print (settings + result) in the print log. Two minutes that compound.

*Compiled from: ELEGOO Mars 5 User Manual V2 (in this folder), ELEGOO wiki + download
center, Mercury Plus 2.0 manual (manuals.plus), AmeraLabs settings & troubleshooting
guides, 3DTechValley Mars 5 review, Goonhammer resin guide, OpenELAB slicer comparisons,
Lychee changelogs, UVtools discussions.*
