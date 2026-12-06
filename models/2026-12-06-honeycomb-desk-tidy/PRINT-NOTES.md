# Honeycomb Desk Tidy (2026-12-06)

Original design: seven fused hexagonal cups of varied height (50-95 mm) for pens, brushes, tools. Not based on any real product, brand or character.

**Why this one:** research (see links in the run summary) points to desk accessories and organizers as consistent sellers; planters and vases sell poorly as 3D prints. The data is directional, not Etsy sales figures.

## Dimensions
- Footprint 116.8 x 112.7 mm, height 95 mm (fits the Snapmaker U1 build volume with room to spare)
- Volume about 95 cm3, about 118 g of PLA at 100% (with a 4-wall, 15% infill profile expect roughly 90-100 g)

## Designed for Snapmaker U1, 0.4 mm nozzle
- Wall thickness 1.6 mm = exactly 4 x 0.4 mm lines, so no gap-fill or thin-wall artifacts
- Floor 2.0 mm = 10 layers at 0.2 mm
- Flat base, vertical walls, no overhangs, no supports, no bridging
- Cell wall dimensions are multiples of 0.4 mm, so heights chosen are multiples of 0.2 mm layers

## Suggested slicer settings (Snapmaker Orca, U1 0.4 mm profile)
- Layer height 0.2 mm, 4 wall loops, 3 top / 3 bottom layers (top layers barely matter, cells are open)
- Infill 10-15% gyroid (base only), no supports, brim optional
- PLA, outer wall 60-100 mm/s for clean hex corners
- Print orientation: as exported (base on bed)

## Files
- `honeycomb-desk-tidy.3mf` - print file (mm)
- `honeycomb-desk-tidy.kerf.json` - editable Kerf document
- `../../examples/honeycomb-desk-tidy.png` - render for listing mockups

## Etsy
Not published. Waiting for your permission before anything is listed.
Etsy requires disclosing that the item is 3D printed and that you designed it.
