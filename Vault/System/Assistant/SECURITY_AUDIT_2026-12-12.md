# Hermes Security Audit — 2026-12-12 (07:00)

**Overall: 🟢 STABLE** — No FAIL items this window (7th consecutive stable window). Live Telegram token valid (`getMe ok` → @Ogaitchhermesbot, 46-char, AppData root). Live gateway healthy (PID 7824, Telegram connected, polling recovered 07:01 after transient resolver error). Topic 20 (Memory Review) verified supergroup+forum. 0 backup `.env` copies, 0 credential caches, 0 `InvalidToken` in live logs. Persistent WARNs carried over: **4 workspace checkin scripts read the stale dead `~/.hermes/.env` token directly** (exposure + likely functional breakage), `mission_control.py` reads sat-nav profile `.env`, dead dual-root token, silent cron delivery (24/55), Nous Portal not re-authenticated, xAI-OAuth pool exhausted, WhatsApp not currently connected.

Active config root: `C:\Users\User\AppData\Local\hermes\` (live gateway.log, jobs.json, whatsapp session live here). `~/.hermes/` holds a stale dead root.

---

## 1. Credential Exposure

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — @Ogaitchhermesbot, id 8277244378, 46-char, valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | 13-char token, HTTP 404 (`Not Found`) — dead/revoked. Live gateway uses AppData token. Persistent dual-root divergence (every cycle since Dec 2). |
| **Checkin scripts read DEAD token** | 🔴 ELEVATED | The 4 workspace checkin scripts (`ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`) open `Path.home()/.hermes/.env` — the 13-char dead 404 token. Their Telegram deliveries likely FAIL. Exposure + probable functional break. Persistent since Dec 11. |
| Backup `.env` copies | ✅ PASS | 0 across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`. Sustained clean (7th consecutive window). |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None present in AppData or `~/.hermes` cache dirs. |
| Live-tree `.env` readers | ⚠️ WARN | 67 matches total (incl. normal 2real-agent refs); the 4 named checkin scripts + `mission_control.py` (Vault/business/2real/MissionControl/, line 113 reads `profiles/sat-nav/.env`) read `.env` directly. |
| Legacy Google Sheets creds | ⚠️ WARN | `.openclaw/google-sheets-creds.json` + `openclaw.json` plaintext on disk. 0 active refs. Migrate/rotate. |
| `google_token.json` | ✅ PASS | Present; ACL previously verified SYSTEM/Admins/User only. |
| AGENTS.md BOM / invisible chars | ✅ PASS | No main `~/.hermes/AGENTS.md`; workspace copy UTF-8 (CRLF), no BOM. |
| `allow_all_users` (config) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true`. Persistent — confirm intentional. |

## 2. Channel Integrity

| Check | Status | Detail |
|---|---|---|
| Gateway process | ✅ PASS | PID 7824 running. Serves coach, content-buddy, harold, sat-nav, taiwah. 55 jobs / 35 active. |
| Telegram adapter | ✅ PASS | Live token valid; polling recovered 07:01 after single transient resolver (`getaddrinfo failed`) then sticky IPv4 path 149.154.166.110. 0 `InvalidToken`. |
| **WhatsApp** | ⚠️ WARN | `creds.json` present (Dec 11 15:28, session file). But gateway log: Dec 11 10:03 `[Whatsapp] Fallback send also failed: Not connected to WhatsApp`, and persistent `Home-channel startup notification failed for whatsapp... Cannot connect to host 127.0.0.1:3000`. Session exists but WhatsApp not actively connected this cycle. |
| Topic 20 (Memory Review) | ✅ PASS | `getChat` → supergroup Agent Hermes, `is_forum=true`. This job (security-policy-check) delivers to `telegram:-1003784520976:20`. |
| Cron silent delivery | ⚠️ WARN | 24/55 silent: 8 `local` + 16 `origin`. Topic-20 targeted: 10 jobs. Same as prior window. |
| Duplicate telegram credential | ⚠️ WARN | profiles `content-buddy` and `sat-nav` show `fatal duplicate_credential` — same telegram credential configured for them; only main gateway serves telegram. |

## 3. Recent Security Events

- ⚠️ **Nous Portal session still not re-authenticated** (persistent since Dec 8). `nous_auth_keepalive: No access token found for Nous Portal login` (06:40, 06:55 today). `hermes auth add nous` required.
- ⚠️ **xAI-OAuth credential pool exhausted** (persistent). agent.log (07:00-07:02): `xai-oauth: no available entries (all exhausted or empty)` ×3. xai-video/generation tools degraded.
- ⚠️ **WhatsApp home-channel startup notification failing** — `Cannot connect to host 127.0.0.1:3000` (repeated 02:52, 04:26, 07:01 today). WhatsApp not actively serving.
- ✅ **No credential-compromise markers**: 0 `InvalidToken` / `Unauthorized` / 401 in live AppData logs.
- ✅ No polling conflict (absent since Dec 5).
- ✅ Single transient Telegram resolver error 07:01 — recovered immediately, not a security event.

## 4. Trend Summary (vs 2026-12-11)

| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent debt) |
| Checkin scripts read dead token | 🔴 ELEVATED | No Change (persistent debt, 2nd cycle) |
| Backup `.env` copies (0) | ✅ PASS | No Change (sustained clean) |
| Workspace `.env` readers | ⚠️ WARN | No Change (4 checkin scripts + mission_control.py) |
| **WhatsApp active** | ⚠️ WARN | **REGRESSED** — WAS connected (RECOVERED 12-11), now creds present but not actively serving |
| Polling conflict | ✅ RESOLVED | No Change (absent) |
| Silent cron delivery 24/55 | ⚠️ WARN | No Change (persistent debt) |
| Nous Portal session | ⚠️ WARN | No Change (still not re-authenticated) |
| xAI-OAuth pool | ⚠️ WARN | No Change (still exhausted) |

## 5. Recommendations

1. **PRIORITY: Fix the 4 checkin scripts** (`ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`) — they read the dead 13-char `~/.hermes/.env` token; point them at the live AppData token (`C:/Users/User/AppData/Local/hermes/.env`) or Hermes cred store.
2. **Reconnect WhatsApp** — session file present but gateway reports `Not connected to WhatsApp` and home-channel notification to 127.0.0.1:3000 fails; re-pair / restart WhatsApp adapter.
3. **Delete dead `~/.hermes/.env`** (and `.env.bak-*`) — standing dual-root exposure. Consolidate to AppData root.
4. **Refactor `mission_control.py`** — stop reading `profiles/sat-nav/.env` directly.
5. **Re-authenticate Nous Portal** (`hermes auth add nous`) — Nous tooling offline pending this.
6. **Refill xAI-OAuth tokens** — pool exhausted, xai-video/generation tools down.
7. **Resolve duplicate telegram credential** across `content-buddy`/`sat-nav`.
8. **Re-evaluate `deliver=origin/local` on 24 jobs** — verify key jobs deliver visibly.

---

*Audit performed 2026-12-12 07:00 GMT by internal security-audit cron. Non-destructive inspection only. No secrets echoed in this report.*
