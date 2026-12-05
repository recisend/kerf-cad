# Honeycomb Desk Organizer (original design, 2026-12-05)

Original geometric design. It is not based on any real product, brand or character.

## Why this one
Desk and office organizers are a steady Etsy 3D-print category, and "home office gift" searches peak in Oct–Dec. Multi-colour honeycomb is a popular look. The sources are seller guides, not verified sales data, so treat the demand as directional:
- https://blog.snapmaker.com/blog/most-popular-3d-printed-items/
- https://hyper3d.ai/blog/best-selling-3d-printed-items

## Model
- 7 hexagonal cups: 1 centre + 6 around it, heights 45–85 mm.
- Footprint about 115 × 111 mm. Max height 85 mm.
- Cell inner width 35.2 mm flat-to-flat. Fits pens, brushes, scissors, makeup brushes and a phone or small tablet.
- Each cup is a separate part with its own colour. Only 4 colours are used, one per U1 toolhead:
  - `#264653` charcoal, centre
  - `#2a9d8f` teal, rings 1 and 4
  - `#e76f51` coral, rings 2 and 5
  - `#e9c46a` sand, rings 3 and 6
- Neighbouring cups touch at flat faces (3.2 mm double wall). Print them as one plate.

## Snapmaker U1 optimisation (0.4 mm nozzle)
- Walls are 1.6 mm = exactly 4 × 0.4 mm perimeters. Floor is 2.0 mm = 10 layers at 0.2 mm.
- All walls are vertical and the base is flat, so no supports or brim are needed.
- Fits the 270 × 270 × 270 mm bed with a wide margin.
- Slicer: Snapmaker Orca, 0.4 mm nozzle, 0.20 mm layer height, 4 walls, top and bottom layers ≥ 5, infill is irrelevant (walls are solid).
- Material: PLA. Load the 4 colours into the 4 toolheads and map each part colour in the slicer.
- Estimated filament: about 130 g.

## Files
- `honeycomb-organizer.3mf`: print file (mm, per-part colours)
- `honeycomb-organizer.kerf.json`: editable Kerf CAD source
- `preview.png`: render

## Etsy draft (NOT published; needs your approval)
Title: Honeycomb Desk Organizer, Multicolor Hexagon Pen Holder, Home Office Gift
Tags: desk organizer, pen holder, honeycomb, home office gift, hexagon organizer, desk decor, 3d printed, office gift, makeup brush holder, geometric
