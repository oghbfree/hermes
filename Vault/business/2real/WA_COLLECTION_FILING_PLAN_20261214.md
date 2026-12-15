# WhatsApp catalogue — filing items into collections
**Assessed:** 14/12/26 · Live catalogue measured at **1,662 products** (paged the catalogue API to exhaustion)

## Is it possible? Yes — but only one item at a time from WhatsApp Web

| Route | Verdict |
|---|---|
| **Add-item form** (when posting) | ❌ No collection field — Name / Description / Link / Item code / Country only (verified 31/10/26) |
| **Catalogue item → ⋯ menu → "Add to collection"** | ✅ **This is the working path.** Post-hoc, per item, in WhatsApp Web. Documented as verified 31/10/26 in the poster job and it is what the poster already attempts after each post |
| **Meta Commerce Manager product sets** | ⚠️ Unverified mapping to WhatsApp collections; Commerce Manager has been unreliable here (redirects/IPC timeouts). Not the primary route |
| **WhatsApp Business app on phone** | ✅ Same per-item filing, but unusable at 1,662 items |

**There is no bulk "assign all" control.** 1,662 items, one at a time.

## How well do the existing rules classify?

Ran all 18 collection rules over every live product name:

| | Count | Share |
|---|---|---|
| Classified cleanly by the current keyword rules | **1,020** | 61% |
| …after adding ~30 more patterns (games/consoles, security lights, padlocks, cutting/polishing accessories, Apple/chargers, sports, kitchen) | **1,188** | **71%** |
| Still unclassified — the long tail | **474** | 29% |

The tail is genuine variety, not failure: *Gaggenau industrial deep fryer, antique Chinese chess set, dog training lead, teardrop banner poles, christening keepsake frame, grout rake, sump plug key set, rechargeable AA batteries*.

Distribution of the 1,188: Hand Tools 244 · Electronics & Audio 177 · Power Tools 153 · Home & Furniture 127 · Floodlights 63 · Gorilla Glue 62 · Kids & Baby 49 · Master Lock 43 · LEGO 43 · Paint/Consumables 40 · Stanley Knife 37 · Garden 35 · Staples/Nail 31 · Office 28 · Sports 23 · Magnum 17 · Glue Guns 13 · Car Inverters 3.

## What it actually costs

- ~8–10s per item including verify → **1,188 items ≈ 3–3.5 hours** of paced UI automation.
- Must be paced (a few seconds between items) — it is UI automation on the WhatsApp Business account that already carries ~1,600 catalogue items; blasting it risks a rate limit or a WhatsApp warning banner.
- Must be **resumable**: every confirmed filing logged to a file so a crash or a WhatsApp hiccup never means starting again.

## Recommended plan

1. **Freeze the classification**: dump the product name → collection map to `wa_collection_plan.json` from the live catalogue (1,188 hits + 474 leftovers).
2. **Decide the leftovers**: either route all 474 into a new **"Other Stock"** collection (nothing is left loose), or leave them uncollected for a manual pass later.
3. **Build `wa_file_collections.py`** modelled on `wa_cdp_run.py`: reads the plan, skips anything already filed, paces at ~6s/item, logs `filed` / `failed` per item, honours a `--limit` so it can run in batches of 150.
4. **Dry run on 5 items first** and verify in the drawer that the collection actually took, before committing to the full run.
5. Run in batches (150/run) over a few sessions; never during a posting run.

## Caveats, stated plainly
- The business **manage** view caps how many items it renders per collection (10 per collection observed 13/12) — filing 244 items into Hand Tools will not make the manage drawer show 244. Whether a *customer* sees the full collection is not something I have verified; do not promise H's customers a tidy 244-item collection until one is checked from the buyer side.
- Filing changes placement, not price or stock — no price-guard exposure.
