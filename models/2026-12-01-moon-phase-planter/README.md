# Moon Phase Hex Planter (2026-12-01)

Original design, not based on any real product, brand or licensed character.
Parametric Kerf CAD source: `moon-phase-hex-planter.kerf.json`. Print file: `moon-phase-hex-planter.3mf` (mm, 2 parts with colours).

## Parts
| Part | Size (mm) | Volume | Colour in 3MF |
|---|---|---|---|
| Moon Phase Planter | 69.3 x 80 x 75 | 47.9 cm3 | midnight blue #2b3a55 |
| Drip Saucer | 79.7 x 92 x 10 | 18.1 cm3 | cream #e8dcc0 |

Six faces carry the moon cycle (waxing crescent, first quarter, waxing gibbous, full, waning gibbous, last quarter), recessed 1.2 mm into the 2.4 mm wall. 6 mm drain hole in the floor. Saucer has about 2.8 mm clearance around the planter base.

## Snapmaker U1 / 0.4 mm nozzle design rules used
- Walls and floor 2.4 mm = exactly 6 perimeters at 0.4 mm; moon recess depth 1.2 mm = 3 perimeters.
- Flat bottoms, vertical walls, no overhangs steeper than the recess arches (shallow, bridge fine). **No supports needed.**
- Smallest feature (crescent tips) is wider than 0.4 mm only toward the middle; tips are cosmetic.
- Fits the 270 x 270 x 270 mm build volume with room to spare; both parts fit on one plate.

## Suggested slicer settings (starting point, not yet test-printed)
0.4 mm nozzle, 0.2 mm layer, 3-4 walls (walls are fully solid anyway), 2-3 top/bottom layers, 10-15% infill, no supports, brim not needed. PLA or PETG. Print the saucer in a second colour on the U1's other toolheads if wanted. Print a first sample before listing and check the moon recesses.

## Verification done
3MF re-read: both meshes watertight/manifold (0 bad edges), volumes match the CAD.
Known Kerf limitation found: an extrude-remove pocket on a hex face corrupted the solid, so the hollow is made with the Shell feature instead.

## Etsy listing draft (NOT published)
Title idea: Moon Phase Planter, Geometric Hexagon Succulent Pot with Drip Tray, Modern Desk and Windowsill Decor, 3D Printed
Tags: moon phase planter, succulent pot, geometric planter, hexagon pot, desk decor, windowsill plant, celestial decor, housewarming gift, 3d printed planter, boho plant pot
Trend basis: moon-phase decor and planters appear as steady Etsy searches in public guides (InsightAgent, Elegoo, Hyper3D blogs). These are vendor blogs, not Etsy sales data, so treat as directional. Check live Etsy search volume before listing.
