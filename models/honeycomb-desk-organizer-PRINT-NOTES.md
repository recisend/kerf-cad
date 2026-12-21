# Honeycomb Desk Organizer (original design, 2026-12-21)

Original geometric design: 7 hexagonal cells, staggered heights (100 / 85 / 70 mm). Not based on any real product, brand, or character.

## Files
- `honeycomb-desk-organizer.3mf` - print file (3MF, mm)
- `honeycomb-desk-organizer.kerf.json` - editable Kerf CAD source
- `honeycomb-desk-organizer-iso.png` - preview render

## Dimensions
- Footprint 131.9 x 127.2 mm, height 100 mm (Snapmaker U1 volume 270^3 mm - fits with margin)
- Volume ~120.8 cm^3, ~150 g PLA at 100% (less with sparse infill; walls dominate)

## Optimised for Snapmaker U1, 0.4 mm nozzle
- Walls 1.6 mm = exactly 4 x 0.4 mm perimeters (shared walls between cells too)
- Floor 2.0 mm = 10 layers at 0.2 mm; all heights are multiples of 0.2 mm
- Flat bottom, vertical walls: no supports, no overhangs, no bridging
- Print upright, as exported

## Suggested slicer settings
- 0.2 mm layer height, 4 walls, 3-4 top/bottom layers, 10-15% gyroid infill
- PLA, brim not required (large flat base); use 5 mm brim if bed adhesion is marginal
- Single colour as exported (part colour #3d8b7a). For a multicolour look on the U1, paint the part by height in the slicer.

## Trend note (unverified)
Web search found desk/home organizers and fidgets repeatedly listed as popular Etsy 3D-print categories, but those are mostly vendor blog posts, not Etsy sales data. Check Etsy search and your shop stats before relying on it.
Sources: https://www.snapmaker.com/blog/most-popular-3d-printed-items/ , https://www.insightagent.app/guides/popular-3d-printed-items-etsy
