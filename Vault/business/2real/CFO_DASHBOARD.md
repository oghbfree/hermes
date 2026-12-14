# CFO DASHBOARD — 2Real Enterprises
**Week ending:** Sunday, 13 December 2026  
**Generated:** 13 Dec 2026 07:00 GMT  
**Status:** Active trading (Tue–Sat working week)

---

## 💰 MONEY IN

### This Week (Mon 7 Dec – Sat 12 Dec)
**Working days:** 5 (Tue–Sat)  
**Target:** 12,500 GHS (2,500/day × 5)  
**Actual:** 3,765 GHS ⚠️  
**Variance:** -8,735 GHS (-70%)  

| Date | Day | Sales (GHS) | COGS (GHS) | Margin |
|------|-----|-------------|------------|--------|
| 07/12/26 | Mon* | 2,050 | 360 | 82.4% |
| 08/12/26 | Tue | — | — | No entry |
| 09/12/26 | Wed | 455 | 415 | 8.8% |
| 10/12/26 | Thu | 1,230 | ? | ⚠️ UNPAID |
| 11/12/26 | Fri | 30 | 0† | — |
| 12/12/26 | Sat | — | — | No entry |

\* Monday = day off; Jiji orders landed on their own (per standing rule).  
† Spray COGS not recorded in Zobaze (cost=0), so margin unstated — actual COGS is ~6 GHS (40p/can × 3).

**COGS & Margin (known only):**
- Total COGS (known): 775 GHS (on 2,535 of 3,765 sales)
- Gross profit (known): 1,760 GHS
- Blended margin on known-COGS sales: 69.4%
- ⚠️ 10/12 invoice (1,230 GHS) — COGS unknown, payment NOT confirmed
- ⚠️ 09/12 laptops — 300 GHS still owed (pair sold 700, only 400 deposit received)

**What sold:**
- **Mon:** Cow hide rug (1,800), Gorilla Max Strength tape (250) — online
- **Wed:** 2 laptops deposit (400 of 700), pan (25), 4× spray (30) — walk-in
- **Thu:** 5× Stanley knives to Obuasi (1,230 invoiced, unpaid) — Jiji
- **Fri:** 3× spray paint (30) — walk-in repeat (Noah Cables)

**⚠️ DATA GAPS:** 2 of 5 working days blank (Tue + Sat). Plus 10/12 payment unconfirmed and 09/12 300 GHS receivable outstanding. Effective collected cash this week: ~2,235 GHS (3,765 - 1,230 unpaid - 300 owed).

**Previous week (1–6 Dec):** 2,340 GHS (3 of 5 days blank).  
**Trailing 4-week avg:** ~2,700/week — consistently ~78% below target.

---

## 💸 MONEY OUT

### This week (7–13 Dec)
**Total tracked:** 0 GHS ⚠️ — NOTHING LOGGED

| Category | Amount | Notes |
|----------|--------|-------|
| Payroll | 0 | No new payments logged |
| Vehicle | 0 | Kia Rio — no running costs logged |
| Business | 0 | No sourcing/ops costs logged |
| Personal | 0 | — |
| Family | 0 | — |

**⚠️ This is an EXPENSE LOGGING GAP, not zero spend.** H operates daily — transport, food, supplies. Nothing was recorded to daily-expenses-log.md all week. Weekly spend realistically ~500–1,500 GHS unlogged.

### Standing payables (not yet settled)
| Item | Amount | Status |
|------|--------|--------|
| Solo sprayer balance | 1,000 GHS | From 06/11, pending |
| Solo sprayer oven | 300 GHS | From 06/11, pending |
| Fluid CC payment | ? | Due 15th monthly |
| Hughie payment | ? | Due 25th monthly |
| Dec payroll (Sammy, Habib, Stephanie, Kyei) | 5,150 GHS | Unconfirmed dates |
| K.O. commentary books | 1,000 GHS | 30/11, Dad's behalf, not H's |

### Last month's outgoings (for context)
- **Nov:** Vehicle 950 + Business 880 + Farm 80 + Family 1,000 = 2,910 GHS
- **Dec so far:** Payroll 2,500 (Joycelyn 02/12) + 0 this week = 2,500 GHS

---

## 💡 MONEY SAVED

### Cost efficiencies active
1. **Free sourcing remains the backbone.** Cow hide rug: £20 cost → 1,800 GHS sale (98.9% gross margin at £=15). Gorilla tape: £4 → 250 GHS. These lines carried the week.
2. **No vehicle costs this week.** Kia Rio LHD conversion still in progress — zero running costs while off-road. Masterpaul discount (-1,000 GHS) from 06/11 still holding.
3. **Low-overhead operating model.** No rent logged, no utilities, no fixed staff (payroll ~2,500/month, lean). The cost structure is right — the problem is top-line, not expenses.

### Anti-patterns
- **COGS blind spots.** 10/12 knives: Zobaze shows cost=0 — not real. 11/12 spray: same. Can't compute true margin on ~33% of this week's sales.
- **Receivables risk.** 1,230 GHS invoiced unpaid + 300 GHS owed = 1,530 GHS floating. That's 41% of the week's logged sales. Cash-is-king rule: collect before dispatch.
- **Expense amnesia.** 0 GHS logged all week. Unknown whether transport/food/sourcing costs ate into the thin margin.

---

## 🔍 USAGE AUDIT (Cron jobs)

**Active cron jobs:** 55 total. Approx cost: ~$5/month (DeepSeek v4 Flash). Not material.

### High-value runners (healthy)
- `2Real — Daily Morning Brief` (07:00) — consolidated brief ✓
- `mum-health-{morning,afternoon,evening}` (08:04/13:00/19:00) — Mum care ✓
- `2Real Open-Loops Tracker` (18:00 Mon–Sat) — follow-up engine ✓
- `github-memory-backup` (06:00) — daily vault backup ✓
- `2Real — Daily Jiji→Ledger Report` (04:30) — inventory reconciliation ✓
- `2Real — Zobaze→Jiji Gap Pipeline` (Sun 02:45) — weekly gap scan ✓
- `2Real — WhatsApp Catalogue Poster` (09:00) — 102 completions ✓

### ⚠️ Waste & risk flags

**Revenue-lever FAILING:**
- 🛑 **2Real Jiji Lead Nudger — ENABLED + PAUSED contradiction.** 50 free nudges/day to warm Jiji leads not firing. This is the single highest-ROI job. Unpause immediately.
- 🛑 **2Real Customer Inquiry Loop — DISABLED since ~9 Nov (34 days).** Core customer WhatsApp/Jiji inquiry responder — offline for over a month. Any Jiji inquiries in that window went unanswered. This is the #1 operational risk. Was it consolidated into another job? If not, re-enable TODAY.

**Duplicate/overlapping jobs (candidate for merge):**
- `health-check-morning` (180 runs) **+** `mum-health-morning` (181 runs) — both at 08:04 daily. Likely duplicate coverage.
- `health-check-afternoon` (181 runs) **+** `mum-health-afternoon` (182 runs) — both at 13:00. Same pattern.
- `health-check-evening` (177 runs) **+** `mum-health-evening` (177 runs) — both at 19:00. Same pattern.
- `checkin-mum` (153 runs, 10:18 daily) — overlaps with mum-health-morning. ERROR state.
- `Mom Morning Exercise Reminders` (142 runs, 08:00) — overlaps with mum-health.
- **Impact:** ~6 jobs covering the same ground. Merging could cut 3–4 cron runs/day = ~$1.50/month saved, but more importantly: cleaner signal, fewer Telegram notifications.

**Disabled deadwood (11 jobs, 0 runs in 26–158 days):**
- `tasks-md-to-kanban` — merged into tasks-queue-sync (22 Oct) ✓
- `cron-status-report` — idle 43 days
- `2Real Daily Jiji Report` — idle 43 days (replaced by consolidated morning brief)
- `Morning Priority Check-in` — idle 55 days
- `Market Seller Daily Briefing 4:30 AM` — idle 55 days
- `Daily Marketplace Monitor` — idle 26 days
- `weekly-intelligence-briefing` — idle 48 days
- `Mom Evening Exercise Reminders` — idle 112 days, fail-streak 5
- `jnr-payment-reminder` — idle 118 days
- `farm-morning-prompt` + `farm-evening-log` — idle 158 days (farm crons paused)
- **Action:** Archive or delete. These clutter the cron store and the morning brief's team digest.

**Error-state jobs needing triage:**
- `checkin-mum` — error, fail 1
- `checkin-dad` — error, fail 2
- `Dad 3-Day Condition` — error, fail 2
- `stephanie-nurse-wellbeing-checkin` — error, fail 2
- `Monday Kyei Rose Check-in` — error, fail 1
- `Monthly-Tax-Submission-Audit` — error, fail 1

---

## 🎯 TOP 3 WAYS TO SAVE / GROW

### 1. Re-enable customer inquiry response (existential)
- **Problem:** Customer Inquiry Loop disabled 34 days. Jiji/WhatsApp inquiries going unanswered. This is the front door to the business — and it's locked.
- **Action:** Re-enable `2Real — Customer Inquiry Loop` today. Verify it processes any backlog. If it was deliberately consolidated into another job, confirm which one and that it's actually responding to inquiries.
- **Impact:** Every unanswered inquiry = lost sale. At avg ticket ~500 GHS and 70% margin, even 1 lost inquiry/day = 10,500 GHS/month in forgone profit.

### 2. Unpause the Jiji Lead Nudger (free distribution)
- **Problem:** 50 free nudges/day to warm Jiji leads. Enabled+paused — not firing. This reaches people who already showed interest and just need a nudge.
- **Action:** Unpause. Verify nudge_queue.json has fresh leads. Let it run tomorrow 10:00.
- **Impact:** Even 0.5% conversion = 0.25 sales/day. At avg 500 GHS with 70% margin = ~2,600 GHS/month profit from a job costing $0.03/run. **Highest-ROI single action in the business.**

### 3. Volume on proven lines (H's standing rule)
- **This week's evidence:** Cow hide rug (1,800), Gorilla tape (250), Stanley knives (1,230 invoiced). Spray paint = repeat every single week.
- **Action:** Push Gorilla + spray on Jiji. Restock Erbauer tape (3 sold last week at 450–850). The lever is customer reach (Lead Nudger + Catalogue Poster + Inquiry Loop), not cost-cutting.
- **Impact:** Getting to ONE 2,500 GHS day/week = +10,000 GHS/month = +7,000 profit at 70% margin. Cutting 7,000 from costs would mean eliminating payroll — impossible. Volume is the only lever.

---

## 📋 NOTES & CONTEXT

- **Working week:** Tue–Sat (Sun–Mon off per 16 Nov standing rule). Sun/Mon sales = opportunistic.
- **Jiji = inventory source of truth** (not Zobaze). Zobaze costs are stale (many at 0).
- **Payment SLA:** pay-before-delivery default. 10/12 Obuasi invoice (1,230 GHS) shipped without payment — exception, not rule.
- **Receivables this week:** 1,530 GHS (1,230 invoice + 300 laptop balance). Chase before week-end.
- **Cow hide rug:** highest single ticket since Ske bulk (27/11). One sale carried 48% of the week. Fragile — one big-ticket dependency.
- **Gorilla tape line:** sold every week for 8+ weeks. The most reliable repeat SKU in the business. Stock deep on this.
- **Spray paint:** moves every single week. ~10 GHS/can, 40p cost, 94% margin. Pure profit line — keep stocked.
- **Expense logging:** 0 GHS logged this week. End-of-day discipline needed — log transport, food, sourcing costs same day. Can't manage what isn't measured.

---

**Dashboard lines:** ~200 (under 250 target)  
**Next refresh:** Sunday, 20 December 2026  
**Owner:** H (2Real Enterprises, Accra)
