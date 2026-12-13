# Lattice Star Ornament — 2026-12-13

Original abstract geometric ornament (no real-world product, brand or character). Designed in Kerf CAD.

**Status: DRAFT. Nothing has been published or listed anywhere.**

## Files
| File | What |
|---|---|
| `lattice-star-ornament.3mf` | Print file (Kerf export, mm, 3 colour-tagged objects) |
| `lattice-star-ornament.kerf.json` | Editable Kerf source (open in the Kerf app) |
| `lattice-star-ornament-top.png`, `-iso.png` | Previews |

## Why this design (trend rationale, honestly stated)
A web search for current Etsy / 3D-print demand did not return verifiable December-2026 sales rankings.
It gave general 2026 signals only: seasonal decor (December spike), personalised and giftable pieces,
desk/home accessories, multicolour prints. Most "bestseller" lists were content marketing, and character/IP
items (which dominate listings) are excluded here by your rule. So this is a seasonal, giftable, multicolour
decor item. Please check Etsy search for current ornament/geometric-snowflake demand and competition
before listing. I could not confirm sales volume.
Timing: it is Dec 13, so shipping cut-offs for Christmas delivery may already be tight. Consider also
marketing it as a winter / New Year decoration, or a year-round hanging suncatcher.

## Geometry
- Size 80 x 90 mm, 3.0 mm body + 0.8 mm accent layer = 3.8 mm tall. Prints flat, **no supports**.
- Narrowest wall 1.7 mm (hex-node walls; ≈ 4 perimeters at 0.4 mm nozzle). Spokes are 3.0 mm, rim 3.6 mm, accent band 2.0 mm. Smallest hole is the 4.4 mm hanging hole.
- Body is one extruded outline (no boolean overlaps), so the mesh is watertight.
  Verified on export: 0 non-manifold edges, volumes match Kerf (body 6993.9 mm³, rim 383.5, hub 75.8).
- Est. filament ≈ 9.2 g PLA (≈ 8.7 g body + 0.6 g accent).

## Snapmaker U1 print settings (0.4 mm nozzle)
- Slicer: Snapmaker Orca, U1 machine profile, 0.4 mm nozzle, 0.20 mm layer height (Standard).
- Walls: 4 (all-wall part, infill is irrelevant; set 100 % if asked). Top/bottom shells 4-5 layers.
- Supports: off. Brim: off (large flat base).
- Colours: body = tool 1 (e.g. white/pearl PLA). Accent rim + hub = tool 2 (e.g. gold PLA).
  The accent starts at Z = 3.0 mm, so it is a clean colour change at layer 16 (0.2 mm layers). The 3MF carries
  the part colours, but **assign the filaments to the U1 tools in the slicer**; I did not set tool numbers.
- Single-colour option: print all three objects with one filament.
- I have not run the file through the Snapmaker slicer from here. Do one test print before selling.

## Draft Etsy listing (NOT published)
**Title:** Geometric Snowflake Ornament, 3D Printed Christmas Tree Decoration, Gold Accent Hanging Ornament, Winter Gift

**Tags (13):** geometric ornament, snowflake ornament, 3D printed gift, christmas tree decor, minimalist
ornament, winter decor, modern christmas, hanging suncatcher, stocking stuffer, holiday gift, gold accent
ornament, lattice ornament, secret santa gift

**Description:** A modern geometric snowflake ornament, designed and 3D printed by me in PLA. Two-colour
build with a metallic-look gold rim and centre. 80 x 90 mm, lightweight (≈ 9 g), hangs from any string,
ribbon or hook (hanging hole 4.4 mm). Choose your colours at checkout. Hand-finished, printed to order.
Not a toy; not suitable for children under 3 (small parts, decorative item).

Disclosure: tell buyers it is 3D printed (Etsy's creativity standards require describing how it is made).
