# Honeycomb Desk Organizer (2026-12-20)

Original design: 7 hexagonal cells of staggered height (55-100 mm) in a honeycomb cluster. Pens and brushes go in the tall cells. Scissors, sticky notes and small tools go in the short ones. It isn't based on any real product, character or brand.

Files
- `honeycomb-desk-organizer.3mf`: print file (mm, single part)
- `honeycomb-desk-organizer.kerf.json`: editable Kerf CAD source

## Geometry (checked in Kerf)
- Footprint 94.8 x 91.5 mm, height 100 mm, so it fits the Snapmaker U1 build volume (270 mm cube) with a lot of room to spare.
- Volume about 61.4 cm3, so roughly 76 g of PLA at 100% density. Expect less with the settings below.
- Cell opening is 30 mm flat to flat.
- Wall thickness is 1.2 mm everywhere. That is 3 perimeters at a 0.4 mm line width, so there are no gap-fill or thin-wall surprises.
- Floor is 1.6 mm, which is 8 layers at 0.2 mm.
- Every surface is vertical or flat. There are no overhangs and no supports.

## Suggested slicer settings (Snapmaker U1, 0.4 mm nozzle)
- Layer height 0.2 mm, line width 0.42 mm
- 3 walls, 6-8 bottom layers, 5 top layers (the top is open)
- Infill: the model is almost all walls, so 10% gyroid is plenty
- No supports, no brim needed (brim 3 mm if the bed adhesion is marginal)
- Print as-is, flat side down
- The model has a single part, so it prints in one colour. For colour, pick a filament per cell in the slicer by painting or splitting the model.

## Notes
- The geometry and the 3MF export are done. I have not test-printed it. Do a test print before listing.
- The trend evidence is directional only. See the `Etsy listing draft` section for the sources and what they do and don't prove.

## Etsy listing draft (NOT published)
Title: Honeycomb Desk Organizer - Hexagon Pen Holder - Modern Desk Decor - 3D Printed
Tags: desk organizer, pen holder, honeycomb decor, hexagon organizer, office desk decor, desk accessories, 3d printed, minimalist desk, geometric organizer, teacher gift, home office gift, makeup brush holder, modern desk
Description: Modular-look hexagon desk organizer with 7 cells of different heights. Seven cells, 1.2 mm walls, 3D printed in PLA. Available in your choice of colour. About 95 x 91 x 100 mm.

Trend basis: Etsy and seller-tool articles for 2026-2027 point to functional-but-decorative home and desk items, geometric/honeycomb shapes and gifts for home offices. Search results gave no hard Etsy sales numbers, so treat this as a reasonable bet and not a proven bestseller. Check Etsy's search suggestions and competitor review counts before you price it.
