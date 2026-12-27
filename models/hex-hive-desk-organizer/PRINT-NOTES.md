# Hex Hive Desk Organizer — 2026-12-27

Original design (no real-world brands, characters or products). Built in Kerf CAD via the MCP server.

## Files
- `hex-hive-desk-organizer.3mf` — print file (millimetres, one solid part, PLA colour `#E8A33D`)
- `hex-hive-desk-organizer.kerf.json` — editable Kerf source
- `preview-iso.png`, `preview-top.png` — renders

## Geometry
- 7 hexagonal cells in a honeycomb, stepped heights 60 / 75 / 90 mm
- Footprint 115.9 x 111.8 mm, height 90 mm (U1 build volume 270 x 270 x 270 mm)
- Cell opening 36.5 mm flat-to-flat; every wall 1.6 mm (4 perimeters at 0.4 mm); floor 2.0 mm
- Prints flat on its base, no supports, no overhangs, no bridges
- Solid volume 92.8 cm3 (about 115 g if fully solid; real usage will be lower with sparse infill)

## Suggested slicer settings (Snapmaker U1, 0.4 mm nozzle, PLA)
These are recommendations; they are not embedded in the 3MF.
- Layer height 0.20 mm, line width 0.42-0.45 mm
- Walls 4 (1.6 mm), top layers 5, bottom layers 5
- Infill 10-15% gyroid (the part is almost all walls)
- Supports off, brim off (or 3 mm brim if bed adhesion is marginal on tall cells)
- Seam: aligned/back, so the vertical seam falls in a corner

## Known limitations
- Print time and filament use were NOT measured (no slicer in the build environment). Slice before quoting them in a listing.
- Mesh check: watertight apart from one zero-width T-junction on a straight vertical edge, which slicers weld automatically. Signed mesh volume matches Kerf's solid volume.
- Only the 3MF geometry and colour are exported; it was not test-printed.
