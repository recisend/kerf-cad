# Honeycomb Desk Organizer (2026-12-01)

Original geometric design. No brand, character, or real-product reference.
Status: DRAFT. Nothing has been published or listed anywhere.

## Files
- `honeycomb-desk-organizer.3mf` is the print file (millimetre units, 1 part, 862 triangles).
- `honeycomb-desk-organizer.kerf.json` is the editable Kerf source.
- `../examples/honeycomb-organizer.png` is a preview render.

## Geometry
- 7 hex cells (1 centre + 6 around), 105 x 101 mm footprint, 90 mm tall.
- Cell heights: centre 90 mm, three cells 75 mm, three cells 60 mm.
- Flat bottom, vertical walls, open top. No overhangs, so no supports are needed.

## Snapmaker U1 / 0.4 mm nozzle choices
- Wall 1.6 mm = 4 x 0.4 mm lines, so 4 perimeters with no gap fill.
- Floor 1.6 mm = 8 layers at 0.2 mm. Heights 60/75/90 mm are exact multiples of 0.2 mm.
- Suggested slicer settings (Snapmaker Orca, U1 profile, 0.4 mm nozzle): 0.2 mm layer height, 4 walls,
  5 top / 8 bottom layers, 10-15% infill (barely matters, walls are almost all perimeters), no supports, no brim.
- PLA range from the Snapmaker wiki: nozzle 190-230 C, textured PEI bed 55-65 C.
- Single colour as modelled. For multi-colour on the U1, split into parts or colour per layer/cell in the slicer.

## Not verified
- No slicer was run here, so print time and filament use are unknown. Slice it and check before listing.
- Mass shown by Kerf (215 g) uses aluminium density and is wrong for PLA.
  Solid volume is about 79.6 cm3, so roughly 100 g of PLA at 100% fill. Real use will be lower.
- Bottom-edge chamfer (elephant-foot relief) was tried but the Kerf selector did nothing, so it was left out.
  Add `Elephant foot compensation` in the slicer instead.

## Trend evidence (weak)
- Search results were vendor blog posts, not Etsy sales data, and they conflict with each other.
  - Desk and phone accessories, keychains, and seasonal gifts are repeatedly named as steady sellers.
  - One source (Zik Analytics, 5 Nov 2026) says planters, vases and cookie cutters sell poorly as 3D prints on eBay.
  - The strongest sales signal in that source was named characters, which this routine avoids on purpose (IP risk).
- Before listing, check Etsy search suggestions and sold-listing counts for "desk organizer", "pen holder",
  "honeycomb organizer" and "hexagon desk organizer".
