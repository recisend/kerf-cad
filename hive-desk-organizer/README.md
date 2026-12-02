# Hive Desk Organizer (original design, 2026-12-02)

A modular honeycomb desk organizer: 7 hexagonal cells of staggered heights
(50-100 mm). It is an original abstract geometric design. It is not a copy of
any real product, brand, character or licensed item.

Files
- `hive-desk-organizer.3mf` - print file (millimetres, one PLA part)
- `hive-desk-organizer.kerf.json` - editable Kerf CAD source (variables: flat, wall, floor)
- `preview_iso.png`, `preview_top.png` - renders

## Optimized for: Snapmaker U1, 0.4 mm nozzle
| Item | Value | Why |
|---|---|---|
| Size | 108 x 104 x 100 mm | Well inside the 270 mm cube build volume |
| Outer wall | 1.2 mm | 3 perimeters at 0.4 mm, so no gap fill |
| Shared wall | 2.4 mm | 6 perimeters, fully solid |
| Floor | 2.0 mm | 10 layers at 0.2 mm |
| Heights | 50/60/65/70/80/90/100 mm | All multiples of 0.2 mm layer height |
| Overhangs | None | Vertical walls and flat base, so no supports |
| Mass | about 109 g PLA | From the CAD volume (88,190 mm3) |

Suggested slicer profile (Snapmaker Orca / U1 profile, 0.4 mm nozzle):
- 0.20 mm layer height, 3 walls, 4 top / 4 bottom layers
- Sparse infill is irrelevant here: the walls are almost entirely solid perimeters
- No supports, no brim needed (large flat base)
- Print as exported (flat side down, no rotation)
- Optional multicolor: the U1 has 4 toolheads, so you can color-by-height or
  give each cell its own filament in the slicer (the 3MF is a single part)

Mesh check: 279 vertices / 567 triangles, volume matches CAD exactly. Edges
along shared faces are split differently on each side (T-junctions). This is
normal for CAD mesh export and slicers handle it. I have not test-sliced it
here because no slicer is available in this environment.

## DRAFT Etsy listing (not published, needs your approval)
Title: Honeycomb Desk Organizer - Hexagon Pen Holder, Modern Desk Decor, 3D Printed
Tags: desk organizer, pen holder, hexagon decor, honeycomb, office gift,
desk accessories, 3D printed, geometric decor, WFH gift, modular organizer
Description notes: designed by me and 3D printed to order in PLA; state the
size (108 x 104 x 100 mm) and available colors.

Etsy requires 3D printed items to be your own original design, so keep the
"designed by me" wording. Check Etsy's current policy before listing.

## About "trending"
Web research found vendor and blog guides. They consistently list desk
organizers and desk accessories, geometric home decor, and fidget toys as
steady sellers, and they warn that licensed or branded characters are not
allowed. I could not find hard Etsy sales rankings, so "trending" is a
reasonable inference, not a guarantee. Check Etsy search suggestions and
competitors' review counts before you decide to list.
