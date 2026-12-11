# Hermes Security Audit — 2026-12-10 (08:30)

**Overall: 🟢 STABLE** — No FAIL items this window (5th consecutive stable window). Live Telegram token valid (`getMe ok` → @Ogaitchhermesbot), gateway healthy with fresh logs (08:47, active dispatch), topic 20 (Memory Review) verified as supergroup+forum, 0 backup `.env` copies, no credential caches, no `InvalidToken` in current logs. Persistent WARNs: **4 workspace checkin scripts open `~/.hermes/.env` directly**, `mission_control.py` reads sat-nav profile `.env`, dead `~/.hermes/.env` dual-root token, silent cron delivery (24/55), Nous Portal not re-authenticated. **NEW WARN:** xAI-oauth credential pool fully exhausted (xai-video tools unavailable).

Active config root: `C:\Users\User\AppData\Local\hermes\` (gateway.log, jobs.json, whatsapp all live here).

---

## 1. Credential Exposure

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — **@Ogaitchhermesbot**, id 8277244378, 46-char token, valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | 13-char token, HTTP 404 (`Not Found`) — dead/revoked. Live gateway uses AppData token. **Persistent dual-root divergence** (every cycle since Dec 2). |
| Backup `.env` copies | ✅ PASS | **0** across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`. Sustained clean (5th consecutive window). |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None present in AppData or `~/.hermes` cache dirs. |
| Live-tree `.env` readers | ⚠️ WARN | **4 scripts in `workspace/scripts/` open `Path.home()/.hermes/.env` directly** to extract `TELEGRAM_BOT_TOKEN`: `ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`. Leak token to process table/logs. **Also** `mission_control.py` (Vault/business/2real/MissionControl/) still reads `profiles/sat-nav/.env` (line 113). |
| Legacy Google Sheets creds | ⚠️ WARN | `.openclaw/google-sheets-creds.json` + `-fixed.json` + `openclaw.json` (37KB) plaintext on disk. 0 workspace refs. Migrate/rotate. |
| `google_token.json` | ✅ PASS | Present in both roots (AppData `~/.hermes`), ACL verified previously as SYSTEM/Admins/User only. |
| AGENTS.md BOM / invisible chars | ✅ PASS | No main AGENTS.md (`~/.hermes/AGENTS.md` absent); workspace copy UTF-8 (CRLF), **no BOM**. |
| `allow_all_users` (config) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` (multiplexed profiles), also set in `.hermes/config.yaml`. Persistent — confirm intentional. |

## 2. Channel Integrity

| Check | Status | Detail |
|---|---|---|
| Gateway process | ✅ PASS | `hermes status` → Gateway ✓ running; `gateway.log` fresh (**08:47** today, active WhatsApp dispatch). 55 jobs / 6 profiles scheduled. |
| Telegram adapter | ✅ PASS | Live token valid; gateway log: `Connected to Telegram (polling mode)` (**08:30** today), `✓ telegram connected` (08:30), `Disconnected`→`Connected` re-pair cycle 08:29–08:30 logged cleanly. 60 commands registered (prior window). |
| Telegram network | ✅ PASS | No IPv4-literal flap logged this window; sticky path stable. |
| Topic 20 (Memory Review) | ✅ PASS | `getChat` → supergroup **Agent Hermes**, `is_forum=true`, invite link present, send perm OK. This job delivers to `telegram:-1003784520976:20`. |
| WhatsApp | ⚠️ WARN | `creds.json` present (**08:29** today), gateway processing WhatsApp events (Jiji catalog gate registered 08:47; pre_gateway dispatch 08:40). BUT home-channel startup notification failed: `"Not connected to WhatsApp"` (08:47). Bridge pairing not fully confirmed. |
| Cron silent delivery | ⚠️ WARN | **24/55** silent: 8 `local` + 16 `origin`. 31 topic-targeted (valid). Same as prior window. |
| Duplicate telegram credential | ⚠️ WARN | gateway.log: profiles `default`/`content-buddy`/`sat-nav` configure the **same** telegram credential — duplicates refused to start; only main gateway serves telegram. |

## 3. Recent Security Events

- ⚠️ **NEW: xAI-OAuth credential pool exhausted.** `agent.log` (08:47): `credential pool xai-oauth: no available entries (all exhausted or empty)` × 11 today; `check_fn _check_xai_video_requirements returned False; dependent tools will be unavailable this turn`. xAI-video/generation tools degraded — provider OAuth tokens all expired/empty. Not a compromise; a credential-availability gap.
- ⚠️ **Persistent: Nous Portal session still not re-authenticated.** `auth.json` credential_pool contains only `openrouter` + `gemini`; **no nous entry**. Refresh-token-reuse revocation flagged since Dec 8 unresolved — Nous-managed tooling offline until `hermes auth add nous`.
- ✅ **No credential-compromise markers**: 0 `InvalidToken` in `agent.log`, `errors.log`, `gateway.log`. `Unauthorized`/401 hits in `bootstrap-installer.log`, `desktop.log`, `gateway-shutdown-watchdog.log` are stale (outside current window, bridge/installer-auth only).
- ✅ **No polling conflict** (absent since Dec 5).

## 4. Trend Summary (vs 2026-12-09)

| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent debt) |
| Backup `.env` copies (0) | ✅ PASS | No Change (sustained clean) |
| Workspace `.env` readers | ⚠️ WARN | No Change (4 checkin scripts + mission_control.py) |
| WhatsApp functional | ⚠️ WARN | No Change (creds present, some events processed, but startup notif "Not connected to WhatsApp") |
| Polling conflict | ✅ RESOLVED | No Change (absent) |
| Telegram API network flakiness | ✅ PASS | No flap today |
| Silent cron delivery 24/55 | ⚠️ WARN | No Change (persistent debt) |
| Nous Portal session | ⚠️ WARN | No Change (still not re-authenticated) |
| xAI-OAuth pool | ⚠️ WARN | **NEW** — exhausted 11× today, xai-video tools unavailable |

## 5. Recommendations

1. **Delete dead `~/.hermes/.env`** (and `.env.bak-*`) — the 404 token is a standing dual-root exposure. Consolidate to AppData root.
2. **Refactor the 4 workspace checkin scripts** (`ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`) — stop opening `~/.hermes/.env` directly; read token from Hermes env/cred store or live AppData root.
3. **Refactor `mission_control.py`** — stop reading `profiles/sat-nav/.env` directly. Inject via Hermes cred store.
4. **Re-authenticate Nous Portal** (`hermes auth add nous`) — Nous tooling offline pending this.
5. **Refill xAI-OAuth tokens** — all entries exhausted; xai-video/generation tools down. Re-auth the pool.
6. **Confirm WhatsApp pairing** — creds present but startup notification reported "Not connected to WhatsApp"; verify/re-pair if needed.
7. **Unlink/rotate `.openclaw/*.json`** — plaintext legacy service account + openclaw.json config, 0 active refs.
8. **Resolve duplicate telegram credential** across `default`/`content-buddy`/`sat-nav` — each profile its own credential or disable telegram for non-serving profiles.
9. **Re-evaluate `deliver=origin/local` on 24 jobs** — verify key checkin/ops jobs deliver visibly.

---
*Audit performed 2026-12-10 08:30 GMT by internal security-audit cron. Non-destructive inspection only. No secrets echoed in this report.*
