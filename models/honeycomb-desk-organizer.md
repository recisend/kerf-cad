# Honeycomb Desk Organizer (2027-01-01)

Original design: three fused hexagonal cups of different heights (90 / 70 / 56 mm).
Generic geometry, no real-world item, brand or character.

Files
- `honeycomb-desk-organizer.3mf` - print file (millimetres, one closed mesh)
- `honeycomb-desk-organizer.kerf.json` - editable Kerf source (open with the web app's Open button)
- `honeycomb-desk-organizer.png` - preview render

## Snapmaker U1 / 0.4 mm nozzle design choices
| Rule | Value used |
|---|---|
| Footprint | 82.4 x 83.5 mm (bed is 270 x 270) |
| Height | 90 mm (U1 max 270) |
| Walls | 1.6 mm = 4 x 0.4 mm lines, so no gap-fill or thin-wall artefacts |
| Floor | 1.6 mm = 8 layers at 0.2 mm |
| Heights | 90 / 70 / 56 mm, all multiples of 0.2 mm |
| Overhangs | None. All walls vertical, flat base, no supports needed |
| First layer | 0.4 mm chamfer on the bottom edge to offset elephant's foot |
| Material | about 47.6 cm3, about 59 g PLA |

## Suggested slicer settings (Snapmaker Orca, my suggestions, not official presets)
- Nozzle 0.4 mm. It must match the value set on the printer touchscreen, or the job will not start.
- Layer height 0.2 mm, 4 walls, Arachne wall generator, 0 to 10 % infill (it is essentially all walls).
- No supports. Brim optional. Orientation: as exported, flat on the bed.
- Rough print time is my estimate, not a slicer result: about 5 to 7 hours. Slice it to confirm.
- The U1 has 4 toolheads. You could colour each cup differently by painting the model in the slicer.

## Etsy listing draft (NOT published)
Title idea: Honeycomb Desk Organizer - Hexagon Pen Holder - Modern Geometric Desk Decor - 3D Printed
Why this category: desk organizers, cable/pen holders and geometric home decor appear repeatedly in 2026
"what sells on Etsy" guides. Those guides are mostly SEO blog posts, so treat them as soft signals and
check Etsy's own search and bestseller pages before committing to stock.
Variant ideas: colours, a 2-cell / 5-cell size, a custom-name base plate.
