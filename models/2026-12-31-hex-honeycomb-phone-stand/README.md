# Hex Honeycomb Phone Stand (2026-12-31)

Original design, not based on any real product, brand or character. Modeled in Kerf CAD.

## Files
- `hex-honeycomb-phone-stand.3mf`: print file, millimeters, already oriented for printing.
- `hex-honeycomb-phone-stand.kerf.json`: editable Kerf source.
- `preview-*.png`: renders.

## Design
- Size: 99.8 × 106 × 60 mm. This fits the Snapmaker U1 bed with a lot of room (about 270 mm per axis, check your machine).
- Phone slot: 13 mm wide at the floor, backrest at 72° from horizontal. It fits phones and small tablets in slim cases.
- 16 mm cable notch in the front lip for a charging cable.
- 20 through-cut honeycomb cells, 6 mm circumradius, 2.4 mm walls. Cell walls are 6 × 0.4 mm lines, so there are no gap-fill artifacts.
- Outer walls are at least 3.2 mm (8 lines). The base is 6 mm thick. The vertical edges have a 1.2 mm chamfer.
- 0.4 mm × 45° chamfer on the bed face to offset elephant foot.

## Print settings (Snapmaker U1, 0.4 mm nozzle)
- Print as exported, profile face down on the bed. **No supports and no brim needed.** Every wall is vertical, and the only sloped faces are the 45° first-layer chamfer.
- Layer height 0.20 mm (0.16 mm gives a nicer finish).
- 4 walls (1.6 mm), 5 top and 5 bottom layers, 15–20% gyroid infill.
- PLA or PETG. Use your own filament profile for temperatures.
- Single color. For multicolor on the U1, split into parts in the slicer.
- Estimate: about 100–130 g of filament with these settings. This is an estimate, not a slicer result, so slice it to get real time and weight.

## Mesh check (3MF)
Single object, unit = millimeter, watertight (0 open edges), volume 208,693 mm³ (matches Kerf), Z range exactly 0–60 mm.

## Draft Etsy listing (NOT published)
Title: Honeycomb Phone Stand with Cable Slot, Geometric Desk Phone Holder, 3D Printed
Tags: phone stand, desk organizer, geometric decor, honeycomb, home office, cable management, 3d printed, gift for him, tablet stand, minimalist desk
