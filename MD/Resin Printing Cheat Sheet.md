# Resin Printing Cheat Sheet — ELEGOO Mars 5

## Safety, every session

- Nitrile gloves on before you touch anything resin-adjacent. Fresh pair each session.
- Splash goggles when pulling prints off the plate or handling liquid resin or IPA.
- Enclosure zipped and the fan running while printing.
- Keep IPA closed when you're not actively using it.
- Nothing resin-related ever touches kitchen or household items again.

## Waste disposal

The rule for everything: **cure it, then bin it.**

- **Dirty IPA** — leave it in a clear container in direct sunlight. The suspended resin cures into
  solid sludge you can bag and throw out, and the clarified IPA on top can be decanted and reused.
- **Liquid resin** — same. Sun-cure until solid, then regular trash.
- **Paper towels, failed prints, supports, empty bottles** — sun-cure, then trash.
- **Never** down a sink or drain, ever, at any dilution.

## Wash and cure times (miniatures)

| Step | Time | Note |
|---|---|---|
| Wash (Mercury Plus, IPA) | 3–4 min | Over-washing makes prints brittle and crazes thin parts |
| Dry | until fully dry | Curing while wet leaves a tacky surface |
| Cure (405 nm) | 2–4 min per side | Over-curing makes minis brittle — this matters for swords and staffs |

Longer is not better on either step. Both failure modes are brittleness, which is exactly what
kills thin miniature parts.

## Exposure calibration

Do this once per new resin, before printing anything you care about.

1. Print a calibration model (Cones of Calibration, or AmeraLabs Town).
2. Too blobby / details filled in / holes closed → **reduce** exposure.
3. Details missing / parts snapped off / print didn't stick → **increase** exposure.
4. Adjust in 0.2–0.5s steps. Re-print. Repeat until crisp.
5. Write the winning number in `04 Print Log\Print Log.md` and save the profile in
   `05 Software\Profiles & Presets`.

Starting point is whatever the resin bottle says. Treat it as a guess, not an answer.

## Slicing rules for miniatures

- **Orient at 20–45°.** Never flat, never dead vertical. Orientation matters more than support density.
- **Supports off the back and underside.** Never on the face, never on detailed front surfaces.
- **Do not hollow 28mm minis.** Hollowing is for busts and large models. At mini scale it creates
  suction cups and causes failures, and saves pennies of resin.
- **Raft/base plate on** for anything with a small footprint.
- **Check for islands** before slicing — Lychee flags unsupported floating geometry in red.

## Making a model printable

| Rule | Why |
|---|---|
| Watertight and manifold — no holes, no interior faces | Slicer can't tell inside from outside otherwise |
| 1 Blender unit = 1 mm on export | The classic beginner failure is a model landing 1000× off |
| 28mm heroic scale ≈ 32mm to eye level | What "28mm" actually means in practice |
| Minimum thickness ~0.8mm on thin parts | Swords, staffs, spears, outstretched arms |
| Export STL or 3MF | 3MF where supported, STL is universal |

Blender's **3D Print Toolbox** add-on checks the first and fourth of these for you.

## When a print fails

| Symptom | Usual cause |
|---|---|
| Nothing on the plate, cured sheet in the vat | Under-exposed bottom layers, or plate not leveled |
| Print detached partway up | Too few supports, or supports too thin |
| Details mushy / filled in | Over-exposed |
| Fine parts missing entirely | Under-exposed |
| Layer lines / visible banding | Loose Z-axis, or vat film needs replacing |
| Prints snap when handling | Over-cured, or over-washed, or brittle standard resin |
| Holes in the print | Suction from hollowing without drain holes |

## Consumables to keep on hand

- **Spare release film** (FEP/nFEP) — the one part whose failure stops you cold. A torn film leaks
  resin onto the LCD. 2–3 pack is cheap; get it before you need it.
- 91% IPA
- Nitrile gloves — a 100-count box goes faster than you'd think
- Paper towels, resin filters/funnels

---

## Water-washable resin (clear blue) — different rules

### Using water in the Mercury Plus — fine, with one habit

**You can use water in it.** The Mercury Plus 2.0 manual says to fill the bucket with "your
preferred cleaning solution (e.g., Isopropyl Alcohol, Ethanol)" — alcohol-oriented phrasing,
but no prohibition on water anywhere in the manual.

The real concerns are longevity, not function:

- **Corrosion** — the main one. IPA evaporates bone-dry; water doesn't. The bucket has a
  magnetically-driven rotor at the bottom, and standing water rusts metal parts over time.
- **Weaker cleaning** — water carries resin away rather than dissolving it. Expect longer
  wash times than IPA-on-standard-resin.
- **Standing water goes foul** — resin-laden water sealed in a bucket for weeks starts to
  smell. IPA is self-sterilizing; water isn't.

**The habit that solves all three: empty and dry the bucket after every session.** Don't
store water in it between prints.

Alternatives if you'd rather not think about it: a cheap plastic tub as a dedicated water
basin (two-basin method — dirty rinse, then clean rinse), or a 50/50 water+IPA mix in the
station, which cleans better than plain water while keeping the powered agitation.

*Correction note: an earlier version of this file claimed ELEGOO officially says the wash
function is "not suitable" for water-washable resin. That traced to an unverified search
summary, not a source I could confirm — the cited ELEGOO page returns 403. Treat it as
unsubstantiated.*

### End-of-session routine (water wash)

Gloves on for all of it.

1. **Print out of the basket** → dry it (air or cool hairdryer) → cure it. Deal with the
   machine after the print is safe, not before.
2. **Pour the wash water back into your storage jug** — you are *reusing* this, not binning
   it. A clear, lidded, labeled jug. Clear matters: UV needs to get in later.
3. **Splash of clean water into the bucket**, swirl, pour that into the jug too.
4. **Wipe the bucket interior dry** with paper towel (cure + bin the towel).
5. **Pop the rotor out** — the manual says it's removable, and this is where water hides.
   Dry it, the screws, and the recess underneath. This is the actual rust-prevention step.
6. **Optional but genuinely useful: a quick IPA wipe** on the rotor and any metal. Alcohol
   displaces water and flashes off in seconds, leaving it properly dry. Not required, but
   it's the cheapest insurance against corrosion.
7. **Leave the lid off overnight** so it air-dries fully.

### Do you need to wash prints in alcohol afterward?

**No.** That's the entire point of water-washable resin — water alone is sufficient. Adding
an IPA rinse afterward gains nothing and can cloud or tack the surface. Water, dry, cure.

The alcohol in step 6 above is for drying *the machine*, not the print. Different job.

### The water loop — what to do with contaminated water

The rinse water is toxic waste — "running water" does NOT mean the sink

This is the trap. Water-washable resin makes people think drain-safe. It is not: the rinse
water fills with dissolved uncured resin and is as harmful as the bottle it came from.

It's a closed loop, not a per-session disposal chore:

1. **Reuse the water** for many washes. Store it in the jug between sessions.
2. When it clouds up and stops cleaning well, **set the jug in direct sunlight for several
   days.** UV cures the suspended resin into flakes that clump and drop out. A sunny
   windowsill works — resin cures at ~405nm, which passes through window glass fine —
   though outdoors is faster.
3. **Filter it** through a paint strainer or coffee filter to catch the cured solids.
4. **Solids:** give them extra sun until fully hard, then regular trash.
5. **Clarified water:** either put it back in service for more washes, or retire it by
   leaving it in a shallow tray to **evaporate completely**, then cure and bin the residue.

**Never pour resin-laden water down any drain, at any dilution** — it's toxic to water
systems and likely prohibited by local rules. If you'd rather not manage evaporation, your
municipal household hazardous waste facility takes it.

**Two-basin trick:** a dirty first rinse and a clean second rinse. The first jug does the
heavy lifting and gets grubby; the second stays clean far longer and gives a better finish.

### Clear/translucent resin cures differently

Pigment is what *stops* UV light. Clear and lightly-tinted resins let light travel much deeper
into the cured layer, so they:

- Need **less** exposure than grey or black resin, not more
- Are prone to **light bleed** — overexposure closes small holes, bloats fine features, and
  produces elephant foot
- **Start your bracket BELOW the machine default**, e.g. 1.6 / 1.9 / 2.2 / 2.5 s at 0.05mm

### Reading a calibration print in clear resin is hard

Fine detail is nearly invisible on a transparent part. Tricks:

- Set it on a **dark matte background** and light it from the side at a low angle
- A whisper of grey primer from 12+ inches makes every feature pop instantly
- Wet the surface — a film of water temporarily kills the internal reflections

### Still needs UV post-curing

Water-washable is not cure-free. Dry it completely, then cure 2–4 min per side as usual.

### Known weaknesses

Most brittle of the common resin families, and it keeps absorbing atmospheric moisture after
curing — prints can craze or crack weeks to months later. Fine for calibration parts, test
prints, and terrain. Not the choice for thin swords, staffs, or spear shafts; that's what the
gray ABS-like is for.
