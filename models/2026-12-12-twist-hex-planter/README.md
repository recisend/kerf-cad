# Twist Hex Planter / Desk Cup (2026-12-12)

Original parametric design (no real-world product, brand or character).
A hexagonal vase that twists 60° over its height, with a hex drain hole.
Works as a succulent planter (drain hole) or a pen / brush cup.

| | |
|---|---|
| File to print | `twist-hex-planter.3mf` (millimetres, one part) |
| Kerf source | `twist-hex-planter.kerf.json` (open in the Kerf web app to edit) |
| Size | 70.5 x 76 x 80 mm (fits the Snapmaker U1's 270 mm cube many times over) |
| Volume / weight | ~30.9 cm3, ~38 g in PLA at ~100 % walls (about 83 g only if the part were solid aluminium; ignore Kerf's mass figure) |
| Supports | None. Worst overhang is ~15 deg from vertical; the bottom is flat |

## Designed around the Snapmaker U1 + 0.4 mm nozzle

- Wall = 1.6 mm = exactly 4 x 0.4 mm lines, so the slicer fills the wall with perimeters and no gap-fill.
- Floor = 2.0 mm = 10 x 0.2 mm layers.
- Drain hole is a hexagon (clean straight edges, no faceted circle) and is 9 mm across, well above the 0.4 mm nozzle's minimum feature size.
- Flat 70 x 76 mm footprint, so it needs no brim or raft.

### Suggested slicer settings (Snapmaker Orca)
- Layer height 0.20 mm (0.16 mm for a smoother twist; about 1.25x print time)
- Walls / perimeters: 4 (1.6 mm). Top layers: 0 (open top). Bottom layers: 5 to 6
- Infill: any (the walls fill the whole part); 0 to 10 %
- Supports: off. Brim: off
- Material: PLA or PETG. Silk or two-colour PLA looks best on the twisted facets
- Optional on the U1: switch filament at a layer height (about 3 bands) for a colour-gradient look

## Known mesh note
The exported mesh is a closed solid with one small flaw: about 10 tiny
edges (<3 mm each) on the bed layer are not perfectly stitched. The volume
matches the CAD value, and the slicer's automatic repair should close them.
Check the preview in the slicer on first load.

## Etsy notes (NOT published - waiting for your approval)
- Trend basis: 2026 seller guides repeatedly name home organisation, planters/vases and desk accessories as steady Etsy 3D-print categories. These are vendor blog posts, not Etsy sales data, so check Etsy's own search suggestions or eRank before pricing.
- Etsy requires 3D-printed items to be your own design. This model is original.
- Draft title: "Twisted Hex Planter - Modern Geometric Succulent Pot with Drainage - 3D Printed Desk Cup"
- Draft tags: geometric planter, succulent pot, desk organizer, pen holder, modern home decor, 3D printed, twisted vase, office gift, plant lover gift
- Sell variants by colour (e.g. matte white, sage, black, silk gold).
