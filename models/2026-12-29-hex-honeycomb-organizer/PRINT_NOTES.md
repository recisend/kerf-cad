# Hex Honeycomb Desk Organizer (2026-12-29)

Original design, not based on any real-world product, brand, or character.

## Why this one
Web research (Dec 2026) shows functional desk/home organizers and original-design
decor among the consistently listed Etsy 3D-print categories. Seller-guide sources
are directional, not hard sales data. Etsy requires original designs for 3D-printed items.

## Geometry
- 7 hexagonal cells (1 + 6 ring), staggered heights 45-80 mm
- Footprint 115.6 x 111.5 mm, max height 80 mm. Fits the Snapmaker U1 bed (270 mm cube).
- Walls 1.6 mm (4 perimeters at a 0.4 mm line width), shared between cells
- Floor 2.0 mm (10 layers at 0.2 mm)
- Every wall is vertical, so no supports are needed. Print flat, floor on the bed.
- Mass of the solid model: about 105 g at PLA density.

## Suggested slicer settings (Snapmaker U1, 0.4 mm nozzle)
- Layer height 0.2 mm, 4 walls, 5 bottom layers, 4 top layers (no top surface on the open cells)
- Infill 10-15% (walls are nearly solid anyway)
- No supports, brim not needed. Add a 3-5 mm brim if the bed adhesion is poor.
- The U1 can print this in multiple colours: set a colour change per cell or at a layer height.
- Verify settings in your slicer. They are suggestions, not tested on a machine.

## Files
- hex-honeycomb-organizer.3mf (print file, mm units)
- hex-honeycomb-organizer.kerf.json (editable Kerf document)
