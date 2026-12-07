# Hermes Security Audit — 2026-12-06 (07:00)

**Overall: 🟢 STABLE** — No FAIL items this window. Live Telegram token valid, gateway healthy with fresh logs, WhatsApp delivering, 0 backup `.env` copies, no credential caches, no credential-compromise events, no polling conflict (prior window's concern resolved). Persistent WARNs remain: dual-root token divergence (dead `~/.hermes/.env` token), 24/55 silent cron delivery targets, `allow_all_users: true`, and legacy `.openclaw/google-sheets-creds.json` referenced by 3 workspace scripts.

Active config root: `C:\Users\User\AppData\Local\hermes\` (jobs.json, config.yaml, gateway.log all live here, fresh).

---

## 1. Credential Exposure

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — **@Ogaitchhermesbot**, id 8277244378. Valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | Token returns HTTP 404 (`Not Found`) — dead/revoked. Live gateway uses AppData token. **Persistent dual-root divergence** (flagged every cycle since at least Dec 2). |
| Backup `.env` copies | ✅ PASS | **0** across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`. Sustained clean. |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None present. |
| Scripts reading `.env` directly | ✅ PASS | **0** hard `.env` readers. 4 flagged hits are false positives: 3 workspace scripts (`fetch_sheet.py`, `test_creds.py`, `test_sheets.py`) read legacy **`~/.openclaw/google-sheets-creds.json`** (Google service-account cred, not `.env`); `apply_no_prefix_patch.py` matches on `Path.home()`. |
| Legacy Google Sheets creds | ⚠️ WARN | `.openclaw/google-sheets-creds.json` + `-fixed.json` + `identity/device-auth.json` exist. ACL locked (SYSTEM/User only) but plaintext service account. Referenced by 3 live workspace scripts. Migrate to Hermes-managed cred store. |
| `google_token.json` ACL | ✅ PASS | `icacls`: SYSTEM (F) / Administrators (F) / User (F) only. No Everyone/BUILTIN\Users. |
| AGENTS.md BOM / invisible chars | ✅ PASS | No main AGENTS.md; workspace copy UTF-8 (CRLF), no BOM. |
| `allow_all_users` (config.yaml) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` (multiplexed profiles). Persistent — confirm intentional. |

## 2. Channel Integrity

| Check | Status | Detail |
|---|---|---|
| Gateway process | ✅ PASS | PID 28744 running; `gateway.log` fresh (**06:52 today**, ~8 min before audit). `hermes status` = running. 36 active / 55 total jobs. |
| Telegram adapter | ✅ PASS | Token valid (getMe). Polling healthy; no polling conflict today. |
| Telegram network | ⚠️ WARN | 1,835 `All connection attempts failed`/`unreachable via all paths` lines across Dec 4–6 (host-level network flakiness). **Self-recovered** — not credential, multi-provider, or traffic-redirection. |
| Polling conflict | ✅ PASS | Prior window's `Conflict: terminated by other getUpdates` **absent** today — no dual-polling race. |
| WhatsApp | ✅ PASS | **Functional**: delivery `status=server_ack` + text-batch flushes today (06:52). Messages delivering to `@lid` chats. Paired. |
| Cron silent delivery | ⚠️ WARN | **24/55** silent: 8 `local` + 16 `origin`. 5 jobs target topic 20 (`telegram:-1003784520976:20`). |
| Sanctioned jobs | ⚠️ WARN | `checkin-mum` (daily 10:18, origin) + `2Real - FB Marketplace Batch Poster` (daily 10:00, origin) still enabled, both silent delivery. |

## 3. Recent Security Events

- ✅ **No credential-compromise markers**: No `InvalidToken`, no provider 401/403/402/429 rejected-key events this window or today.
- ✅ **No polling conflict** today (resolved since Dec 5 window).
- ✅ **Matrix error absent**: 0 `MATRIX_HOME_ROOM` / `UnscopedSecretError` hits today (clean 2nd consecutive window).
- ⚠️ Telegram API network flakiness (Dec 4–6) — host-network issue, self-recovering, monitored.
- ⚠️ `cron.dispatcher` warns: sub-profile duplicate-credential known (`content-buddy`/`sat-nav` share root TG token) — parked adapters, not an active breach.

## 4. Trend Summary (vs 2026-12-05)

| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent debt) |
| Backup `.env` copies (0) | ✅ PASS | No Change (sustained clean) |
| Scripts reading `.env` (0) | ✅ PASS | No Change (clean) |
| WhatsApp functional | ✅ PASS | **Improved** (server_ack deliveries confirmed) |
| Polling conflict | ✅ RESOLVED | **Improved** (absent this window) |
| MATRIX_HOME_ROOM error | ✅ RESOLVED | **Improved** (absent, 2nd window) |
| Telegram API network flakiness | ⚠️ WARN | Worsened (1835 hits vs prior) |
| Silent cron delivery 24/55 | ⚠️ WARN | Persistent security/perf debt |

## 5. Recommendations

1. **Delete dead `~/.hermes/.env`** — revoke/remove the stale 404 token to end dual-root divergence permanently. Consolidate to AppData root.
2. **Migrate `.openclaw/google-sheets-creds.json`** to Hermes-managed cred store; 3 workspace scripts still reference the legacy plaintext service-account file.
3. **Confirm `allow_all_users: true`** is intentional for multiplexed profiles.
4. **Reconsider `deliver=origin` on 24 jobs** if any output should reach a user; verify `checkin-mum` / FB Batch Poster output visibility.
5. Monitor Telegram network flakiness — if it persists across providers/hours, treat as host-DNS/ISP issue.
