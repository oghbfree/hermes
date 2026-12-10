---
title: Apiary Log — Kanzoni Bees
created: 2026-06-29
status: active
linked_workflow: FARM_WORKFLOW.md
---

# 🐝 Apiary Log — Kanzoni Shop + Farm Hives

**Location**: Kanzoni shop (Senya) + potential farm apiary expansion
**Manager**: Kanzoni (daily), Kwasi (training/technical)
**Cron**: Tuesday 7:00 AM check-in (`farm-apiary-check`)

---

## Hive Registry

| Hive ID | Location | Type | Status | Queen | Last Inspection | GPS | Notes |
|---------|----------|------|--------|-------|-----------------|-----|-------|
| K-01 | Kanzoni shop | Langstroth | Active | Seen 2026-06-15 | 2026-06-15 | — | Strong, 8 frames brood |
| K-02 | Kanzoni shop | Top-bar | Active | Not seen | 2026-06-15 | — | Needs inspection |
| K-03 | Kanzoni shop | Langstroth | Weak | — | 2026-06-01 | — | Low stores, feed needed |
| F-01 | Farm — under small mango | — | **Populated** | — | 2026-09-08 | `5.401542, -0.532559` | Brood present since Aug; was already populated |
| F-02 | Farm — under small mango | — | **Populated** | — | 2026-09-08 | `5.401542, -0.532559` | Bees returned — absconded Aug, re-entered |
| F-03 | Farm — under big mango | — | **Populated** | — | 2026-09-08 | `5.401710, -0.532541` | Bees returned after vacating; moved from open space to shade |
| F-04 | Farm — under big mango | — | **Populated** | — | 2026-09-08 | `5.401545, -0.532401` | Bees entered ~6/9/26 ✅ |
| F-05 | Farm — in the bush (new spot) | — | **Populated** | — | 2026-09-08 | `5.401545, -0.532401` | Newly placed & populated ✅ |
| F-06 | Farm — under orange & coconut (GPS 20/9) | — | Empty — baited & set | — | 2026-09-08 | `5.401875, -0.532240` | On field, awaiting swarm |
| F-07 | Farm — small coconut on mango–plantain line (GPS 20/9) | — | Empty — baited & set | — | 2026-09-08 | `5.402058, -0.531751` | On field, awaiting swarm |
| F-08 | Farm — near end of mango line (GPS 20/9; set 14/9 under big coconuts) | — | **POPULATED** ✅ 15/9 | — | 2026-09-15 | `5.401995, -0.531628` | Baited 14/9, bees entered 15/9 — 1 day! |
| F-09 | Farm — under big mango (GPS 20/9; set 14/9 near small coconut/big mango) | — | **Set — baited, awaiting swarm** | — | 2026-09-14 | `5.401775, -0.531677` | Set by Habib 14/9/26 |
| F-10 | Farm — under big mango (GPS 20/9) | — | Empty — spare | — | — | — | 1 hive remaining in room as spare |
| F-11 | Farm — GPS 5.402097, -0.532250 (bush/north area) | — | **Set out — status TBC** | — | 2026-09-20 | `5.402097, -0.532250` | Spotted in GPS export 20/9 — new placement? |
| K-NEW1 | From Kwasi (Saltpond, colonised 4+ mo) | Top-bar ×20 | **PURCHASE CONFIRMED** — with stand — **PICKUP POSTPONED to next week** | — | — | — | GHS 1,000. Kanzoni to drive to Winneba for pickup → farm. Stand price TBC |
| K-NEW2 | From Kwasi (Saltpond, colonised 4+ mo) | Top-bar ×20 | **PURCHASE CONFIRMED** — with stand | — | — | — | GHS 1,000. Kanzoni to drive to Winneba for pickup → farm. Stand price TBC |
| K-NEW3 | From Kwasi (Saltpond, colonised 4+ mo) | Top-bar ×20 | **PURCHASE CONFIRMED** — with stand | — | — | — | GHS 1,000. Kanzoni to drive to Winneba for pickup → farm. Stand price TBC |

**🤝 Kwasi Partnership (decided 8/9/26)**: Kwasi is now the **exclusive hive constructor & maintenance provider** for the apiary. **3 colonised hives + hive stands being purchased now** (stands priced separately — TBC). Standard purchase price going forward: **GHS 600 per empty hive**, built with **queen excluder + front hive gate**, uniform dimensions across the fleet. Colonised hives at GHS 1,000. Single service charge of GHS 500 for the batch.

**Fleet summary (15/9/26)**: **11 hives on farm** — **7 populated** (F-01–F-05, F-08), 3 baited & set awaiting swarms (F-06, F-07, F-09), 1 spare in room (F-10). Plus 3 hives at Kanzoni shop (K-01 to K-03). **+3 Kwasi colonised hives incoming** → projected **10 populated colonies** on farm.

---

## 🔴 PENDING INSPECTION — 08/12/26 (delegated)

**H, 08/12/26:** Mustapha (new farm helper) to link up with **Kanzoni** and check the bees.

- **Today is Tuesday** — Kanzoni's standing check-in day. The `farm-apiary-check` cron is **PAUSED**, so
  this is the first look since **20/09/26 → ~11 weeks undocumented.**
- **Must capture on return:** occupied vs empty per hive (F-01–F-11 + K-01–K-03), queen seen, brood,
  stores level, any absconding over the dry season, and whether **sugar-water feeding** is needed.
- **Also verify K-NEW1–3** — 3 colonised hives from Kwasi at **GHS 1,000 each**, purchase confirmed,
  stand price TBC, **delivery never confirmed on record.**
- **Cost:** Kanzoni charges **GHS 300–400/trip**. Confirm whether Mustapha travelling with him is one
  charged trip or an additional cost, and agree it before it is invoiced.
- Update this registry with the results; do not leave "Last Inspection" in September once the check is done.

---

## Inspection Template (Per Hive)

```markdown
## {{date}} — Hive {{id}} Inspection

**Inspector**: {{Kanzoni / Kwasi / Ben}}
**Weather**: {{sunny / overcast / rainy}}
**Time**: {{HH:MM}}

### Observations
- **Entrance activity**: High / Medium / Low / None
- **Guard bees**: Yes / No
- **Pollen coming in**: Yes / No / Heavy / Light
- **Smoker used**: Yes / No

### Brood Chamber
- **Frames with brood**: {{count}} / {{total}}
- **Brood pattern**: Solid / Spotty / Drone-heavy
- **Queen seen**: Yes / No
- **Queen cells**: None / Supersedure / Swarm / Emergency
- **Drone brood**: {{count}} frames

### Honey Supers
- **Supers on**: {{count}}
- **Frames capped**: {{count}} / {{total}}
- **Ready to harvest**: {{kg estimate}}

### Pests / Diseases
- **Varroa**: None / Low / Medium / High (count per 100 bees)
- **Wax moth**: None / Larvae / Damage
- **Small hive beetle**: None / Adults / Larvae
- **Ants**: None / Trail / Invasion
- **Other**: 

### Actions Taken
- [ ] Added/removed super
- [ ] Fed syrup (1:1) — {{L}}
- [ ] Fed pollen patty
- [ ] Treated for varroa — {{method}}
- [ ] Removed queen cells
- [ ] Split hive
- [ ] Combined hives
- [ ] Replaced frames
- [ ] Other: {{detail}}

### Notes / Follow-up
{{free text}}
```

---

## Inspection Log

### 2026-09-20 (Sunday visit) — GPS MAPPED + SPRAY CODED + DRINKERS FILLED

**Done**:
- **GPS captured all hives** (F-01–F-11) — saved to `land/gps-survey-2026-09-20.geojson` + written into registry
- **Hive codes spray painted** on all hives (blue paint)
- **Drinkers filled up**
- **Absconded hives (F-06, F-07, F-09)** — checked for ants/spider webs & anything that could push bees away; **Habib to clean**

**Fleet notes from GPS**: F-10 appears set out under big mango (was room spare); F-11 exists as new placement. Status to confirm.

---


### 2026-09-15 — F-08 POPULATED (1 day after baiting!)

**Source**: Habib report | **Type**: Visual

- **F-08** (under big coconut trees, away from waterlogged area): **bees entered 15/9** — baited 14/9, populated within ~1 day. Fast catch = strong local swarm pressure / good baiting.

**Fleet after 15/9 (11 hives on farm)**: 7 populated (F-01–F-05, F-08), 3 set & baited awaiting swarms (F-06, F-07, F-09), 1 spare in room (F-10). Plus 3 Kwasi colonised hives incoming → **10 populated projected**.

---


### 2026-09-14 — Habib Visual Check + 2 New Hives Set + Kanzoni Delivery

**Inspector**: Habib (visual check) | **Type**: Routine every-2-days visual

**Hives Set (2 new from room):**
| Hive | Location | Notes |
|------|----------|-------|
| F-08 | Under big coconut trees — away from waterlogged area | Dry ground, good drainage |
| F-09 | Under small coconut tree near big mango | Shade + near forage |

**Visual Check**: Done — drinkers filled where necessary.

**Crops**: Habib instructed to walk around and report what's ready / coming up for harvest.

**Supplies run planned 16/9** (money to be sent): 4× Gramazole weedicide @ GHS 75 = GHS 300 + more dirty oil (free/cheap sourcing).

**Kanzoni delivery**: 10 bags of chicken manure ("chicken toilet") dropped at farm — for coconut circles / crop beds.

**Fleet after 14/9**: 11 hives — 6 populated, 4 set & baited awaiting swarms (F-06–F-09), 1 spare in room (F-10). +3 Kwasi colonised incoming.

---


### 2026-09-08 (c) — APIARY STRATEGY DECISION: KWASI IS OFFICIAL HIVEMASTER

**Decision made by H**: All future hive construction, purchase, and maintenance goes through **Kwasi (Greensgold Agribusiness)**.

**The Deal — 3 Populated Hives + Stands:**

| Item | Detail |
|------|--------|
| Hives | **3 colonised/populated hives** from Kwasi (Saltpond, 4+ months) |
| Stands | Hive stands included — **price TBC** (Kwasi to quote) |
| Future standard | All hives bought from Kwasi henceforth: **GHS 600 each**, uniform size, with **queen excluder** + **front hive gate** |
| Logistics | **Kanzoni drives** to Winneba to collect the 3 hives from Kwasi and deliver to farm |
| Fleet effect | 6 populated + 3 Kwasi = **9 populated colonies** on farm |

**Terms noted**:
- Empty hives from Kwasi: GHS 600 (with excluder + gate, uniform dimensions)
- Colonised hives: GHS 1,000 each (4+ months established)
- Service charge: GHS 500 (single charge for the batch, as negotiated)
- ⚠️ **To confirm with Kwasi**: cost of the 3 hive stands, and whether the 3 colonised hives include the excluder/gate fittings or those come with the GHS 600 standard only

**Why this structure works**:
- **Uniformity** (Kwesi's recommendation #4) — all hives same size makes inspection, harvesting, and moving standardised
- **Queen excluder** — keeps queen in brood box → honey supers stay clean for harvest
- **Front hive gate** — controls robbing, absconding, and can lock hives against theft at night
- **Single supplier** — one accountable person for hive quality, repairs, and replacements

**Follow-ups**:
- [ ] Ask Kwasi: hive stand price for the 3 units
- [ ] Confirm transport arrangement with Kanzoni (Winneba → farm) — trip rate
- [ ] Budget update once stand price confirmed

### 2026-09-08 (c) — APIARY STRATEGY DECISION: KWASI IS OFFICIAL HIVEMASTER

**Decision made by H**: All future hive construction, purchase, and maintenance goes through **Kwasi (Greensgold Agribusiness)**.

**The Deal — 3 Populated Hives + Stands:**

| Item | Detail |
|------|--------|
| Hives | **3 colonised/populated hives** from Kwasi (Saltpond, 4+ months) |
| Stands | Hive stands included — **price TBC** (Kwasi to quote) |
| Future standard | All hives bought from Kwasi henceforth: **GHS 600 each**, uniform size, with **queen excluder** + **front hive gate** |
| Logistics | **Kanzoni drives** to Winneba to collect the 3 hives from Kwasi and deliver to farm |
| Fleet effect | 6 populated + 3 Kwasi = **9 populated colonies** on farm |

**Terms noted**:
- Empty hives from Kwasi: GHS 600 (with excluder + gate, uniform dimensions)
- Colonised hives: GHS 1,000 each (4+ months established)
- Service charge: GHS 500 (single charge for the batch, as negotiated)
- ⚠️ **To confirm with Kwasi**: cost of the 3 hive stands, and whether the 3 colonised hives include the excluder/gate fittings or those come with the GHS 600 standard only

**Why this structure works**:
- **Uniformity** (Kwesi's recommendation #4) — all hives same size makes inspection, harvesting, and moving standardised
- **Queen excluder** — keeps queen in brood box → honey supers stay clean for harvest
- **Front hive gate** — controls robbing, absconding, and can lock hives against theft at night
- **Single supplier** — one accountable person for hive quality, repairs, and replacements

**Follow-ups**:
- [ ] Ask Kwasi: hive stand price for the 3 units
- [ ] Confirm transport arrangement with Kanzoni (Winneba → farm) — trip rate
- [ ] Budget update once stand price confirmed

### 2026-09-08 — Habib Farm Update: 6 HIVES POPULATED ✅

**From Habib (Farm)**: 6 hives now occupied after the earlier abscond issues — bees moving back well.

| Location | Hives Populated |
|----------|:---------------:|
| Under small mango | 2 |
| Under big mango | 2 |
| New spot in the bush | 1 |
| Already populated (original) | 1 |
| **Total on farm** | **6** |

- **Registry updated**: F-01 to F-05 populated; F-03 recovered from abscond (was the wax-moth hive — bees returned once moved to shade); F-05 placed in a new bush spot and caught bees.
- **Still empty**: F-06, F-07 (baited, waiting)
- **Placement confirms Kwesi's principle**: shade + quiet bush spots = colonisation. The two hives moved under mango shade repopulated fastest.
- **Implication for Kwasi purchase**: 6 of 11 farm hives now self-populated (fleet: 6 populated + 2 baited on field + 2 being set from room + 1 spare). Buying 2 colonised hives (GHS 2,500) looks less urgent — consider 1 or hold.

---

### 2026-09-08 (b) — Fleet Correction & New Instructions

- **Fleet count corrected**: 11 hives total on farm (previously tracked as 7). 2 empty baited on field, 3 in the room.
- **Habib instructed**: bait and set **2 of the 3 room hives** out on the field (now F-08, F-09). One hive (F-10) stays in the room as spare.
- Fleet target once done: 8 hives set on field (6 populated + 2 baited) + 2 being placed + 1 spare.

---

### 2026-09-07 — Movement Update (via H)
- **F-03 (open space)**: Bees **vacated** — clean the hive, rebait, leave set. Watch for re-entry.
- **F-04**: Bees **entered** on ~6/9/26 ✅ — first naturally-colonised farm hive beyond F-01.
- Net position: still counting active colonies; the swarm circuit is working (abscond here = populate there).
- **Action**: Habib to check F-04 entrance activity every 2 days; no lid opening for 2 weeks to let them settle. Kanzoni to confirm on weekly round.

---

### 2026-08-09 — Kwesi Apiary Visit (Greensgold Agribusiness)

**Inspector**: Kwesi (Greensgold Agri) | **Assisted by**: Kanzoni, Habib  
**Weather**: — | **Time**: —

---

### Hive F-01 (Farm field)
- **Status**: Brood present
- **Condition**: Active
- **Action**: Observation only

### Hive F-02 (Farm field, near lemon tree)
- **Status**: Absconded — bees swept out
- **Condition**: Empty hive
- **Action**: Cleaned hive, removed sponge, bristle, key soap. Rebaited.

### Hive F-03 (Farm field — moved to open space)
- **Status**: Wax moth attack
- **Condition**: Damaged
- **Action**: Moved hive to open space

---

### Overall Observation: POOR APIARY MANAGEMENT

**Effects observed:**
1. Absconding of bees
2. Bee pest attack (wax moth)
3. Deformation of comb
4. Damage of hive frames — need new frames (36 × 69 cm)

**Waterlogged area effects:**
1. Fungi development
2. Falling of hives
3. Rotting of hives

### Recommendations (from Kwesi)

| # | Suggestion |
|---|------------|
| 1 | Selection of suitable site |
| 2 | Relocation of hives to the boundary |
| 3 | Plant acacia trees (sachet water, dry seeds hanging on tree → get the pod) |
| 4 | Standardise hive dimensions for uniformity |
| 5 | Construction of new frames (36 × 69 cm) |
| 6 | Maintenance: wash all hives under mango tree |
| 7 | Construct hive covers: plywood → aluminium roofing sheet |
| 8 | Purchase bee suits |
| 9 | Rabbit feeder (GHS 10) + dirty oil |
| 10 | Bee feeders |
| 11 | Consistent apiary management |
| 12 | Label all hives |

---

### Invoice from Visit

| Item | Qty | Unit Price | Total |
|------|-----|-----------|-------|
| Hive inspection, harvest & pressing | 4 (1) | GHS 200 | GHS 800 |
| Transportation (2-way) | 1 | GHS 100 | GHS 100 |
| **Total** | | | **GHS 900** |

> **⚠️ Note**: Invoiced for 4 hives but only 3 were actually worked on (F-01, F-02, F-03). The 4th unit on the invoice corresponds to the pressing/harvest component. Raised with H — confirmed as Greensgold's standard billing structure.

**Supplier**: Greensgold Agribusiness  
**Invoice #**: INV-000004 | Date: 29/07/2026  
**Payment**: GCB 5151250001511 (Turkson Amoako Jonathan) or MoMo 677338  
**Notes**: Kwesi from Greensgold Agri conducted the visit. Invoice was issued 29 Jul 2026 for the inspection/harvest/pressing work.

---

## Follow-Up Actions (Instructed 12/8/26)

### Habib — Immediate Tasks

| # | Task | Detail | Status |
|---|------|--------|--------|
| 1 | **Wash absconded hives** | F-02 (lemon tree) + F-03 (open space) — clean thoroughly | ✅ Done — all 7 hives cleaned, baited & set |
| 2 | **Bait & set spare hives** | 7 hives + 4 drinkers. Team: Kobby, Ahinful, Habib, Kanzoni | ✅ Done — 30/8/26 |
| 3 | **Find dirty oil** | 1 gallon free ✅. **Need more** — Habib said he'll get some | 🟡 More needed — Habib sourcing |
| 4 | **Find welder for hive stands** | Design: 14mm ribbed rod, 2 inverted U-frames + 2 cross rails. **Expanded to 42 cm width** (1 cm clearance each side for 40 × 60 cm hive). 448 cm/stand. | ✅ **Done** — GHS 200 paid, 4 stands collected & in use at farm. *Note: future hive stands now sourced via Kwasi as part of partnership* |
| 5 | **Move sun-exposed hives to shade** | Afternoon sun exposed hives — relocate under tree cover | ✅ **Done** — Habib moved them |
| 6 | **New door locks** | 2 locks bought 2/9 — GHS 150 each | ✅ Done |
| 7 | **Habib absent 4/9–5/9** | Funeral | 🔄 Back 6/9 |

### Freeman (Carpenter) — Hive Frames & Cover

| # | Task | Detail | Status |
|---|------|--------|--------|
| 1 | **Inspect existing hive frames** | Visit farm, assess condition of damaged frames | ✅ Done |
| 2 | **Quote for new frames** | Per Kwesi's spec: 36 × 69 cm frame dimensions — **GHS 600 total job** | ✅ Quoted |
| 3 | **Sample build** | 1 of each frame type (2 different sizes given) + 1 hive cover — **tested fit: good** ✅ | ✅ Done — **only need 5 of the bigger frames**, awaiting quotation |
| 4 | **Full production run** | Samples fit ✅ — **only 5 of the bigger frames needed**. Freeman has the sample — awaiting his quote. | 🔄 **Freeman quoted GHS 480** (180 wood+cut, 50 nails, 250 workmanship). H says 250 workmanship too much — told him to come down. |
| 5 | **Payment status** | GHS 300 advanced 14/8/26 (GHS 170 = 2×4 wood, GHS 130 = deposit). Balance GHS 300 on completion | 🟡 Partial paid — samples ready |

**Timeline**: GHS 300 sent 14/8/26 → ✅ samples tested (fit good) → awaiting Freeman's revised quote for 5 bigger frames (quoted 480, workmanship too high) → pay balance

---

### Next Time Bring to Farm
- 🪵 **Wood frame ×5** from Freeman — use roofing sheets + stones on top for now
- 🎨 **Spray paint** — for labeling hives
- 📍 **GPS location of hives** — mark each of the 7 hives with coordinates
- 🛢️ **More dirty oil** — Habib said he'll get some
- 🫙 **2× empty Voltic bottles** — for feeders

---

## 📅 Apiary Check Schedule (from 30/8/26)

**Three-tier: Habib (daily) + Kanzoni (weekly, own trips) + H visits (fortnightly)**

| Tier | Who | Task | Frequency | When | Compensation |
|------|-----|------|-----------|------|:------------:|
| 👁️ Visual + feed | Habib | Bees active? Drinkers full? Ants? Top up sugar water. Weed 1m around hives with veil. | **Every 2 days** | Part of caretaker routine | Included in GHS 750/month |
| 🔍 Full inspection | Kanzoni | Open hives — brood, queen, pests, frames, honey stores. Own initiative — doesn't wait for H. | **Weekly (one weekday)** | Kanzoni goes to farm alone for just the inspections | ? |
| 🚗 H + Kanzoni trip | Kanzoni drives H | Pickup + labour for general farm work | **Fortnightly (Sunday)** + special runs (e.g. Winneba hive pickup from Kwasi) | When H goes to farm / errands | GHS 300/trip (long runs like Winneba may cost more — agree before departure) |
| 🧠 Advanced / hive build | Kwasi | **Exclusive hive constructor & maintenance** — all future hive builds & maintenance. Empty hives GHS 600 (queen excluder + front gate, uniform size). Colonised GHS 1,000. | **Ongoing partnership** | Scheduled separately | Per build + GHS 200–300/day services |

### Kanzoni's Two Roles

| Role | When | Pay |
|------|------|:---:|
| 🚗 Driver + labour (picks H up, they go together) | Fortnightly Sunday | GHS 300 |
| 🐝 Beekeeper (inspects hives alone during the week) | Weekly on a weekday | Needs separate rate |

### Suggested Rate for Kanzoni's Weekly Inspection

He's on-site just for the hives — 7 hives × ~5 min inspection = ~35–45 min work + travel:

- **GHS 100–150 per weekly inspection trip** (separate from his GHS 300 fortnightly trips with you)
- That's **GHS 400–600/month** for all 4 weekly inspections
- Plus his existing **GHS 300** per fortnightly Sunday when he drives you = **~GHS 600 on trip Sundays**

### Habib's Visual Check (Every 2 Days — No Hive Opening)

**Full checklist — copy to Habib:**

---

**🟡 HIVE CHECK (all 8 hives: F-01 to F-07 + K-01 if at shop)**
1. **F-04 (new bees)** — are they still inside? Bees flying in and out of entrance? Don't open the lid.
2. **F-01, F-02** — bees active at entrance? Same numbers as before, more, or fewer?
3. **F-03, F-05, F-06, F-07** — any new bees moved in? Look for bees at entrance.
4. Any hive fallen, tilted, or sinking into the ground?
5. Any ants crawling on the hive or stand legs?
6. Any wax moth signs — webbing, cocoons at the entrance?

**💧 DRINKERS & FEEDING**
7. Water/sugar water drinkers — still have liquid? Top up if low.
8. Dirty oil in the leg cups — still there? Top up if dried out.

**🌳 PLACEMENT**
9. Are any hives now in afternoon sun (shadow moved)? Note which ones.

**📱 REPORT FORMAT (send as WhatsApp text)**
"Hive check [date]:
F-01: [active/quiet] | F-02: [active/quiet] | F-04: [active/quiet]
F-03/05/06/07: [any new bees? yes/no which]
Drinkers: [topped up / need refill]
Ants: [none / where]
Problems: [anything odd]"

---

**Rules for Habib:**
- **Never open a hive lid** — visual only
- **Photo of anything unusual** — send on WhatsApp
- **If bees are gone from a hive** — report immediately, don't touch anything else
- **If strangers/surveyors on the land** — photo + call immediately (Flycotech watch)

### Kanzoni's Full Inspection (Weekly — Tuesday)
1. Hives active: [count of 7]
2. Honey ready to harvest: [kg estimate / none]
3. Queen status: [seen / not seen / queen cells]
4. Pests: [wax moth / ants / beetles / none]
5. Water source: [ok / need refill]
6. Kwasi training needed: [yes / no — what topic]

---

## ☀️ Hive Placement Principle (Kwesi + H's Setup)

**Morning sun → shade by 11 AM → oil moats → tree cover**

| Factor | Ideal Setup | Why |
|--------|-------------|-----|
| ☀️ Morning sun | Hives face east, catch early rays | Wakes bees early → start foraging sooner |
| 🌳 Shade from 11 AM | Under natural tree cover | Protects from peak heat, prevents overheating |
| 🔩 Iron stands | 60×42×62 cm on legs with oil moats | Keeps ants/termites out |

**The rabbit drinker cups on each leg (4 per stand) get filled with dirty oil** — this is your barrier against driver ants and termites. Combined with the tree canopy for afternoon shade, this setup keeps hives cool, pests out, and bees foraging early for maximum honey production.

---

**Design**: Inverted U-frame construction
- **2 Inverted U-Frames** — each from one continuous rod with 2 smooth 90° bends: 60 cm (leg) + 42 cm (top width) + 60 cm (leg) = **162 cm each**
- **2 Horizontal Side Rails** — straight rods welded across top corners: **62 cm each** (60 cm hive + 1 cm clearance each side)
- **Feet** — small metal flat plates/pads welded to base of each leg (prevents sinking in soft ground)

**Per Stand**: 448 cm rebar
- 2 U-frames × 162 cm = 324 cm
- 2 side rails × 62 cm = 124 cm

**Yield**:

| Rods | Cost | Stands | Leftover | Cost/Stand |
|:----:|:----:|:------:|:--------:|:----------:|
| 1 | GHS 110 | **2** | 323 cm | GHS 55 |
| 2 | GHS 220 | **5** | 146 cm | GHS 44 |
| **3** | **GHS 330** | **8** | **~30 cm** | **~GHS 41** |

**Note**: 3 rods (GHS 330) gives 8 stands with virtually no waste — best value.

---

### Pest Barrier — Rabbit Drinker Moats

| Item | Qty | Unit Cost | Total |
|------|:---:|:---------:|:-----:|
| Rabbit drinkers (cups) | 32 | GHS 10 | GHS 320 |
| Delivery | 1 | GHS 50 | GHS 50 |
| **Total** | | | **GHS 370** |

- **8 stands covered** (4 drinkers per stand — one on each leg)
- **Cost per stand**: GHS 46.25
- **Use**: Fill with dirty oil (per Kwesi's recommendation #9) or water to create ant/beetle barrier moats
- **Status**: ✅ Purchased — ready for installation once stands are built

---

## Harvest Log

| Date | Hive | Method | Honey (kg) | Wax (kg) | Comb (kg) | Buyer | Price (GHS/kg) | Revenue (GHS) |
|------|------|--------|------------|----------|-----------|-------|----------------|---------------|
|      |      | Crush & strain / Extractor |            |          |           |       |                |               |

---

## Training Log (Kwasi + Kanzoni)

| Date | Topic | Trainer | Attendees | Duration | Materials | Next Session |
|------|-------|---------|-----------|----------|-----------|--------------|
|      | Hive inspection basics | Kwasi | Kanzoni, Ben | 3 hrs | Smoker, PPE, hive tool | 2 weeks |

---

## Kwasi Training Scope (When Funded)

### **Day 1 — Intensive (6 hours)**
| Module | Duration | Content | Practical |
|--------|----------|---------|-----------|
| 1. Bee biology & colony cycle | 45 min | Castes, seasons, communication | Observe hive entrance |
| 2. Hive inspection protocol | 60 min | Safety, smoker, tools, sequence | Full inspection K-01 |
| 3. Queen ID & assessment | 45 min | Find queen, brood pattern, cells | Mark queen (practice) |
| 4. Pest/Disease ID & IPM | 60 min | Varroa, wax moth, SHB, ants, AFB/EFB | Alcohol wash demo |
| 5. Honey harvest & hygiene | 60 min | Timing, extraction, filtering, jars | Harvest 1 super |
| 6. Record-keeping | 30 min | Hive log, harvest log, calendar | Fill template |
| 7. Splitting & queen rearing basics | 45 min | Walk-away split, grafting intro | Demo split |
| 8. Q&A + calendar planning | 30 min | Monthly tasks, Kwasi follow-up | Set dates |

### **Follow-up (Monthly, 2 hours)**
- Inspection of all hives together
- Review Kanzoni's solo inspections
- Address issues, plan next month

### **Budget**
| Item | Cost (GHS) |
|------|------------|
| Kwasi fee (Day 1) | 300–500 |
| Kwasi transport | 100–200 |
| Materials (smoker, PPE, tools, jars, labels) | 800–1,200 |
| Lunch/water for 6 people | 200 |
| Kwasi monthly retainer (3 months) | 900–1,500 |
| **Total Phase 1** | **2,300–3,600** |

---

## Equipment Inventory

| Item | Qty | Condition | Location | Notes |
|------|-----|-----------|----------|-------|
| Smoker | 1 | Good | Kanzoni | |
| Hive tool | 2 | Good | Kanzoni, Ben | |
| Bee suit | 2 | Good | Kanzoni, Ben | |
| Gloves | 4 pairs | Good | Kanzoni, Ben | |
| Veil | 2 | Good | Kanzoni, Ben | |
| Extractor (manual) | 0 | — | — | Need to acquire |
| Uncapping knife | 0 | — | — | Need |
| Strainer/sieve | 1 | Good | Kanzoni | |
| Buckets (food grade) | 4 | Good | Kanzoni | |
| Jars (500g) | 50 | New | Kanzoni | |
| Labels | 100 | New | Kanzoni | |
| Drink feeders | 3 | New | — | Purchased 16/8/26 from Gracent (GHS 90 ea) |
| Bottle drink feeders | 3 | New | — | Purchased 16/8/26 from Gracent (GHS 35 ea) |
| Head veil | 1 | New | — | Purchased 16/8/26 from Gracent (GHS 95) |
| Plastic snow scraper (hive tool) | 1 | Good | — | Repurposed — brought to farm 30/8/26 |
| Rabbit drinkers (pest moats) | 32 | New | — | For ant/beetle barriers on hive stands |

---

## Monthly Task Calendar

| Month | Task |
|-------|------|
| **Jan** | Feed check, varroa monitor, repair equipment |
| **Feb** | Spring build-up watch, add supers early |
| **Mar** | Swarm prevention, splits, queen rearing prep |
| **Apr** | Main flow — super management, harvest early |
| **May** | Harvest, extract, jar, label, sell |
| **Jun** | **Rainy** — feed if dearth, check drainage at apiary |
| **Jul** | Feed, pest check, prepare for minor flow |
| **Aug** | Minor flow — harvest, treat varroa post-harvest |
| **Sep** | Build winter stores, feed 2:1 syrup |
| **Oct** | Final harvest, consolidate, reduce entrance |
| **Nov** | **Dry starts** — water stations, shade, varroa treat |
| **Dec** | Monitor stores, emergency feed, plan next year |

---

## Financial Tracking (Link to `farm/finance/YYYY-MM.md`)

| Month | Honey Sales (kg) | Revenue (GHS) | Expenses (GHS) | Net (GHS) |
|-------|------------------|---------------|----------------|-----------|
|       |                  |               |                |           |

---

*Updated by cron `farm-apiary-check` (Tue 7 AM) and manual entries after inspections.*


---

## Timeline

- **2026-07-29** | Apiary — Notes: Kwesi from Greensgold Agri conducted the visit. Invoice was issued 29 Jul 2026 for the inspection/harvest/pressing work.
- **2026-08-09** | Apiary — 2026-08-09 — Kwesi Apiary Visit (Greensgold Agribusiness)
- **2026-08-12** | Apiary — Follow-Up Actions (Instructed 12/8/26)
- **2026-08-14** | Apiary — Timeline: GHS 300 sent 14/8/26 → ✅ samples tested (fit good) → awaiting Freeman's revised quote for 5 bigger frames (quoted 480, workmanship too high)
- **2026-08-30** | Apiary — 📅 Apiary Check Schedule (from 30/8/26)
- **2026-09-06** | Apiary — F-04: Bees entered on ~6/9/26 ✅ — first naturally-colonised farm hive beyond F-01.
- **2026-09-07** | Apiary — 2026-09-07 — Movement Update (via H)
- **2026-09-08** | Apiary — 2026-09-08 (b) — Fleet Correction & New Instructions
- **2026-09-08** | Apiary — 2026-09-08 (c) — APIARY STRATEGY DECISION: KWASI IS OFFICIAL HIVEMASTER
- **2026-09-08** | Apiary — 2026-09-08 — Habib Farm Update: 6 HIVES POPULATED ✅
- **2026-09-08** | Apiary — 🤝 Kwasi Partnership (decided 8/9/26): Kwasi is now the exclusive hive constructor & maintenance provider for the apiary. 3 colonised hives + hive stan
- **2026-09-14** | Apiary — 2026-09-14 — Habib Visual Check + 2 New Hives Set + Kanzoni Delivery
- **2026-09-15** | Apiary — 2026-09-15 — F-08 POPULATED (1 day after baiting!)
- **2026-09-15** | Apiary — Fleet summary (15/9/26): 11 hives on farm — 7 populated (F-01–F-05, F-08), 3 baited & set awaiting swarms (F-06, F-07, F-09), 1 spare in room (F-10).
- **2026-09-20** | Apiary — 2026-09-20 (Sunday visit) — GPS MAPPED + SPRAY CODED + DRINKERS FILLED
- **2026-09-20** | Apiary — GPS captured all hives (F-01–F-11) — saved to `land/gps-survey-2026-09-20.geojson` + written into registry
- **2026-09-20** | Apiary — this is the first look since 20/09/26 → ~11 weeks undocumented.
- **2026-12-08** | Apiary — H, 08/12/26: Mustapha (new farm helper) to link up with Kanzoni and check the bees.
- **2026-12-08** | Apiary — 🔴 PENDING INSPECTION — 08/12/26 (delegated)
