# Honeycomb Desk Organizer (2026-12-15)

Original design: a 7-cell stepped honeycomb desk organizer (pens, brushes, tools, cables, makeup brushes).
Generic geometric form. It is not based on any real product, brand, character or licensed item.

| File | What |
|---|---|
| `honeycomb-desk-organizer.3mf` | Print file (millimetres, one watertight body) |
| `honeycomb-desk-organizer.kerf.json` | Editable Kerf CAD source (open in the Kerf web app) |
| `preview.png` | Render |

## Geometry (checked)

- Size: 114.3 x 110.0 x 90.0 mm (fits the Snapmaker U1's 270 mm cube with room to spare, with room for a brim)
- One closed body, 0 open/non-manifold edges, outward normals, volume 102.1 cm3 (about 127 g solid PLA; far less with sparse infill)
- Flat bottom on the bed, vertical walls, open top: **no supports, no overhangs, no bridging**
- Cell heights 40 / 50 / 55 / 60 / 70 / 75 / 90 mm

## Sized for a 0.4 mm nozzle

| Feature | Size | Why |
|---|---|---|
| Outer wall | 1.6 mm | 4 x 0.4 mm perimeters |
| Wall shared between cells | 3.2 mm | 8 x 0.4 mm perimeters |
| Floor | 2.0 mm | 10 layers at 0.2 mm, or 8 at 0.25 mm |
| Cell inner width | about 34.9 mm flat to flat | fits pens, brushes, scissors |

The cell tops step at the shared walls with a 0.4 mm offset. The taller cell always keeps at least a 1.2 mm wall.

## Suggested slicer settings (Snapmaker Orca / Orca-based slicer, U1, 0.4 mm nozzle)

These are suggestions. I could not run the slicer here, so please do a test slice. The 3MF carries only geometry, not slicer settings.

- Profile: the U1 0.4 mm nozzle profile, 0.20 mm layer height
- Walls: 4 loops, or let the slicer use the 1.6 mm outer wall as is. Top and bottom shell: 5 layers or more
- Infill: 10-15% gyroid. The walls are mostly solid, so infill barely matters.
- Seam: aligned or rear, to hide the Z seam on the outer walls
- Brim: optional (3-5 mm) for the tall 90 mm cell
- Multi-colour (the U1 has 4 toolheads): the model is a single body. For a colour-block look, paint each cell in the slicer, or change colour at a layer height (for example at 40 mm, 55 mm and 75 mm for a gradient).
- Material: PLA or PETG. The preview colour (teal) is only cosmetic.

## Market notes (not a sales guarantee)

Only directional sources were reachable: vendor blogs and listing pages, not verified Etsy search volumes.
Desk organizers and cable-management items and print-in-place fidget toys are consistently listed as steady sellers.
This design sits in the desk-organizer niche. Nobody can promise sales. Check Etsy search and competing listings for the final title and tags.

Etsy rule (from June 2025): a 3D-printed item must come from a design you made yourself. This design is original. Check Etsy's current wording on AI/CAD-assisted design disclosure before listing.

## Draft listing text (NOT published; waiting for approval)

**Title:** Honeycomb Desk Organizer - Stepped Hexagon Pen Holder - Modern Desk Storage - 3D Printed

**Description:** A stepped 7-cell honeycomb organizer for pens, brushes, scissors and small tools. Seven hexagon cells in six heights (40-90 mm), solid 1.6 mm walls, flat stable base. 3D printed in PLA. Size about 114 x 110 x 90 mm. Colour: choose at checkout.

**Tags (13):** desk organizer, pen holder, honeycomb, hexagon, office decor, desk accessories, makeup brush holder, 3d printed, geometric decor, workspace, craft storage, gift for him, gift for her
