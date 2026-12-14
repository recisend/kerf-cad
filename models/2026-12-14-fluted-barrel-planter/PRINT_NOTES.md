# Fluted Barrel Planter / Desk Cup — 2026-12-14

Original design (pure geometry, not a copy of any real product, brand or character).
Built in Kerf CAD: revolved barrel profile + 24 circular-patterned flute cuts.

Files
- `fluted-barrel-planter.3mf` — print file (millimetres, single watertight body; verified 0 open edges)
- `fluted-barrel-planter.kerf.json` — editable Kerf source
- `preview.png` — render

## Geometry (optimized for Snapmaker U1, 0.4 mm nozzle)
| Item | Value | Why |
|---|---|---|
| Size | 87.7 x 87.7 x 100 mm | Fits U1 270^3 mm bed with huge margin |
| Wall | 3.2 mm (2.8 mm min.; 1.4 mm at flute floor) | Multiples of the 0.4 mm line width |
| Floor | 3.2 mm | 16 layers at 0.2 mm |
| Max overhang | about 11 deg from vertical | No supports needed |
| First layer | 0.6 mm 45-degree chamfer on the bottom edge | Hides elephant's foot |
| Orientation | Open end up, as modelled | Nothing else to do |

## Suggested slicer settings (Snapmaker Orca / U1 profile, 0.4 mm nozzle)
- Layer height 0.2 mm (0.12 mm for a smoother "premium" finish), first layer 0.2 mm
- Line width 0.42 mm, walls 3 (1.26 mm) — flute floor still gets 3 perimeters
- Top/bottom layers 4 / 5, infill 10-15% gyroid (barely any infill: the walls are nearly solid)
- Supports: OFF, brim: OFF (flat base 67 mm wide)
- Seam: aligned to rear or "back", so it lands inside a flute groove
- Optional: spiral vase mode will NOT work (floor + flutes are fine, but the wall is wider than 1 line) — print normally
- Estimated material: roughly 95-110 g PLA depending on infill (the part is about 84.6 cm^3 of solid, mostly wall)
- Colour ideas for the U1's multi-tool head: matte sage, terracotta, cream/oatmeal, charcoal, or a silk gradient

Not waterproof as printed: tell buyers to use a nursery pot inside / liner, or add a drain hole of 6 mm
if sold as a planter. Sold as a pen/brush/makeup-brush cup it needs nothing.

## Why this design (honest evidence)
Sources I could reach: seller-marketing blogs and tool vendors, NOT Etsy's own sales data, so treat as
directional. They consistently list (a) geometric/modern planters and desk accessories (pen holders)
as steady sellers, (b) functional desk/home organizers, (c) gifts and personalization (+30-50% price),
and (d) seasonal gifting spikes in Q4. A fluted/ribbed look is currently a popular home-decor aesthetic.
I could not verify demand numbers for this exact shape; check Etsy search suggestions / EverBee / Erank
before listing. The 2025 Etsy rule that 3D-printed items must be your own design is satisfied here.

## Listing draft (NOT published — awaiting your permission)
Title: Fluted Barrel Planter - Modern Ribbed Desk Pen Cup - 3D Printed Succulent Pot - Minimalist Home Decor Gift
Tags: ribbed planter, fluted vase, succulent pot, pen holder, desk organizer, modern decor, 3d printed,
minimalist gift, office decor, makeup brush holder, housewarming gift, plant lover gift, boho decor
Variants to offer: colour (5-6), size scale 75% / 100% (reprint = same file, scale in slicer), optional drain hole.
Suggested price: $22-32 (confirm against current competing listings).
Disclose "made-to-order, 3D printed from my own original design" in the listing.

## Ideas queue for the next days (all original geometry)
1. Twisted-rib pen cup (needs a sweep/twist approach; Kerf's loft blends corners, so avoid loft)
2. Honeycomb cable-and-card desk tray
3. Layered-wave wall art tile (3 colours on the U1)
4. Stackable ribbed coaster set with holder
5. Geometric tea-light shade with lattice cut-outs
