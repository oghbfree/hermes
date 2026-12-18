# LEGO audit + Jiji Top-Slot plan — 17 Dec 2026

## 1. LEGO — 30 ads, all live, prices verified

Live check of all 30 public listing pages: **30/30 live, 0 dead, 0 price drift** from inventory.

| Item | Price (GH₵) | Nearest competitor on Jiji | Verdict |
|---|---|---|---|
| 2006 DUPLO Pirates Big Pirate Ship (7880) | 1,200 | **none in Ghana** | HOLD — no comp exists |
| Kylo Ren's Command Shuttle | 630 | **none** (only microfighters @400) | HOLD — different set class |
| Bulk bricks (300 / 350 / 350 / 850) | — | "Lego Building Blocks" @170, @70 | HOLD — comps are unsorted/unbranded |
| Technic Koenigsegg | 1,800 | Technic Helicopter 8068 @2,000 | Correctly placed |
| Star Wars Grogu | 1,550 | X-Wing 75301 @1,350 | Fine (more pieces) |
| Harry Potter Knight Bus / Monster Book | 1,050 / 1,100 | Ministry of Magic @1,800, Hogwarts Express @1,700 | Fine |
| Icons Williams FW14B / Plum Blossom | 1,350 / 580 | Ideas 1100 @950, Brickheadz @720 | Fine |

**Reversal recorded:** the earlier recommendation to cut the DUPLO Pirate Ship to 800–850 and Kylo to 500 was based on comparing them to generic/low-piece Duplo lots — not like-for-like. Searches for both items return only our own ads: there is no Ghanaian competitor. Same error pattern as the tape measures; corrected before any edit was made. **No LEGO price changed.**

Competitive read: roughly 20–30 LEGO sellers nationally, all thin. We are the deepest LEGO range on Jiji. The constraint is demand, not price.

## 2. Jiji Top slot — data, not guesswork

Source: `jiji_ads_performance.json`, 1,460 ads.

- Impressions: **352,061** · chats: **1,562** → **0.44 chats per 100 impressions**
- Boosted (Enterprise): **500 ads**; unboosted: 960
- **450 ads with ≥100 impressions have never produced a single chat** — 98,324 impressions (28% of all traffic) burned on dead listings
- 13 ads have zero impressions

**Highest chat-earners are not retail stock** — they are the recruitment ads (private nurse 29, construction team 24, female driver 21, live-in nurse 18, farm workers 14). Retail winners: Panasonic Lumix camera 31, XYZprinting 3D printer 18, Asus X200MA laptop 15, Halfords bulk spray paint 14.

**Proposed rotation (not applied):**
1. Evict the top 40 zero-chat boosted ads (list: `top_slot_plan.json` → `evict`)
2. Grant the slot to the proven chat-earners with ≥2 photos
3. Never boost a 1-photo ad — photo count correlates with chat conversion in this dataset
4. Weekly re-rank; report impressions → chats delta per cohort

**Not executed:** Jiji Top/Plus placement is a paid promotion. No boost purchased or moved without H's explicit go.
