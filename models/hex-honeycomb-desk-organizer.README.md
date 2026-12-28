# Hex Honeycomb Desk Organizer (original design, 2026-12-28)

Original geometric design — not based on any real product, brand or character.
Status: **DRAFT, not published anywhere.** Listing on Etsy needs the owner's permission.

## Why this design
Desk organizers and cable/desk-management items are consistently named among the
steadier sellers for 3D-printed goods in 2026 (third-party guides; Etsy publishes no
sales counts, so treat this as a demand signal, not a guarantee). Etsy has required
original designs for 3D-printed items since June 2025 — this is original.

## Geometry
- 7 hex cells (1 center + 6 ring), staggered heights 55 / 65 / 80 / 85 / 100 mm
- Cell inner flat-to-flat 36 mm (fits markers, brushes, scissors, makeup brushes)
- Shared wall 1.6 mm (4 x 0.4 mm lines), floor 2.0 mm
- Footprint 114.4 x 110.4 mm, height 100 mm (Snapmaker U1 build volume is 270 mm cube — fits easily)
- No overhangs, no supports, flat first layer. Vertical walls only.
- Volume 101.8 cm3 solid (about 126 g PLA solid; roughly 90-110 g sliced at 15% infill)

## Snapmaker U1 / 0.4 mm nozzle print settings
- Nozzle 0.4 mm, layer height 0.20 mm (0.16 mm for a finer finish)
- Wall loops: 4 at 0.42 mm line width gives a 1.68 mm wall (matches the 1.6 mm design wall)
- Top/bottom layers: bottom 10 layers (floor 2.0 mm), no top surface needed (open cells)
- Infill: 10-15% gyroid (almost all walls)
- Supports: off. Brim: off (large flat base). Seam: aligned/back, or random for hex edges
- Material: PLA or PETG; the U1 multi-toolhead can do a 2-tone variant by changing colour per cell height (use layer-change colour swap)
- Orientation: as exported (Z up). Export format: 3MF (mm units)

## Files
- `hex-honeycomb-desk-organizer.3mf` — print file
- `hex-honeycomb-desk-organizer.kerf.json` — editable Kerf source
- `../examples/hex-honeycomb-organizer.png` — preview render

## Etsy listing ideas (NOT posted)
Keywords: honeycomb desk organizer, hexagon pen holder, geometric desk storage,
makeup brush holder, desk tidy, modern office decor.
Variants worth offering: colours, custom cell heights.
