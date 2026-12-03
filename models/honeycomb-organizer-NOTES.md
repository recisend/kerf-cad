# Honeycomb Desk Organizer (2026-12-03)

Original design, not based on any real product or brand. Three joined hexagonal cups (90 / 70 / 50 mm tall) for pens, brushes, tools, makeup brushes or plants.

## Why this one
Trend research (seller guides; no hard Etsy sales data found, so directional only):
- Desk and drawer organizers are repeatedly listed as the most reliable functional category, because people search by problem. Home-office gift searches peak October to December.
- Modular and honeycomb styling fits the "tidy desk" gift niche and is easy to colour-swap into a product range.
- No licensed characters or branded items, so there is no IP risk.

Sources: <https://www.insightagent.app/guides/popular-3d-printed-items-etsy>, <https://hyper3d.ai/blog/best-selling-3d-printed-items>

## Files
- `honeycomb-organizer.3mf`: print file (mm, one part, colour `#E8A33D`)
- `honeycomb-organizer.kerf.json`: editable Kerf source
- `honeycomb-organizer-iso.png`, `honeycomb-organizer-top.png`: previews

## Snapmaker U1 / 0.4 mm nozzle optimisation
- Footprint 103.9 x 105 mm and 90 mm tall, which fits well inside the 270 mm build volume with room to batch 4 per plate.
- Wall thickness 1.6 mm = exactly 4 perimeters at 0.4 mm line width. Shared walls between cups are 3.2 mm = 8 perimeters.
- Floor 2.0 mm = 10 layers at 0.2 mm. All heights (90, 70, 50, 2) are multiples of 0.2 mm, so there are no partial layers.
- Flat bottom, vertical walls, no overhangs, no supports needed.
- Suggested slicer settings: 0.4 mm nozzle, 0.2 mm layer height, 4 walls, 3 top/bottom layers, 10 to 15% infill (mostly walls), no supports, no brim.
- Estimated mass about 88 g in PLA (about 71 cm3).

## Etsy listing draft (NOT published)
Title: Honeycomb Desk Organizer, Hexagon Pen Holder, Modern Desk Decor, Home Office Gift
Tags: desk organizer, pen holder, honeycomb decor, office gift, 3d printed, hexagon organizer, desk accessories, makeup brush holder, teacher gift, minimalist desk
Idea: sell in several colours (honey, black, white, sage) and offer a 2-pack of mixed sizes as an upsell.

## Notes
- The fillet on the vertical edges hung the Kerf MCP server (it timed out and stayed stuck at 80% CPU), so the final model has sharp corners. A hung `node mcp/server.mjs` process may still be running and needs restarting.
- Nothing has been published anywhere.
