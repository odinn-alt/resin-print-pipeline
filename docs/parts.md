# Parts list

The printing setup, what each piece is for, and what was left on the shelf. Prices are left out
on purpose. The open-box checks and the full "do not buy yet" list live in the
[Equipment Spec](../MD/Equipment%20Spec.md); profile and print facts live in the
[Verified Process](../MD/Resin%20Print%20Pipeline%20-%20Verified%20Process.md).

Back to the [README](../README.md).

## Hardware

| Part | Exact model | What it does | Notes |
|---|---|---|---|
| Printer | ELEGOO Mars 5 (standard, not Ultra), open box | MSLA resin printer, 6.6" mono 4K LCD, about 35 µm XY, 143 × 90 × 150 mm build volume | First check: run the LCD exposure test; a bad LCD is the one failure that matters. Not the Mars 5 Ultra, which is a 7" screen with different profiles and screen protectors. |
| Wash and cure | ELEGOO Mercury Plus V2.0, open box | Agitated wash tank, 405 nm UV cure on a turntable | Sized for Mars-class build plates |
| Enclosure | YOOPAI ventilated enclosure, about 17 × 18 × 28 in | Holds the printer and keeps fumes in | Comes with an exhaust fan, hose and carbon filter |
| Ventilation | The enclosure's own fan and hose, out of a window | Printer to enclosure to fan to hose to outdoors | A bigger inline fan only if testing shows the included one is not enough |
| GPU (for image-to-3D only) | NVIDIA RTX 5070 Ti, 16 GB | Runs TRELLIS.2 and Pixal3D locally to turn images into meshes | Not needed for printing |

## Consumables

| Item | Exact product | Notes |
|---|---|---|
| Resin | ELEGOO Water Washable Resin 2.0, Ceramic Grey | The resin on every entry in the print log. Wash in water for 2 to 4 minutes at most; it absorbs water, so no long soaks, and dry fully before curing. |
| Spare release film | 2 to 3 pack for the Mars 5 | Moved up from optional: a torn film leaks resin onto the LCD and stops printing until a new one arrives |
| LCD screen protectors | 5-pack sized for the 6.6" Mars 5 (about 145 × 92 mm) | Spares only; the printer ships with a factory film on the LCD. Many listings bundle the 7" Ultra size, so check the dimensions. |
| Safety | Powder-free nitrile gloves (about 5 mil), chemical splash goggles, silicone mat with a raised lip | Gloves on whenever resin is open |

## Software

| Tool | Version | Job |
|---|---|---|
| Lychee Slicer | 7.6.6 | Slicing and supports. Pick "ELEGOO Mars 5", not the Ultra. |
| Blender | 5.2.0 | Mesh repair and prep, with the 3D Print Toolbox extension |
| ComfyUI | 0.43 | Local image-to-3D (TRELLIS.2 and Pixal3D, both MIT licensed) |
| This repo's `TOOLS/` and `LOG/` scripts | Python 3 | Mesh checks, `.goo` byte checks, island checks, the print log |

Install steps and links: [Software Setup and Links](../MD/Software%20Setup%20%26%20Links.md).

## Left on the shelf

Not bought until real use shows a need: a larger inline fan, a second vat, a second build plate,
a magnetic flex plate, a resin heater, an ultrasonic cleaner, a slicer subscription, a spare LCD,
extra curing gear, an expensive air purifier.

Next resin to try: a grey ABS-like resin, for thin swords, staffs and arms that snap in standard
resin.
