# Software Setup & Links

## Installed automatically

| Software | Version | What it's for | Source |
|---|---|---|---|
| Blender | 5.2.0 | Modeling, sculpting, mesh repair, kitbashing | winget, `BlenderFoundation.Blender` |
| Lychee Slicer | 7.6.6 | Slicing — best auto-supports for miniatures | winget, `Mango3D.LycheeSlicer` |

Both came from the official publishers via Windows Package Manager, with installer hashes verified.

To update either one later:

```bash
winget upgrade --id BlenderFoundation.Blender --exact
```

```bash
winget upgrade --id Mango3D.LycheeSlicer --exact
```

### First-run notes

**Lychee** will ask you to make a free account on first launch and to pick your printer.
Choose **ELEGOO Mars 5** (not Mars 5 Ultra — different machine, different resolution).
The free tier is fine to start; Pro only adds adaptive supports and support recalculation.

**Blender — 3D Print Toolbox.** As of Blender 4.2 this is no longer a bundled add-on, so it does
*not* appear in `Preferences > Add-ons` on a fresh install. It moved to the Extensions system:

`Edit > Preferences > Get Extensions` → search **"3D Print Toolbox"** → Install.

If the extension list is empty or won't load, it's because Blender ships with **Online Access
disabled** by default. Turn it on at `Preferences > System > Network > Allow Online Access`,
then the repo will populate.

After enabling it, **save your preferences** — `Preferences > ☰ (bottom-left) > Save Preferences`
— unless Auto-Save Preferences is on. Otherwise the add-on is only active until you close Blender.

**Where the panel actually is:** in the 3D Viewport, press **N** to open the sidebar, then pick the
**3D-Print** tab. It is not in the Properties editor, which is where most people look first.

Select your model, hit **Check All**, and it reports non-manifold edges, holes, thin walls, and
overhangs before you waste resin finding out.

---

## Optional — needs a manual step

I couldn't install these two automatically. Neither is required: Lychee handles the Mars 5 fully.

### ELEGOO SatelLite (resin slicer)

<https://www.elegoo.com/pages/satellite-3d-slicer>

ELEGOO's own free resin slicer. The download button runs JavaScript that the sandboxed browser
wouldn't complete, so it needs a real click from you. Worth having as a second opinion — its EVO
auto-support system is decent and the Mars 5 profile is guaranteed correct.

**Careful:** on the ELEGOO Download Center there's also something called **"ElegooSlicer"**
(v1.5.3.4). That is their **FDM/filament** slicer and is the wrong tool for the Mars 5.
You want **SatelLite**, the resin one.

Also avoid `elegooslicer.com` and `superslicer.net` — third-party sites, not ELEGOO.

### CHITUBOX Basic (resin slicer)

<https://www.chitubox.com/en/download/chitubox-free>

Free, but requires registering an account before it'll let you download, which I can't do for you.
Genuinely optional — it's the traditional default, but Lychee is better for minis specifically.

---

## Browser-based, nothing to install

| Tool | URL | What it's for |
|---|---|---|
| HeroForge | <https://www.heroforge.com> | Click-together D&D character minis. Free to design, ~$8 per STL |
| Tinkercad | <https://www.tinkercad.com> | Dead-simple CAD for bases, trays, boxes |
| Eldritch Foundry | <https://www.eldritchfoundry.com> | HeroForge alternative |

## Worth paying for, later

| Tool | Cost | Notes |
|---|---|---|
| Nomad Sculpt | $14.99 one-time (iPad/Android), ~$35 desktop | Best value in the hobby if you have a tablet with a pen. Far friendlier than Blender for character sculpting |
| Lychee Pro | subscription | Only if auto-supports start costing you prints |
| ZBrush | $40/mo or $895 perpetual | Industry standard. Skip it — four times the price of your printer, and you don't need it |

---

## Where to get models

**Free:**

- Printables — <https://www.printables.com> — best curated all-rounder
- MyMiniFactory — <https://www.myminifactory.com> — strongest for miniatures and terrain
- Thingiverse — <https://www.thingiverse.com> — huge, unmoderated, hit-or-miss
- Cults3D — <https://cults3d.com> — solid free section
- Thangs — <https://thangs.com> — searches across all of the above
- Yeggi — <https://www.yeggi.com> — same idea, different index

**Paid, once you're printing regularly** — the mini world runs on Patreon and MyMiniFactory Tribes,
roughly $8–15/month for 20–50 models. Artisan Guild, Loot Studios, Titan Forge, Archvillain Games,
Cast n Play. Most release a free sample monthly — grab those to judge quality before subscribing.

**Calibration tests to print first** (both free):

- Cones of Calibration — search on Printables or Thingiverse
- AmeraLabs Town — <https://ameralabs.com/blog/town-test-print-model/>

**On Warhammer:** you won't find Games Workshop likenesses on the big sites — GW has them taken
down. Printing proxies for your own table is a gray area people live in comfortably; selling
prints of them is straightforwardly infringing. Plenty of studios sell legally-clear designs that
scratch the same itch.

---

## AI model generators (Meshy.ai and similar)

**Verdict: useful for terrain, props, busts, and blockouts. Not yet for 28mm infantry.**

Free tier is 100 credits/month, no card required — enough to test the claims yourself.
Pro is $20/mo.

**The licensing catch:** free-tier output is **CC BY 4.0** — publicly licensed, attribution
required. Private ownership of what you generate starts at the Pro tier. Fine for personal
prints, worth knowing before you build anything around it.

**Why it struggles at mini scale:** STL files carry *no texture data at all* — only geometry.
AI generators put a large share of their apparent detail into texture and normal maps, which
look great in a render and vanish completely on export. A model that looks crisp on screen can
print as a smooth blob. Thin parts (swords, spears, fingers, antennae) also come out below
printable thickness and need manual thickening.

**Where it genuinely works:**
- Terrain, scatter, crates, barricades, objective markers
- Busts and larger display pieces where detail-per-mm is forgiving
- Blockout base meshes to sculpt over in Blender — arguably its best use

**Treat vendor benchmarks with suspicion.** The widely-quoted "97% slicer pass rate / 55%
watertight" figures come from Meshy's own marketing blog, not independent testing.

Always run Blender's 3D Print Toolbox (`N` panel > 3D-Print > Check All) on anything AI-generated
before slicing.
