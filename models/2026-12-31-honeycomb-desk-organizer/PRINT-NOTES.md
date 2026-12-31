# Honeycomb Desk Organizer (original design, 2026-12-31)

Seven fused hexagonal cells in a staggered skyline (100 / 80 / 60 mm). Pens, brushes, tools, makeup brushes, cables, succulents (dry). Not based on any real product, brand, character or licensed item.

## Files
- `honeycomb-desk-organizer.3mf` - print file (mm, one part, closed solid, 461 verts / 916 tris)
- `honeycomb-desk-organizer.kerf.json` - editable Kerf source (open in the web app or with the MCP `open_document`)
- `preview-iso.png`, `preview-top.png` - renders

## Size / material
- 121.5 x 117.2 x 100 mm (Snapmaker U1 build volume 270 x 270 x 270 mm, so it fits with lots of room)
- Volume 103.3 cm3, about 128 g PLA (about 150 g with walls/infill settings below)

## Snapmaker U1 / 0.4 mm nozzle design choices
- Wall thickness 1.6 mm = exactly 4 perimeters of 0.4 mm, so no gap-fill or thin-wall artifacts
- Floor 2.0 mm = 10 layers at 0.2 mm
- Shared walls between cells (1.6 mm), pockets 38.4 mm flat-to-flat
- Flat base, vertical walls, zero overhangs: no supports, no brim needed
- Single part; no moving pieces or tight tolerances

## Suggested slicer profile (Snapmaker Orca / Orca-based, 0.4 nozzle, 0.20 mm Standard)
- Orientation: as exported (open top up)
- Supports: off
- Perimeters (walls): 4, top layers 0 (open top), bottom layers 5
- Infill: 10-15% gyroid (floor only; walls are fully solid)
- PLA, nozzle ~215-220 C, bed ~55-60 C, 0.2 mm layers
- Optional: "Elephant foot compensation" 0.1-0.15 mm
- Optional multicolor (U1 has 4 toolheads): paint by height, or use different colors per cell in the slicer. Honey/amber (#e8a33d) is the suggested hero color.
- Print time estimate: roughly 6-8 hours (estimate only; slice to confirm)

## Trend basis (directional, from seller blogs, not verified Etsy sales data)
Desk and cable organizers, planters and personalized/gift items are repeatedly listed among top 3D-printed Etsy categories for 2026. The research pages could not be verified against Etsy's own sales data, so treat this as a reasonable bet, not a guarantee. Check Etsy search autocomplete and a tool such as eRank or EHunt before pricing.

Sources: zikanalytics.com, hyper3d.ai, jlc3dp.com, printpal.io, snapmaker blog (search results only; the pages themselves were not reachable from this session).

## Draft listing ideas (NOT published, needs your approval)
- Title: "Honeycomb Desk Organizer, Hexagon Pen Holder, Modular Desk Tidy, 3D Printed Office Decor Gift"
- Tags: honeycomb organizer, pen holder, desk organizer, desk tidy, office gift, hexagon decor, makeup brush holder, 3d printed, geometric decor, teacher gift
- Offer color options (Amber, Matte Black, White, Sage) to match what Etsy shoppers filter by
- Suggested price range to test: $24-34 plus shipping
