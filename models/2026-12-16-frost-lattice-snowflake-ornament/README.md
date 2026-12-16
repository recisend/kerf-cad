# Frost Lattice Snowflake Ornament (2026-12-16)

Original, design (no real-world product, brand, character or licensed IP).
Built in Kerf CAD, exported as 3MF. **Not published anywhere — listing draft below is for your review.**

## Why this one (trend rationale)
Web search on 2026-12-16 found no hard December-2026 Etsy sales data, only seller-guide roundups, so
treat this as directional, not proof of sales:
- Seasonal items (cookie cutters, ornaments) spike in October and December; this is a flat, fast, cheap
  holiday ornament that fits the current window.
- Keychain/decor-style personalised gifts and "collectible"/decor items are repeatedly named as
  consistent sellers.
Sources: [zikanalytics](https://www.zikanalytics.com/blog/top-selling-3d-printed-items-on-etsy/),
[InsightAgent](https://www.insightagent.app/guides/popular-3d-printed-items-etsy),
[Etsy best-selling 3D printed](https://www.etsy.com/market/best_selling_3d_printed),
[hyper3d](https://hyper3d.ai/blog/best-selling-3d-printed-items).
No sales are guaranteed. Check Etsy's current policy on 3D-printed/handmade items before listing.

## Model
- File: `frost-lattice-snowflake-ornament.3mf` (units: mm, Z up, 3 objects with colours)
- Source: `frost-lattice-snowflake-ornament.kerf.json` (open in the Kerf web app)
- Size: 71.3 x 89.0 x 3.8 mm (fits the U1's 270 mm bed about 9 per plate with spacing)
- Objects: `Snowflake Base (white)` 3.0 mm thick; `Inlay Hex` and `Inlay Diamonds` (ice blue) 0.8 mm
  raised on top (exactly 4 layers at 0.2 mm), so only 2 filaments (2 of the U1's 4 toolheads).
- Hanging hole: 3.5 mm through, 3.25 mm ring wall (>= 8 perimeters at 0.4 mm).
- Mesh checked: all 3 objects watertight (0 open / non-manifold edges). ~6.3 g of PLA per ornament.

## Snapmaker U1 / 0.4 mm nozzle optimisation
- Minimum feature width 3.0 mm (branches) and 4.0 mm (arms) = 7-10 perimeters, no thin walls or
  sub-nozzle detail; the only fine detail is the sharp diamond tips (22 deg), which are 0.8 mm tall inlay.
- Print flat on the bed, no supports, no overhangs, no bridges.
- Suggested slicer profile (Snapmaker Orca, Snapmaker U1, 0.4 mm nozzle, PLA): 0.20 mm layer height,
  3 walls (arms are narrow, so walls fill most of the part), 4 top layers, 15% gyroid or even 100%
  solid for the thin parts, ironing optional on the inlay, brim not needed.
- Colour: assign white to the base object and any contrast colour to both inlay objects (they share a colour).
  The 3MF carries per-object colours; remap them to your filaments in the slicer if they are not picked up.
- Please slice it once and eyeball the preview before selling: I could not run the Snapmaker slicer here, so
  slicing/print results are untested.

## Etsy listing draft (NOT PUBLISHED)
Title: Geometric Snowflake Christmas Ornament, 2-Colour 3D Printed Holiday Tree Decoration, Winter Gift
Tags: snowflake ornament, christmas ornament, 3d printed decor, holiday tree decoration, winter gift,
minimalist christmas, geometric ornament, stocking stuffer, secret santa gift, tree decoration
Description: Lightweight 2-colour snowflake ornament, 3D printed in PLA, about 89 mm tall. Comes with
a hanging hole for ribbon or twine. Colours can be customised on request.
