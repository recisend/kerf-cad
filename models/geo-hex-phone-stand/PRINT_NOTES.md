# Geo-Hex Phone & Tablet Stand — 2026-12-09

Original generic design (no brands, logos or real-world product shapes).
Honeycomb backrest, 70° viewing angle, cable pass-through notch.

## Why this design
Third-party Etsy guides (Dec 2026) consistently rank phone stands/holders and
desk accessories among top-selling 3D prints. Honeycomb/geometric styling is
the popular look. No verified Etsy sales ranking exists, so check live Etsy
search/best-seller pages before listing.

## Files
- `geo-hex-phone-stand.3mf` — mesh, millimetres, Z-up, sits flat on Z=0
- `geo-hex-phone-stand.kerf.json` — editable Kerf source
- `preview-iso.png` — render

## Dimensions
84 x 90 x 80 mm (fits Snapmaker U1 270 x 270 x 270 mm). Volume ~100 cm3.
Phone slot ~13.8 mm wide (fits phones with cases up to ~12 mm thick).

## Snapmaker U1 / 0.4 mm nozzle design choices
- Print as-is, base on the plate. No supports needed (max overhang ~20° from vertical; hex tops are pointed).
- Honeycomb ribs 3 mm (7+ perimeters at 0.42 mm), base/lip 8 mm, back 8 mm — all multiples of the 0.4 mm line width, no thin walls.
- Hex openings are horizontal through the slanted wall, so they print without bridging problems.

## Suggested slicer settings (Snapmaker Orca, U1 0.4 mm profile)
These are suggestions, not embedded in the 3MF (Kerf exports geometry only).
- Layer height 0.2 mm, 3 walls, 15–20% gyroid/grid infill, 4 top/bottom layers
- PLA (or PETG for a sturdier stand), no supports, brim optional
- Multicolor: this is a single part; to use the U1's 4 toolheads, colour the lip/base in the slicer
- Est. print time ~3–4 h (estimate; verify in slicer)

## Status
Not published. Listing on Etsy requires your approval.
