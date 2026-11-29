# Spiral Hex Desk Organizer (2026-11-29)

Original design, not based on any real product, brand, character or existing file.
Seven interlocked hexagonal cups, tallest in the middle, six outer cups stepping down in a spiral (70/62/54/46/38/30 mm).
Pens, brushes, makeup brushes, tools, cables.

## Files
- `spiral-hex-desk-organizer.3mf` – print file (mm), single body
- `spiral-hex-desk-organizer.kerf.json` – editable Kerf CAD source (variable `wall`)
- `preview-iso.png`, `preview-top.png` – renders

## Size / volume
123 x 119 x 90 mm (fits the Snapmaker U1 270x270x270 bed with large margin), 66.3 cm3 of material.

## Snapmaker U1 / 0.4 mm nozzle optimisation
- All walls and floor 1.2 mm (= 3 x 0.4 mm lines); shared walls between cups 1.63 mm (4 lines; cups overlap 0.8 mm so no coplanar faces).
- Export checked: watertight, every edge shared by exactly two triangles, no T-junctions, volume matches CAD.
- Flat base, fully vertical walls: no supports, no bridging, no overhangs.
- Print as-is (open side up). Suggested: 0.2 mm layers, 3 walls, 3 bottom / 3 top layers, 0-10% infill (walls only), brim not needed.
- Material: ~66 cm3 = roughly 80 g of PLA at 1.24 g/cm3 (estimate - confirm in slicer).
- Multicolour idea (U1 toolchanger, up to 4 filaments): colour each cup differently in the slicer by Z range, or print in a silk/gradient PLA.

## Etsy listing notes (draft only - NOT published)
Title idea: "Hexagon Pen Holder Desk Organizer, Honeycomb Geometric Desk Tidy, Modern Office Decor"
Tags: desk organizer, pen holder, hexagon organizer, honeycomb decor, office desk accessories, makeup brush holder, geometric decor, 3d printed organizer, desk tidy
Rationale: desk organizers / geometric functional prints are consistently cited as reliable sellers; Etsy's 3D-printing policy requires the seller's own original design - this is original.
