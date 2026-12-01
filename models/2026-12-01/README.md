# Hive Desk Organizer (2026-12-01)

Original design: three joined hexagonal cells of different heights (110 / 80 / 55 mm) for pens, brushes and tools.
Not based on any real product, brand or character.

## Why this one
Etsy category pages (checked 2026-12-01) show desk organizers and desk toys among the most visible 3D-printed
listings, and blog roundups list organizers as steady sellers. This is directional only: Etsy's own pages are
not sales counts and no sales-data tool was reachable in this run. Confirm demand in Etsy search/Etsy Insights before listing.

## Files
- `hive-desk-organizer.3mf` - print file (mm, 3MF)
- `hive-desk-organizer.kerf.json` - editable Kerf CAD source
- `hive-desk-organizer-preview.png` - render

## Dimensions
76.2 x 77.0 x 110 mm. Volume about 57.2 cm3 solid (before infill settings).

## Snapmaker U1 / 0.4 mm nozzle design rules applied
- Fits the U1 build volume (270 x 270 x 270 mm) with large margin.
- Flat base on the bed, vertical walls only: no supports, no overhangs, no bridges.
- Outer walls 1.6 mm (4 perimeters at 0.4 mm); shared walls between cells 3.2 mm (8 perimeters).
- Floor 2.4 mm = 12 layers at 0.2 mm; all dimensions are multiples that slice cleanly.
- No feature thinner than 1.6 mm.

## Suggested slicer settings (Snapmaker Orca / U1 profile, 0.4 mm nozzle)
- Layer height 0.2 mm, 4 wall loops, 3 top / 4 bottom layers, 15% infill (gyroid), no supports.
- PLA or PETG. Use the U1 0.4 mm nozzle profile for your filament. Verify in the slicer; these are not tested prints.
- Optional: vase-friendly colors via U1 multi-tool color changes per cell height.

## Status
Not printed or test-sliced in this run (no slicer in the environment). NOT published anywhere.
