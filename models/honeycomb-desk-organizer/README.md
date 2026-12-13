# Honeycomb Desk Organizer (2026-12-13)

Original geometric design, no characters, brands or licensed items. Built in Kerf CAD (`honeycomb-desk-organizer.kerf.json`), exported as `honeycomb-desk-organizer.3mf`.

**Why this one:** desk and home organization, geometric/honeycomb decor and gift-friendly shapes are consistently among the most-searched 3D printed categories on Etsy in 2026 (see sources at the bottom). Named-character items sell best but are IP-restricted, so they are intentionally avoided.

## Model
- 7 hex cells, stepped heights: center 90 mm, three at 65 mm, three at 45 mm (pens/brushes, scissors/rulers, small items).
- Footprint 121.5 x 117.2 mm, height 90 mm. Fits the Snapmaker U1 bed (270 x 270 x 270 mm) with lots of room.
- Estimated 109 g of filament at 100% infill; far less with the settings below.

## Optimized for Snapmaker U1, 0.4 mm nozzle
Design rules already built into the geometry:
- Walls 1.6 mm = exactly 4 perimeters at 0.4 mm line width (shared walls between cells are also 1.6 mm).
- Floor 2.0 mm = 10 layers at 0.2 mm. Heights (45 / 65 / 90 mm) are multiples of 0.2 mm.
- Flat bottom, fully vertical walls: no supports, no bridges, no overhangs.
- Single watertight solid, mm units, validated 0 open edges.

Suggested slicer settings (Snapmaker Orca):
| Setting | Value |
|---|---|
| Nozzle | 0.4 mm |
| Layer height | 0.20 mm (0.16 mm for a finer finish) |
| Walls | 4 (1.6 mm) |
| Top / bottom layers | 5 / 5 |
| Infill | 10% gyroid (walls are nearly solid anyway) |
| Supports | Off |
| Brim | Optional 3 mm, helps the tall center cell |
| Material | PLA, PLA+ or PETG |
| Color idea | Teal (#2f8f83 in the file); also sells in matte white, black, sage and terracotta. The U1 can do a gradient or color-per-cell if you split cells in the slicer. |

## Draft Etsy listing (NOT published, for your review)
**Title:** Honeycomb Desk Organizer, Hexagon Pen Holder, Geometric Desk Decor, Modern Office Gift, 3D Printed
**Tags:** desk organizer, pen holder, honeycomb decor, hexagon organizer, office gift, desk accessories, geometric decor, 3d printed gift, teacher gift, makeup brush holder, home office, modern desk
**Price idea:** $24-$34 (about 40 g of filament at 10% infill; print time several hours)
**Photo ideas:** show it on a desk with pens, brushes and scissors; show a color-variant collage.

## Sources
- https://www.etsy.com/market/best_selling_3d_printed
- https://www.snapmaker.com/blog/most-popular-3d-printed-items/
- https://stacksheriff.com/3d-printing/best-3d-prints-sell-etsy/
