# Honeycomb Desk Organizer — 2026-12-14

Original design (generic hexagon geometry, not based on any real product, brand or character).
**Status: DRAFT. Not published anywhere. Publishing to Etsy needs the owner's approval.**

## Files
- `honeycomb-desk-organizer.3mf` — print file (millimetres, single manifold body, 384 triangles)
- `honeycomb-desk-organizer.kerf.json` — editable Kerf CAD source
- `preview_iso.png` — render for listing mock-up

## Model facts (measured from the exported 3MF)
- Size: 153.5 x 124.6 x 105.0 mm (fits the Snapmaker U1 270 x 270 x 270 mm volume with wide margin)
- Four hex cups, heights 105 / 80 / 62 / 38 mm, shared honeycomb walls
- Volume ~104 cm3, roughly 129 g of PLA at solid density (the real figure is lower with sparse infill; slicer will confirm)
- Manifold mesh, 0 open edges, sits flat on the bed, no overhangs, **no supports needed**

## Snapmaker U1 / 0.4 mm nozzle profile
Dimensions are chosen as multiples of the 0.4 mm line width:
- Walls 1.6 mm (= 4 perimeters), floor 2.0 mm (= 10 layers at 0.2 mm)
- Layer height 0.20 mm, first layer 0.20 mm
- Perimeters/wall loops: 4 (shared walls then print as exactly 4 lines). Top/bottom layers: not critical, open top; bottom 5-6 layers
- Infill: 10-15% gyroid or grid (walls are almost the whole part)
- Supports: off. Brim: optional, 3-5 mm if the bed adhesion on the tall 105 mm cup is a concern
- Seam: back/rear or aligned on a hex corner
- Material: PLA / PLA+ (silk or matte PLA look best for photos). PETG also fine
- Tune speeds and temps in the U1 profile for your filament; I did not slice this file here, so print time is unverified (expect several hours)

## Listing draft (do not publish without approval)
Title idea: Honeycomb Desk Organizer, Hexagon Pen Holder, Modern Desk Accessory, Office Gift
Tags idea: desk organizer, pen holder, honeycomb decor, office gift, hexagon organizer, geometric desk, 3D printed, teacher gift, work from home, makeup brush holder
Photos: print in a two-colour or silk filament, show with pens/brushes, and add a scale shot.

## Market-trend notes (web research, standard confidence)
Sources were vendor/marketing blogs, not Etsy sales data, so treat as directional only:
- Organizers, planters, keychains, phone stands are repeatedly listed as steady 3D-print sellers.
- Etsy has required original designs for 3D-printed listings (since June 2025), so character/real-item models are a risk; this design avoids that.
- No source could confirm December-specific rankings. Check Etsy search for seasonal demand before pricing.
