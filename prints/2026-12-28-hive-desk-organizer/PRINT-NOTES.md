# Hive Desk Organizer — 2026-12-28

Original design (no real-world product, brand or character). Seven-cell honeycomb pen / tool / desk-clutter organizer.

Files: `hive-desk-organizer.3mf` (print file), `hive-desk-organizer.kerf.json` (editable Kerf source), `preview-top.png`, `../../examples/hive-desk-organizer.png`.

## Geometry (verified in Kerf)
- Footprint 111.1 x 107.2 mm, height 90 mm. U1 bed is 270 x 270 x 270 mm, so it fits with a lot of room.
- Volume 74.6 cm3, about 92 g of PLA at 100% (real use is lower with 2-3 walls, see below).
- Flat bottom on Z=0, no overhangs, no supports. Vertical walls only.
- Walls 1.6 mm = exactly 4 x 0.4 mm lines. Shared walls between cells are a single 1.6 mm wall. Floor 1.2 mm = 6 layers at 0.2 mm.
- Cell heights: centre 90 mm, three at 68 mm, three at 46 mm.
- 3MF checked: unit = millimetre, closed mesh (0 unmatched edges), 390 verts / 776 tris.

## Suggested slicer settings (Snapmaker Orca, Snapmaker U1, 0.4 mm nozzle)
- Printer/nozzle: Snapmaker U1, 0.4 mm (must match the nozzle set on the printer touchscreen or the job will not start).
- Layer height 0.20 mm, line width default (0.42).
- Wall generator: Arachne. Walls: 4 loops (so the 1.6 mm wall fills solid). Top/bottom shell: 6 layers bottom, 5 top.
- Infill: not needed, the floor is solid at 6 layers. Sparse infill 10-15% is fine.
- Supports: off. Brim: off (large flat base). If you do use a brim, set the brim-object gap to 0.8-0.9 mm as recommended for the U1 toolhead rails.
- Elephant-foot compensation about 0.15 mm (the bottom edge has no chamfer in the model).
- Colour: model is one part. Suggested single colour PLA, or on the U1 use a colour change at 46 mm and 68 mm layer heights for a banded honeycomb look.
- Est. print time: roughly 8-10 h at default speeds (estimate, not sliced here).

## Etsy listing draft (NOT published; needs your approval)
Title: Honeycomb Desk Organizer - Hexagon Pen Holder - Modern Geometric Desk Storage - 3D Printed
Tags: desk organizer, pen holder, honeycomb, hexagon, geometric decor, office gift, 3d printed, desk accessories, gift for coworker, home office
Selling points: seven hexagon compartments of three heights; sturdy 1.6 mm walls; made to order in your choice of colour; original design.
Note: disclose on the listing that it is 3D printed / made to order, as Etsy's creativity standards require.

## Trend check (honest)
No source found gave an actual December 2026 Etsy sales ranking. Guides consistently list desk organizers, geometric/honeycomb items and personalised gifts among steady sellers. Verify on Etsy search and its best-selling 3D-printed pages before committing to a big batch. Colour/personalised variants (e.g. engraved name plate) tend to lift price.
