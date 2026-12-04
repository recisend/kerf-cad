# Honeycomb Desk Organizer — 2026-12-04

Original design (generic geometric shape, not based on any real product/character/brand).
Seven hex cells (36 mm flat-to-flat, 33.6 mm inner) in a honeycomb cluster; cell heights 100 / 80 / 60 mm
(centre tallest, alternating ring) for pens, brushes, scissors, markers, small tools.

- Size: 105.6 x 101.9 x 100 mm (fits Snapmaker U1's 270 mm cube with room to spare)
- Volume 67.2 cm3 (~83 g PLA at 1.24 g/cm3 solid; real use is lower with sparse infill)
- Files: `hex-honeycomb-organizer.3mf` (print file), `hex-honeycomb-organizer.kerf.json` (editable source)

## Optimised for Snapmaker U1, 0.4 mm nozzle
- Walls 1.2 mm = 3 perimeters at 0.4 mm line width; shared walls between cells are also 1.2 mm
- Floor 1.6 mm = 8 layers at 0.2 mm; all heights are multiples of 0.2 mm (100 / 80 / 60 / 1.6)
- No overhangs, no bridges, no supports; flat bottom, prints upright as exported
- Slicer settings (Snapmaker Orca): 0.2 mm layer, 0.4 mm nozzle, 3 walls, 3 top / 4 bottom layers,
  10-15% infill (gyroid), no supports, brim not needed (large flat base)
- Single colour; for U1 multi-colour you can paint-by-height (e.g. colour change at 60 mm / 80 mm)

## Trend basis (directional, vendor/SEO sources — no hard Etsy sales data found)
- Desk organisers and problem-solving functional prints rank consistently among best sellers
- Etsy requires 3D-printed listings to be your own design (since June 2025) — this is original
- Planters are reported weak on eBay, so this run chose an organiser instead

## Not done
- Nothing published. Listing is up to you.
- Bottom-edge chamfer (elephant-foot relief) was attempted but Kerf applied no change, so it was left out;
  enable "elephant foot compensation" (~0.15 mm) in the slicer instead.
