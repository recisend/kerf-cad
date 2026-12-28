# Minimal Phone Stand (2026-12-28)

Original design, not based on any real product, brand, character or licensed item.
Status: **DRAFT - not published anywhere.** Needs the owner's approval before any Etsy listing.

## Why this product
Generic phone/tablet stands rank first or near-first in several 2026 "best selling 3D prints" roundups
(vendor blogs, so treat as directional, not verified Etsy sales data). It is original, needs no supports,
prints fast, and ships flat-ish. Brand-tied trends (tumbler accessories, named characters) were skipped on purpose.

## Files
- `minimal-phone-stand.3mf` - print file (millimetres, single part)
- `minimal-phone-stand.kerf.json` - editable Kerf CAD source
- `preview.png` - render

## Geometry
- 98.9 x 76 x 84 mm, about 213 cm3 solid envelope before infill (fits any 220+ mm bed; check U1 bed in slicer)
- Groove 12 mm wide for phones with cases, back rest about 68 degrees, 2 mm edge fillets
- Cable slot 10 mm wide through the base under the groove, for a charging plug
- Triangular window saves material; all overhangs are 45 degrees or steeper, so no supports

## Snapmaker U1 print setup (0.4 mm nozzle)
The 3MF carries geometry only (Kerf does not embed slicer profiles). In Snapmaker Orca pick the
Snapmaker U1 profile with the 0.4 mm nozzle, and make sure the nozzle size on the printer touchscreen is also 0.4 mm
(a mismatch blocks the job).
- Orientation: as exported, flat on the base (Z=0), no supports, no rotation
- Layer height 0.20 mm, first layer 0.20 mm
- Walls: 3 (1.2 mm; Arachne), top/bottom 4-5 layers
- Infill: 15% gyroid or cubic
- Material: PLA or PETG; textured PEI plate
- Brim not needed (large flat base); add a 3-5 mm brim only if corners lift
- Est. filament: roughly 45-60 g depending on infill (estimate, confirm in slicer)

## Listing draft (do not post without approval)
Title: Minimal Phone Stand with Cable Slot - Desk Phone Holder, Charging Dock Stand, 3D Printed
Tags: phone stand, desk phone holder, charging stand, desk accessories, minimalist desk, office gift, nightstand organizer, modern desk decor, gift for him, gift for her, 3d printed
Notes to verify before listing: Etsy's current 3D-printed item disclosure rules, pricing vs. filament + machine time,
and test-fit with 2-3 phone sizes (cased and uncased) on a real print.
