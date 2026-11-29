# MEMORY.md

Durable facts from periodic daily-processing runs.

_facts below are limited to verified findings. Last refreshed: 2026-11-28 (Sat EOD)._

## 2026-11-28 Consolidated (Sat, EOD) — PRUNED over 27 Nov
- 💼 **2Real: FB Marketplace Batch Poster SANCTIONED 5 posts/day @10:00 (H 27 Nov) + QUEUE REFILLED 600 fresh Jiji items (~Mar 2027 refill). Daily ceiling ENFORCED (fb_daily_count=5).** 🔴 **BUT 5128ceaa fires ~1 run/min → ~50 outputs/day (runaway loop — normalize).** 🔴 **checkin-mum c3db50 STILL ENABLED + firing ~50 runs/day (empty WA-spam) — KILL.** 🔴 **FB Page content capture BROKEN 10 days (DNS+profile-mode since ~18 Nov) — the mandated real loop is dark.** FB_LISTING_PERFORMANCE still unwired. Jiji ~1,405 ads / 1,811 chats (+86) · WA catalogue 601 items (+2/wk).
- 💰 **25 Nov = Ske-man bulk CLEARANCE 3,440 GHS / ~95%† / profit ~3,240†** (COGS ~186 EXCLUDES bulk, cost TBD). Row dtd "27/11" = weekday Wed ⇒ **25 Nov (typo)**. → **17 + 20 + 26 + 27 Nov rows UNLOGGED (4 working gaps) + 28 Nov due.** Warehouse-turnover strategy working.
- 👵 **Mum: 🔴 silent-report gap — no inbound since 24 Nov 20:09 (25–28 + 18–19 Nov = 6 unaccounted days).** Last vitals 24 Nov **BP 122/85 · P80 · T36.4** (diastolic high). BP streak clean all captured; **Furosemide stop-rule NEVER fired.** ⚠️ **Imodium OUT (11+ wks; 23 Nov diarrhoea ×3)**. Na recheck labs overdue · Kenus-spa ask open · **ACTION: H call Stephanie 0548236698.**
- 🦷 **H (52): 15-day food-diary gap (14–28 Nov).** Renerve ZERO ~62d · 31 Aug review ~90d · labs (1,075 GH) pending · dental ~48d · **no vitals ~97d**. 🟢 60+ days acute-free.
- 👴 **Dad:** winter jabs unbooked (window ~6 Dec) · ONE GP call closes foot+AAA+PSA+jabs. WhatsApp PASS-ISH retry possible.
- 💰 **Hagija 4,000 OVERDUE 27d (DO FIRST)** · Joycelyn 2,500 · VAT 10-M UNCONFIRMED · WA Ads dark ~39d · Olymech RFQ ~55d · faulty-grinder decision open. TAIWAH reel ON HOLD (17 Nov ruling) · face LOCKED MASTER_LOCK.png.
- 🔒 **Security 28 Nov 09:10: 🟢 STABLE** — TG token VALID (getMe), gateway **PID 22768** alive (restart; MATRIX_HOME_ROOM err **CLEARED** — improvement over 26 Nov), **WhatsApp delivering**, **0 backup .env**, no InvalidToken (historical only), no provider 4xx. Persistent WARNs: Nous Portal revoked (`hermes auth add nous`) · dual-root token divergence (stale `~/.hermes/.env`) · TG morning transport flapping (self-healed) · 24/55 silent cron targets · 2 dead-thread Mom jobs → 424.
- 🖥️ **System:** ✅ Backup VERIFIED Mon 23 Nov 03:56 — 16,270 files / 3,503 dirs / 0 errors; **next Sun 30 Nov 23:03**. github-memory-backup 27 Nov 06:02 ✅. Integrated-daily-synthesis (d719cd80fa5b, 5 22 * * *) healthy.

## Superseded daily detail (27 Nov) — pruned
- Full per-day detail preserved in `Vault/insights/INTEGRATED_INSIGHTS_2026-11-2X.md` + `Vault/Daily/2026-11-2X.md` (24, 26, 27 Nov). Carried forward as standing rules: Sun/Mon days-off rule, kidney-capsule=Dr Morris (powdered), FB-poster SANCTIONED 5/day + flooding, checkin-mum to kill, FB Page capture dark, Hagija/Joycelyn, VAT 10-M, WA catalogue 601, TAIWAH exit-narrative ban, faulty-grinder pattern.

## Standing rules & durable facts (NOT day-specific)
- **SOURCING POLICY (H 24 Oct 2026):** non-stock customer requests INTERNAL-ONLY → hold → `sourcing_log.json` → research → H approves → nothing leaves 2Real.
- **SALES RULE (H 16 Nov 2026):** Sun + Mon = H days off — **NO sales expected; missing rows are NOT gaps, never chase; only log if a sale genuinely happened.** Working week Tue–Sat.
- **Mum med rules:** Furosemide 20mg — **STOP/HOLD if BP <100 or >140 (RIGHT arm, standardise)**. Kidney capsule = AVS Dr Morris med, taken **powdered in water** (liquid NOT taken). Phase-out list (Na 161 / K 5.48): banana, orange, pineapple, groundnut, butter, grains, smoked fish (+ plantain drift flagged).
- **FB doctrine (standing):** 2Real FB Marketplace = H's personal, manually-published; agent holds system-side (Jiji/WhatsApp) only. Page posts = scheduled lane via Professional Dashboard. **27 Nov: H raised batch poster to 5/day @10:00 + refilled 600-queue (fix doc `FB_MARKETPLACE_POSTER_FIX_27NOV26`, refill `FB_QUEUE_REFILL_27NOV26`).**
- **Meta agent trial (NEW 6 Nov):** agent in TEST MODE awaiting first clean trading week; approval gate ~1 full trading week clean; rollback = re-enable Hermes f3228b7ede78 + reactivate whatsapp-customer-gate.
- **Content doctrine — 2Real/Taiwah reels (H 17 Nov 2026 RULING, in DECISION_LOG):** **NO exit / no-longer-importing / clearing / "emptying the container" framing in any reel** — the container was offloaded long ago; goods sit in a **RENTED shop**. Speak of origin as past, rented-shop as present; no invented scarcity deadlines. TAIWAH Christmas brief **ON HOLD** until H adds context. Taiwah face LOCKED to MASTER_LOCK.png.

## Archived (before 2026-11-08)
- Daily consolidation entries 2026-08-18 → 2026-11-07 were **pruned from MEMORY.md** to keep the working store lean. Full per-day detail preserved in `Vault/insights/INTEGRATED_INSIGHTS_<date>.md` and `Vault/Daily/<date>.md`.

## System
- Canonical vault path: `C:\Users\User\.hermes\workspace\Vault\`.
- Python full path: `C:\Users\User\AppData\Local\Programs\Python\Python314\python.exe` (uv-managed cp311 on PATH).
- **Current live state (28 Nov 2026 EOD):** Gateway TG up (**PID 22768**; MATRIX_HOME_ROOM err CLEARED) · **Security 28 Nov STABLE (TG VALID, 0 .env, WhatsApp delivering; Nous Portal revoked; TG morning flapping self-healed)** · **FB poster SANCTIONED 5/day (ceiling met) but ~50 runs/day runaway; checkin-mum c3db50 STILL ENABLED → KILL; FB Page capture BROKEN 10 days** · **Mum no inbound since 24 Nov (~6 unaccounted days; Imodium OUT; H call Stephanie 0548236698)** · **H food gap 15d RED, Renerve ZERO ~62d** · **2Real: 25 Nov Ske-man 3,440 LOGGED (row dtd 27/11 typo); 17/20/26/27 Nov UNLOGGED + 28 due; Hagija 4,000 OVERDUE 27d** · WA catalogue 601 · Jiji ~1,405 · **Backup RAN 23 Nov 03:56 (16,270 files, 0 errors); next Sun 30 Nov 23:03** · cron model pinned deepseek-v4-flash.
- Integrated-daily-synthesis job (`d719cd80fa5b`, `5 22 * * *` daily) present and healthy; delivers to Telegram topic 20.