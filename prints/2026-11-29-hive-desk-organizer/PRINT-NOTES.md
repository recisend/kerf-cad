# Hive Desk Organizer (2026-11-29)

Original design: 7 fused hexagonal cells (honeycomb pen / tool / brush caddy), staggered heights 55-95 mm. Not based on any real product, character or brand.

Files
- `hive-desk-organizer.3mf` - print file (mm, single part, colour #e8a33d)
- `hive-desk-organizer.kerf.json` - editable Kerf CAD source
- `preview.png` - render

Geometry (verified in Kerf)
- Footprint 111.1 x 107.2 mm, height 95 mm; 117 g PLA estimated (solid volume 94.6 cm3)
- Cell AF 38.1 mm, inner pocket AF 34.9 mm; walls 1.6 mm = 4 perimeters at 0.4 mm line width
- Floor 2.4 mm = 12 layers at 0.2 mm
- Flat bottom, vertical walls, no overhangs: prints with NO supports

Suggested Snapmaker U1 (0.4 mm nozzle) settings - Snapmaker Orca
- Layer height 0.2 mm (0.24 for faster), PLA, textured PEI plate
- Walls 4 (matches the 1.6 mm wall), top/bottom layers 5-6, infill 10-15% (walls are nearly all perimeter)
- First layer speed <= 50 mm/s (Snapmaker guidance), auto bed leveling on
- Brim 3-5 mm: the model is 95 mm tall on thin walls; a brim helps adhesion and stability
- Scale/orientation: print as exported (upright)
- Colour: U1 is multi-toolhead, so a gradient or colour-by-height (e.g. change filament at layer-height steps) makes a good listing photo. Use the same 0.4 mm nozzle on all heads (mixed nozzle sizes are not supported).

Not verified
- U1 build volume was not confirmed from Snapmaker's site (blocked in this environment). The model is 111 x 107 x 95 mm, so it should fit any reasonable volume. Please confirm in the slicer.
- Nothing has been test-printed or sliced here.
