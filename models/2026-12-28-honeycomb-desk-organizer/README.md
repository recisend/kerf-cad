# Honeycomb Desk Organizer (7 cells) — 2026-12-28

Original design (generic hexagon geometry, no real-world product, brand or character). Built in Kerf CAD via the MCP server.

## Why this product
Desk/home organizers and display pieces are a consistently strong, low-IP-risk category for 3D-print sellers on Etsy. Sources found by search were seller-guide blogs, not official Etsy data, so treat trend strength as indicative, not proven. Verify with Etsy search-volume or sold-listing research before listing.

## Files
- `honeycomb-desk-organizer.3mf` — print file (millimetres, single part, colour `#e8c170`)
- `honeycomb-desk-organizer.kerf.json` — editable parametric source (open in Kerf; `#wall`, `#flats` variables)
- `preview.png` — render

## Geometry
- Footprint 116.8 × 112.7 mm, tallest cell 90 mm (cells at 90 / 75 / 60 mm)
- Cell across-flats 40 mm, shared wall **1.6 mm** (4 perimeters at 0.4 mm), floor **2.0 mm**
- Volume 93.7 cm³ (about 116 g PLA solid-equivalent; real usage lower with sparse infill)
- Flat base, vertical walls: **no supports, no overhangs**
- Fits the Snapmaker U1 build volume (270 × 270 × 270 mm) with large margin

## Recommended slicer settings (Snapmaker U1, 0.4 mm nozzle)
- Layer height 0.2 mm (all Z dimensions are multiples of 0.2)
- Walls 4 (1.6 mm), top/bottom layers 5 / 10 (floor is exactly 10 layers)
- Infill 10–15 % (walls are mostly perimeters), supports off, brim off
- PLA, flat side down. Optional: use the other U1 toolheads for a second colour via a colour change at a chosen layer.

## Not done / needs the owner
- Not listed or published anywhere. Etsy listing is left for owner approval.
- Not test-printed. Slice and print one sample before selling.
- The model has not been checked by a slicer here (no Snapmaker Orca available in this environment).
- An attempted 0.6 mm bottom chamfer (elephant-foot relief) had no effect in the kernel and was removed. Enable "elephant foot compensation" in the slicer instead.
