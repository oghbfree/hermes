# Jiji Weekly Performance Log — 2Real Enterprises

## 2026-10-03 (Sat) — Weekly Harvest + Review

**Harvest status:** 🔴 PER-LISTING HARVEST BLOCKED. `jiji_ads_harvest.py` could not run this week —
no browser tooling exists in the scheduled cron session (`browser_exec`/`goto_url`/`js` primitives
absent), and live Jiji capture historically requires a human to approve Chrome remote-debugging /
be logged in as **Two Real Enterprises**. H must run the harvest once interactively to refresh
`jiji_ads_performance.json`.

**Per-listing snapshot on disk is STALE:** scraped 2026-09-01 (1,078 ads) — 32 days old at review.
Totals from that snapshot (context only, NOT current): 241,628 impressions · 33,167 visitors ·
1,247 chats · 150 reverse-flow flags (visits≥20, 0 chats) · 485 ads with ≥1 chat.

**Current account picture — source:** fresh account-overview capture in `jiji_daily_history.json`
(2026-10-03 06:34).

| Metric | 25 Sep | 02 Oct | 03 Oct | WoW Δ |
|--------|--------|--------|--------|------|
| Active listings | 1,140 | 1,266 | **1,272** | **+132** |
| Followers | 332 | 335 | **335** | **+3** |
| Clients | 36 | 36 | **37** | **+1** |
| Declined ads | 1 | 8 | **5** | (spike → +4 to fix) |
| Reviewing | 10 | 0 | 3 | — |
| TOP+ credits | expired 19/09 | — | **renewed → 16/12/26** | ✅ renewed |
| WhatsApp ads | expired 3/09 | active→17/10 | **active→17/10** | ✅ renewed |
| Balance (GHS) | 0 | 0 | **0** | 🔴 persistent |

**Top movers (live, 03 Oct):** Ring 8A Charger (346 imp / 0 chats) · Halfords Chain Lock (251 vis /
2 chats) · Gillette Labs Razor (169 imp / 1 chat).

**Top reverse-flow / fix targets:**
1. **Ring 8A Smart Battery Charger (RSC808)** — 346 imp, 29 visitors, **0 chats** → STRONG flag (≥20 vis, 0 chats). Rename + photo-tweak + price check.
2. **INGCO Tile Cutter 1100mm** — 147 imp, 12 vis, 0 chats (below 20-vis threshold but high reach / no conversion — rework).
3. **5 declined ads** pending resubmission.

**Recommended actions (passed to ops):**
- H run the Jiji harvest once interactively so per-listing data is fresh for next Saturday.
- Rework Ring 8A charger title/photo/price; reply to Halfords Chain Lock (2 chats) + Gillette (1 chat).
- Fix & resubmit 5 declined ads; use 10 available ad discounts.
- Recharge GH¢0 balance to unlock TOP+/pro tools.
## 2026-10-10 (Sat) — Weekly Harvest + Review

**Harvest status:** 🔴 PER-LISTING HARVEST BLOCKED (unchanged since 2026-09-01). `jiji_ads_harvest.py`
(stale on disk, scraped 2026-09-01, 1,078 ads) requires live browser primitives
(`browser_exec`/`goto_url`/`js`) that are NOT present in the unattended cron session — confirmed
via tool catalog this run. H must run the harvest once interactively (logged in as **Two Real
Enterprises**) to refresh per-listing impressions/visitors/chats. Per-listing snapshot is now **39 days old**.

**Current account picture — WoW deltas (source: fresh `jiji_daily_history.json`, latest 2026-10-09):**

| Metric | 03 Oct | 09 Oct | WoW Δ |
|--------|--------|--------|-------|
| Active listings | 1,272 | **1,278** | **+6** |
| Followers | 335 | **336** | **+1** |
| Clients | 37 | **38** | **+1** |
| Declined ads | 5 | **9** | **+4 (spike → fix)** |
| Reviewing | 3 | **1** | −2 |
| Closed | 115 | 115 | 0 |
| TOP+ credits | 500/500 → 16/12/26 | **16/12/26** | ✅ renewed |
| WhatsApp ads | active → 17/10 | **17 Oct 2026** | ✅ renewed |
| Balance (GHS) | 0 | **0** | 🔴 persistent |

**Top movers (09 Oct):** Ring 8A Battery Charger (339 imp / 29 vis / **0 chats**) · INGCO Tile Cutter
(169 imp / 12 vis / **0 chats**) · Gillette Labs Razor (167 imp / 27 vis / 1 chat) · BugClear Ultra 2
(113 imp / 9 vis / 0 chats) · Westland Resolva (106 imp / 7 vis / 0 chats).

**Reverse-flow flags (visits ≥20 OR high-reach, 0 chats — from top-items overview):**
1. **Ring 8A Smart Battery Charger (RSC808)** — 339 imp, 29 visitors, **0 chats** → STRONG flag
   (≥20 vis, 0 chats). Persisted all week (was 346 imp / 29 vis / 0 chats on 03 Oct). Rework title/photo/price.
2. **INGCO Tile Cutter 1100mm** — 169 imp, 12 vis, 0 chats (below 20-vis threshold but high reach / no
   conversion — rework). Impressions UP from 147→169 despite no chats.
3. Halfords Chain Lock (Oct 3: 251 vis / 2 chats) now converting, not flagged.

**Top chats (09 Oct):** Gillette Labs Razor 1 chat · Halfords Chain Lock 2 chats (03 Oct). Engagement
across the shop remains LOW — several high-reach items with zero conversions.

**Needs attention (from 09 Oct capture):** 4 NEW declined ads (9 total) · **19 client messages
unanswered (813/832)** · 43 contact views + 24 saved-ads NOT followed up · GH¢0 balance.

**Recommended actions (passed to ops / John):**
1. **Fix Ring 8A charger** (title/photo/price) — declined impressions 346→339, 0 chats for 2 straight weeks.
2. **Fix & resubmit 4 newly-declined ads** (9 total pending).
3. **Reply to 19 unanswered client chats** + follow up 43 contact views + 24 saved-ads — first reply wins.
4. H run the Jiji harvest once interactively so per-listing data is fresh for next Saturday.
## 2026-10-24 (Sat) — Weekly Harvest + Review

**Harvest status:** ✅ **SUCCESS — fresh per-listing harvest via CDP harvester** (`jiji_ads_harvest_cdp.py`, connected to persistent Chrome :9222, logged in as Two Real Enterprises). Saved **1,250 ads** to `jiji_ads_performance.json` (scraped 2026-10-24 07:02). All 1,250 ads populated with nested totals — no fabricated numbers.

**Account totals (THIS week, live):**
| Metric | Total |
|--------|-------|
| Impressions | 276,530 |
| Visitors | 45,454 |
| Chats | 1,485 |
| Chats/visitors (conversion) | **3.27%** |
| Count-contacts | 1,356 |
| Ads with ≥1 chat | 566 |
| Ads with 0 impressions | **0** (healthy — every active ad has reach) |
| Reverse-flow flags (vis≥20, 0 chats) | **138** |

*(Per-listing WoW baseline unavailable: the only ordered backup (17/10) predates the 19/10 cdp field-extraction fix and holds all-zero totals — not comparable. Account-level WoW below is real from `jiji_daily_history.json`.)*

**TOP-10 by chats:** Panasonic Lumix camera (33c) · LVYUAN power inverter (19c) · Elite Construction Team wanted (18c) · Skateboard (16c) · Female Private Driver (16c) · Mini Guitar Amp 15W (15c) · Xbox 360 games (15c) · Farm Workers (14c) · Live-in Private Nurse (14c) · Wireless Mouse w/LED (13c).

**Top movers / hot items (daily history, 24/10):** Panasonic Lumix camera — 33 chats (hottest item) · LVYUAN Inverter — 19 chats · Facilitator for Child with Autism — 2,606 imp / 334 vis / 7 chats / 13 phone views.

**Reverse-flow fixes (strong flags, vis≥20 & 0 chats):**
1. **Magnum Plus Colossus Security Chain 180cm** — 298 visitors / 389 imp / **0 chats** → rework title/photo/price.
2. **LEGO Harry Potter Knight Bus (COMPLETE)** — 204 visitors / 365 imp / **0 chats** → rework.
3. **ELC Water Wave Pool for Kids** — 163 visitors / 275 imp / **0 chats** → rework.

**Account picture — WoW (source: fresh `jiji_daily_history.json` 24/10):**
| Metric | 17–20 Oct | 24 Oct | WoW Δ |
|--------|-----------|--------|-------|
| Active listings | 1,310 | **1,318** | **+8** |
| Followers | 338 | **339** | **+1** |
| Clients | 1 | **1** | 0 |
| Declined ads | 1–4 | **1** | stable |
| Closed | 130–135 | 130 | 0 |
| WhatsApp ads | expired **17 Oct** | **still expired** | 🔴 blocker |
| Balance (GHS) | 0 | **0** | 🔴 persistent |
| Pro Sales bonus | — | **6,822** | dropping (−200) |

**URGENT action items for H/John:**
1. **Renew WhatsApp ads** — expired since **17 Oct**, never renewed. Direct reach blocker.
2. **Panasonic Lumix camera = 33 chats** — follow up now, hottest item in shop.
3. **Reply to 566 live-thread ads' chats** — first reply wins.
4. **Fix declined Daewoo Cnx+ smartwatch** (open since 21 Oct — switch to Smart Watches category, re-submit).
5. **Rework top-3 reverse-flow items** (Magnum chain, LEGO Knight Bus, ELC pool).
6. GH¢0 balance persists; raise Pro Sales bid (competitors winning flag on profile).
## 2026-11-07 (Sat) — Weekly Harvest + Review

**Harvest status:** ✅ **SUCCESS — fresh per-listing harvest via CDP harvester** (`jiji_ads_harvest_cdp.py`, connected to persistent Chrome :9222, logged in as Two Real Enterprises). Launched the persistent Chrome on :9222 via `launch_2real_browser.sh` (was down at cron start), ran the harvester with the hermes-agent venv (`python` resolves to a bare interpreter without `websocket`; pip absent there, so used `.../hermes-agent/venv/Scripts/python.exe` which has all deps). Saved **1,250 active ads** to `jiji_ads_performance.json` (scraped 2026-11-07 07:06). All ads populated with nested totals — no fabricated numbers.

**Account totals (THIS week, live harvest):**
| Metric | Total |
|--------|-------|
| Impressions | 266,754 |
| Visitors | 37,735 |
| Chats | 1,518 |
| Chats/visitors (conversion) | **4.02%** |
| Count-contacts | 1,230 |
| Ads with ≥1 chat | 572 |
| Ads with 0 impressions | **0** (healthy) |
| Reverse-flow flags (vis≥20, 0 chats) | **93** |

*Vs last full harvest (24/10): visitors DOWN 45,454→37,735 (−17.0%); chats UP 1,485→1,518 (+2.2%); conversion UP 3.27%→4.02%; reverse-flow DOWN 138→93 (−33%) — reworks working. Compare with caution: 24/10 baseline from daily-history top-items, not a full per-listing snapshot.*

**TOP-10 by chats (live 07/11):** Panasonic Lumix camera (32c) · Farm Workers (22c) · LVYUAN 800/2000W inverter (22c) · Elite Construction Team wanted (22c) · Live-in Private Nurse (21c) · Female Private Driver (20c) · Mini Guitar Amp 10W (15c) · Skateboard (14c) · Wireless Mouse w/LED (14c) · Live-in Graduate Nurse (14c).

**Reverse-flow fixes (strong flags, vis≥20 & 0 chats — TOP 3):**
1. **Marvin's Magic Executive Magic Collection Set** — **757 visitors / 1,281 imp / 0 chats** → CRITICAL flag (biggest reach-without-conversion in the shop). Rework title/photo/price; phone-chase (was also flagged in daily-history needs_attention).
2. **Magnum Plus Colossus Security Chain 180cm** — **302 visitors / 320 imp / 0 chats** (persistent since 24/10). Rework.
3. **ELC Water Wave Pool for Kids** — **153 visitors / 200 imp / 0 chats** (persistent since 24/10). Rework.
*(Also high: Learning Resources 5-in-1 Measure-Mate 141 vis/0 ch · Lowenergie Dusk-to-Dawn Light Switch 131 vis/0 ch · LEGO Knight Bus 107 vis/0 ch · Goodmans Solar Power Bank 92 vis/0 ch.)*

**Account picture — WoW (source: freshest `jiji_daily_history.json` entries, 25–30 Oct; no newer daily capture):**
| Metric | 25 Oct | 30 Oct | WoW Δ |
|--------|--------|--------|-------|
| Active listings | 1,317 | **1,351** | **+34** |
| Followers | 339 | **342** | **+3** |
| Clients | 1 | **1** | 0 |
| Declined ads | 3 | **5** | **+2 (spike → fix)** |
| Closed | 133 | **133** | 0 |
| Pro Sales bonus (GHS) | ~6,622 | **6,147** | **−175/step, dropping** |
| WhatsApp ads | expired 17/10 | **expired 17/10** | 🔴 21 days dark |
| Balance (GHS) | 0 | **0** | 🔴 persistent |

**URGENT action items for H/John (from daily-history needs_attention + this harvest):**
1. **Marvin's Magic (757 visitors, 0 chats)** — highest-reach dead-end in shop; call now + rework listing.
2. **Renew WhatsApp ads** — expired since **17 Oct**, now **21 days dark**; GH¢180 add-on (20 ads / 14 days) available; critical before Christmas push.
3. **5 declined ads pending** — 2 NEW (Koo-Di Pop-Up Bassinet Cot, Norton Clipper Blade 230mm) + 3 from 28 Oct (Biometric Fingerprint Terminal, Stanley Sanding Sheets, Daewoo Smartwatch) — re-categorise & resubmit.
4. **Panasonic Lumix camera = 32 chats** — follow up now, hottest selling item in shop.
5. **572 live-thread ads with ≥1 chat** — first reply wins.
6. GH¢0 balance persists — recharge to run promos; Pro Sales bonus still sliding (6,147).
7. **Service ads freshly renewed → perf counters reset** (Female Private Driver was pulling 19 chats pre-renewal; warm them back up).


## 2026-11-21 (Sat) — Weekly Harvest + Review

**Harvest status:** ✅ **SUCCESS — fresh per-listing harvest via CDP harvester** (`jiji_ads_harvest_cdp.py`, persistent Chrome live on :64365, Jiji logged in as Two Real Enterprises). Saved **1,405 active ads** to `jiji_ads_performance.json` (scraped 2026-11-21 07:06). All ads populated with real nested totals — no fabricated numbers.

**Account totals (THIS week, live harvest):**
| Metric | Total | vs 07/11 |
|--------|-------|---------|
| Ads | 1,405 | +155 |
| Impressions | 293,372 | +26,618 (+10.0%) |
| Visitors | 46,145 | +8,410 (+22.3%) |
| Chats | 1,797 | +279 (+18.4%) |
| Chats/visitors (conversion) | **3.89%** | −0.13pp |
| Count-contacts | 1,445 | +215 |
| Ads with ≥1 chat | 652 | — |
| Ads with 0 chats | 753 | — |
| Zero-impression ads | **0** (healthy) | 0 |
| Reverse-flow flags (vis≥20, 0 chats) | **140** | +47 (⚠ rework not holding) |

*Note: comparison window is +14 days (prev harvest 07/11), not a strict 7-day WoW. Visitors & chats both grew strongly; conversion slipped slightly but stays near 4%. Reverse-flow jumped 93→140 (+50%) — reworks failed to hold / new dead-ends appeared.*

**TOP-10 by chats (live 21/11):** Panasonic Lumix Digital Camera (37c) · Live-in Private Nurse (27c) · Elite Construction Team wanted (26c) · Farm Workers / Farming Family (24c) · Female Private Driver (22c) · Live-in Graduate Nurse (18c) · Building Elite Construction Team (17c) · Skate Board Pre-owned UK (15c) · Wireless Mouse w/LED (15c) · Laptop ASUS X200MA (15c).

**Reverse-flow fixes (strong flags, vis≥20 & 0 chats — TOP 3):**
1. **Marvin's Magic Executive Magic Collection Set** — **815 visitors / 1,790 imp / 0 chats** → CRITICAL, biggest dead-end in the shop, persistent since at least 07/11. Rework title/photo/price; phone-chase.
2. **Magnum Plus Colossus Security Chain 180cm** — **306 visitors / 279 imp / 0 chats** (persistent since 24/10). Rework.
3. **Learning Resources 5-in-1 Outdoor Measure-Mate** — **172 visitors / 817 imp / 0 chats** (was 141 on 07/11, worsening). Rework.
*(Also high: Lowenergie Dusk-to-Dawn Light Switch 139 vis/0 ch · Various PC DVD-Rom Games 131 vis/0 ch · LEGO Knight Bus 113 vis/0 ch.)*

**Today activity (fresh this morning, chase now):** 33 chats_today across 32 ads — hottest live threads: Xyzprinting Da Vinci 1.0w (2 today) + single new chats on Dyson V10, Tapo C200 cam, Farm Workers, Halfords charger, Black & Decker circ saw. 183 views_today across 90 ads (top: Panasonic Stereo Amp 19 · Havaianas flip-flops 17 · Blyss Video Intercom 13).

**Account picture (no newer daily-history capture — latest ≈30 Oct; flagging capture gap):** Active 1,351 · Followers 342 · Clients 1 · Declined **5** (2 new: Koo-Di Bassinet + Norton Clipper Blade; 3 from 28 Oct) · Closed 133 · Balance **GHS 0** 🔴 · Pro Sales bonus 6,147 (declining) · WhatsApp ads **still dark since 17 Oct** 🔴.

**URGENT action items for H/John:**
1. **33 chats received this morning → reply now, first reply wins.** Top: Xyzprinting Da Vinci printer, Dyson V10, Tapo C200 cam.
2. **Marvin's Magic (815 visitors, 0 chats)** — highest-reach dead-end in the whole shop; rework + phone.
3. **Renew WhatsApp ads** — expired since **17 Oct** (now 35 days dark); GH¢180 add-on available (20 ads/14 days). Critical before Christmas push.
4. **5 declined ads pending** (2 new + 3 from 28 Oct) — re-categorise & resubmit.
5. **Panasonic Lumix camera = 37 chats** — follow up now, hottest item in shop.
6. **652 live ads with ≥1 chat** — first reply wins.
7. GH¢0 balance persists → recharge to run promos; Pro Sales still sliding (6,147).
8. **Reverse-flow up 93→140** — reworks from last 2 weeks NOT holding; re-attack title/photo/price + phone-chase on top 3.


## 2026-11-28 (Sat) — Weekly Harvest + Review

**Harvest status:** ✅ **SUCCESS — fresh per-listing harvest via CDP harvester** (`jiji_ads_harvest_cdp.py`, persistent Chrome :9222 live, Jiji logged in as Two Real Enterprises). Saved **1,424 active ads** to `jiji_ads_performance.json` (scraped 2026-11-28 09:10). All ads populated with real nested totals — no fabricated numbers.

**Account totals (THIS week, live harvest):**
| Metric | Total | vs 21/11 (7d) |
|--------|-------|---------------|
| Ads | 1,424 | +19 |
| Impressions | 321,856 | +28,484 (+9.7%) |
| Visitors | 51,755 | +5,610 (+12.2%) |
| Chats | 1,961 | +164 (+9.1%) |
| Chats/visitors (conversion) | **3.79%** | −0.10pp |
| Count-contacts | 1,555 | +110 |
| Ads with ≥1 chat | 682 | +30 |
| Ads with 0 chats | 742 | — |
| Zero-impression ads | **0** (healthy) | 0 |
| Reverse-flow flags (vis≥20, 0 chats) | **175** | +35 (+25%) ⚠ rework not holding |

**TOP-10 by chats (live 28/11):** Panasonic Lumix Digital Camera (41c) · Live-in Private Nurse (28c) · Elite Construction Team Wanted (28c) · Farm Workers/Farming Family (25c) · Female Private Driver (22c) · Live-in Graduate Nurse (19c) · Building Elite Construction Team (19c) · Energizer AA Recharge 4-Pack (16c) · Wireless Mouse w/LED (16c) · Laptop ASUS X200MA (16c).

**Reverse-flow fixes (strong flags, vis≥20 & 0 chats — TOP 3):**
1. **Marvin's Magic Executive Magic Collection Set** — **831 visitors / 1,774 imp / 0 chats** → CRITICAL, biggest dead-end in the shop, persistent (815 on 21/11). Rework title/photo/price; phone-chase.
2. **Magnum Plus Colossus Security Chain 180cm** — **307 visitors / 322 imp / 0 chats** (persistent since 24/10). Rework.
3. **Learning Resources 5-in-1 Outdoor Measure-Mate** — **194 visitors / 750 imp / 0 chats** (worsening: 172→194). Rework.
*(Also high: Lowenergie Dusk-to-Dawn Light Switch 144 vis/0 ch · Various PC DVD-Rom Games 133 · Belkin BoostUp Wireless Charging Pad 130 · Akai 3-Way Loudspeaker 124 · LEGO Knight Bus 115 · DeWalt Table/Mitre Saw Blade 113.)*

**Today activity (fresh this morning, chase now):** **35 chats_today across 32 ads** — hottest live threads: Vivitar Vivicam 7022 (2 today) · Universal phone camera lens kit (2) · Various PS2 games (2) · + single new chats on Panasonic Lumix, Clairol Foot Spa, GARDENA drip system, Wilson tennis racket, A3 laminator, Bosch PSR 14.4, ASUS X200MA, Robotics/Coding facilitator. **123 views_today across 98 ads** (top: Nintendo Wii Bundle 4 · Sony SA-WCT180 subwoofer 4 · Xbox 360 Speed Wheel 3 · Panasonic Stereo Amp 3 · Folding Guest Bed 3).

**Account picture (no newer daily-history capture — latest **30 Oct**, gap persists):** Active 1,351 · Followers 342 · Clients 1 · Declined **5** (older entries; no new decline data in this live harvest — all 1,424 ads active) · Closed 133 · Balance **GHS 0** 🔴 · Pro Sales bonus 6,147 (declining) · WhatsApp ads **still dark since 17 Oct** 🔴 (now 42 days).

**URGENT action items for H/John:**
1. **35 chats received this morning → reply now, first reply wins.** Top: Vivitar Vivicam 7022, phone camera lens kit, PS2 games.
2. **Marvin's Magic (831 visitors, 0 chats)** — highest-reach dead-end in the whole shop; rework + phone.
3. **Renew WhatsApp ads** — expired since **17 Oct** (now 42 days dark); GH¢180 add-on available (20 ads / 14 days). Critical before Christmas push.
4. **Panasonic Lumix camera = 41 chats** — hottest item in shop; follow up now.
5. **682 live ads with ≥1 chat** — first reply wins.
6. GH¢0 balance persists → recharge to run promos; Pro Sales still sliding (6,147).
7. **Reverse-flow up 140→175 (+25%)** — reworks from prior weeks still NOT holding; re-attack title/photo/price + phone-chase on top 3.


## 2026-12-05 (Sat) — Weekly Harvest + Review

**Harvest status:** ✅ **SUCCESS — fresh per-listing harvest via CDP harvester** (`jiji_ads_harvest_cdp.py`, persistent Chrome :9222 live, Jiji logged in as Two Real Enterprises). Saved **1,416 active ads** to `jiji_ads_performance.json` (scraped 2026-12-05 07:07, 57 pages). All ads populated with real nested totals — no fabricated numbers.

**Account totals (THIS week, live harvest):**
| Metric | Total | vs 29/11 (backup, 7d) |
|--------|-------|----------------------|
| Ads | 1,416 | −7 (−0.5%) |
| Impressions | 335,647 | +24,654 (+7.9%) |
| Visitors | 37,576 | −14,285 (**−27.5%** ⚠) |
| Chats | 1,417 | −543 (**−27.7%** ⚠) |
| Chats/visitors (conversion) | **3.77%** | −0.01pp (stable) |
| Count-contacts | 1,181 | −385 (−24.6%) |
| Ads with ≥1 chat | 595 | −87 (−12.8%) |
| Ads with 0 chats | 821 | — |
| Zero-impression ads | **0** (healthy) | 0 |
| Reverse-flow flags (vis≥20, 0 chats) | **166** | −11 (−6.2%) |

*⚠ Impressions rose +7.9% but visitors/chats fell ~27% WoW. Weighted-average visitors-per-ad down 51,861/1,423→37,576/1,416. Flags as a REACH-CONVERSION CONTRACTION: reach is up, converting reach is down. Note today's snapshot (07:07) catches early-morning only: chats_today=1, views_today=431 across 95 ads — low "today" counts are time-of-day artifacts, not a full-day trend.*

**TOP-10 by chats (live 05/12):** Panasonic Lumix Digital Camera (30c) · Live-in Private Nurse (26c) · Elite Construction Team Wanted (20c) · Live-in Graduate Nurse (17c) · Female Private Driver (17c) · Xyzprinting Da Vinci Jr 3D Printer (16c) · Farm Workers/Farming Family (13c) · Building an Elite Construction Team (13c) · Laptop ASUS X200MA (13c) · Energizer AA Recharge 4-Pack (12c) · Karcher 900 Pressure Washer (12c).

**Reverse-flow fixes (strong flags, vis≥20 & 0 chats — TOP 3):**
1. **Marvin's Magic Executive Magic Collection Set** — **840 visitors / 1,515 imp / 0 chats** → CRITICAL, biggest dead-end in the shop, persistent since 07/11 (831→840). Rework title/photo/price; phone-chase.
2. **Learning Resources 5-in-1 Outdoor Measure-Mate** — **205 visitors / 813 imp / 0 chats** (worsening: 194→205). Rework.
3. **Lowenergie Dusk-to-Dawn Auto-Light Switch** — **129 visitors / 466 imp / 0 chats** (persistent). Rework.
*(Also high: Belkin BoostUp Wireless Charging Pad 123 vis/0 ch · DeWalt Table/Mitre Saw Blade DT4323 111 vis/0 ch · Akai 3-Way Loudspeaker 85 vis/0 ch.)*

**Account picture (no newer daily-history capture — latest **30 Oct**, 36-day gap persists 🔴):** Active 1,351 · Followers 342 · Clients 1 · Declined 5 (older; no new decline data in this live harvest — all 1,416 ads active) · Closed 133 · Balance **GHS 0** 🔴 · Pro Sales bonus 6,147 (declining) · WhatsApp ads **still dark since 17 Oct** 🔴 (now **49 days**).

**URGENT action items for H/John:**
1. **Reach-conversion contraction**: impressions +7.9% but chats −27.7% WoW → conversion velocity slipping. Re-attack title/photo/price on top dead-ends; keep service ads (nurse/driver/construction = biggest chat pullers) warm.
2. **Marvin's Magic (840 visitors, 0 chats)** — highest-reach dead-end in the whole shop; rework + phone NOW.
3. **Renew WhatsApp ads** — expired since **17 Oct** (now **49 days dark**, longest yet); GH¢180 add-on (20 ads/14 days) available. Critical before Christmas push.
4. **Panasonic Lumix camera = 30 chats** — hottest item in shop; follow up now.
5. **595 live ads with ≥1 chat** — first reply wins.
6. GH¢0 balance persists → recharge to run promos; Pro Sales still sliding (6,147).
7. **35-day daily-history capture gap** — restore Jiji account-overview daily cron so active/followers/clients/declined stay tracked.
8. **Reverse-flow 177→166** (−6.2%) — improvement but still high; re-attack top-3 dead-ends.

---

## 2026-12-12 (Sat) — Weekly Harvest + Review

**Harvest status:** ✅ **SUCCESS — fresh per-listing harvest via CDP harvester** (`jiji_ads_harvest_cdp.py`, persistent Chrome :9222 live, Jiji logged in as Two Real Enterprises). Saved **1,442 active ads** to `jiji_ads_performance.json` (scraped 2026-12-12 07:04, 58 pages). All ads populated with real nested totals — no fabricated numbers.

**Account totals (THIS week, live harvest):**
| Metric | Total | vs 05/12 (live, 7d) |
|--------|-------|----------------------|
| Ads | 1,442 | +26 (+1.8%) |
| Impressions | 354,714 | +19,067 (+5.7%) |
| Visitors | 45,290 | +7,714 (**+20.5%** ✅) |
| Chats | 1,563 | +146 (**+10.3%** ✅) |
| Chats/visitors (conversion) | **3.45%** | −0.32pp ⚠ |
| Count-contacts | 1,341 | +160 (+13.5%) |
| Ads with ≥1 chat | 631 | +36 (+6.1%) |
| Ads with 0 chats | 811 | −10 (−1.2%) |
| Zero-impression ads | **8** | 0→8 ⚠ (new/dead) |
| Reverse-flow flags (vis≥20, 0 chats) | **209** | +43 (**+25.9%** ⚠) |

*Strong WoW RECOVERY: visitors +20.5% and chats +10.3% after last week's −27% contraction. Reach velocity restored. BUT conversion slipped to 3.45% (−0.32pp) and reverse-flow dead-ends surged +25.9% (166→209). 8 zero-impression ads appeared (Parkside x3, Saber One bat pack, Gardena sprinkler, Hippo glue, Lutec light, Dunlop racket) — flag dead listings for review.*

**TOP-10 by chats (live 12/12):** Panasonic Lumix Digital Camera (31c) · Live-in Private Nurse (29c) · Elite Construction Team Wanted (24c) · Female Private Driver (21c) · Live-in Graduate Nurse (18c) · Xyzprinting Da Vinci Jr 3D Printer (18c) · Yamaha PSR-150 Keyboard (16c) · Building an Elite Construction Team (15c) · Laptop ASUS X200MA (15c) · Farm Workers / Farming Family (14c). *Service ads (nurse/driver/construction) + Lumix camera still the biggest chat pullers.*

**Reverse-flow fixes (strong flags, vis≥20 & 0 chats — TOP 3):**
1. **Marvin's Magic Executive Magic Collection Set** — **852 visitors / 1,535 imp / 0 chats** → still CRITICAL, biggest dead-end, now 852 (worsening: 840→852). Rework title/photo/price; phone-chase.
2. **Learning Resources 5-in-1 Outdoor Measure-Mate** — **233 visitors / 781 imp / 0 chats** (worsening: 205→233). Rework.
3. **Belkin BoostUp Bold Wireless Charging Pad 10W** — **128 visitors / 692 imp / 0 chats** (persistent). Rework.
*(Also high: DeWALT Table/Mitre Saw Blade DT4323 114 vis/0 ch · Stanley Fatmax Blades 100pcs 98 vis/0 ch · Vintage Portsmouth alarm clock 90 vis/0 ch · Akai 3-Way Loudspeaker 90 vis/0 ch.)*

**Account picture (daily-history STALE — latest **30 Oct**, 43-day gap persists 🔴):** Active 1,351 · Followers 342 · Clients 1 · Declined 5 (older; no fresh decline data in this live harvest — all 1,442 ads active) · Closed 133 · Balance **GHS 0** 🔴 · Pro Sales bonus 6,147 (flat) · WhatsApp ads **still dark since 17 Oct** 🔴 (now **56 days**).

**URGENT action items for H/John:**
1. **Recovery confirmed**: visitors +20.5%, chats +10.3% WoW — keep the momentum; service ads + Lumix camera (top chat pullers) stay warm.
2. **Marvin's Magic (852 visitors, 0 chats)** — highest-reach dead-end in the whole shop (worsening); rework + phone NOW.
3. **Renew WhatsApp ads** — expired since **17 Oct** (now **56 days dark**, longest yet); GH¢180 add-on (20 ads/14 days) available. Critical before Christmas push.
4. **Panasonic Lumix camera = 31 chats** — hottest item in shop; follow up now.
5. **631 live ads with ≥1 chat** — first reply wins.
6. **Conversion dip to 3.45%** (−0.32pp) while reach grew — dead-ends up +25.9%; re-attack top-3.
7. **8 zero-impression ads appeared** — confirm dead, delist or refresh (Parkside x3, Saber One, Gardena, Hippo, Lutec, Dunlop racket).
8. **43-day daily-history capture gap** — restore Jiji account-overview daily cron so active/followers/clients/declined stay tracked.


---

## Timeline

- **2026-09-01** | Jiji — (stale on disk, scraped 2026-09-01, 1,078 ads) requires live browser primitives
- **2026-09-01** | Jiji — Harvest status: 🔴 PER-LISTING HARVEST BLOCKED (unchanged since 2026-09-01). `jiji_ads_harvest.py`
- **2026-09-01** | Jiji — Per-listing snapshot on disk is STALE: scraped 2026-09-01 (1,078 ads) — 32 days old at review.
- **2026-10-03** | Jiji — (2026-10-03 06:34).
- **2026-10-03** | Jiji — 2026-10-03 (Sat) — Weekly Harvest + Review
- **2026-10-09** | Jiji — Current account picture — WoW deltas (source: fresh `jiji_daily_history.json`, latest 2026-10-09):
- **2026-10-10** | Jiji — 2026-10-10 (Sat) — Weekly Harvest + Review
- **2026-10-24** | Jiji — 2026-10-24 (Sat) — Weekly Harvest + Review
- **2026-10-24** | Jiji — Harvest status: ✅ SUCCESS — fresh per-listing harvest via CDP harvester (`jiji_ads_harvest_cdp.py`, connected to persistent Chrome :9222, logged in as
- **2026-11-07** | Jiji — 2026-11-07 (Sat) — Weekly Harvest + Review
- **2026-11-07** | Jiji — Harvest status: ✅ SUCCESS — fresh per-listing harvest via CDP harvester (`jiji_ads_harvest_cdp.py`, connected to persistent Chrome :9222, logged in as
- **2026-11-21** | Jiji — 2026-11-21 (Sat) — Weekly Harvest + Review
- **2026-11-21** | Jiji — Harvest status: ✅ SUCCESS — fresh per-listing harvest via CDP harvester (`jiji_ads_harvest_cdp.py`, persistent Chrome live on :64365, Jiji logged in a
- **2026-11-28** | Jiji — 2026-11-28 (Sat) — Weekly Harvest + Review
- **2026-11-28** | Jiji — Harvest status: ✅ SUCCESS — fresh per-listing harvest via CDP harvester (`jiji_ads_harvest_cdp.py`, persistent Chrome :9222 live, Jiji logged in as Tw
- **2026-12-05** | Jiji — 2026-12-05 (Sat) — Weekly Harvest + Review
- **2026-12-05** | Jiji — Harvest status: ✅ SUCCESS — fresh per-listing harvest via CDP harvester (`jiji_ads_harvest_cdp.py`, persistent Chrome :9222 live, Jiji logged in as Tw
