# Honeycomb Desk Organizer (2027-01-02)

Original design. It is not based on any real product, brand, character or licensed item.

## Why this one
- Desk organizers peak in search demand in January (new-year / home-office reset), and home/workshop organizers are rated a strong functional category, less crowded than fidget toys.
- Geometric/parametric hex designs are a rising decor style.
- Caveat: the trend sources were seller/vendor blog posts, not Etsy's own sales data. Check Etsy search autocomplete or a keyword tool (eRank, Marmalead) before listing.

## Model
- 3 hexagonal cells sharing 1.6 mm walls, stepped heights 95 / 75 / 55 mm (tall pens, markers, small tools).
- Overall 109.3 x 110.6 x 95 mm (Snapmaker U1 bed is about 270 mm, so it fits with margin).
- Volume 69.0 cm3, about 85.5 g PLA.
- Single part, watertight, 0 non-manifold edges, units mm.
- Files: `honeycomb-desk-organizer.3mf` (print), `honeycomb-desk-organizer.kerf.json` (editable source), `honeycomb-desk-organizer-iso.png` (preview).

## Optimized for Snapmaker U1, 0.4 mm nozzle
- Walls 1.6 mm = exactly 4 perimeters at 0.4 mm line width, with no gap-fill artifacts.
- Floor 1.6 mm = 8 layers at 0.2 mm.
- All walls vertical and the base flat, so there are no overhangs and **no supports**.
- Suggested slicer settings (Snapmaker Orca): 0.2 mm layer, 4 walls, 3 top / 8 bottom layers, 15% gyroid infill (walls are nearly solid anyway), 0.4 mm nozzle, brim off, seam aligned on a back corner. Apply elephant-foot compensation (about 0.1 mm) in the slicer. My attempt at a Kerf base chamfer only applied to some edges, so I left it out.
- U1 toolchanger: one color is fine. For a two-tone variant, print the cells in different filaments (for example a different tool per cell) after splitting the model into parts. Not done today.
- Layer lines run up the cell walls. Vase-style or print-in-silk filaments look good on the flat hex faces.

## Etsy listing draft (NOT published, awaiting your approval)
**Title:** Honeycomb Desk Organizer, Hexagon Pen Holder, Geometric Office Decor, 3D Printed Desk Tidy
**Tags:** desk organizer, pen holder, hexagon decor, geometric desk, office gift, home office, 3d printed, honeycomb, desk tidy, stationery holder, modern desk, new year desk reset, teacher gift
**Description:** three stepped hexagon cups for pens, markers, brushes and small tools. Printed in PLA, about 11 x 11 x 9.5 cm, available in multiple colors.
Suggested price: $24-32 (about 85 g PLA, roughly 7-8 h print time; verify in the slicer).
