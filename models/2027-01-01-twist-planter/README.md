# Twist Planter + Drip Saucer (2027-01-01)

Original design, modelled in Kerf CAD. It copies no real product, brand, character or licensed item.
Exported as **3MF** (millimetres, two separate objects, already laid out side by side on the plate).

## Why this design
Desk-size planters with faceted/twisted geometry and fidget/articulated prints were the categories
most often named as strong sellers in the guides I found (see "Trend evidence" below).
The design needs no supports, prints in about 1 colour and works as a gift item.

## Printer optimization (Snapmaker U1, 0.4 mm nozzle)
| Item | Value |
|---|---|
| Footprint | 180 x 92 mm (bed is 270 x 270 x 270) |
| Planter | 78 x 78 x 95 mm, 47.1 cm3 (about 58 g PLA solid-equivalent) |
| Saucer | 92 x 92 x 9 mm, 15.9 cm3 (about 20 g PLA solid-equivalent) |
| Walls | 2.0 mm (planter and saucer) = 5 perimeters at 0.4 mm line width |
| Floors | 2.0 mm = 10 layers at 0.2 mm |
| Drain hole | 8 mm diameter (well above the 0.8 mm minimum feature size) |
| Steepest overhang | about 31 degrees from vertical, so **no supports needed** |
| Bottom | flat, prints directly on the plate |

Suggested slicer settings (Snapmaker Orca / OrcaSlicer, U1 profile, 0.4 mm nozzle):
- Layer height 0.2 mm, 5 wall loops, 0% to 10% infill (walls are solid anyway), supports off.
- Material: PLA or PETG. Use a brim only if bed adhesion is marginal on the 8-sided base.
- Colour idea for the U1's 4 toolheads: planter in one colour, saucer in a contrasting colour.
  Each object is separate, so assign a filament per object.
- Select the U1 profile in the slicer rather than relying on this file for machine settings.

## Files
- `twist-planter.3mf` - print file
- `twist-planter.kerf.json` - editable Kerf source (open it in the Kerf web app)

## Draft Etsy listing (NOT published, for your review)
**Title:** Twisted Geometric Planter with Drip Saucer - Modern Desk Succulent Pot - 3D Printed

**Tags:** succulent planter, modern planter, geometric plant pot, 3d printed planter, desk plant pot,
housewarming gift, minimalist decor, plant lover gift, small plant pot, office decor

**Description draft:** Modern twisted-facet planter, 3D printed in PLA, with drainage hole and matching
saucer. About 78 mm wide and 95 mm tall. Layer lines are part of the look. Not food safe.

## Trend evidence (honest caveat)
Sources were seller and printer-vendor blogs, which conflict and give no verified Etsy sales counts:
some list planters as top Etsy sellers, an eBay-based analysis says planters sell weakly.
Check Etsy's live "best selling" pages before committing to a production run.
I could not verify any sales numbers, so I can't promise high sales.
