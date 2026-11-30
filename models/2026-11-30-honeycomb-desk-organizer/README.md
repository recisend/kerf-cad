# Honeycomb Stair Desk Organizer (2026-11-30)

Original design (no real-world product, brand or character). Seven hexagonal cells, stepped in height (50–110 mm) so pens, brushes, scissors and rulers each sit at their own level.

## Files
- `honeycomb-desk-organizer.3mf` – print file (mm units, flat bottom on Z=0, no supports needed)
- `honeycomb-desk-organizer.kerf.json` – editable Kerf CAD source
- `preview.png` – render

## Geometry (tuned for a 0.4 mm nozzle)
- Overall: 96.4 x 93.1 x 110 mm (fits the U1's 270 mm build volume with room to spare)
- Walls: 1.6 mm everywhere (= 4 x 0.4 mm perimeters; shared wall between neighbouring cells)
- Floor: 1.2 mm (6 layers at 0.2 mm)
- Cell inner size: 30 mm flat-to-flat
- All walls vertical, hex corners at 120°: no overhangs, no bridges, no supports
- Volume 78.2 cm³ (~97 g PLA at 100% - real use is far less with 15% infill)

## Suggested slicer settings (Snapmaker Orca / U1 profile, 0.4 mm nozzle)
- Layer height 0.20 mm, first layer 0.2 mm
- Walls: 4 loops (1.6 mm), top/bottom: 6 layers; infill 10-15% (walls carry the load)
- Supports: off. Brim: optional 5 mm (tall, small footprint cells) - recommended
- PLA, nozzle ~215 °C, bed ~60 °C
- Seam: aligned / back; consider "Arachne" wall generator
- Multi-colour (U1 toolheads): add a colour change per cell height or paint by height range for a gradient look

## Etsy listing draft (NOT published)
Title: Honeycomb Desk Organizer - Hexagon Pen Holder - Modern Stepped Desk Storage - 3D Printed Gift
Tags: honeycomb organizer, pen holder, desk organizer, hexagon, desk decor, office gift, makeup brush holder, 3d printed, teacher gift, home office, desk accessory, geometric
Why this product: pen/desk organizers and honeycomb/hex styles are a consistent seller on Etsy; the stepped heights and 7-cell layout differentiate it from the usual flat-height hex cups. Sales figures could not be verified (no trend-analytics tool reachable), so treat demand as directional.
