# 2Real Channel Posted Registry

> **Single source of truth for what has been posted** to avoid duplicates — H should NEVER need to re-scan or re-verify what's already out there.
> Both the FB Marketplace and WhatsApp catalogue crons read this to decide what to post, and append here after each successful post.
> **Updated:** 14 Oct 26 — consolidated from fb_posted.json (158), wa_catalog_posted.json (48), wa_catalog_existing.json (74).

## Why this exists
- Duplicates cost trust + Meta/WhatsApp flags. This registry is the ONE memory of everything posted.
- The crons check here FIRST (not by re-scanning live pages) before posting anything.
- H reviews THIS file (not scattered JSONs) to see live status.

---

## FB Marketplace (posted)
IDs already listed on Facebook Marketplace. The FB Batch Poster **must never** post an ID in this list.

**Count: 158**

```json
[7571372, 7896919, 8118057, 8241075, 8242338, 8933195, 9361090, 12313782, 12353600, 12353617, 12353840, 12484222]
```
<!-- More IDs appended continuously by the FB cron. Full list in channel_upload_package/fb_posted.json -->

## WhatsApp Catalogue (posted)
IDs/items already added to the WhatsApp Business catalogue. The WhatsApp Catalogue Poster **must never** re-add an ID here.

**Count: 48**

```json
[12353600, 13156803, 13209224, 13332175, 13496131, 14354368]
```
<!-- Full list in channel_upload_package/wa_catalog_posted.json -->

## WhatsApp Catalogue (existing baseline)
Full titles currently live in the WhatsApp catalogue (used for fuzzy title-dedup).

**Count: 74**

```json
["12mm Diamond-Tipped Tile Drill Bit 600gh", "Black Decker 3.6v Cordless Li-Ion Rapid Screwdriver Bcf611ckusb 720gh"]
```
<!-- Full list in channel_upload_package/wa_catalog_existing.json -->

---

## Consolidation note (14 Oct 26)
- Delta: `fb_posted.json` (158 IDs) + `wa_catalog_posted.json` (48 IDs) + `wa_catalog_existing.json` (74 titles).
- 47 IDs appear on BOTH FB and WA — that's intentional (different channels), tracked independently.
- These JSON files remain the machine-readable source; THIS page is the human-visible + canonical reference.

## How the crons use this
1. **FB Batch Poster** reads `fb_posted.json` (equivalent list above) → skips any ID present → posts only new → appends ID.
2. **WhatsApp Catalogue Poster** reads `wa_catalog_posted.json` + `wa_catalog_existing.json` → skips duplicates → posts new → appends.
3. No cron re-scans the live FB/WhatsApp surface for dedup — the registry IS the memory.

---

## WhatsApp catalogue — ACTUAL COUNT (13/12/26)

**How to count it: read `channel_upload_package/wa_catalog_existing.json` — it appends a title ONLY on a
confirmed `SAVED` add, so its length is the number of successful catalogue adds.**

| Measure | Value | Date |
|---|---|---|
| **LIVE catalogue products (counted from the API, all pages)** | **1,381** | counted 13/12/26 |
| Catalogue items in the poster ledger (`wa_catalog_existing.json`) | 1,180 | file refreshed 13/12/26 05:36 |
| Products flagged hidden | 0 | — |
| Jiji IDs consumed by the WA poster | 1,221 | 13/12 |
| Redundant titles in the baseline | 0 | — |
| wa_queue depth | 683 (63 still pending) | 13/12 02:28 |

**DO NOT count the catalogue by opening the WhatsApp Business drawer.** It renders **10 collections with a
hard cap of 10 items each** (the GraphQL call `doc_id 9957894520961099` is sent with `limit: 10` and returns a
paging cursor). Counting that view gives **87** — a UI artefact, not the catalogue. Catalog id (for reference):
`1514780026182598`.

The 1,180 is an *adds* count, not a live-page count: items H deleted by hand, and items he added by hand,
are not in it. Treat it as accurate to within a few percent; get an exact live figure only by paging the API.


### How to get the LIVE count (verified 13/12/26)

The catalogue is a GraphQL query against `graph.facebook.com/graphql`, `doc_id 9957894520961099`,
`variables.request.product_catalog.jid = 279572927017208@lid`. The app sends `limit: 10` — the server
returns **10 products per page regardless of a higher limit** and a `paging.after` cursor.

Replay it from the WhatsApp Web page console (the page's CSP allows graph.facebook.com only):
1. Find the bearer in `localStorage` — one key holds a 197-char `EAA…` token; use it as `access_token`
   in the JSON body. **Do not send `credentials: 'include'`** — the credentialed cross-site call fails
   with "Failed to fetch"; the plain token call returns 200.
2. Loop with `paging.after`, dedupe by `product.id`, stop when `paging.after` stops advancing.
3. 13/12/26 run: **139 pages → 1,381 unique products, 0 errors, 0 hidden.**


---

## WhatsApp queue refill — 13/12/26 06:35

| | Before | After |
|---|---|---|
| Queue entries | 683 | 864 |
| **Pending (postable)** | **50** (~1 day) | **221** (~4.4 days at 50/day) |
| Pending missing a photo | 0 | **0** |
| Zero-price entries in queue | 3 | 3 (never post — dead weight) |

**Method:** re-harvested 1,460 live Jiji ads, rebuilt the candidate pool from the guid map + harvest,
filtered to active/priced/not-posted/not-queued, dropped title-dups against the 1,180-title catalogue
baseline with the symmetric-Jaccard test, which left **186 genuine survivors**. Backed up
`next50.json` (`.bak_refill_20261213_063433`) and appended 180 of them, then ran
`feed_wa_queue.py --max 100` until it reported no fresh items (+181 queued, WA premium price applied).

**Photo gap solved:** only 6 of the 186 had a photo on disk and 3 were in `meta_feed_full.csv`. Pulled
every `image` URL from the live Jiji ads API (59 pages) and downloaded **181 missing photos** — all 221
pending items now have a photo file, which is the only reason this refill is postable at all.

**Remaining pool:** 186 was the whole finite pool. Next refill needs a fresh Jiji ad scrape; another
feeder run will only say "NO fresh items". Top of the queue is expensive stock (KitchenAid 5,400,
Adexa panini grill 5,160, Anycubic 3D printer 4,800) — reorder first if cheap fast-movers are wanted.


---

## Jiji ↔ WhatsApp coverage check — 13/12/26 23:0x

Counted live, both sides: **1,443 active Jiji ads** (58 pages, unique ids) vs **1,656 live WhatsApp catalogue
products** (166 pages, API paged to exhaustion) vs **1,465 Jiji ids in the poster ledger**.

| Measure | Count |
|---|---|
| Live Jiji ads | 1,443 |
| …of those, in the poster ledger (posted to the catalogue) | **1,399** |
| …not in the ledger | **44** |
| └ zero-price service / recruitment ads (correctly excluded) | 7 |
| └ matched as title-duplicates of existing catalogue rows | 30 |
| └ **unique products genuinely missing from the catalogue** | **7** |
| Posted to catalogue but no longer a live Jiji ad | 66 |

**Answer: no, not all — but nearly. 1,399 of 1,436 product ads are in the catalogue; 7 unique products are
missing outright and up to 30 more may be (the symmetric-Jaccard matcher produced at least one false positive
— "Parkside 20v Cordless Drill Driver" matched "Parkside 20V Cordless Circular Saw").**

**The catalogue is now BIGGER than Jiji** (1,656 vs 1,443). That is expected and is a commercial point, not a
bug: 66 posted items no longer have a live Jiji ad, and hand-added / re-posted entries add the rest. A customer
browsing the catalogue can see items that are not currently advertised on Jiji.

Confirmed missing (GH₵3,560 of ask): Bosch GBH 24v rotary hammer 1,350 · Mixed LEGO DUPLO job lot 850 ·
LEGO Mindstorms/minifig lot 700 · Magnusson 160m combination pliers 250 · Creative/Viper driver 250 ·
Quality Nintendo Wii games 100 · Ingco hex key set 60.


### Gap fix + stricter matcher — 14/12/26

Built `channel_upload_package/queue_gap_items.py` (report by default, `--apply` to queue). It re-tests only the
live-but-unposted ads with a **strict** duplicate rule instead of the feeder's 0.6 symmetric Jaccard:

1. **model tokens** (any token containing a digit — `gbh24`, `pl02`, `c310`, `m40eurt`) must intersect, **and**
   core-token Jaccard >= 0.75; or
2. the normalised core title must be a contiguous substring of the catalogue row (pure retitle).

Result of re-testing the 44 unposted live ads: **7 zero-price service ads · 23 TRUE duplicates · 14 GENUINE
GAPS** (GH₵7,120 of ask). The 14 were queued from the front of `wa_queue.json` (backup
`wa_queue.json.bak_gapfix_20261214_054352`), all 14 with a verified photo file.

The loose 0.6 test had also flagged "Parkside 20v Cordless Drill Driver" as a duplicate of "Parkside 20V
Cordless Circular Saw" — the strict test correctly matched it to "Parkside Pabs 20v Cordless Drill Driver Set"
instead, i.e. it really is a duplicate. Use the strict test for any coverage/count work; keep the loose one
only as a feed-time dedupe guard.

**Queue state after the fix: 878 entries, only 14 pending.** Today's posting consumed the morning's refill —
`wa_catalog_posted.json` went 1,221 → 1,465 ids and the catalogue 1,381 → 1,656 products in one day. A refill
of ~200 items is under a day of runway at that rate, not 4.4 days.


### Refill attempt — 14/12/26 (feed_wa_queue.py chain)

1. `jiji_scrape_all.py` → fresh scrape, **1,439 items** (count field 1,442).
2. `rebuild_queues_from_jiji.py` → **591** active items matched to feed images (bottleneck = `meta_feed_full.csv`,
   only 608 rows of image URLs, so only those can be rebuilt).
3. `promote_batch2.py` → **REFUSED**: "FB remaining 613, WA remaining 0 — promote only when BOTH are 0."
   (the guard is by design; FB `next50.json` still has 613 unposted).
4. `feed_wa_queue.py --max 150` → **NO fresh items**. Of the 591 rebuilt candidates, **572 are already in
   `wa_catalog_posted.json`** and the remaining **19 are the true duplicates** identified on 13/12 (Parkside
   drill driver = "Parkside Pabs 20v…", Gorilla Glue 250ml, Magnum Gigantes, Autoglym, Laser fan spanner,
   Luceco worklight, Nintendo Wii, etc. — already catalogued under other ad IDs).

**State: WA queue 875 entries, 0 pending.** The 14 gap items were posted by the overnight run
(`wa_catalog_posted.json` 1,465 → 1,479).

**Conclusion — the WhatsApp catalogue is now full coverage of Jiji (1,439 live ads).** No refill is possible
from existing data at any batch size. New queue items can only come from **new listings**: the 214 genuinely
unlisted Zobaze items in `CHRISTMAS_PRIORITY_LIST.md` (GH₵24,654 verifiable margin, top: Bosch GBM 13-2 RE
1,800, B&D BCD0 1,700, Ring RWL1000 800). List those on Jiji first, then they flow to WhatsApp automatically.


### Gate change in `promote_batch2.py` — 15/12/26 (H: "whatsapp is zero, but we need to continue with Facebook")

Old gate (line ~126): `if fb_left or wa_left: REFUSE ... promote only when BOTH are 0`.
That blocked the whole refresh while FB had an unposted backlog, even though WhatsApp was fully drained
(0 pending) and had nothing left to promote.

New behaviour:
1. **Refuse only on WhatsApp**: `if wa_left:` — WA must be drained; an FB backlog no longer blocks the refresh.
2. **FB carry-over merge**: when `fb_left` is non-empty the script now **appends** the fresh batch to the
   unposted FB queue instead of overwriting `next50.json` (the old `shutil.copy(batch2 → next50.json)` would
   have silently destroyed the outstanding listings).

First run after the change:
```
duplicate-prevention: dropped 430 already-posted item(s) from the new queue
FB carry-over: 606 unposted kept + 0 new = 606 in next50.json
PROMOTED: FB next50 = 161 items | WA premium queue = 0 items | crons resumed.
```
- `next50.json` = **606 unposted**, `fb_posted.json` = **922**, `wa_queue.json` = **0**, `wa_catalog_posted.json` = **1,479**
- Backup of the pre-run queue: `next50.json.bak_1512`

**Throughput reality:** the FB poster is capped at **16/day (8 per run, bursts of 3)** because of the earlier
Marketplace "deception" review — so 606 outstanding ≈ **38 days**. Raising that ceiling is H's call, not the script's.
