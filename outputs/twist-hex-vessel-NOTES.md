# Twist Hex Vessel — print and listing notes (draft, NOT published)

Original abstract design. It is not a copy of any real product, brand, character or licensed item.
Files: `twist-hex-vessel.3mf` (export), `twist-hex-vessel.kerf.json` (editable Kerf source), `twist-hex-vessel-iso.png` (preview).

## Model facts (from Kerf)
- Size 76 x 76 x 84 mm, fits the Snapmaker U1 bed (270 mm cube) with a lot of room to spare.
- 14 stacked hexagon layers, each 6 mm tall and rotated 5 degrees from the one below (65 degrees total twist).
- Round cavity, 3.0 mm solid floor, and at least 2.4 mm wall (6 perimeters at 0.4 mm).
- Volume 79.1 cm3, about 98 g of solid PLA (a lot less with the settings below).
- 3MF is in millimetres, a single watertight body (checked: 0 open edges, positive volume, lowest point exactly Z=0).

## Printer-driven design choices
- Flat bottom, no supports needed. Each twist step leaves a small overhang wedge of at most about 1.6 mm, which bridges fine at 0.2 mm layers.
- All walls are multiples of the 0.4 mm nozzle width (2.4 mm side walls, 3.0 mm floor).
- The 6 mm layer steps are a multiple of 0.2 mm, so they land exactly on layer boundaries.

## Suggested slicer profile (Snapmaker U1, 0.4 mm nozzle; check against your own filament profile)
- Layer height 0.20 mm, first layer 0.20 mm.
- 4-6 perimeters, 4 top layers, 5 bottom layers, infill 10% gyroid.
- Supports off. Seam: aligned or back (the corners of the hexagons hide it).
- Turn on elephant-foot compensation of about 0.1-0.2 mm in the slicer. I tried a CAD chamfer, but it corrupted the mesh, so it was removed.
- Filaments that look good for this shape: silk PLA, or a two-colour gradient.
- The U1 has 4 toolheads, so a colour change at a layer line or a per-layer colour cycle would work. I haven't set that up.
- Rough print time: a few hours. Check it in the slicer; I haven't sliced it.

## Etsy angle (draft, not posted)
- Title idea: "Twisted Hexagon Desk Vase / Pen Cup - Modern Geometric 3D Printed Decor".
- Tags: geometric vase, desk organizer, modern decor, pen holder, 3d printed, twist vase, office gift.
- Variants worth offering: colour choices and a small/medium/large size set.

## Trend research (honest limits)
- The sources found were seller listings and marketing blogs. There was no hard sales-volume data.
- What shows up repeatedly: desk and home decor, modular and geometric organizers, personalized items such as name signs and keychains, planters and lamps, and print-in-place articulated figures.
- Articulated animals and generic desk organizers are described as crowded. A distinctive geometric piece is a reasonable bet, but sales are not guaranteed.
- Personalization commands a premium. A later version could add an engraved name or monogram band.

Sources: etsy.com best-seller listing pages, ehunt.ai/best-etsy-3d-printed, trendlytic.io, 3dsearch.net, snapmaker.com/blog/most-popular-3d-printed-items.
