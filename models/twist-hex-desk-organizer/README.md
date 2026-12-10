# Twist-Hex Desk Organizer (2026-12-10)

Original design: a hexagonal pen / desk cup whose walls twist 30° from base to rim.
Not based on any real product, brand or character.

## Why this item
Desk/home-office organizers, geometric decor and gifts are consistently named as strong Etsy
3D-print categories, and December is gift season ("home office gift"). Caveat: the sources are
mostly printer/software vendor blogs plus a ZIK Analytics piece on eBay, not Etsy sales data, so
treat this as directional, not proven. Check Etsy search suggestions yourself before listing.

## Model
- File: `twist-hex-desk-organizer.3mf` (millimetres, one part). Source: `.kerf.json`.
- Size: 80 x 80 x 100 mm (across corners), open top. Volume 56.5 cm3 (~70 g PLA at 1.24 g/cm3).
- Wall 2.1 mm (5 perimeters at 0.42 mm line width), floor 2.1 mm. No supports needed:
  steepest lean is ~12 degrees from vertical. Flat bottom, prints upright.
- Fits the Snapmaker U1 (270 x 270 x 270 mm) with room to spare; 4 would fit on one plate.

## Snapmaker U1 settings (0.4 mm nozzle)
- Nozzle 0.4, layer 0.2 mm (0.16 mm for a smoother twist), line width 0.42.
- Walls: 5 (2.1 mm). Bottom layers: 5. Top layers: n/a (open top). Infill: 10% gyroid (walls are nearly solid anyway).
- Supports: off. Brim: optional (~5 mm) if the bed is not perfectly clean. Seam: aligned or back.
- Material: PLA / PLA+ is fine; silk PLA looks great on twisted facets. Single colour (one tool).
- Slice in Snapmaker Orca with the U1 / 0.4 profile and check the preview before the first run.
  Print time was not estimated here; read it from the slicer.

## File note
Kerf's exporter leaves the bottom face triangulated with T-junctions (open edges) on this
lofted shape. `models/repair3mf.py` re-triangulates the bottom face; the delivered 3MF is the
repaired one (verified watertight, every edge paired once, mesh volume == CAD volume).
Re-run it after any re-export:  `python3 -I models/repair3mf.py in.3mf out.3mf`
Not yet test-printed or sliced on a real U1.

## Listing draft (NOT published - needs your approval)
**Title:** Twisted Hexagon Pen Holder - Modern Desk Organizer - 3D Printed Home Office Gift
**Tags:** desk organizer, pen holder, home office gift, geometric decor, 3d printed, makeup brush holder, desk accessory, modern desk decor, gift for him, gift for her, minimalist
**Description:** A modern twisted-hexagon desk cup, 3D printed in durable PLA. Holds pens,
pencils, brushes and small tools. 80 mm wide x 100 mm tall. Choose your colour at checkout.
Original design. Colours may vary slightly by screen.
