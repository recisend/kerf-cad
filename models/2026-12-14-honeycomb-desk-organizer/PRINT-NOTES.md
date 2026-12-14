# Honeycomb Desk Organizer — 2026-12-14

Original abstract design (7 hex cells, stepped heights 60/75/90 mm). No brands, characters or real-world products.

## Why this design (trend research, Dec 2026)
Seller guides (Etsy best-seller page, Snapmaker, Hyper3D, InsightAgent) consistently list desk/home-office accessories and
gifts as steady sellers; "home office gift" is a Q4 gifting search. Caveat: none of the sources give verified Etsy sales
numbers, so "trending" is directional, not guaranteed. Check Etsy search before listing.

## Snapmaker U1 / 0.4 mm nozzle optimisation
- Footprint 93.4 x 90.2 x 90 mm (U1 volume 270^3) — single part, no assembly.
- Zero supports, zero overhangs: all walls vertical, flat 2.0 mm floor on the bed.
- Walls 1.6 mm = exactly 4 x 0.4 mm perimeters (shared inner walls and outer walls are all 1.6 mm). Floor 2.0 mm = 10 layers at 0.2 mm.
- Slicer: 0.4 mm nozzle, 0.2 mm layer, 4 walls, 3 bottom / 4 top layers, 10-15% infill (walls are almost all perimeter), no supports, no brim needed.
  Suggest 3-4 outer-wall passes with "vase-friendly" seam on a corner; spiral mode is NOT suitable (multiple cells).
- Material: PLA (est. 95 g solid-model mass, less after slicing). Colour in file: teal #3fb8a5; multi-colour on U1 can be done by colour change on layers.
- Note: bottom-edge chamfer for elephant-foot was attempted but the CAD tool did not apply it; use the slicer's "elephant foot compensation" (0.1-0.15 mm) instead.

## Files
- honeycomb-desk-organizer.3mf — print file (mm)
- honeycomb-desk-organizer.kerf.json — editable Kerf source
- preview.png

NOT published anywhere. Listing on Etsy requires your approval.
