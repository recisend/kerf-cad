# Honeycomb Desk Organizer (2026-12-10)

Original design, not based on any real-world product, character or brand.
7 hexagonal cups in a honeycomb cluster at staggered heights (88 / 62 / 48 mm).
It holds pens, brushes, markers, scissors, a ruler and small tools.

**Status: DRAFT. Not published anywhere. Nothing is listed on Etsy until the owner approves.**

## Files
- `honeycomb-organizer.3mf`: print file (millimetres, flat base at z=0)
- `honeycomb-organizer.kerf.json`: parametric Kerf source
- `preview-iso.png`, `preview-top.png`: renders for listing photos / sanity check

## Geometry (checked on the exported mesh)
| | |
|---|---|
| Size | 105.6 x 102.1 x 88 mm (Snapmaker U1 build volume 270 x 270 x 270, so lots of room) |
| Volume | 92.5 cm3, about 115 g in PLA (almost all perimeters, so infill barely matters) |
| Mesh | Watertight, 0 open or non-manifold edges, single body, 836 triangles |
| Overhangs | None. Vertical walls and a flat bottom, so no supports and no brim needed |

## 0.4 mm nozzle design rules applied
- Shared wall between cups is 1.6 mm (4 lines), exterior wall 2.0 mm (5 lines), floor 2.0 mm (10 layers at 0.2 mm).
  All of these are exact multiples of 0.4, so there is no gap fill and no thin-wall artefacts.
- Hex cups with vertical walls need no bridging and no supports.
- Hex pockets are 32.8 mm across flats, comfortable for pens and tools.

## Suggested slicer profile (Snapmaker Orca, U1, 0.4 mm nozzle)
- Layer height 0.20 mm (0.16 mm for a nicer finish), first layer 0.2 mm
- Walls: 4 loops (the geometry is nearly solid anyway), top/bottom 4 layers
- Infill: 15% gyroid (barely used), supports off, brim off
- Orientation: as exported (flat on bed)
- Material: PLA or PETG, one colour, or a colour change at layer heights for a two-tone look
- Estimated print time: roughly 6-8 h at standard speeds (verify in the slicer)

## Why this product (trend research, 2026-12-10)
- Desk organizers and home/workshop organizers show up as a strong, less crowded category in the
  vendor and market guides I could find. The rankings are directional and none of them is hard Etsy sales data.
- Articulated fidgets are the most crowded category and are easy to copy, so I did not pick one.
- Planters, vases and cookie cutters sold poorly in the eBay-based analysis, so I skipped them.
- Many top-selling items on eBay are named characters and licensed designs, which is excluded here by rule.
- Etsy does not publish sales counts, so I cannot guarantee sales. Check Etsy search and competing listings before pricing.

## Draft listing (NOT published)
**Title:** Honeycomb Desk Organizer - Hexagon Pen Holder - Modern Geometric Desk Storage - 3D Printed
**Tags:** desk organizer, pen holder, hexagon, honeycomb, office decor, desk accessories, 3d printed, geometric, home office, gift for him, gift for her, art supply holder, makeup brush holder
**Description:** 3D printed hexagonal desk organizer with 7 cups at varied heights. Sturdy 1.6 mm walls, flat stable base.
Available in many colours. Approx. 105 x 102 x 88 mm. Made to order.
Suggested price range: check comparable Etsy listings; suggest $24-34 plus shipping given roughly 115 g of material.
