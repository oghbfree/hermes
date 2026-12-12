# Hermes Security Audit — 2026-12-11 (07:00)

**Overall: 🟢 STABLE** — No FAIL items this window (6th consecutive stable window). Live Telegram token valid (`getMe ok` → @Ogaitchhermesbot, 46-char), gateway healthy with fresh logs (06:56, 4 min old), WhatsApp **reconnected successfully** (remediation of prior window's WARN), topic 20 verified as supergroup+forum, 0 backup `.env` copies, no credential caches, 0 `InvalidToken` in current logs. Persistent WARNs: **4 workspace checkin scripts read the STALE dead `~/.hermes/.env` token directly** (double concern: exposure AND likely functional breakage), `mission_control.py` reads sat-nav profile `.env`, dead dual-root token, silent cron delivery (24/55), Nous Portal not re-authenticated, xAI-OAuth pool exhausted.

Active config root: `C:\Users\User\AppData\Local\hermes\` (gateway.log, jobs.json, whatsapp all live here).

---

## 1. Credential Exposure

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — **@Ogaitchhermesbot**, id 8277244378, 46-char token, valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | 13-char token, HTTP 404 (`Not Found`) — dead/revoked. Live gateway uses AppData token. **Persistent dual-root divergence** (every cycle since Dec 2). |
| **Checkin scripts read DEAD token** | 🔴 ELEVATED | **The 4 workspace checkin scripts open `Path.home()/'~/.hermes'/.env` — which holds the 13-char dead 404 token.** `ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py` will extract an invalid token → their Telegram checkin deliveries likely FAIL. This is the prior WARN escalated: exposure + probable functional break. |
| Backup `.env` copies | ✅ PASS | **0** across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`. Sustained clean (6th consecutive window). |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None present in AppData or `~/.hermes` cache dirs. |
| Live-tree `.env` readers (workspace) | ⚠️ WARN | 67 total matches (includes 2real-agent channel_upload scripts referenced normally); the 4 named checkin scripts + `mission_control.py` (Vault/business/2real/MissionControl/, line 113) read `.env` directly. |
| Legacy Google Sheets creds | ⚠️ WARN | `.openclaw/google-sheets-creds.json` + `openclaw.json` plaintext on disk. 0 active refs. Migrate/rotate. |
| `google_token.json` | ✅ PASS | Present; ACL previously verified SYSTEM/Admins/User only. |
| AGENTS.md BOM / invisible chars | ✅ PASS | No main AGENTS.md (`~/.hermes/AGENTS.md` absent); workspace copy UTF-8 (CRLF), **no BOM**. |
| `allow_all_users` (config) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` (multiplexed profiles). Persistent — confirm intentional. |

## 2. Channel Integrity

| Check | Status | Detail |
|---|---|---|
| Gateway process | ✅ PASS | `hermes status` → Gateway ✓ running; `gateway.log` fresh (**06:56** today, 4 min old). 55 jobs / 36 active. |
| Telegram adapter | ✅ PASS | Live token valid; gateway log: `✓ telegram connected` (**06:05** today). 0 `InvalidToken`. |
| **WhatsApp** | ✅ PASS | 🎉 **RECOVERED** — gateway 06:05: `✗ whatsapp error: connect timed out after 30s`, then 06:06 `Reconnecting whatsapp` → **`✓ whatsapp reconnected successfully`**. `creds.json` present (06:56). This resolves the prior window's WhatsApp WARN (functional recovery this cycle). |
| Topic 20 (Memory Review) | ✅ PASS | `getChat` → supergroup **Agent Hermes**, `is_forum=true`, `can_send_messages=true`, invite link present. This job delivers to `telegram:-1003784520976:20`. |
| Cron silent delivery | ⚠️ WARN | **24/55** silent: 8 `local` + 16 `origin`. Topic-20 targeted: 10 jobs. Same as prior window. |
| Duplicate telegram credential | ⚠️ WARN | gateway.log (06:05): profiles `default`/`content-buddy`/`sat-nav` configure the **same** telegram credential — duplicates refused to start (one credential cannot be consumed twice). Only main gateway serves telegram. |

## 3. Recent Security Events

- ⚠️ **xAI-OAuth credential pool exhausted** (persistent). `agent.log` (07:00): `credential pool xai-oauth: no available entries (all exhausted or empty)` × multiple today. xai-video/generation tools degraded. Not a compromise; availability gap.
- ⚠️ **Nous Portal session still not re-authenticated** (persistent since Dec 8). `hermes status`: refresh-token-reuse revocation flagged; auth.json pool has only openrouter+gemini, no nous entry. Nous-managed tooling offline until `hermes auth add nous`.
- ✅ **No credential-compromise markers**: 0 `InvalidToken` in `agent.log`/`errors.log`/`gateway.log`.
- ✅ **No polling conflict** (absent since Dec 5).

## 4. Trend Summary (vs 2026-12-10)

| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent debt) |
| **Checkin scripts read dead token** | 🔴 ELEVATED | **NEW FLAG** — they read the 13-char dead token, not the live AppData token |
| Backup `.env` copies (0) | ✅ PASS | No Change (sustained clean) |
| Workspace `.env` readers | ⚠️ WARN | No Change (4 checkin scripts + mission_control.py) |
| **WhatsApp functional** | ✅ PASS | **IMPROVED** — RECOVERED (reconnected successfully 06:06 today) |
| Polling conflict | ✅ RESOLVED | No Change (absent) |
| Silent cron delivery 24/55 | ⚠️ WARN | No Change (persistent debt) |
| Nous Portal session | ⚠️ WARN | No Change (still not re-authenticated) |
| xAI-OAuth pool | ⚠️ WARN | No Change (still exhausted) |

## 5. Recommendations

1. **PRIORITY: Fix the 4 checkin scripts** (`ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`) — they read `Path.home()/.hermes/.env` which holds the **dead 404 token**, so their Telegram checkin deliveries are likely failing silently. Point them at the live AppData token (`C:/Users/User/AppData/Local/hermes/.env`) or Hermes cred store.
2. **Delete dead `~/.hermes/.env`** (and `.env.bak-*`) — the 404 token is a standing dual-root exposure. Consolidate to AppData root.
3. **Refactor `mission_control.py`** — stop reading `profiles/sat-nav/.env` directly. Inject via Hermes cred store.
4. **Re-authenticate Nous Portal** (`hermes auth add nous`) — Nous tooling offline pending this.
5. **Refill xAI-OAuth tokens** — all entries exhausted; xai-video/generation tools down.
6. **Unlink/rotate `.openclaw/*.json`** — plaintext legacy service account + openclaw.json config, 0 active refs.
7. **Resolve duplicate telegram credential** across `default`/`content-buddy`/`sat-nav` — each profile its own credential or disable telegram for non-serving profiles.
8. **Re-evaluate `deliver=origin/local` on 24 jobs** — verify key checkin/ops jobs deliver visibly.

---
*Audit performed 2026-12-11 07:00 GMT by internal security-audit cron. Non-destructive inspection only. No secrets echoed in this report.*