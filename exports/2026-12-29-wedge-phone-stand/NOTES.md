# Wedge Phone Stand — 2026-12-29

Original design (no brand, character or real product reference). Draft only: nothing has been listed or published.

## Files
- `wedge-phone-stand.3mf` — print-ready, millimetres, already lying on its side at Z=0
- `wedge-phone-stand.kerf.json` — editable Kerf document (open in the Kerf web app). Variable `#width` (default 70) drives the stand width.
- `preview-print-orientation.png` — render in print orientation

## Printer fit (Snapmaker U1, 0.4 mm nozzle, 270 x 270 x 270 mm bed)
- Footprint 80.2 x 71.7 mm, height 70 mm: fits with plenty of room (about 6 per plate for batch runs).
- Orientation: profile face flat on the plate. No supports, no bridges, no overhangs. Layer lines run along the load path of a leaning phone, so it is strong where it matters.
- Smallest wall is roughly 4.7 mm and every fillet is 2 mm, all comfortably above the 0.4 mm nozzle limits (multiples of 0.4 / 0.8 work cleanly).
- Phone slot: 16 mm wide, 9 mm lip, backrest at 70 degrees. Fits phones in a typical case. Not tested against real devices.

## Suggested starting slicer settings (verify in your slicer profile)
- 0.4 mm nozzle, 0.2 mm layer height, 3 walls (1.2 mm), 4 top and 4 bottom layers
- 15% gyroid or cubic infill
- PLA or PETG, no supports, no brim needed (large flat contact area)
- Print a first copy and check the phone fit before selling

## Weight
Solid volume 106.7 cm3 = about 132 g if 100% filled. Real use is much less with walls plus 15% infill. Check the slicer for the actual figure before pricing.

## Listing ideas (not published)
- Etsy requires 3D-printed items to be the seller's own design, which this is.
- Variants to offer: colour options, optional engraved name or text (needs a model change), width for tablets (change `#width`).
- Trend note: a web search found phone stands, personalised items, desk accessories and fidget toys listed repeatedly as strong 3D-print categories. These lists are mostly blog and SEO content, not Etsy sales data, so treat them as directional only.
