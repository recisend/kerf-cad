# Articulated Wiggle Chain (print-in-place) — 2026-12-01

Original design (no real-world product, brand or character). 10 interlocking links, alternating hinge axes
so the chain bends in two directions. Prints assembled, no supports, no assembly.

## Why this one
Web research (blog/vendor guides, not verified Etsy sales data): print-in-place articulated fidgets are the most
consistently cited strong Etsy category for 3D prints. Etsy (since June 2025) requires the seller to have designed
the item, so this is an original design. Treat "trending" as directional, not guaranteed.

## Files
- `wiggle-chain.3mf` — export (mm, 10 parts, one colour per link, 4-colour cycle for the 4 toolheads)
- `wiggle-chain.kerf.json` — editable Kerf CAD source
- `preview.png` — render
- `LISTING-DRAFT.md` — Etsy listing text draft (NOT published)

## Geometry
- Chain 246 x 12 x 10 mm (links are 10 mm tall), 10 links, ~24.5 g PLA total (solid). Fits 270 x 270 mm bed.
- Hinge clearance: 0.30 mm per side (measured in Kerf between all adjacent links), pin 3.6 mm, hole 4.2 mm.
- Min wall/plate: 2.7 mm (ears), 4.0 mm (tongue). Both >= 3 perimeters at 0.4 mm.
- Octagonal bead with flat sides: lies flat on the bed, no overhang beyond the 0.3 mm gaps (short <5 mm bridges).

## Snapmaker U1 settings (0.4 mm nozzle)
- Print flat, as exported (z = 0 is the bed). Chain is 246 mm long: place along the X or Y axis, or diagonally.
- Layer height 0.16 mm (0.20 mm works). Line width 0.42-0.45 mm.
- Walls 3 (1.2+ mm), top/bottom 4 layers, infill 15% gyroid (or 100% for fidget durability).
- No supports, no brim needed (add 3 mm brim if bed adhesion is marginal). Do NOT use "slicing gap closing"
  or elephant-foot compensation larger than 0.1 mm — it can fuse the 0.3 mm gaps.
- Speed: outer wall <= 60 mm/s, bridges 30 mm/s, fan 100% for bridges. PLA ~ 210 C nozzle / 60 C bed.
- Colours: the 3MF carries 4 colours (coral, amber, teal, violet). Assign them to the 4 U1 toolheads
  in the slicer. For single-colour prints, merge to one filament.
- First test with a 3-link slice if the gaps fuse; open gaps with a 0.35 mm clearance by editing the
  `.kerf.json` (hole dia 4.2 -> 4.4).

## Not verified
Kerf's 3MF has geometry + part colours only; there is no Snapmaker/Orca profile embedded, so the settings above
must be applied in the slicer. I could not test-print or slice here; clearance is verified numerically only.
