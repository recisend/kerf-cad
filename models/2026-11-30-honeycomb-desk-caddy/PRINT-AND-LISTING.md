# Honeycomb Desk Caddy — 2026-11-30

Original design: three interlocking hexagonal cells at staggered heights (100 / 80 / 60 mm). No brands, characters, logos or real-product likeness.

## Files
- `honeycomb-desk-caddy.3mf` — print file (millimetres, Z-up, sits flat on the bed)
- `honeycomb-desk-caddy.kerf.json` — editable Kerf source (open with the Kerf web app / MCP `open_document`)
- `preview.png` — render

## Snapmaker U1 print profile (0.4 mm nozzle)
| Setting | Value | Why |
|---|---|---|
| Nozzle | 0.4 mm | design is sized for it |
| Layer height | 0.20 mm | base = 12 layers (2.4 mm); 100 mm tall = 500 layers |
| Walls / perimeters | 5 (2.0 mm) | model wall is 2.0 mm = exactly 5 x 0.4 mm lines, so no gap-fill or thin-wall artefacts |
| Top/bottom layers | 12 bottom (floor is solid), top n/a (open top) | |
| Infill | 0-10% | walls and floor are effectively solid |
| Supports | none | all walls vertical, no overhangs; 0.6 mm bottom chamfer reduces elephant foot |
| Orientation | as exported (open end up) | |
| Brim | optional 3-5 mm | tall, narrow-ish footprint; recommended if bed adhesion is marginal |
| Material | PLA (any single colour) | ~80 g; the U1's 4 toolheads let you batch other colours/SKUs on one plate |
| Bed fit | 81.1 x 82.2 x 100 mm | U1 build volume is 270 x 270 x 270 mm, so a plate can hold ~9 caddies if you want to batch |

Slicer note: Kerf's 3MF carries geometry and a part colour only. Select the U1 profile and the settings above in Snapmaker Orca/slicer; the file does not embed slicer settings.

## Trend check (honest)
There are no hard Etsy sales numbers available from this environment. Sources are mostly printer-vendor blogs, so treat them as directional. Consistent signals: desk/home organisers, personalised gifts, geometric/minimalist decor, and cable/desk tech accessories. The same sources warn that licensed characters and brand logos are the top Etsy takedown risk, hence this model is generic. Please check Etsy search for "desk organizer", "pen holder" and "honeycomb" yourself before listing to confirm current demand and price points.

## DRAFT Etsy listing (NOT published — needs your approval)
**Title (<=140 chars):**
Honeycomb Pen Holder, Hexagon Desk Organizer, Modern Desk Caddy, Minimalist Office Decor, 3D Printed Gift for Coworker, Teacher or Student

**Tags (13, <=20 chars each):**
desk organizer, pen holder, honeycomb decor, hexagon organizer, office gift, teacher gift, desk accessory, geometric decor, minimalist desk, pencil cup, 3d printed, makeup brush cup, coworker gift

**Description:**
A modern three-compartment desk caddy with a honeycomb layout and staggered heights. Holds pens, pencils, markers, scissors, makeup brushes or small tools. Printed in durable PLA with solid 2 mm walls and a flat, stable base. Size: about 81 x 82 mm footprint, 100 mm tall. Available in multiple colours. Original design. Note: slight layer lines are normal for 3D printing.

**Pricing idea:** comparable desk organizers on marketplaces cluster around $12-25. About 80 g of filament plus roughly 7-9 hours of print time at 0.2 mm; price after your own filament, power and Etsy fee costs.

**Variations to offer:** colour (4-6 options), and a personalised-name version is a natural follow-up SKU (not made today).
