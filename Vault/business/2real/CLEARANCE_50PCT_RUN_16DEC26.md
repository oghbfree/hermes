# 50% clearance on soft/wet consumables — run record (final)
**Run:** 16 December 2026 · Jiji (2 REAL ENTERPRISES) · one ad at a time through the seller edit form
**Second pass:** added 6 missed items, resolved the photo exceptions, and re-scanned the whole live catalogue

## Result
- **49 listings cut by 50%**, each verified on the public listing page
- Retail value **GH₵9,575 → GH₵4,790**
- 2 more discounted to **GH₵20** (Jiji's practical floor) — a 20% cut, not 50%
- **1 listing blocked**: Ingco Acetic Silicone Sealant Black 225ml (ad 9471457) — the ad has fewer than
  2 photos, Jiji refuses to save any edit until a second photo is added. The form says
  *"Add at least 2 photos. First picture is the title picture."*

## Second-pass additions (6)
| Item | Was | Now |
|---|---|---|
| Loctite Threadlocker Normal (Medium Strength) | 150 | 75 |
| Resin Tint Neon 6 Colours | 200 | 100 |
| Roundup Weed Control Super Concentrate 280ml | 250 | 125 |
| CarPlan Flat Mate Puncture Repair 500ml | 130 | 65 |
| CarPlan Flat Mate Puncture Repair 300ml | 80 | 40 |
| Rubbing Compound Spray | 75 | 40 |

## The photo rule — what it actually does
The "Add at least 2 photos" warning appears on several ads and does **not** block saving by itself
(CarPlan ×2 and the two 25 GH₵ items all saved with the warning showing). The Ingco ad is the genuine
blocker: after clicking Post ad the page stays on the edit form, no save, no error text. So the rule is:
**a one-photo ad will usually still save, but that one ad will not.** Its photo won't accept scripted upload
either — Jiji's uploader (.b-create-ad-card__photos-section) ignores programmatic file assignment, so a human
must attach the second photo in the app.

## Catalogue re-scan (all 1,431 live ads)
Searched titles and descriptions for every wet/soft consumable term — glue, adhesive, sealant, silicone, epoxy,
resin, hardener, paint, primer, varnish, lacquer, thinner, solvent, filler, putty, spray, wax, polish, compound,
oil, fluid, lubricant, degreaser, insecticide, pesticide, weed, bleach, detergent, cleaner, sanitiser, coolant,
threadlock — with tool words excluded (gun, pen, brush, roller, sprayer, remover, blade, saw, drill, charger,
battery, kit, tool).

**No further soft/wet consumables remain in the live catalogue.** What is left matching those words is tape
(Frogtape, Gorilla tapes, Dantinox, drywall joint tape), a lock, a boomerang, a pressure-cooker sealing ring and
a grout blade — none of which are wet/expiring stock. If items are still missing, they are ads whose titles
don't describe the product, or ads outside the 1,431-row scrape (live count drifts to 1,442).

## Method notes for reuse
- No bulk edit exists. ~15s per ad.
- Set `input[name=price]` with the native value setter + input/change events, click **Post ad**.
- **Always verify on the public page** — the success banner lies.
- Minimum price the platform accepts: **20 GH₵** (12 and 15 are silently rejected).
- Programmatic photo upload does not work on the ad edit form; one-photo ads need a human.
