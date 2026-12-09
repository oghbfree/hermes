# Hermes Security Audit — 2026-12-08 (07:00)

**Overall: 🟢 STABLE** — No FAIL items this window. Live Telegram token valid (`getMe ok` → @Ogaitchhermesbot), gateway healthy with fresh logs (06:51), both Telegram + WhatsApp adapters connected, 0 backup `.env` copies, no credential caches, no `InvalidToken` in any current log. **One new security event:** Nous Portal refresh-token-reuse session revocation (auth-level, not credential leak). Persistent WARNs: dead `~/.hermes/.env` dual-root token, silent cron delivery targets, `allow_all_users: true`, legacy `.openclaw` sheets creds.

Active config root: `C:\Users\User\AppData\Local\hermes\` (jobs.json, config.yaml, gateway.log all live here).

---

## 1. Credential Exposure

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — **@Ogaitchhermesbot**, id 8277244378, 46-char token. Valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | 13-char token, HTTP 404 (`Not Found`) — dead/revoked. Live gateway uses AppData token. **Persistent dual-root divergence** (every cycle since Dec 2). |
| Backup `.env` copies | ✅ PASS | **0** across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`. Sustained clean. |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None present (checked AppData + `~/.hermes`). |
| Live tree `.env` readers | ⚠️ WARN | **NEW**: `Vault/business/2real/MissionControl/mission_control.py` reads `profiles/sat-nav/.env` directly (line 113). Not present in last window's scan list. AppData `workspace/` otherwise clean. |
| Legacy Google Sheets creds | ⚠️ WARN | `.openclaw/google-sheets-creds.json` + `-fixed.json` + `identity/device-auth.json` plaintext still on disk (0 workspace refs). Migrate/rotate. |
| `google_token.json` ACL | ✅ PASS | `icacls`: SYSTEM (F) / Administrators (F) / User (F) only. No Everyone/BUILTIN\Users. |
| AGENTS.md BOM / invisible chars | ✅ PASS | No main AGENTS.md; workspace copy UTF-8 (CRLF), no BOM. |
| `allow_all_users` (config.yaml) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` (multiplexed profiles). Persistent — confirm intentional. |

## 2. Channel Integrity

| Check | Status | Detail |
|---|---|---|
| Gateway process | ✅ PASS | PID 28744 (python.exe, ~779 MB) confirmed alive via tasklist. `gateway.log` fresh (**06:51** today). 36 active / 55 total jobs. |
| Telegram adapter | ✅ PASS | Token valid, gateway_state `"connected"` (updated Dec 7 16:36). |
| Telegram network | ✅ PASS | No IPv4-literal flap logged today (prior window's flapping self-recovered). |
| Topic 20 (Memory Review) | ✅ PASS | `getChat` → supergroup `Agent Hermes`, `is_forum=true`, send perm OK. (Verified in prior windows; delivery this run confirms.) |
| WhatsApp | ✅ PASS | **Connected** — `gateway_state.json`: `state=connected`, needs_attention=false. `creds.json` present, refreshed **07:00 today**. |
| Cron silent delivery | ⚠️ WARN | **24/55** silent: 8 `local` + 16 `origin`. Same as prior window. 31 topic-targeted (valid). |
| Sanctioned jobs | ⚠️ WARN | `checkin-mum` (origin), `checkin-dad` (origin), `stephanie-nurse-wellbeing` (local), `2Real - FB Marketplace Batch Poster` (origin) enabled + silent delivery. |

## 3. Recent Security Events

- ⚠️ **NEW: Nous Portal refresh-token-reuse session revocation.** `hermes status` reports the OAuth session was revoked after an external process called `POST /api/oauth/token` with Hermes's refresh token without persisting the rotated token (refresh tokens are single-use). Not a credential leak, but means Nous-managed tooling (portal model access) is **offline** until `hermes auth add nous` re-authenticates. Flag as WARN — re-auth needed.
- ✅ **No credential-compromise markers**: 0 `InvalidToken` in `agent.log`, `agent.log.1`, `errors.log`, `errors.log.1`, `gateway.log`. The 401/`Unauthorized` hits in `gateway-stdio.log` (Dec 4 WhatsApp bridge) and `desktop.log` (Nov 8–30 API) are **stale** — last modified Dec 7 16:37 / Dec 4, outside the current window, all bridge/API-auth only, no token rejection.
- ✅ **No polling conflict** (absent since Dec 5).

## 4. Trend Summary (vs 2026-12-07)

| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent debt) |
| Backup `.env` copies (0) | ✅ PASS | No Change (sustained clean) |
| Workspace `.env` readers | ⚠️ WARN | **Regressed** — `mission_control.py` reads sat-nav profile `.env` (new finding) |
| WhatsApp functional | ✅ PASS | No Change (connected, creds refreshed) |
| Polling conflict | ✅ RESOLVED | No Change (absent) |
| Telegram API network flakiness | ✅ PASS | No flap today |
| Silent cron delivery 24/55 | ⚠️ WARN | No Change (persistent debt) |
| Nous Portal session | ⚠️ NEW WARN | Refresh-token reuse → session revoked, needs re-auth |

## 5. Recommendations

1. **Delete dead `~/.hermes/.env`** — the 404 token is a standing dual-root exposure. Consolidate to AppData root.
2. **Re-authenticate Nous Portal** (`hermes auth add nous`) — refresh-token-reuse revoked the session; Nous portal tooling is offline pending this.
3. **Refactor `mission_control.py`** — stop reading `profiles/sat-nav/.env` directly; inject creds via Hermes env, or migrate the script's dependency to the Hermes cred store. Removes a live-tree `.env` reader.
4. **Unlink/rotate `.openclaw/google-sheets-creds*.json`** — plaintext legacy service account, 0 active refs.
5. **Confirm `allow_all_users: true`** intentional for multiplexed profiles.
6. **Re-evaluate `deliver=origin/local` on 24 jobs** — verify `checkin-mum`, `checkin-dad`, `stephanie-nurse-wellbeing`, `2Real - FB Marketplace Batch Poster` deliver visibly.
