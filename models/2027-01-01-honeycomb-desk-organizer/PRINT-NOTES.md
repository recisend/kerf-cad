# Honeycomb Desk Organizer (2027-01-01)

Original design, not based on any real product, character or brand.
Seven hexagonal cells of different heights for pens, brushes, scissors, a phone or cables.

## Files
- `honeycomb-desk-organizer.3mf`: print file (millimeters, one watertight part, flat on Z=0)
- `honeycomb-desk-organizer.kerf.json`: editable parametric source (open in Kerf)
- `../../examples/honeycomb-organizer.png`: preview render

## Geometry (checked on the exported mesh)
| Item | Value |
|---|---|
| Footprint | 100.8 x 97.2 mm |
| Height | 90 mm (cells: 45 / 50 / 60 / 65 / 70 / 80 / 90 mm) |
| Cell inner width | 32 mm across flats |
| Wall thickness | 1.2 mm (exactly 3 perimeters at 0.4 mm) |
| Floor thickness | 1.6 mm (8 layers at 0.2 mm) |
| Volume / weight | 57.3 cm3 / about 71 g in PLA (solid-wall estimate, before slicer infill) |
| Overhangs / supports | None. Every wall is vertical and the base is flat. |
| Fits Snapmaker U1 bed (270 x 270 x 270) | Yes, with large margin |

## Suggested slicer settings (Snapmaker Orca, U1, 0.4 mm nozzle)
- Layer height 0.2 mm, first layer 0.2 mm
- Walls: 3 (= 1.2 mm), so the walls fill solid with no gap fill
- Bottom layers: 8, top layers: not relevant (open cells)
- Infill: 0-10% (walls are solid; the base is almost entirely solid at 8 bottom layers)
- Supports: off
- Brim: a small brim (about 0.8 mm) is suggested by U1 community creators, but I did not verify this against Snapmaker documentation
- Material: PLA or PETG; silk PLA looks good on the plain faces

Not done: I did not run a slicer in this environment, so print time and filament use are not measured. Slice once on your U1 before listing and test-print.

## Draft Etsy listing (NOT published)
Title: Honeycomb Desk Organizer - Hexagon Pen Holder - 3D Printed Desk Storage - Modern Office Decor
Tags: desk organizer, pen holder, hexagon decor, office decor, 3d printed, desk accessories, honeycomb, makeup brush holder, home office gift, minimalist desk
Description points: original geometric design, seven cells of different heights, 1.2 mm solid walls, printed in PLA, multiple colours available.

## Trend evidence (be honest about it)
Web search results (marketplace blogs, not Etsy sales data) repeatedly put desk and home organizers, cable management and desk decor among consistent 3D-print sellers. Etsy does not publish sales counts, so "trending" here is directional, not proven. Check live Etsy search results before pricing or listing.
