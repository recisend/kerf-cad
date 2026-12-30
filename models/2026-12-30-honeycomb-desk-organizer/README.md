# Honeycomb Desk Organizer (2026-12-30)

Original design (generic hexagon geometry, not based on any real product, brand or character).
7 hex cells in 3 height tiers (center 80 mm, two back cells 65 mm, four outer cells 50 mm) for pens, brushes, tools, makeup brushes, cables.

**Status: DRAFT. Nothing has been listed or published anywhere.**

## Files
- `honeycomb-desk-organizer.3mf`: print file (millimetres, 1 part, PLA-orange colour tag)
- `honeycomb-desk-organizer.kerf.json`: editable Kerf CAD source
- `preview-iso.png`: render for listing photos (replace with real photos of the print before listing)

## Geometry (checked)
- Size 102.4 x 98.8 x 80 mm (fits the Snapmaker U1 270 mm cube build volume with lots of room)
- Volume 68.0 cm3, about 84 g PLA by Kerf's estimate (before infill/wall settings in the slicer)
- Mesh check on the exported 3MF: 452 triangles, 0 open edges, 0 degenerate triangles, volume matches the CAD model
- No overhangs, no supports, flat base, one piece

## Snapmaker U1 / 0.4 mm nozzle optimisation
- Walls are 1.6 mm = exactly 4 perimeters at 0.4 mm line width (shared walls between cells too)
- Floor is 2.0 mm = 10 layers at 0.2 mm; every tier height (50 / 65 / 80 mm) is a multiple of 0.2 mm
- Suggested slicer profile: 0.4 mm nozzle, 0.20 mm layer height, 4 walls, 5 top/bottom layers, 10-15% infill (walls are nearly solid anyway), no supports, no brim needed
- Print upright as exported. Single colour is simplest. For a U1 multicolour variant, colour change by height tier at z = 50 and 65 mm is easy to add
- Estimates for time are not included; check in Snapmaker Orca before quoting a lead time

## Why this one (trend notes, directional only)
- Desk/home-office organisers and gifts were named top Etsy 3D-print categories in the guides found; home-office gift searches reportedly peak Oct-Dec
- Honeycomb/hex style is a popular look for organisers and works well in multicolour on a toolchanger
- The sources were vendor/marketing blogs, not Etsy sales data, so treat "trending" as an informed guess, not a guarantee
- Etsy requires original designs for 3D printed listings; this is original

## Draft listing copy (not published)
Title: Honeycomb Desk Organizer, Hexagon Pen Holder, 7 Cell Desktop Storage, 3D Printed Office Gift
Tags: desk organizer, pen holder, honeycomb organizer, office gift, hexagon decor, desk accessories, makeup brush holder, 3d printed, home office, teacher gift, geometric decor
Description: 7-cell tiered honeycomb organizer, 102 x 99 x 80 mm, printed in PLA in your choice of colour. Sturdy 1.6 mm walls. Cells fit pens, brushes, scissors, markers and cables. Hand finished.

## Next steps needing the owner
1. Slice in Snapmaker Orca on the U1 and do a test print
2. Take real photos
3. Approve before any Etsy listing is created
