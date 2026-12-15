# Hex Desk Caddy: print notes (DRAFT, not published)

Original design: three fused hexagonal cups of different heights (90 / 70 / 50 mm) for pens, brushes, cables and small tools. It is a generic organizer and doesn't copy any real product, brand or character.

**Why this one:** home and desk organization is a consistently selling Etsy category for 3D print sellers, and Etsy now restricts reselling prints of third-party STLs, which favors original designs. These are vendor-blog sources, so treat the trend as directional, not measured December sales data. Double-check by searching Etsy for "desk organizer" sorted by Best Selling before you list.

## Printer: Snapmaker U1, 0.4 mm nozzle
| Setting | Value | Why |
|---|---|---|
| Footprint / height | 92.8 x 94.0 x 90 mm | Fits the U1 build volume easily |
| Orientation | As exported, flat on the bed | No supports needed (all walls vertical, flat floor) |
| Layer height | 0.20 mm | Standard 0.4 mm nozzle quality/speed balance |
| Walls | 4 loops (about 1.6 mm) | Wall thickness is 1.6 mm, so there is no thin-wall gap fill |
| Bottom layers | 12 (2.4 mm floor) | Floor thickness is 2.4 mm, a multiple of 0.2 mm |
| Top layers | n/a | Open-top cups; the top edge is a plain 1.6 mm wall |
| Infill | 10-15% | Mostly walls; the floor is solid |
| Supports | Off | |
| Brim | Optional, 3-5 mm | Tall and narrow, so it helps adhesion |
| Seam | Aligned or back | Hides the seam on a vertical corner |
| Material | PLA or PETG | Part colour in file is teal (#2f7f79); recolor per toolhead as you like |

Weight is about 72 g of PLA at 100% density. Real weight will be lower with sparse infill, so check the slicer estimate.

## Files
- `hex-desk-caddy.3mf` is the print file, exported from Kerf in mm.
- `hex-desk-caddy.kerf.json` is the editable parametric source. Open it in Kerf with Open.
- `preview.png` is a render for listing photos or review.

## Before selling (needs you)
- Print one test piece and photograph it. Kerf renders are not good listing photos.
- Nothing has been published or listed. Publishing is your call.
