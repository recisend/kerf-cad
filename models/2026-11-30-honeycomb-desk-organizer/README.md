# Honeycomb Desk Organizer (2026-11-30)

Original design: seven fused hexagonal cells in three heights (96 / 72 / 48 mm). It is not based on any real product or brand. Pens and brushes go in the tall cell, scissors and markers in the mid cells, and clips, sticky notes and small items in the short cells.

Files
- `honeycomb-desk-organizer.3mf` - print file (millimetres, one watertight part)
- `honeycomb-desk-organizer.kerf.json` - editable Kerf CAD source (open in the Kerf web app)
- `preview-iso.png`, `preview-top.png` - renders

## Printer target: Snapmaker U1, 0.4 mm nozzle

| Item | Value |
|---|---|
| Size | 114.4 x 110.1 x 96.0 mm (fits the 270 mm cube build volume) |
| Orientation | Open end up, flat bottom on the bed. Already oriented in the file. |
| Supports | None. All walls are vertical and there are no overhangs or bridges. |
| Outer wall | 1.25 mm (3 perimeters of 0.4 mm) |
| Shared wall between cells | 2.4 mm (6 perimeters) |
| Floor | 1.6 mm (8 layers at 0.2 mm) |
| Z features | All heights and the floor are multiples of 0.2 mm |
| Volume / weight | about 84 cm3, about 104 g (PLA, 1.24 g/cm3) |

Recommended slicer settings (Snapmaker Orca, U1 profile, 0.4 mm nozzle)
- Layer height 0.20 mm (0.16 mm for a finer finish)
- Wall loops 3, top/bottom shell layers 5/8, infill 10-15% (it barely matters, the walls are almost solid)
- No supports, brim not needed (large flat footprint)
- Optional: Z seam "aligned" or "back" so the seam lines up. Enable elephant-foot compensation of about 0.1-0.2 mm for crisp bottom edges.
- Printing time is roughly 4-6 h. This is an estimate and not a sliced result, so check it in the slicer.
- Single colour by default. Because the U1 is a multi-toolhead machine, one nice variant is to print each height tier in a different colour (split by Z height in the slicer).

Mesh check: closed and manifold (0 unpaired edges), positive volume, millimetre units.

## Trend reasoning (research done 2026-11-30)
- Desk and home-office organizers and gifts are a stronger fit for the December gift window, and personalization commands a price premium.
- Articulated flexi animals are described as saturated and price-collapsed, and planters and vases look weak, so I avoided those.
- Honeycomb and hex geometry is a popular desk-decor look.
- Caveat: these are third-party seller blog posts without verified sales figures. Check Etsy search, "Best Seller" filters and your own shop stats before committing inventory.

Sources
- https://www.trendlytic.io/blog/3d-printed-items-to-sell-on-etsy
- https://3dsearch.net/blog/best-selling-3d-printed-items-etsy-2026
- https://hyper3d.ai/blog/best-selling-3d-printed-items
- https://www.insightagent.app/guides/popular-3d-printed-items-etsy
- https://printify.com/blog/leading-trends-for-etsy-sellers-in-2026/

## DRAFT Etsy listing (NOT published, needs your approval)

Title (max 140 chars): Honeycomb Desk Organizer, Hexagon Pen Holder, Modern Desk Decor, Office Gift, Geometric Pencil Cup, 3D Printed

Tags (13): desk organizer, pen holder, honeycomb decor, hexagon organizer, office gift, desk accessories, pencil cup, home office decor, geometric decor, 3d printed gift, makeup brush holder, teacher gift, coworker gift

Description:
A modern honeycomb desk organizer with seven hexagonal compartments in three heights. Pens, brushes, scissors, markers and small supplies each get their own cell. 3D printed in PLA, about 114 x 110 x 96 mm. Colour options available on request. Slight layer lines are normal for 3D printed items.

Suggested price: check comparable sold listings first. Material cost is about 104 g of filament.

Before listing: print a test copy, photograph it, and check that Etsy's current 3D-printing policy (you made the design yourself, so this should be fine) and your shop settings apply.
