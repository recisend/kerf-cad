# Honeycomb Desk Organizer (2026-11-30)

Original design (no real-world product, brand or character). Three interlocking hex cells
(90 / 70 / 50 mm tall) for pens, brushes, scissors/notes. Gift-friendly, ships flat-packed
in one piece, no supports, no assembly.

Etsy research basis (vendor blogs, not Etsy sales data): home/desk organization, personalised
gifts and phone stands are the recurring best-selling 3D-print categories; Etsy requires
original designs for 3D-printed items.

## Files
- `honeycomb-desk-organizer.3mf` — print file (mm, 1 part, sits flat on Z=0)
- `honeycomb-desk-organizer.kerf.json` — editable Kerf source
- `preview-iso.png`, `preview-top.png` — listing/preview renders (Kerf shaded view, not photos)

## Fit for Snapmaker U1 (0.4 mm nozzle, 270 x 270 x 270 mm bed)
- Size 102 x 103 x 90 mm — fits with large margin; room to print 2 per plate.
- Walls 2.0 mm (5 perimeters @ 0.4), floor 1.6 mm (8 layers @ 0.2), 0.8 mm bottom chamfer
  to avoid elephant-foot. Shared wall between cells ~2.04 mm.
- Zero overhangs; vertical walls only. No supports needed.

## Suggested slicer settings (Snapmaker Orca, 0.4 nozzle, PLA)
- Layer height 0.2 mm, 3 walls (4 for sturdier feel), 4 top / 5 bottom layers
- Infill 10-15% (it is almost all walls), no supports, brim not needed
- Estimated PLA mass ~90 g solid-volume upper bound (actual usage lower with infill)
- Orientation: as exported (flat bottom down)

## Not done (needs the owner)
- Not published anywhere. Listing title/tags/photos/pricing left for the owner to approve.
- Not slice-tested: no slicer in this environment; verify the plate in Snapmaker Orca.
