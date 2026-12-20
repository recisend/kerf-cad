# Hex Honeycomb Desk Organizer (2026-12-20)

Original, generic design: seven interlocking hexagonal cups at staggered heights
(40 / 50 / 60 / 70 / 80 / 90 / 100 mm) for pens, brushes, scissors, tools and
small clips. No real-world product, brand, character or logo is involved.

**Files**
- `hex-honeycomb-desk-organizer.3mf` - print file (1 object, millimetres, watertight)
- `hex-honeycomb-desk-organizer.kerf.json` - editable Kerf CAD source
- `preview-iso.png`, `preview-top.png` - listing/preview renders (plain CAD renders, not photos)

## Snapmaker U1 / 0.4 mm nozzle optimisation
| Design choice | Value | Why |
|---|---|---|
| Outer wall | 1.2 mm | exactly 3 perimeters at 0.4 mm |
| Shared wall between cells | 2.4 mm | exactly 6 perimeters, no gap-fill needed |
| Floor | 2.0 mm | 10 layers at 0.2 mm |
| All Z heights | multiples of 10 mm | land exactly on 0.2 mm layer boundaries |
| Overhangs / supports | none | every wall is vertical, flat base |
| Size | 135 x 130 x 100 mm | well inside the U1 build volume |
| Bottom edge chamfer | omitted | Kerf skipped a curved edge and left slivers; use the slicer's elephant-foot compensation (about 0.1-0.2 mm) instead |

Suggested slicer settings (PLA): 0.4 mm nozzle, 0.20 mm layer height, 3 walls,
top/bottom 2.0 mm, 10-15% infill (walls are nearly solid anyway), no supports,
no brim needed. Print upright as exported. Model volume is about 111.7 cm3,
roughly 135 g of PLA at 100% - check the exact figure and print time in the
slicer.

Mesh check on the exported 3MF: 276 vertices, 548 triangles, 0 degenerate
triangles, 0 non-manifold edges, mesh volume matches CAD volume.

## Trend research (honest caveats)
Web search on 2026-12-20 found only seller-guide blogs and vendor posts, not
verified Etsy sales data. They agree that desk/phone organisers, wall storage,
fidgets and personalised gifts are consistent categories, and that Etsy wants
original designs (a reason to avoid licensed characters). Treat this as
directional. Before listing, confirm demand in Etsy search suggestions, eRank
or EHunt. Dec 20 is also too late for Christmas shipping, so frame this as a
New Year / home-office / back-to-work gift.

## Listing draft (NOT published)
Title idea: Honeycomb Pen Holder, Hexagon Desk Organizer, 7 Cup Modern Office Storage, 3D Printed
Tags idea: desk organizer, pen holder, hexagon, honeycomb, office decor, geometric, teacher gift, makeup brush holder, home office, workspace

Nothing has been published or uploaded anywhere.
