# Cloud Desk Organizer (original design, 2026-12-27)

Original cloud-shaped, 3-compartment desk organizer (pens / markers / scissors+notes). Not based on any real product, brand or character.

**Why this concept:** the only trend signal found that matched a printable, non-licensed item was a "cloud-shaped desk organizer" listed among 2027 home-decor examples on eRank's Etsy trends page, plus general advice that home decor and gifts sell well. Web search returned no hard Etsy 3D-print sales data for December 2026 (the one sales report found was eBay, and mostly licensed characters, which are excluded). Treat "trending" as a reasonable bet, not a proven bestseller.

## Files
- `cloud-desk-organizer.3mf` - export (mm). Single part, 152 x 78 x 80 mm.
- `cloud-desk-organizer.kerf.json` - editable Kerf source (variable `H` = height).
- `preview-iso.png`, `preview-top.png` - renders.

## Snapmaker U1 / 0.4 mm nozzle fit
- Build volume 270^3 mm: fits with large margin. Footprint 152 x 78 mm; could plate 2 side by side.
- Prints upright, flat bottom, all walls vertical: **no supports, no brim needed**.
- Outer wall and dividers 1.6 mm (4 x 0.4 mm lines); floor 2.0 mm (10 layers at 0.2 mm); height 80 mm (400 layers at 0.2 mm).
- Suggested slicer settings (Snapmaker Orca, U1 0.4 mm profile): 0.2 mm layer, 4 walls, 5 bottom layers, 0 top layers (open top), 10-15% gyroid infill (walls are nearly all perimeters), PLA/PETG. Plain single colour; the U1 can do a multicolour variant by assigning a different filament to the base layers or modifier.
- Volume ~82 cm3 as modelled (upper bound of filament use; real usage is lower with sparse infill).

## Known caveats
- Mesh check of the 3MF: units mm, bounding box matches, but ~22 edges (of ~24,500) are non-manifold tessellation slivers on the floor/divider joins. The slicer's auto-repair handles these, but open it in the slicer once and confirm there is no repair warning before listing.
- Not test-printed. Tall thin 1.6 mm dividers may need a slower outer wall speed to avoid wobble.
- Nothing has been published or listed anywhere.
