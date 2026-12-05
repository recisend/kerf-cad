# Hive Desk Organizer (2026-12-05)

Original hexagonal honeycomb desk organizer: 7 cells at three heights (70 / 50 / 38 mm). Holds pens, brushes, makeup tools, cables. It is an original geometric design with no brands, characters, logos or copies of real products.

## Why this one
Organization and desk/home-office items are consistently cited as top Etsy 3D-print categories (sources are seller-blog / tool-vendor articles, so directional rather than hard sales data):
- https://hyper3d.ai/blog/best-selling-3d-printed-items
- https://www.snapmaker.com/blog/most-popular-3d-printed-items/
- https://blog.printpal.io/top-3d-models-to-sell-in-2026-profitable-designs-for-etsy-and-online-marketplaces/

## Snapmaker U1 / 0.4 mm nozzle optimisation
- Footprint 103.2 x 99.5 x 70 mm, well inside the 270 mm cube build volume. Several fit per plate.
- Walls 1.2 mm (3 x 0.4 mm perimeters, no gap fill). Floor 1.6 mm (8 layers at 0.2 mm). All Z heights are multiples of 0.2 mm.
- No overhangs or bridges: flat base on the bed, vertical walls. No supports needed.
- Wall between cells is 1.2 mm (1.196 in the sketch because of hex rounding).
- Est. volume 45.7 cm3, about 57 g PLA at 100% (less with the slicer's wall-only fill).

## Suggested slicer settings (Snapmaker Orca, textured PEI)
- 0.4 mm nozzle, 0.2 mm layer, 3 walls, 8 bottom layers, 0 or 15% infill, no supports.
- PLA nozzle 190-230 C, bed 55-65 C (Snapmaker wiki range). Start at ~210/60.
- Multi-colour option: assign colours per height band in the slicer (same-family PLA only).

## Files
- `hive-desk-organizer.3mf` (print file)
- `hive-desk-organizer.kerf.json` (editable Kerf source)
- `preview.png`

## Not done
- Etsy listing NOT published (per your standing rule). No listing text drafted yet; ask and I will prepare one for your approval.
- Actual Etsy demand numbers could not be verified (no access to Etsy / marketplace analytics tools this run). Trend choice is based on public articles only.
- The 3MF was not test-sliced in Snapmaker Orca (not available here).
