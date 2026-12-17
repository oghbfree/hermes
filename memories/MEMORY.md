# MEMORY.md

Durable facts from periodic daily-processing runs.

_facts below are limited to verified findings. Last refreshed: 2026-12-16 (Wed; 22:05 EOD run)._

## 2026-12-16 Consolidated (Wed) — PRUNED over 14 Dec
- 🚨👵 **Mum: 🔴 CARE GAP 8–16 Dec = 9 days — PAST redline (meals last 7 Dec; Stephanie intake 0 new of 91).** 🔴 **FUROSEMIDE OUT ~3→16 Dec (13–14 days) → RESTOCK URGENT (H call Steph 0548236698).** Perceptual-episode cluster (5 Dec 03:12 + 6 Dec) → Dr Morris SAME-DAY rule ACTIVE. Vitals last 6 Dec BP 113/64. LEMON OFF (Na 161) → sobolo/watermelon/water. Imodium OUT 12+ wks. Gaps 25–29 Nov + 2 Dec unlogged. Masseuse Tue 15/Fri 11/Tue 8 Dec UNCONFIRMED. Afternoon+evening check-ins 16 Dec FAILED (model provider).
- 🏠🔴 **Real estate: MENGISTU DEAL VOID (corrected 15/12/26)** — tenant did NOT take the property; NO tenancy in force; **Flat 19 STILL VACANT, back on market, day-loss £43.33/day resumed**; 4 tenancy crons disabled. Vetting `Vault/business/real-estate/tenancy/MENGISTU_WELDE_VETTING.md` + RentGuarantor fees (not rent) noted for future tenants.
- 📈 **FB Marketplace ramp HOLDS (H 13/12/26, hold 14d to 27/12): 16/day ceiling ACTIVE, 16/16 clean**; counter `fb_daily_count_<date>.json`. WA catalogue **QUEUE COMPLETE — 0 remaining, 1,479 posted** → run `feed_wa_queue.py` to refill before next session.
- 🟢 **2Real: 15/12 logged 3,140 GH₵ (target 2,500 ✓, margin ~81%) — week ON pace.** 🔴 **Ignatius 2R-IMM-20261210 (1,230) UNPAID day 6 + stock mismatch (4×10424 vs 1 shelf)** · laptop 09/12 300 OWED (buyer unnamed) · Hagija 4,000 · Joycelyn 2,500 · VAT 10-M UNCONF · WA Ads ~57d · Olymech RFQ ~76d · **Jiji fresh 1,434 live; 61 items left Jiji (likely SOLD), 1,492 need zone (John)** · Christmas gap ~260 window — Lux TOP+ ENDED 16 Dec. Missing working-day rows: 08/12, 12/12, 03–05 Dec, 17/20/26 Nov; 16/12 row at EOD.
- 🦷 **H (52): food gap 33d; Renerve ZERO 79d; no vitals 114d (24 Aug); dental 65d; labs (1,075 GH) pending.** 15th regressing week. 🟢 78d acute-free. ONE-LEVER: BP + Renerve reorder + one meal.
- 👴 **Dad: WhatsApp bridge :3000 DOWN whole platform (~09/12)** → 15 Dec checkin NOT sent; 3-day check 16 Dec FAILED (HTTP 402). Next Fri 18/12 at risk. JAB WINDOW (UK flu record highs) — GP Dulwich 020 8693 2727.
- 🔒 **Security: audit 16 Dec 07:00 🟡 STABLE-with-debt (10th clean window) [[SECURITY_AUDIT_2026-12-16]]:** TG VALID (@Ogaitchhermesbot) · 0 backup dotenv copies · topic 20 verified (msg 15494). 🔴 **ESCALATED (5th cyc): 4 checkin scripts (ghana_telegram_report.py, h_evening_checkin_send.py, memory_review_telegram.py, mum_evening_checkin.py) read DEAD `~/.hermes/.env` 13-char token → point at live AppData/env-inject.** ⚠️ WA chat bridge DOWN (:3000) · xAI-OAuth EXHAUSTED · Nous re-auth pending · 23/54 silent · dup TG credential (content-buddy/sat-nav).
- 🖥️ **System: 🛑 FLOODER FILE ECHO STILL ACTIVE DAY 12** — 100 junk files/min-slice across c3db50 + 5128ceaa as of 22:08 (morning audit's "stopped" claim CONTRADICTED by disk). KILL the ECHO/zombie schedulers — KEEP real FB poster. ⚠️ Provider flakiness: reachability errors 04:03/13:50/19:05 + Dad 402 → check openrouter credits. ✅ **Weekly backup 13 Dec VERIFIED: 16,459 files / 3,281 dirs / 10 DBs byte-verified / 0 secrets.** github-memory-backup 16 Dec ✓.

## Superseded daily detail (14 Dec & earlier) — pruned
- Full per-day detail in `Vault/insights/INTEGRATED_INSIGHTS_2026-12-14.md` and `Vault/Daily/2026-12-14.md`. MENGISTU "move-in 12 Dec / unsigned day 3" superseded by VOID (15/12). FB "ramp day 2" superseded (holds to 27/12). Standing rules carried: Sun/Mon days-off, kidney-capsule=Dr Morris (powdered), FB-poster ceiling 16/day hold to 27/12, checkin-mum echo to kill, Hagija/Joycelyn, VAT 10-M, WA Ads renew-or-kill, TAIWAH exit-narrative ban, faulty-grinder pattern, 21A Philip Walk council route, KIA_SHOP_20261104, Kwesi rider 0503084022, Meta agent trial f3228b7ede78 rollback path.

## Standing rules & durable facts (NOT day-specific)
- **SOURCING POLICY (H 24 Oct 2026):** non-stock customer requests INTERNAL-ONLY → hold → `sourcing_log.json` → research → H approves → nothing leaves 2Real.
- **SALES RULE (H 16 Nov 2026):** Sun + Mon = H days off — NO sales expected; missing rows are NOT gaps, never chase; only log if a sale genuinely happened. Working week Tue–Sat.
- **Mum med rules:** Furosemide 20mg — STOP/HOLD if BP <100 or >140 (RIGHT arm, standardise). Kidney capsule = AVS Dr Morris med, taken powdered in water (liquid NOT taken). Phase-out list (Na 161 / K 5.48): banana, orange, pineapple, groundnut, butter, grains, smoked fish. Perceptual episode → Dr Morris SAME DAY if recurs.
- **FB doctrine (standing):** 2Real FB Marketplace = H's personal, manually-published; agent holds system-side (Jiji/WhatsApp) only. Page posts = scheduled lane via Professional Dashboard. **Ceiling (H 13 Dec 26): 16/day across two 8-item runs (10:00+16:00), bursts ≤3 with 4–8min pauses; counter `fb_daily_count_<date>.json`; ramp hold 14d to 27/12; abort on ANY warning/rejection/removal/<2 buyer msgs.**
- **Meta agent trial (6 Nov):** TEST MODE awaiting first clean trading week; rollback = re-enable Hermes f3228b7ede78 + reactivate whatsapp-customer-gate.
- **Content doctrine (H 17 Nov 2026):** NO exit/no-longer-importing/clearing framing in any reel — goods sit in a RENTED shop; no invented scarcity deadlines. TAIWAH Christmas brief ON HOLD. Taiwah face LOCKED to MASTER_LOCK.png.
- **Cron provider doctrine (30 Nov 2026):** sat-nav uses `cron.provider=openrouter`; agent crons inherit — never set `model.provider` to a provider without a key; check `profiles/<name>/config.yaml` after large config changes.

## Archived (before 2026-11-08)
- Daily consolidation entries 2026-08-18 → 2026-11-07 pruned. Full detail in `Vault/insights/` + `Vault/Daily/`.

## System
- Canonical vault path: `C:\Users\User\.hermes\workspace\Vault\`.
- Stephanie nursing master files: `Vault/business/2real/Nursing/` (elder-care skill; contact topic 424).
- Python full path: `C:\Users\User\AppData\Local\Programs\Python\Python314\python.exe` (uv-managed cp311 on PATH).
- **Current live state (16 Dec 2026 EOD):** **MENGISTU VOID — Flat 19 VACANT/back on market** · **Mum: FUROSEMIDE OUT 13–14d; care gap 9d; escalation STANDS (call Steph 0548236698)** · **H food 33d, vitals 114d, Renerve 79d** · **2Real: 15/12 3,140 on pace; Ignatius 1,230 UNPAID; 16/12 row + working-day gaps UNLOGGED; Jiji 1,434; WA cat queue COMPLETE (refill needed)** · **Farm: Mustapha pay UNSET; bee check due** · **SECURITY 🟡 STABLE 10th window; WA bridge DOWN (:3000 whole platform); 4 checkin scripts DEAD token; flooder ECHO day 12 STILL ACTIVE → kill echo, keep poster** · **backup 13 Dec ✓ VERIFIED (16,459 files, 10 DBs)** · Dad jab ASAP via GP.
- Integrated-daily-synthesis job (`5 22 * * *` daily) present; delivers to Telegram topic 20 (Memory Review, chat -1003784520976). NOTE: 12-15 run failed (provider) — no insight that day.
