# Twist Hex Planter + Drip Saucer (2026-12-14)

Original design, built in Kerf CAD (no real product, brand or character). Files:

- `twist-hex-planter.3mf` - print file (2 parts on one plate: planter = teal, saucer = off-white)
- `twist-hex-planter.kerf.json` - editable Kerf source (open in the Kerf web app)
- `preview.png` - render

## Why this product
Directional (not hard-sales) signals from seller guides: geometric planters and desk/home organizers are
recurring Etsy 3D-print categories, and original designs avoid the IP takedown risk that hits
character/branded items. Etsy's Fall/Winter '26 edit stresses bold colour and giftable decor.
Etsy publishes no sales counts, so check live search + "Bestseller" badges before pricing/listing.

## Geometry
- Planter: hexagon loft, 34 mm -> 44 mm circumradius, 25 deg twist, 80 mm tall, 2.0 mm walls, 2.0 mm floor, 6 mm drain hole. Bounding box 87.7 x 79.8 x 80 mm.
- Saucer: hex tray 84 x 72.7 x 8 mm, 2 mm floor, 3.5 mm wall, ~3 mm clearance around the planter base.
- Plate footprint ~175 x 84 mm - fits the Snapmaker U1 (270 x 270 x 270 mm) easily.

## Print settings (Snapmaker U1, 0.4 mm nozzle)
- Material: PLA (PLA+/silk PLA looks best on the twist). Colour per part via the U1's toolheads, or one colour.
- Layer height 0.20 mm, line width ~0.42 mm. Walls 4 loops (= 1.68 mm, near-solid 2 mm wall), top/bottom 4 layers, infill 15 % (barely used).
- No supports, no brim needed: flat base on the bed, max overhang ~20 deg from vertical.
- Do NOT use spiral-vase mode (floor + drain hole). Seam: aligned/back or "random" to hide on the hex corners.
- Est. filament: planter ~52 g, saucer ~18 g (solid-PLA estimate; slicer may differ a little).
- Not food-safe, not watertight long-term: sell as a plant pot with drain + saucer; use a nursery liner for wet plants.

## Known issue
Kerf's loft tessellation leaves 14 tiny T-junction edges on the planter's top/bottom rim (volume is
correct, 41,757 mm3). Slicers auto-repair this; if the slicer warns, run "repair" / "fix model".

## Draft listing ideas (NOT published - needs your OK)
- Title idea: "Geometric Twist Hexagon Planter with Drainage Saucer | Modern Succulent Pot | Desk Plant Gift"
- Tags: geometric planter, succulent pot, desk plant gift, modern plant pot, 3d printed planter, housewarming gift, office decor
- Make 3-4 colour variants (e.g. teal/cream, terracotta, black/gold-silk) for photos.
