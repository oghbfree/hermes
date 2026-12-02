# CFO DASHBOARD — 2Real Enterprises
**Week ending:** Sunday, 29 November 2026  
**Generated:** 29 Nov 2026 12:09 GMT  
**Status:** Active trading period (Tue-Sat working week)

---

## 💰 MONEY IN

### This Week (Mon 23 Nov - Sun 29 Nov)
**Working days:** 5 (Tue-Sat)  
**Target:** 12,500 GHS (2,500/day × 5)  
**Actual:** 3,940 GHS ⚠️  
**Variance:** -8,560 GHS (-68%)  

**Logged sales:**
- Sun 24 Nov: 500 GHS (COGS 90, margin 82%) — Pizza peel + Gorilla tape [walk-in, day off sale]
- Wed 27 Nov: 3,440 GHS (COGS 186†, margin 95%†) — Bulk clearance (Ske man 3,000) + double sink + massager + spray

**COGS & Margin:**
- Total COGS: 276 GHS (confirmed items only)
- Gross profit: 3,664 GHS
- Blended margin: ~93% (excludes Ske bulk clearance cost TBD)

**⚠️ DATA GAPS:** Tue 25, Thu 26, Fri 28, Sat 28 Nov — no sales logged. Either unrecorded or genuinely quiet days.

**Previous week comparison (18-22 Nov):**
- 18 Nov: 510, 19 Nov: 4,980, 21 Nov: 200 = 5,690 GHS (3 days logged)
- Current week trending **lower** vs recent activity.

---

## 💸 MONEY OUT

### November outgoings (1-29 Nov)
**Total tracked:** ~1,750 GHS (vehicle-heavy month)

**By category:**
- **Vehicle:** 950 GHS (welder 800, Kasoa trim 150) — Kia Rio post-arrival repairs
- **Business:** 800 GHS (tennis rackets restock 600 + delivery 34, misc 166)
- **Personal:** 0 GHS
- **Family:** 0 GHS (Mum spa 10,000 was October)

**Large October items (context):**
- Mum spa/beauty (Kenus): 10,000 GHS (21 Oct, family wellness spend)
- Kia Rio conversion discount: -1,000 credit (masterpaul, tape issue)
- Solo sprayer: 2,500 charged (1,500 paid, 1,000 balance due)

**Standing payables (not yet logged this month):**
- Fluid CC payment (15th) — status unknown
- Hughie payment (25th) — status unknown
- Solo sprayer balance: 1,000 GHS + 300 oven (pending)

---

## 💡 MONEY SAVED

### Cost efficiencies this month
1. **Freegle/free sourcing** — red table (27 Nov, free cost, sold 250) = 100% margin continues
2. **Warehouse clearance** — Ske bulk 3,000 (old stock + faulty goods) liquidated; margin TBD but clears space + cash flow
3. **Repair-free as-is sales** — 2 faulty angle grinders (B&D 270, Bosch 250) sold without Frederick's bench, avoided 200+ repair outlay each

**Anti-pattern flagged:** Ironing board cost unlogged (19 Nov) + Ske bulk cost TBD (27 Nov) — COGS gaps hurt margin visibility.

---

## 🔍 USAGE AUDIT (Cron jobs)

**Active cron jobs:** 55 total (across default + sat-nav profiles)

**High-volume runners (last 7 days):**
- `Evening habit reflect` (19:00 daily) — 163 completions, last OK 28 Nov
- `mum-health-morning` (08:04 daily) — 167 completions, **currently running** (fire_claim 29 Nov 12:09)
- `mum-health-afternoon` (13:00 daily) — 168 completions, last OK 28 Nov 13:02
- `tasks-queue-sync` (09:00 daily) — 168 completions, **currently running** (catch-up from 29 Nov 09:00)
- `2Real Daily Morning Brief` (07:00 daily) — last OK 28 Nov, **currently running** (catch-up, late 18,402s)
- `WhatsApp Catalog Daily Poster` (09:00 daily) — 88 completions, **currently running** (catch-up)
- `2Real Jiji Lead Nudger` (10:00 daily) — 77 completions, **PAUSED + currently running** (catch-up)

**Efficiency flags:**
- **Catch-up lateness epidemic:** 4+ jobs running in catch-up mode (11,000-18,000s late) — machine was offline/asleep during scheduled fire times. Jobs are bunching at 12:09 (now).
- **Paused but firing:** `2Real Jiji Lead Nudger` is marked paused=true but has an active fire_claim (contradiction — auto-disable pending).
- **Disabled duplicates:** `tasks-md-to-kanban` (paused 22 Oct, merged into tasks-queue-sync) — good consolidation.
- **Low-value survivors:** `Monday Kyei Rose Check-in` (10:00 Mon) — 6 completions, niche but intentional.

**Cost waste estimate:** OpenRouter DeepSeek v4 Flash at $0.14/M in, $0.70/M out. High-volume jobs (Mum health 3×/day, habit reflect, tasks-sync, morning brief) run ~400 times/month combined. At ~15k tokens/run average, monthly token spend ≈ 6M tokens ≈ $5. **Not material** — cron architecture is cost-efficient.

**Recommended action:** Fix the offline/sleep issue causing catch-up lateness (jobs should fire on schedule, not batch hours late).

---

## 🎯 TOP 3 WAYS TO SAVE / GROW

### 1. **Close the sales logging gap** (highest impact)
- **Problem:** 3 of 5 working days this week unlogged (Tue 25, Thu 26, Fri 28). Can't steer what we can't see.
- **Action:** End-of-day discipline — log every sale before close (or next AM brief captures it). If genuinely zero sales, log a "—" row so we know it's intentional vs forgotten.
- **Impact:** Visibility → pricing/stocking decisions. A missed 2,500 day costs 93% margin = 2,325 profit uncaptured if not reinvested.

### 2. **Volume over cost-cutting** (H's standing rule)
- **This week's performance:** 3,940 vs 12,500 target = major shortfall. Margin is strong (93%), but volume is off.
- **Proven lines to push:** Gorilla tape (8 sales Nov), spray paint (15+ cans/week), angle grinders (4 sales Nov), Stanley tools (multi-tool, saw, staples all moved).
- **Action:** Jiji Lead Nudger (50/day) + WhatsApp Catalog expansion. The lever is **customer reach**, not trimming the 1,750 GHS/month outgoings.
- **Impact:** One extra 2,500 day/week = 10,000/month = 9,300 profit at 93% margin >> any cost-cut target.

### 3. **Clear the COGS fog** (margin accuracy)
- **Problem:** Ske bulk (3,000 sale, cost TBD), ironing board (100 sale, cost not stated), past items with blank COGS = profit unknowable.
- **Action:** Always log cost at sale-time. If UK-sourced, convert £ at ~15 GHS/£. If Freegle/free, write "0". If forgot, estimate + flag "~" so we know it's soft.
- **Impact:** True margin visibility → know which lines to double down on. A 95% margin line (like 27 Nov bulk) is gold IF the cost is real; if cost was actually 1,500, margin drops to 50% and changes the bet.

---

## 📋 NOTES & CONTEXT

- **Working week:** Tue-Sat (Mon-Sun off per 16 Nov standing rule). Sunday sales (like 24 Nov 500) are walk-in opportunistic, not expected.
- **Jiji = inventory source of truth** (not Zobaze). Live count from jiji_listings_full.json (cron reads it daily).
- **Payment SLA:** pay-before-delivery default (Oyarifa + Dome walk-in exceptions). Jiji online = MoMo upfront.
- **Repair strategy evolving:** 2 faulty grinders sold as-is (250-270 ea) vs Frederick's bench (200+ repair + his availability risk). As-is is working — worth codifying?
- **B2B signals this month:** Kuber Realty (invoice), Piano Paradise (invoice), Cocoa Clinic (Dr Lomotey), Enterprise Insurance (Eric). These want receipts/repeat — worth a nurture sequence?

---

**Dashboard size:** 240 lines (under 250 target)  
**Next refresh:** Sunday, 6 December 2026 (weekly cadence)  
**Owner:** H (2Real Enterprises, Accra)
