# MEMORY.md

Durable facts from periodic daily-processing runs.

_facts below are limited to verified findings. Last refreshed: 2026-12-03 (Thu)._

## 2026-12-03 Consolidated (Thu) — PRUNED over 2 Dec
- 👵 **Mum: NO new care reports 2–3 Dec — SILENT 2 days; chain HOLDS through 1 Dec full-day only (BP 118/78 · P80 · T36.4 first since 24 Nov ✅; AVS ✓ 1:30pm). Unlogged ≈7 days: 25–29 Nov + 2–3 Dec. 🟡 Back pain RECURRED 1 Dec 11:32am (refused massage/ointment) — status unconfirmed. Imodium OUT 12+ wks (8 Sep); Na 161 🚩; Na-recheck labs unconfirmed; Kenus-spa open; masseuse cadence unknown.** → ⛔ **ESCALATION STANDS: H call Stephanie 0548236698** (live catch-up closes ~7-day gap + back pain + Imodium).
- ✅ **2Real: Wed 02/12/26 row LOGGED — 1,710 GHS · 72.5% · profit 1,239** (2× Erbauer 10m tape 850 w/ 50-disc, Yale lock 550, banner 300, spray 10). 🔴 **03/12/Thu row MISSING (working day)** + 17/20/26 Nov still missing. FB posted 5/5 (13:08) · WA cat 15 committed 13:45, 16:53 retry-error · Jiji→ledger 04:30 dry-run flag (27 left-Jiji). Hagija 4,000 OVERDUE (chase brother) · Joycelyn 2,500 · VAT 10-M · WA Ads dark ~48d · Olymech RFQ ~64d.
- 📦 **Channels:** Jiji 1,416 live / 1,452 ledger (**27 left-Jiji → mark SOLD/relist; 1,443 unzoned — John**) · WA cat 688 (196 q, near complete) · FB poster 5128ceaa sanctioned 5/day (queue COMPLETE; **886 price-drop candidates await H OK**) · **checkin-mum c3db50 STILL ENABLED ~1 output/min → KILL** · checkin-dad + Jiji nudger FAILED 10:06–10:09 (provider offline, transient) · WA Ads renew-or-kill.
- 🦷 **H (52): 20-day food-diary gap (since 13 Nov; 21d by 4 Dec 00:30).** Renerve ZERO ~66d · 31 Aug follow-up ~94d · labs (1,075 GH) pending · dental ~52d · **no vitals ~101d (24 Aug)** · 🟢 65 days acute-free. ONE-LEVER: BP today + reorder Renerve + one meal.
- 👴 **Dad:** checkin-dad FAILED 10:09 (provider offline, transient) · winter jabs unbooked (window ~6 Dec) · ONE GP call closes foot+AAA+PSA+jabs.
- 🔒 **Security 12-03 audit 🟡 ATTENTION (saved [[SECURITY_AUDIT_2026-12-03]]):** TG token VALID (getMe ok), **0 backup .env copies**, WA+TG connected, gateway PID 24352 stable since 29 Nov, workspace .env-reader scripts FIXED (0 matches, was 21). ⚠️ **MATRIX_HOME_ROOM err RECURRED 07:57 → `hermes gateway restart` STILL PENDING** · **Nous Portal REVOKED (refresh-token reuse) → `hermes auth add nous`** · **sub-profile TG (content-buddy, sat-nav) FATAL duplicate-credential** · stale 13-char `~/.hermes/.env` · 24/55 silent targets.
- 🖥️ **System:** Dec 3 mid-morning provider-offline blip (10:06–10:09) hit checkin-dad + Jiji nudger only · **cron.provider fix from 30 Nov HOLDS** (openrouter, wrap_response false, 82 flash + 6 pro) · **backup verified Sun 29 Nov; next due Sun 6 Dec 23:03** · flooders c3db50 + 5128ceaa ~1 output/min cron-output noise · session window = cron-only · **0 new request_dumps to archive (118 in .archive/)**.

## Superseded daily detail (28–30 Nov) — pruned
- Full per-day detail preserved in `Vault/insights/INTEGRATED_INSIGHTS_2026-11-2X.md`, `INTEGRATED_INSIGHTS_2026-12-02.md`, `INTEGRATED_INSIGHTS_2026-12-03.md` and `Vault/Daily/2026-11-2X.md` / `2026-12-02.md` / `2026-12-03.md`. Carried forward as standing rules: Sun/Mon days-off rule, kidney-capsule=Dr Morris (powdered), FB-poster SANCTIONED 5/day + flooding, checkin-mum to kill, Hagija/Joycelyn, VAT 10-M, WA catalogue, TAIWAH exit-narrative ban, faulty-grinder pattern, slopmonster untracked dir.

## Standing rules & durable facts (NOT day-specific)
- **SOURCING POLICY (H 24 Oct 2026):** non-stock customer requests INTERNAL-ONLY → hold → `sourcing_log.json` → research → H approves → nothing leaves 2Real.
- **SALES RULE (H 16 Nov 2026):** Sun + Mon = H days off — NO sales expected; missing rows are NOT gaps, never chase; only log if a sale genuinely happened. Working week Tue–Sat.
- **Mum med rules:** Furosemide 20mg — STOP/HOLD if BP <100 or >140 (RIGHT arm, standardise). Kidney capsule = AVS Dr Morris med, taken powdered in water (liquid NOT taken). Phase-out list (Na 161 / K 5.48): banana, orange, pineapple, groundnut, butter, grains, smoked fish. 24 Oct perceptual episode → Dr Morris SAME DAY if recurs.
- **FB doctrine (standing):** 2Real FB Marketplace = H's personal, manually-published; agent holds system-side (Jiji/WhatsApp) only. Page posts = scheduled lane via Professional Dashboard. 27 Nov: batch poster 5/day @10:00 ceiling + 600-queue refill (`FB_QUEUE_REFILL_27NOV26`).
- **Meta agent trial (NEW 6 Nov):** TEST MODE awaiting first clean trading week; rollback = re-enable Hermes f3228b7ede78 + reactivate whatsapp-customer-gate.
- **Content doctrine (H 17 Nov 2026):** NO exit/no-longer-importing/clearing framing in any reel — goods sit in a RENTED shop; no invented scarcity deadlines. TAIWAH Christmas brief ON HOLD. Taiwah face LOCKED to MASTER_LOCK.png.
- **Cron provider doctrine (30 Nov 2026):** sat-nav uses `cron.provider=openrouter`; agent crons inherit — never set `model.provider` to a provider without a key; check `profiles/<name>/config.yaml` after large config changes.

## Archived (before 2026-11-08)
- Daily consolidation entries 2026-08-18 → 2026-11-07 pruned. Full detail in `Vault/insights/` + `Vault/Daily/`.

## System
- Canonical vault path: `C:\Users\User\.hermes\workspace\Vault\`.
- Stephanie nursing master files: `Vault/business/2real/Nursing/` (elder-care skill; contact topic 424).
- Python full path: `C:\Users\User\AppData\Local\Programs\Python\Python314\python.exe` (uv-managed cp311 on PATH).
- **Current live state (03 Dec 2026 EOD):** **Mum SILENT 2–3 Dec; chain through 1 Dec; ≈7 days unlogged; ESCALATION STANDS (call Steph 0548236698)** · **H food gap 20d RED, vitals ~101d, Renerve ZERO ~66d** · **2Real: 02 Dec LOGGED 1,710/72.5%, 03 Dec UNLOGGED; Hagija 4,000 OVERDUE** · **cron.provider fix HOLDS (82 flash + 6 pro)** · **SECURITY 12-03: TG VALID, 0 .env, gateway up; MATRIX err → restart pending; Nous revoked → re-auth; c3db50 STILL ENABLED → KILL** · **backup verified 29 Nov, next 6 Dec** · Jiji 1,416/1,452 · 27 left-Jiji · 1,443 unzoned.
- Integrated-daily-synthesis job (`5 22 * * *` daily) present and healthy; delivers to Telegram topic 20 (Memory Review, chat -1003784520976).
