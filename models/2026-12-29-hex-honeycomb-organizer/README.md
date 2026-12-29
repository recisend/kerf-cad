# Hex Honeycomb Desk Organizer — 2026-12-29

Original design (abstract honeycomb geometry; not based on any real product, brand, character or licensed item).
Seven hexagonal cells at three heights (76 / 64 / 52 mm) for pens, brushes, tools, cables.

**Files**
- `hex-honeycomb-desk-organizer.3mf` — print file (mm, one watertight object, PLA colour `#e8a33d`)
- `hex-honeycomb-desk-organizer.kerf.json` — editable Kerf CAD source (open in the Kerf web app)
- `preview-iso.png`, `preview-top.png` — renders
- `etsy-listing-draft.md` — DRAFT only. **Nothing has been published.**

## Snapmaker U1 / 0.4 mm nozzle design rules applied
| Rule | Value |
|---|---|
| Build volume | 270 x 270 x 270 mm → model is 108.6 x 104.8 x 76 mm (fits easily; ~4 per plate possible) |
| Outer wall | 1.6 mm (4 x 0.4 mm lines) |
| Shared wall between cells | 1.7 mm |
| Floor | 2.0 mm (10 layers @ 0.2 mm) |
| All heights | multiples of 0.2 mm (76 / 64 / 52 / 2) |
| Orientation | flat bottom on the bed, vertical walls, zero overhangs → **no supports** |
| Volume / mass | 76.6 cm³ / ~95 g PLA (solid-wall estimate, before slicer infill) |

Mesh check on the exported 3MF: 836 triangles, 0 unpaired/non-manifold edges, signed volume 76,594 mm³, units = millimetre.

## Suggested slicer settings (Snapmaker Orca, U1)
- Nozzle 0.4 mm (must match the printer's synced nozzle or the job will not start), layer 0.2 mm
- Walls: 4 loops, Arachne wall generator, top layers 4, bottom layers 4, infill 10–15 % gyroid (cells are nearly all walls)
- Brim: optional (small contact footprint is large; not needed unless the bed is poorly adhered)
- Single colour is fine. For multicolour on the U1, paint the rim/ cells by height in the slicer.

## Not done / limitations
- No bottom-edge chamfer (elephant-foot compensation): the Kerf chamfer silently did nothing on this body, so it was removed rather than shipped as a no-op. Use the slicer's elephant-foot compensation (0.1–0.15 mm).
- I did not slice or test-print the file. The geometry and mesh checks are done, but print-test one before listing.
- "Trending" is based on third-party seller blogs (see listing draft), not Etsy's own sales data.
