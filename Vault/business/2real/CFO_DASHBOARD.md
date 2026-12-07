# CFO DASHBOARD — 2Real Enterprises
**Week ending:** Sunday, 6 December 2026  
**Generated:** 6 Dec 2026 07:00 GMT  
**Status:** Active trading period (Tue-Sat working week)

---

## 💰 MONEY IN

### This Week (Mon 1 Dec – Sun 6 Dec)
**Working days:** 5 (Tue–Sat)  
**Target:** 12,500 GHS (2,500/day × 5)  
**Actual:** 2,340 GHS ⚠️  
**Variance:** -10,160 GHS (-81%)  

**Logged sales:**
| Date | Day | Sales (GHS) | COGS (GHS) | Margin |
|------|-----|-------------|------------|--------|
| 01/12/26 | Tue | 630 | 165 | 74% |
| 02/12/26 | Wed | 1,710 | 471 | 72.5% |
| 03/12/26 | Thu | — | — | No entry |
| 04/12/26 | Fri | — | — | No entry |
| 05/12/26 | Sat | — | — | No entry |

**COGS & Margin:**
- Total COGS: 636 GHS
- Gross profit: 1,704 GHS
- Blended margin: 72.8%

**What sold:**
- **Tue:** 3× spray paint (30), smartphone lens kit (150), Erbauer 10m tape (450)
- **Wed:** 2× Erbauer 10m tape (850, -50 discount), Yale door lock (550), pull-up banner (300), 1× spray (10)

**⚠️ DATA GAPS:** 3 of 5 working days blank (Thu/Fri/Sat). Either unrecorded or genuinely zero — logging a "—" row confirms intent vs forgotten.

**Previous week comparison (24–29 Nov):**
- 24 Nov: 500, 27 Nov: 3,440 = 3,940 GHS (2 days logged)
- Current week trending **lower** — 2,340 vs 3,940.

**Trailing 4-week average:** ~2,700/week — well below 12,500 target.

---

## 💸 MONEY OUT

### This week (1–6 Dec)
**Total tracked:** 2,500 GHS

| Date | Item | Amount | Category |
|------|------|--------|----------|
| 02/12/26 | Joycelyn — December wages | 2,500 | payroll |

**By category:**
- **Payroll:** 2,500 GHS (Joycelyn only — rest of Dec run unconfirmed)
- **Vehicle:** 0 GHS
- **Business:** 0 GHS
- **Personal:** 0 GHS
- **Family:** 0 GHS

### Standing payables & context
- **Solo sprayer balance:** 1,000 GHS + 300 oven (from 06/11, pending)
- **Fluid CC payment (15th):** status unknown
- **Hughie payment (25th):** status unknown
- **Sammy wage advance 230:** ✅ FULLY RECOVERED (confirmed 1/12/26)
- **Rest of Dec payroll run** (Sammy 1,350, Habib 700, Stephanie 2,500, Kyei 600 = 5,150 GHS) — payment dates NOT yet confirmed; do not log until H confirms
- **K.O. commentary books (30/11):** 1,000 GHS family — prior week, Dad's expense, not H's

### November outgoings (for context)
- Vehicle: 950 GHS (Kia Rio post-arrival repairs)
- Business: 800 GHS (tennis racket restock + delivery)
- Farm: 80 GHS (Habib bicycle repair)
- Family: 1,000 GHS (K.O. commentary books, Dad's behalf)

---

## 💡 MONEY SAVED

### Cost efficiencies this period
1. **Freegle/free sourcing continues** — previous weeks saw red table (free, sold 250), trampoline net (free UK, sold 1,200). 100% margin lines are the backbone.
2. **Repair-free as-is sales pattern** — 2 faulty angle grinders (250–270 ea) sold without repair bench costs. As-is exit is working.
3. **Erbauer tape = proven repeat line** — 3 sold this week (450 + 850 net) at ~70% margin. Small, light, high-margin, moves fast. Restock candidate.

**Anti-pattern still active:** Ske bulk 3,000 (27 Nov) cost TBD — warehouse clearance margin still unknowable. The ironing board (19 Nov, cost unstated) same issue. COGS gaps = steering without instruments.

---

## 🔍 USAGE AUDIT (Cron jobs)

**Active cron jobs:** 55 total (across default + sat-nav profiles)

**High-volume runners (all healthy):**
- `mum-health-morning` (08:04 daily) — 174 completions, last OK 5 Dec
- `mum-health-afternoon` (13:00 daily) — 175 completions, last OK 5 Dec
- `tasks-queue-sync` (09:00 daily) — 174 completions, last OK 5 Dec
- `Evening habit reflect` (19:00 daily) — 170 completions, last OK 5 Dec
- `2Real Daily Morning Brief` (07:00 daily) — running now (07:00)
- `WhatsApp Catalog Daily Poster` (09:00 daily) — 95 completions

**Efficiency flags:**
- **🛑 `2Real Jiji Lead Nudger` — PAUSED with contradiction:** marked `paused=true` but still has active fire_claim. 50 free nudges/day not firing. This is the #1 missed revenue lever — unpause it now.
- **🛑 `2Real Weekly Competitor & Price Scan` — BROKEN:** disabled, last error `RuntimeError: Operation interrupted`, auto-paused 20 Nov. Needs fix or formal retirement.
- **✅ `tasks-md-to-kanban` — correctly disabled** (consolidated into tasks-queue-sync, 22 Oct). Clean.
- **Catch-up lateness:** Machine was offline/sleeping 1 Dec causing 4+ jobs to bunch hours late (11k–18k seconds). Resolved — jobs now firing on schedule.

**Cost assessment:** OpenRouter DeepSeek v4 Flash at ~$0.14/M in, $0.70/M out. ~400 cron runs/month at ~15k tokens avg = ~6M tokens ≈ **$5/month**. Not material — cron architecture is cost-efficient. The waste isn't token spend, it's paused revenue-generating jobs (Lead Nudger).

---

## 🎯 TOP 3 WAYS TO SAVE / GROW

### 1. **Unpause the Jiji Lead Nudger** (highest revenue impact)
- **Problem:** Marked paused + contradictory state. 50 free nudges/day to warm Jiji leads — not firing. This is free distribution to people who already showed interest.
- **Action:** Unpause, verify it runs tomorrow morning (10:00), confirm nudge_queue.json has fresh leads.
- **Impact:** Even a 1% conversion on 50 nudges = 0.5 sales/day. At avg ticket ~500 GHS with 70% margin, that's 350 GHS gross profit/day = 8,750/month from a job costing $0.03/run. **Highest-ROI lever in the business.**

### 2. **Close the sales logging gap** (visibility)
- **Problem:** 3 of 5 working days blank this week. Either sales happened unlogged, or genuinely zero. Can't steer what we can't see.
- **Action:** End-of-day discipline — log every sale before close. If zero sales, log "—" + note why (rain, no footfall, etc.) so it's intentional, not forgotten.
- **Impact:** Visibility → pricing/stocking decisions. The 72.8% margin is strong — knowing which days crater lets H adjust (open earlier, different location, Jiji push).

### 3. **Volume on proven lines** (H's standing rule)
- **This week's evidence:** Erbauer 10m tape moved 3 units (1,300 GHS). Gorilla tape, spray paint, angle grinders = repeat winners from prior weeks.
- **Action:** Restock Erbauer tape if UK cost is still ~£7. Push Gorilla + spray on Jiji. The lever is **customer reach** (Lead Nudger + WhatsApp Catalog), not trimming the 2,500 GHS payroll.
- **Impact:** One extra 2,500/day = 10,000/month = 7,280 profit at 73% margin. Cost-cutting the same amount would mean zero payroll — impossible. Volume is the only path.

---

## 📋 NOTES & CONTEXT

- **Working week:** Tue–Sat (Sun–Mon off per 16 Nov standing rule). Sunday sales are opportunistic only.
- **Jiji = inventory source of truth** (not Zobaze). Live count from jiji_listings_full.json.
- **Payment SLA:** pay-before-delivery default. Jiji online = MoMo upfront.
- **Erbauer measuring tape:** emerged as a proven fast-mover (3 units this week, 1,300 GHS at ~70% margin). Small, light, high perceived value — the ideal Jiji line. Source more if UK cost stays low.
- **B2B signals still warm:** Kuber Realty, Piano Paradise, Cocoa Clinic, Enterprise Insurance — all want receipts, none yet converted to repeat. Worth a dedicated nurture sequence?
- **Dec payroll run:** Only Joycelyn confirmed (2,500). Sammy 1,350 + Habib 700 + Stephanie 2,500 + Kyei 600 = 5,150 GHS still pending confirmation from H. Do not log as paid until H says.

---

**Dashboard size:** ~195 lines (under 250 target)  
**Next refresh:** Sunday, 13 December 2026 (weekly cadence)  
**Owner:** H (2Real Enterprises, Accra)
