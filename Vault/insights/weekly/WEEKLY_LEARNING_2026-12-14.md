---
title: WEEKLY LEARNING — 2026-12-14
date: 2026-12-14
period: 2026-12-07 → 2026-12-13
type: weekly-synthesis
tags: [weekly, learning, synthesis, patterns]
aliases: [WEEKLY_LEARNING_2026-12-14]
---

# WEEKLY LEARNING — 7–13 Dec 2026

**Generated:** 2026-12-14 (Mon, weekly-learning-review)
**Source:** INTEGRATED_INSIGHTS_2026-12-07 → 2026-12-13 (7 runs)

---

## 1. Week in one line

Mum's furosemide outage + perceptual-episode cluster and an **unsigned Mengistu tenancy that became effective anyway** were the two dominant risks; the system stayed green (8th stable security window) but a **9-day-old duplicate-scheduler echo** and **recurring WhatsApp/credential drift** are the standing self-inflicted drains.

---

## 2. Patterns that repeated across the week

### 🔴 Persistent risk patterns (escaped closure)
- **Mum furosemide OUT ~10–11 days all week** (flagged 7, 8, 9, 10, 11, 12, 13 Dec). Dr Morris SAME-DAY escalation on the perceptual-episode cluster (5 Dec 03:12 + 6 Dec midnight) sat ACTIVE every single day — the single call to Stephanie (0548236698) was the #1 action in all 7 reports and still not confirmed closed.
- **Mum care silent gap widened to 6 days** (8–13 Dec) → past the >5-day redline; only 7 Dec fully captured.
- **H personal-health data drift** — the ONE-LEVER was unchanged and never executed across the whole week: food diary 26→30 day gap, no fresh vitals 108→111 days, Renerve Zero 72→76 days, tremor unmedicated. Longest consecutive regressing run on record (13–17th — reports even disagreed on the count).
- **Sales ledger lag** — missing rows were flagged daily (03–05/08 Dec + 17/20/26 Nov). Only 09 (=455), 10 (=1,230 Ignatius), 11 (=30 Noah) got logged. Week drifted ~1,715 vs 12,500 target.
- **Christmas gap NOT closing** — ~279 → 271 (−8 in 7 days; needs 6+/day, achieved ~1.1/day). Off pace the entire week.
- **Real-estate closing discipline** — Mengistu 19 Melford: move-in Sat 12 Dec passed with **AST still unsigned** (day-2 exposure), no £1,800 first-month rent taken, no deposit decision, no RTR/gas/EPC. Landlord obligation exposed by doing a diligent AST review *after* the start date.

### ⚙️ System-level recurring drains (self-inflicted)
- **Duplicate-scheduler echo (day 1→9):** two jobs (checkin-mum c3db50 + FB poster 5128ceaa) produced 50 zero-byte / 50 stale-echo outputs **every day ≈ ~100 junk outputs/day** from zombie schedulers replaying old prompts. Kill-flag sat 8+ days unanswered; the real FB poster (now 16/day sanctioned) was conflated with the echo. Lesson: a duplicate scheduler is a distinct class of failure from a failing job — treat it as its own work item.
- **WhatsApp reliability flip-flop:** bridge chat `Cannot connect 127.0.0.1:3000` / reconnect-timeout (7, 9, 13 Dec) and catalogue Business web session logged out→QR wall (10 Dec) → **recovered to 864/864 by 13 Dec**. Recurring 2-day oscillation between DOWN and healthy; blocks real check-ins (Dad/Mum/Matthias/Kyei).
- **Credential source drift — silent delivery failures:** 4 checkin scripts (`ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`) read the **dead 13-char `~/.hermes/.env`** token instead of the live AppData token → their Telegram deliveries fail silently. Flagged 11, 12, 13 Dec as ELEVATED/persistent but not fixed. Also exposed: some checkin scripts read the sat-nav `.env` in `mission_control.py` (L113).
- **Dead `~/.hermes/.env` 404 token + 24/55 silent-deliver jobs + dup TG credential across content-buddy/sat-nav** — standing housekeeping never actioned.

### ✅ Positive, worth repeating
- **FB pipeline clean and scaling:** 8/8 every day 7–12 Dec, ramp ceiling 8/day → **16/day from 13 Dec (H directive, held to 27/12)**, 0 abort signals, bursts ≤3 with pauses, slopcheck passing. A disciplined ramp that is now a reliable revenue channel.
- **WA catalogue COMPLETE — 864/864** by 13 Dec (+244 that day; the 0-byte `photos/14328987.jpg` re-downloaded & fixed; queue contamination recovered via `wa_post_one.py`). This was a hard, fast win.
- **Jiji catalog refresh restored** (1,425→1,445, no longer stale) and **Lead Nudger recovered** (42 sent, 0 failed on 13 Dec; 20/20, 7/7 verified earlier).
- **Security posture held green through all 8 audits** — 0 FAIL, 0 credential-compromise markers; token valid, 0 backup .env copies. The system layer is fundamentally sound; the weakness is housekeeping + process.

---

## 3. Key learnings / root causes

1. **The most-critical action being under-executed is an escalation to a person (1 call), not an automation fix.** Furosemide restock + confirm Dr Morris informed sat verbatim #1 for 7 straight days and never closed → a daily flag repeated without a hard owner/hold is not enough. **Learning:** for a single human action, escalate the format — a phone-call reminder as its own non-repeating item with a due time, not a bullet inside a big list.
2. **Sign the tenancy before the start date, or the exposure is yours.** AST review happened on the move-in day. Landlord-tenant law gives the tenant possession on commencement regardless of paperwork; the landlord absorbs the risk. **Learning:** run closing/pre-commit checklists against the *start date − N days*, not day-of.
3. **A zombie scheduler is distinguishable from a failed job** — byte-identical stale echo vs. real failure output. Don't merge "kill the echo" with "fix the real job"; they need different owners.
4. **Credential drift is the #1 cause of silent delivery failure** (dead token path in scripts). A token that is valid in one profile is worthless if 4 scripts point at the wrong file — scan for *hardcoded token paths* in scripts during audits, not just the tokens themselves.
5. **Personal-health tracking decays silently without a live/human trigger** — H's one-lever sat 111 days unconsummated precisely because it's "auto-degrading" (no fresh input) and no single owner forces the BP reading. Same failure as #1: no declarative paper-trail owner.
6. **Sales pace can't be managed on a drifting ledger** — ~7 missing work-day rows made the week "blind" and understated (1,715/12,500). Daily row logging is cheaper than a weekly reconstruction.

---

## 4. Actionable improvements (next week)

### 🔴 Critical / must-close
1. **Mum:** H calls Stephanie 0548236698 ONCE with a defined checklist — furosemide restock, Imodium, obtain 8–13 Dec reports, confirm Dr Morris informed + review of the perceptual-episode cluster. Log confirmation with a message id / receipt in MUM_MEDICAL_MASTER. Do not re-flag daily; fix once.
2. **Mengistu/19 Melford:** sign/formalize AST (add clause 5.10, clean track-changes, resolve inventory / 5.4 headlease) or explicit written exposure memo; no keys / further documented tenancy days without a signature. Backfill any pre-start RTR/gas/EPC evidence.
3. **Kill the duplicate-scheduler echo** (c3db50 + 5128ceaa zombie) → find and disable the ONE duplicate scheduler writing junk outputs; keep the sanctioned real FB poster (16/day). Cap WA catalogue job (`18cee69a1011`) to 1×/day.
4. **Log the 12 Dec sales row** and reconcile the missing 03–05/08 Dec + Nov gaps; re-anchor the weekly target.

### 🟡 High
5. **Re-point the 4 checkin scripts** + `mission_control.py` to the live token (end the silent 404-delivery class), then delete dead `~/.hermes/.env`; fix dup TG credential + the 24/55 silent-deliver jobs.
6. **WhatsApp hygiene:** reconnect the chat bridge (127.0.0.1:3000 / websocket module), confirm catalogue session stays logged-in (it reverted mid-week).
7. **H one-lever, with an owner:** one BP reading + one Renerve reorder + one logged meal this week. Assign a specific day and time.
8. **Dad:** one GP call (Dulwich 020 8693 2727) — UK flu record highs (~5,800/day, over-75s worst-hit), jab window is NOW before Christmas travel.
9. **Christmas:** John to hit 6+/day listings or the 271 gap stays — Lux TOP+ window ends Wed 16 Dec; source locally (UK order deadline passed).

### 🟢 Medium
10. Receivables chase: Hagija 4,000 · Joycelyn 2,500 · Ignatius 1,230 (verify shelf stock − Zobaze mismatch before dispatch) · laptop 300 (get buyer name/number) · WA Ads renew-or-kill (~56d dark) · Fluid CC payment due Mon 15 Dec.
11. Farm: decide Mustapha pay/days/residence; confirm Kanzoni bee-check trip (last inspection 20 Sep → ~12 wks) + K-NEW1–3 delivery verify; reactivate farm crons.
12. Restart the Sunday content engine (stale ~6 wks, last board week-2026-10-26); run the weekly backup (due).

---

## 5. Standing open loop (moved forward)

| Item | Status |
|------|--------|
| Mum furosemide + Dr Morris escalation | 🔴 OPEN (10–11d) |
| Mengistu AST signing | 🔴 OPEN (day 2 exposure) |
| Flooder echo kill | 🔴 OPEN (day 9) |
| H one-lever (BP/Renerve/meal) | 🔴 OPEN (~111d) |
| WhatsApp bridge/catalogue hygiene | 🟡 OPEN |
| 4 scripts dead-token fix | 🟡 OPEN |
| Sales ledger reconciliation | 🟡 OPEN (~7 rows) |
| Christmas 271 gap | 🟡 BEHIND PACE |

*Saved: Vault/insights/weekly/WEEKLY_LEARNING_2026-12-14.md*