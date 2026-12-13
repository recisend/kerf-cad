# Orbit Ring Fidget — print notes (Snapmaker U1, 0.4 mm nozzle)

Original design (no real-world item, brand or character). Print-in-place spinning-ring fidget: a grip ring rotates on a 45° V-groove bearing around a hub.

**File:** `orbit-ring-fidget.3mf` (millimetres, 2 objects: Hub + Ring, sitting on Z=0)
**Size:** 48 x 48 x 8 mm — about 15 g of PLA total.

## Slicer settings (Snapmaker Orca, U1 / 0.4 mm nozzle profile)
| Setting | Value |
|---|---|
| Layer height | 0.20 mm (0.16 mm gives a smoother spin) |
| Walls | 3 |
| Infill | 15% gyroid (the walls carry most of the part) |
| Supports | **None** (every overhang is 45° or flatter) |
| Brim | None; skirt is fine |
| Orientation | Flat, as exported |
| First layer | Normal — do not use elephant-foot compensation above 0.1 mm, or the gap closes at the bottom |
| Material | PLA / PLA+ / PETG. Use two colors on the U1 — Hub and Ring are separate objects, so assign one filament to each. |

## Clearance
- Gap between Hub and Ring: **0.40 mm** (verified in Kerf: minimum distance between the parts = 0.400 mm).
- If a print comes out fused: break it free with a quick twist and a fingernail. If it is loose or rattly, reduce the clearance to 0.35 mm in the `clr` variable of the `.kerf.json`.

## Listing ideas (not published — your call)
- Etsy requires seller-original designs. This one is original.
- Tags to consider: fidget toy, desk toy, print in place, spinner, stress relief, ADHD gift, stocking stuffer, office desk gift, two tone.
- Sell in color pairs (e.g. blue/orange, black/gold, pink/mint). The two-color look is the selling point.

## Trend basis (secondary sources only, no Etsy sales data available)
- Fidget / articulated print-in-place toys and personalized desk items are the most consistently named best-sellers. See https://blog.snapmaker.com/blog/most-popular-3d-printed-items/ and https://www.etsy.com/market/best_selling_3d_printed
- No source gave verified Etsy sales numbers, so this is an informed bet, not a guarantee.
