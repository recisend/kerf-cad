# Honeycomb Desk Organizer (original design, 2026-12-27)

Original abstract design. It is not a copy of any real product, brand or character.
Made in Kerf CAD (`honeycomb-desk-organizer.kerf.json`), exported as `honeycomb-desk-organizer.3mf`.

## Why this design
Desk and home organization is one of the steadiest-selling 3D print categories
(see the research notes below). Etsy requires 3D printed items to come from the
seller's own design, so this is an original model.
The stepped honeycomb silhouette makes it photograph well.

## Model facts (checked from the exported file)
- Size: 108.4 x 104.6 x 95 mm (Snapmaker U1 build volume is 270 x 270 x 270 mm).
- 7 hexagonal cells, each 34 mm across the flats inside. They hold pens, brushes,
  markers, makeup brushes, cables and so on. Heights step 55 / 75 / 95 mm.
- Volume 79.6 cm3, about 99 g of PLA at 100% infill. In practice about 60-70 g with
  15% infill. The walls are the bulk of it.
- 3MF: millimetre units, closed manifold mesh (0 open or non-manifold edges),
  flat on Z=0, no supports needed.

## Optimized for Snapmaker U1, 0.4 mm nozzle
- Walls are 1.6 mm = exactly 4 perimeters at 0.4 mm line width. Shared walls between
  cells are also 1.6 mm, so no gap-fill artefacts.
- Floor is 1.2 mm = 6 layers at 0.2 mm.
- All walls are vertical. The model has no overhangs and no bridges, so no supports.
- Largest flat contact area is the bottom, so bed adhesion is good.

Suggested slicer settings (Snapmaker Orca / OrcaSlicer, U1 0.4 profile):
- Layer height 0.2 mm, line width 0.42 mm, 4 walls, 6 bottom layers, 4 top layers
- Infill 10-15% gyroid (only the floor is solid, the rest is walls)
- Supports: off. Brim: not needed. Enable elephant-foot compensation (about 0.1 mm).
- Do not use spiral vase mode (the cells share walls). Use the Arachne wall generator.
- Optional multi-colour on the U1: add a colour change at layer 6 or at the height
  of each step for a two-tone look.
- Print time estimate: about 4-5 h at the U1 default speed (estimate, slice it to confirm).

## Etsy listing draft (NOT published)
Title (<=140 chars): Honeycomb Desk Organizer - Hexagon Pen Holder - Modern Geometric Desk Decor - Stepped Pencil Cup, 3D Printed

Tags (13): desk organizer, pen holder, honeycomb decor, hexagon organizer, geometric desk,
office gift, 3d printed, pencil cup, makeup brush holder, desk accessories, home office
decor, teacher gift, minimalist desk

Description: Seven hexagonal cells in three heights keep pens, brushes and small tools
sorted. Original design, 3D printed to order in PLA. Dimensions about 108 x 105 x 95 mm.
Available in your choice of colour. Hand wash or wipe clean, keep away from heat above 50 C.

Checklist before listing: photograph it, pick colours, confirm the final print time and
weight in the slicer, add the "made by me / designed by me" and 3D printed disclosures
Etsy requires.

## Research notes (what "trending" is based on)
Sources are blog posts and guides, not verified Etsy sales data, so treat the ranking
as indicative, not guaranteed:
- https://www.snapmaker.com/blog/most-popular-3d-printed-items/
- https://hyper3d.ai/blog/best-selling-3d-printed-items
- https://stacksheriff.com/3d-printing/best-3d-prints-sell-etsy/
- https://www.zikanalytics.com/blog/top-selling-3d-printed-items-on-etsy/
Consistent themes: home and desk organization, personalized gifts, fidget and
articulated toys. Planters and vases looked weaker on eBay data.
