# 📚 WEEKLY LEARNING & INSIGHTS — 24 NOV → 29 NOV 2026

**Period:** Tue 24 Nov 2026 → Sun 29 Nov 2026 (review run Mon 30 Nov)
**Generated:** 30 Nov 2026 (Mon) GMT
**Sources:** INTEGRATED_INSIGHTS_2026-11-24/26/27/28/29.md (5 daily files) · 2Real daily-sales-log · CFO_DASHBOARD · security audits 24–29 · cron SLA · family health masters (H/Mum/Dad) · KOBENA/NENYI incident files · CONTENT_PERFORMANCE_2026-11-28 · ROAD_INCIDENT_20261129
**Coverage:** ✅ Full window 24 Nov–29 Nov (weekly period ending Sun 29 Nov); the SILENT WEEKEND data gap (25–28 Nov caregiver reports missing) is itself a headline finding this week

---

## 1. EXECUTIVE SUMMARY

A week where **one big bulk clearance sale masked a thin, poorly-logged sales week, while the family-health reporting pipeline broke not once but three ways at once.** The single most serious finding: **Mum (92) went from a recovered reporting chain (all of 20–24 Nov captured) to a full-week blackout — no caregiver report since 24 Nov 20:09, leaving 6–7 unaccounted days (25–29 Nov + the older 18–19 Nov) for a post-fall, post-hypertension patient.** Crucially, this was NOT the WA-adapter-off crash of prior weeks — the WhatsApp bridge was PASS-ISH / connected all week. The chain went silent because **no one (H) drove a catch-up after the backfill, and no delivery/verification loop re-paged it.** The ``checkin-mum`` flooder that was meant to be the safety net was STILL enabled and STILL emitting ~50 empty-run files/day (day ~14 of the flooder storm across two jobs) — a running but useless alarm.

On the systems side, **the two flooders (FB poster `5128ceaa` + checkin-mum `c3db50`) dominated cron output all week (~100 junk runs/day)**: the FB one got a genuine FIX on 27 Nov (H sanctioned 5/day, queue refilled to 600 Jiji items), which decoupled it from being noise; checkin-mum stayed enabled and must finally be killed. **H's self-health record continued compounding debt: food diary silent to a 16-day gap, no fresh vitals in ~97 days, Renerve Plus unmedicated 62+ days, blood-work labs never drawn, dental unlogged.** Dad's winter-jab window closes ~6 Dec and is STILL unbooked.

On the business side, **the Ske-man bulk clearance (GHS 3,440 / ~95% margin, 25 Nov) validated the warehouse-turnover strategy — the best single-week evidence yet that clearing non-moving stock in bulk works.** But the CFO picture was weak otherwise: **only 2 of the window's sale days logged cleanly (24 Nov 500 + 25 Nov 3,440), with 4 working-day rows (17/20/26/28 Nov) still missing** and Hagija's GH₵4,000 overdue now ~4 weeks. **A NEW family-safety incident emerged on 29 Nov: the boys (Kobena + Nenyi) rode off unnoticed onto roads — Kobena has zero danger awareness — requiring an immediate privilege-pause + training + GPS/airtags plan.**

**Headline: the reporting machinery that was restored and the platform that was healthy both failed to warn — because a once-recovered chain relaPsed silently and the alarm cron was never actually killed; the business landed one excellent bulk sale but the ledger discipline debt and receivable wait persist; and a road-safety incident re-centred the priority list on the kids.**

---

## 2. PATTERN ANALYSIS

### PATTERN A — Mum's care-report chain: recovered (24 Nov backfill) → silently blacked out a FULL WEEK (🟢→🔴 REGRESSION, highest priority, and this time NOT a bridge fault)
- ✅ **Managed expectation first:** 24 Nov closed a ~6.6-day chain gap by ingesting 13 backlog reports (20–24 Nov) from Stephanie's inbox at 13:53–14:04 — this was a celebration-worthy recovery.
- 🔴 **Then it collapsed again:** last inbound caregiver report = **24 Nov 20:09**. 25, 26, 27, 28, 29 Nov ALL missing, joining older 18–19 Nov → **6–7 unaccounted days in ~1.5 weeks** by 29 Nov. STEPHANIE_SILENT_INTAKE stayed at **0 unprocessed of 70** — nothing queued, so this is a *delivery/capture* failure, not an intake one.
- 🔍 **ROOT CAUSE — different from last week:** the **WhatsApp bridge was healthy all week** (PASS-ISH 24 Nov, creds fresh, "WhatsApp delivering" 28/29 Nov). So the blackout is **not a platform outage** — it's the *absence of a paging/verification loop that forces delivery* once a silent day is detected. The 25–28 Nov gap was known-by-26 Nov (each daily insight flagged it) but **no action drove the catch-up**; by 28 Nov the escalation ("H call Stephanie 0548236698 TODAY") was raised but no call appears logged by 29 Nov.
- ✅ **Medical record that IS captured stays healthy:** BP streak clean across every reading (9→13→14→16→20→21→22→23→24 Nov, all low-normal; last 24 Nov 122/85·P80·T36.4); **Furosemide stop-rule (<100/>140 RIGHT arm) never fired**; no 24 Oct perceptual-episode recurrence; no new falls/pain.
- ⚠️ **Standing medication/stock hazard persists:** **Imodium STILL not restocked (12+ wks open since 8 Sep)** against a 23 Nov 3×-watery-stool episode + **Na 161 🚩 + Furosemide** = real dehydration risk if it recurs. Na recheck labs overdue since ~24 Sep. Kidney-capsule name/photo still not obtained.
- **Key insight — a "recovered" chain is not the same as a "reliable" chain.** The 24 Nov backfill succeeded because someone (H/Stephanie) was pushed to act; the subsequent week shows the process is still **human-driven, not loop-enforced.** Two independent cross-checks already exist in the design (daily synthesis flags silent days, STEPHANIE intake shows nothing queued) — but nothing *pages* at day-1 of a miss. **The 07:30–08:00 health-check cron proposed 2+ weeks ago is STILL not installed.**
- **Actionable fix (P0):** (1) **H call Stephanie 0548236698 TODAY** for a verbal catch-up + home-welfare check (92yo, unmonitored ~a week); (2) **restock Imodium NOW**; (3) install the standing **health-check cron with a silent-day pager** that fires on day-1 of a miss, not day-5; (4) schedule the Na recheck + kidney-capsule photo; (5) confirm 25 Nov exists and recover 18–19 + 25–29 Nov reports.

### PATTERN B — Flooder storm: FB poster FIXED + queue refilled (moot); checkin-mum STILL enabled & flooding (day ~14) (🚨 one resolved, one still open)
- 🟢 **FB Marketplace Batch Poster (`5128ceaa2c09`) — genuine fix mid-week:** H direct-raised on 27 Nov to **5 posts/day @10:00**, queue **REFILLED to 600 fresh Jiji items** (~120-day runway ≈ Mar 2027), daily ceiling enforced (`fb_daily_count_20261129 = 4/5`, 5th held on Halfords photo-preview fail = correct anti-velocity). The 0-post viewport debacle from prior weeks is resolved; the `[[FB_QUEUE_REFILL_27NOV26]]` + `[[FB_MARKETPLACE_POSTER_FIX_27NOV26]]` files document it. Still emits ~50 run-files/day (schedule needs normalization) but it is now doing real work.
- 🔴 **But `checkin-mum` (`c3db50`) STILL ENABLED and STILL flooding** ~50 empty WA-spam run-files/day (its job is a cruft that should never have existed once WA gateway is the path). **Killed-was-proposed daily since ~15 Nov — this is now ~day 14 of an open, trivially-actionable kill.**
- ⚠️ **New content-infra failure surfaced:** FB Business Page content-library capture **BROKEN ~10+ days (DNS + profile-mode, since ~18 Nov)** — the mandated real loop is dark; `FB_LISTING_PERFORMANCE` still unwired (all-0). Content engine STALE ~30d (newest week-2026-10-26, P-7 pending H sign-off) — this is Content-Bot's own priority.
- ✅ Jiji healthy: ~1,405 ads / 1,811 chats (+86); WA catalogue 601 items; Jiji→ledger report ran; lead nudger healthy.
- **Key insight — the most dangerous flooder is one that is still "configured" but useless, and a genuinely-broken poster that got fixed shows the fix is known and mechanical.** Both flooders were flagged daily for 2 weeks; one got owned by H (fix), the other is still a one-line cron disable.
- **Actionable fix (P1):** (1) **KILL checkin-mum `c3db50` NOW** — highest-leverage one-line hygiene fix still open; (2) normalize FB poster schedule so it fires 5/day not 50 runs/day; (3) fix FB Page capture cron (DNS + profile-mode) + wire FB_LISTING_PERFORMANCE; (4) content engine rerun + P-7 sign-off.

### PATTERN C — H self-health: food diary RED 16 days, structural debt keeps compounding (🔴 WORSENING, now barely moves)
- 🔴 **Food diary silent 14–29 Nov = 16-DAY RED GAP** (last clean log 13 Nov). No fresh vitals **~97 days** (single most overdue data point). **Renerve Plus ZERO — tremor unmedicated 62 days** (~295 GH reorder never placed). 31 Aug post-shock review undocumented 90d. Blood-work labs (1,075 GH panel) never drawn (requisition never reached Nita). Dental (12 Oct) outcome unlogged 48d.
- ⚠️ **AM headaches + sinus (22 Sep onset, ~66d) on ibuprofen 400 mg/day = cumulative GI/kidney risk until labs run** — this is the acute-risk line every day it stays unresolved.
- 🟢 **Positively unchanged:** no new acute onset since 29 Sep (**61 days clear**), no chest pain/dysphagia, pericarditis quiescent; exercise + clean meals resumed 13 Nov, tennis 26 Oct.
- **Key insight — the settled lesson, still unenforced:** H logs the **LEDGER** reliably (sales) but **not his own medical record**. The money-attached/owned-slot mechanism was proven on 13 Nov (diary resumed) and immediately relapsed. **The fix is to convert these into dated, money-attached deliverables — Renerve reorder + ONE clinic call (labs + dental + 31 Aug closure + fresh BP) — placed this week, not re-diagnosed.**
- **Actionable fix:** **fresh BP (97 days — no trip needed) + reorder Renerve + ONE meal log** are the three cheapest, highest-signal actions and have been un-done for weeks.

### PATTERN D — 2Real: one excellent bulk clearance (25 Nov 3,440) + chronic ledger/COGS/receivables debt (🟡 strategic WIN buried by recurring paperwork debt)
- 📈 **25 Nov (Wed) — the week's standout:** **GHS 3,440 / ~95%† / profit ~3,240†** — **Ske-man bulk buyer**: 10 Amazon bags + 10 non-working TVs + 4 carpets + table + 4 garden machines (3,000) + double sink (300) + spray (10) + Jiji back-roller massager (130). **This is the strongest evidence yet that the warehouse-turnover/clearance strategy works** — clearing obsolete/faulty stock in bulk at ~95% margin beats the slow as-is drain. (†Margin recalculates once bulk COGS is confirmed — "cost TBD".)
- ⚠️ **In-log date CONFUSION:** row entered as "27/11/26 Wed" — weekday Wed = **25 Nov** ⇒ confirmed date typo; **correct to 25/11/26**.
- 📉 **CFO otherwise thin:** window shows only 2 cleanly-logged sale days (**24 Nov 500/82%** Gorilla Black tape + Pizza Peel; **25 Nov 3,440 clearance**). **4 working-day rows still MISSING: 17, 20, 26, 28 Nov.** (Sun/Mon=day-off rule correctly applied — not gaps.) CFO total ≈ GHS 3,940 over 2 logged days + 4 unfilled rows this window.
- 🧾 **COGS gaps accumulating every working day:** Ske-man bulk cost, ironing board, Hagija toys, white paint, 08/11 grinder price (700 vs 70).
- 🔁 **Receivables STALE:** **Hagija GH₵4,000 overdue ~4 wks (DO FIRST)** · Joycelyn 2,500 · **VAT Form 10-M STILL UNCONFIRMED** · WA Ads dark ~39d · Olymech RFQ ~55d · Dunlop + Sony ad closures pending (sold 06/11) · Eva Xbox One Kinect lead (replied 06:18, awaiting reply).
- ✅ **Channels strong:** WA catalogue 601 items · Jiji ~1,420 listings · lead nudger healthy · 4 FB buyer replies pending verification (Stephanie fryer 1,000; King subwoofer 630; Baafi saw 400; Steve laser level 750).
- 🎄 **Christmas gap re-scan:** gap **279→280 (+1)** — pace off-track vs the Dec 10–23 buying peak (25 days out); **John pace push** needed (top items: Blyss intercom 1,800 · Bosch GBM 13-2 1,800 · B&D drills 1,700/1,600).
- **Key insight — this is now a four-week-running pattern:** channels/automation are fixed and health; **the constraint is ledger-data-entry discipline, COGS capture, receivables follow-through, and VAT closure.** A single strong clearance day can mask a week, but 4 unlogged working-days + daily missing COGS actively undercut every CFO view. The designed **COGS-reconciliation cron (Tue–Sat 09:00)** was proposed and STILL not installed.
- **Actionable fix:** (1) log 17/20/26/28 Nov + confirm Ske-man bulk cost; (2) **chase Hagija 4,000 first** (oldest money out) + Joycelyn + VAT(Kath); (3) install the COGS-reconciliation cron; (4) John: fill the Christmas gap (280 & growing); (5) verify 4 FB buyer replies; (6) faulty-grinder repair-bench decision (cost model says fix fetches 500–700 vs ~250 as-is).

### PATTERN E — Kids: ROAD-SAFETY incident 29 Nov — NEW, highest family-safety priority (🚨)
- [[ROAD_INCIDENT_20261129]]: **Kobena (~12, ASD) + Nenyi (~10) left H's house UNNOTICED** on bike/scooter toward grandma's; **Kobena OUTRODE Stephanie — panic; both safe.** Kobena shows **ZERO danger awareness** (cannot be trusted near roads unsupervised); Nenyi's first ever solo outing.
- Fully-mapped fix already exists: **lock bikes/scooters (paused privilege) · teach "tell a named adult + wait for yes" to both · practise "stop" as a real command (aligns with speech functional-words target) · GPS/airtags on bike+scooter (cheap Jiji option) · Stephanie protocol: CALL H, don't chase · separate praise for Nenyi (he did tell grandma).**
- ⚠️ [[NENYI_SLEEP_DISTURBANCE_20261127]]: night waking, laptop in bed, bad dreams, anxiety — blue-light + avoidance loop; **screen-out before bed pending.**
- **Key insight:** two incidents across two consecutive weeks (road safety + sleep) at ages ~10–12 signal **a supervision-bucket change, not one-off lapses.** When a kid is old enough to ride out alone but has no danger awareness, the fix is structural (GPS, privilege-pause, one-named-adult rule), not a scolding.
- **Actionable fix (P0, alongside Mum):** execute the [[ROAD_INCIDENT_20261129]] checklist this week; Nenyi screen-out before bed.

### PATTERN F — Dad (Robert, 92, UK): winter-jab window (~6 Dec) closing, STILL unbooked (🟠 time-critical)
- 🔴 **Winter flu+COVID jabs STILL unbooked — window closes ~6 Dec (~1 week left).** **ONE GP call closes 4** (foot result, AAA diameter + scan, PSA policy, jab booking). WhatsApp PASS-ISH → check-in retry now possible.
- **Key insight — this is now the THIRD consecutive weekly learning calling out the same one-call-to-close-4:** the fix was identified repeatedly and never executed. With the bridge healthy, the only blocker is H making the call.
- **Actionable fix:** **book/complete the ONE GP call THIS WEEK before the 6 Dec jab window closes.**

### PATTERN G — System/Security: largely STABLE audits; MATRIX_HOME_ROOM toggled; flooder debt persists (🟡)
- ✅ **Audits 26/28/29 Nov PASSED** (TG token VALID @Ogaitchhermesbot, gateway live — PID 17840→22768→28596 churn, 0 backup .env copies, google ACLs clean, no InvalidToken / provider 4xx). 24 Nov audit FAILED (transient provider unreachability 07:49 — not a security issue).
- ⚠️ **MATRIX_HOME_ROOM UnscopedSecretError:** recurred 26 Nov → cleared after `hermes gateway restart` (28 Nov PID 22768) → **RECURRED 29 Nov (PID 28596)** → run `hermes gateway restart` again; the see-saw suggests a config/value that survives restarts.
- ⚠️ **Persistent (3+ cycles):** Nous Portal revoked (`hermes auth add nous`) · dual-root token divergence (stale 13-char `~/.hermes/.env` placeholder) · 24/55 silent cron targets · dead-thread Mom jobs (123286468→424) · multiplex dup-credential · `allow_all_users: true` · runtime `.env`-reader senders.
- ✅ **Backup VERIFIED Sun 23 Nov 03:56** (16,270 files / 3,503 dirs / 0 errors); **next backup today Sun 30 Nov 23:03.** GitHub-memory-backup ran 29 Nov (commit `aeafb1c`, 68 files, clean). Google Workspace multi-account LIVE (sat-nav: default=2real, paapa, oghb).
- 🗂 Sessions: overwhelmingly cron — **no interactive H conversation all week** (H absent from the loop across the whole review window).

---

## 3. CROSS-WEEK PATTERNS & LESSONS

1. **A "recovered" reporting chain is worse than useful only if it stays recovered — resilient = loop-enforced, not human-effort.** Two consecutive weeks now end with Mum's chain silent ~5–7 days. Last week it was a bridge fault; **this week the bridge was HEALTHY and it STILL blacked out** — proving the single-point-of-failure is no longer the adapter, it's the missing silent-day pager and the un-installed health-check cron. **Fix the loop, not the channel.**
2. **"Flagged daily" is not "fixed."** Both flooders were called out in every daily insight for ~14 days. One got owned by H and genuinely fixed (FB poster + 600-item refill); checkin-mum is still a one-line disable that no one executed. **The daily-synthesis job reliably DIAGNOSES; it does not EXECUTE. Every recurring fix needs an owner + a due date, shipped in the same week.**
3. **H's ledger vs health-record asymmetry is unchanged and now ~4 months in.** Sales get logged; his own medical record sits at 16-days food gap, 97-day-no-vitals, 62-day-unmedicated-tremor, labs-never-drawn. **Convert health to dated, money-attached deliverables — that mechanism is proven.**
4. **The warehouse-clearance strategy is validated.** 25 Nov 3,440 @~95% (Ske-man bulk: 10 bags + 10 non-working TVs + 4 carpets + 4 garden machines + sink) is the best return-on-dead-stock evidence yet — **worth a deliberate, repeatable playbook (identify slow SKUs, price-to-move-bulk, target scrap/dealers) rather than ad-hoc.**
5. **Chronic cash-paperwork discipline is the true business constraint (4 weeks running).** Channels/automation are done; ledger gaps, daily COGS holes, stale receivables (Hagija ~4 wk, Joycelyn), and unconfirmed VAT are what undercut every CFO view. **The COGS-reconciliation cron + RECEIVABLES.md proposals remain unimplemented.**
6. **Kids are entering a supervision-bucket change.** Road-safety + sleep incidents within a week → structural fixes (privilege-pause, GPS, one-named-adult rule, screen-out) beat scolding.

---

## 4. ACTIONABLE IMPROVEMENTS (Prioritised)

**P0 (health + family safety, do first):**
1. 👵 **H call Stephanie 0548236698 TODAY** — verbal catch-up + home-welfare check; Mum unmonitored ~a week. **Restock Imodium (12+ wks out).** Recover 18–19 + 25–29 Nov reports; confirm 25 Nov exists.
2. 🚧 **Kill checkin-mum cron `c3db50` NOW** — highest-leverage open one-liner, day ~14. Normalize FB poster schedule (5/day not 50 runs/day).
3. 🧒 **Execute [[ROAD_INCIDENT_20261129]] checklist:** lock bikes/scooters, GPS/airtags, one-named-adult rule, practise "stop"; Nenyi screen-out before bed.
4. 🖥️ **`hermes gateway restart`** (MATRIX_HOME_ROOM recurred 29 Nov); **install the silent-day health-check pager + the 07:30–08:00 WA health-check cron.**

**P1 (health, business paper):**
5. 🍽️ **H:** fresh BP (97d, no trip needed) + reorder Renerve (~295 GH, 62d zero) + ONE clinic call (labs 1,075 + dental + 31 Aug) + one meal log — dated deliverables this week.
6. 👴 **Dad ONE GP call BEFORE ~6 Dec** (foot + AAA + PSA + jabs).
7. 💰 **Chase Hagija 4,000 (first) + Joycelyn 2,500 + VAT(Kath)** · log 17/20/26/28 Nov · confirm Ske-man bulk COGS · **install COGS-reconciliation cron (Tue–Sat 09:00, `0 9 * * 2-6`)**.

**P2 (business/content):**
8. 🎄 **John: fill the Christmas gap (280 & growing)** — Blyss intercom, Bosch GBM 13-2, B&D drills.
9. 🔁 **Content engine rerun (~30d stale) + P-7 sign-off** → pre-approved assets; fix FB Business Page capture (DNS + profile-mode) + wire FB_LISTING_PERFORMANCE.
10. ✅ Verify 4 FB buyer replies; faulty-grinder repair-bench decision; WA Ads renew-or-kill (~39d); Olymech RFQ; Daewoo re-submit; Dunlop+Sony ad closures.

**P3 (housekeeping):**
11. 24/55 silent cron targets · 2 Mom jobs → thread 424 · stale `~/.hermes/.env` placeholder · `allow_all_users` · multiplex dup-credential · `hermes auth add nous` · Jiji 1,413 zoning (John) + close sold · Taiwah Christmas reel un-HOLD (needs H context).

---

## 5. SCORECARD (week 24–29 Nov)

| Domain | Grade | Δ | Read |
|--------|-------|---|------|
| Mum health chain | **F−** | ▼▼▼ | recovered 24 Nov → blacked out again; 6–7 unaccounted days, NOT a bridge fault |
| H self-health | **F−** | ▼ | 16-day food RED, 62d Renerve-zero, ~97d no vitals, labs never drawn |
| Dad | **C−** | ▼ | jab window ~1 wk left, STILL unbooked (3rd week calling it) |
| 2Real business | **C+** | ▲ | Ske-man 3,440 clearance validates turnover play; but 4 unlogged rows + stale receivables |
| Channels/Automation | **C+** | ▲▲ | FB poster FIXED + 600-item refill; checkin-mum still flooding; FB page capture dark 10+d |
| Security | **B+** | − | audits held; MATRIX_HOME_ROOM toggles; Nous revoked persists |
| Content | **D+** | ▲ | engine STALE 30d, P-7 unapproved, FB page unmeasurable |
| Kids | **C−** | NEW🚨 | ROAD-SAFETY incident 29 Nov; Nenyi sleep disturbance; fix mapped |
| System reliability | **C** | − | backup ok; flooder + MATRIX oscillation; no interactive H session |

**Week in one line:** the machinery that should have paged Mum's relapse into a full-week blackout didn't — because a recovered chain wasn't loop-enforced and the alarm was never killed — while the business finally proved its warehouse-turnover play with a 3,440 clearance, and a road-safety incident re-centred the priority list on the kids. **Nearly every fix on this page has already been proposed once; this week's task is execution, not another diagnosis.**

*Sources: INTEGRATED_INSIGHTS 24/26/27/28/29 Nov · CFO_DASHBOARD · daily-sales-log · security audits 24–29 · CONTENT_PERFORMANCE 28 Nov · ROAD_INCIDENT_20261129 · NENYI_SLEEP_DISTURBANCE_20261127*