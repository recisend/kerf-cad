# Hex Honeycomb Desk Organizer: print notes (2026-12-08)

Original, abstract design: seven hexagonal cells of staggered height. It copies no real product, brand or character.

Files: `hex-honeycomb-organizer.3mf` (print file), `.kerf.json` (editable in Kerf), `.png` (preview).

## Model
- Footprint 110.3 x 106.5 mm, height 85 mm. It fits the Snapmaker U1's 270 x 270 x 270 mm build volume with room to spare.
- Cell heights: 85 / 78 / 72 / 66 / 60 / 56 / 50 mm.
- Walls are 1.6 mm (4 perimeters at 0.4 mm). Shared walls between cells are 2.0 mm (5 perimeters).
- Floor is 2.4 mm (12 layers at 0.2 mm).
- Flat base, vertical walls, no overhangs. No supports are needed.
- Volume is 91.96 cm³, but most of it is wall, so expect about 80-110 g of PLA.

## Snapmaker U1 slicer settings (0.4 mm nozzle)
- Print profile: Snapmaker U1, 0.4 mm nozzle, 0.20 mm layers (0.16 mm gives a finer finish).
- Walls: 4 loops. Top and bottom layers: 4. Infill: 10-15% gyroid, which barely matters because the part is nearly all wall.
- Supports: off. Brim: optional, 3-5 mm if your bed adhesion needs it.
- Orient it as modeled, base on the bed.
- PLA or PETG. PLA silk or matte looks best in photos.
- Multi-colour (U1 has 4 toolheads): paint cells by height or by cell for a gradient look. This needs a colour-split step in the slicer. The 3MF is a single solid part.

## Listing angle (do not publish without owner approval)
- Etsy's 3D-print rules require an original design, which this is. Disclose "3D printed" in the listing.
- Search terms to try: honeycomb pen holder, hexagon desk organizer, geometric desk organizer, minimalist office decor. These are directional only. The trend research found no hard Etsy sales numbers, and the lists it found were mostly vendor blogs.
- Desk and home organization and gift items were the categories that came up most often.
- Run `git log` on `examples/` for earlier daily models.

## Known export note
The kerf 3MF mesh encloses exactly the model volume (checked against the kernel's volume). It has some T-junction vertices on the base face, which slicers weld automatically. If your slicer reports "auto-repaired errors", that is the cause and the print is unaffected.
