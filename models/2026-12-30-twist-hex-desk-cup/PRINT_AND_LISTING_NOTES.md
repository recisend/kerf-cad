# Twist Hex Desk Cup (2026-12-30)

Original design, not based on any real product, brand or character.
A hexagonal desk cup / pen holder / small planter with a 45 degree twist from base to rim.

Files
- `twist-hex-desk-cup.3mf`: print file (millimetres, one watertight part)
- `twist-hex-desk-cup.kerf.json`: editable Kerf source (open in the Kerf web app)
- `preview.png`: render

Size: 81 x 81 x 90 mm. About 40.3 cm3, about 50 g of PLA solid-equivalent before infill savings.

## Snapmaker U1 / 0.4 mm nozzle design rules used
- Wall is 1.6 mm, which is exactly 4 perimeters of 0.4 mm lines, so there is no gap-fill and no thin-wall artifacts.
- Floor is 2.4 mm, which is 12 layers at 0.2 mm (or 8 at 0.3 mm).
- Flat 81 mm base sits directly on the plate and the twist is gentle (about 19 degrees from vertical at the worst point), so it prints with no supports.
- Rim is a flat 1.6 mm ledge.
- The part fits easily inside the 270 x 270 x 270 mm build volume, and several fit on one plate for batch production.
- Not done: a 0.6 mm bottom chamfer. The kernel could not chamfer the curved wall. Turn on the slicer's elephant-foot compensation (about 0.1 to 0.15 mm) instead.

## Suggested slicer settings (Snapmaker Orca, U1 profile, 0.4 nozzle)
- Layer height 0.2 mm, or 0.16 mm for a smoother twist
- Walls: 4 loops. Top 5 and bottom 5 layers. Infill 10 to 15 % gyroid (it is a container, so this barely matters).
- Supports: off. Brim: off (the base is wide). Seam: aligned or rear.
- Ironing: optional on the rim.
- Colour idea: use the 4 toolheads for a gradient or two-tone band by layer height (for example teal to white at Z 45 mm).
- Material: PLA or PETG. Add a drip tray or put a pot liner inside for live plants (the cup is not waterproof-tested).

## Why this design (trend research, limited confidence)
Search results for Etsy and 3D-print guides show steady demand for desk organizers, planters, and gift or decor items. Several guides also call out personalised desk accessories. The strongest-selling 3D-print listings are mostly licensed characters. That is not allowed here, so this design stays on generic geometric decor.
The sources are marketing guides rather than measured Etsy sales, so treat the trend signal as directional. I could not find December 2026 Etsy sales figures.

## Draft Etsy listing (NOT published, for your review)
Title: Twisted Hexagon Pen Holder, Modern Geometric Desk Organizer, 3D Printed Planter Pot, Home Office Decor Gift
Tags: desk organizer, pen holder, geometric planter, 3d printed, office decor, desk accessories, succulent pot, teacher gift, makeup brush holder, modern decor
Price idea: 14 to 22 USD (Etsy desk organizers are visibly priced roughly 15 to 55 USD). Check the competition before you set it.
