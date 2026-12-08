# Hermes Security Audit — 2026-12-07 (07:00)

**Overall: 🟢 STABLE** — No FAIL items this window. Live Telegram token valid (`getMe ok`), gateway healthy with fresh logs, WhatsApp confirming deliveries, 0 backup `.env` copies, no credential caches, no credential-compromise events. Persistent WARNs: dead `~/.hermes/.env` dual-root token, 24/55 silent cron delivery targets, `allow_all_users: true`, legacy `.openclaw/google-sheets-creds.json` (referenced by 0 workspace scripts now — improved).

Active config root: `C:\Users\User\AppData\Local\hermes\` (jobs.json, config.yaml, gateway.log all live here).

---

## 1. Credential Exposure

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — **@Ogaitchhermesbot**, id 8277244378. Valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | Returns HTTP 404 (`Not Found`) — dead/revoked. Live gateway uses AppData token. **Persistent dual-root divergence** (flagged every cycle since at least Dec 2). |
| Backup `.env` copies | ✅ PASS | **0** across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`. Sustained clean. |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None present. |
| Scripts reading `.env` in live tree | ✅ PASS | **0** in AppData `workspace/`. Root `~/.hermes/*.py` (apply_no_prefix_patch.py, care_checkin.py) match on `Path.home()` — no hard `.env` reads. |
| Legacy Google Sheets creds | ⚠️ WARN → improving | `.openclaw/google-sheets-creds.json` + `-fixed.json` + `identity/device-auth.json` still present (plaintext service account). **But 0 workspace scripts now reference them** (was 3 last window). Migrate to Hermes cred store; unlink legacy file. |
| `google_token.json` ACL | ✅ PASS | `icacls`: SYSTEM (F) / Administrators (F) / User (F) only. No Everyone/BUILTIN\Users. |
| AGENTS.md BOM / invisible chars | ✅ PASS | No main AGENTS.md; workspace copy UTF-8 (CRLF), no BOM. |
| `allow_all_users` (config.yaml) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` (multiplexed profiles). Persistent — confirm intentional. |

## 2. Channel Integrity

| Check | Status | Detail |
|---|---|---|
| Gateway process | ✅ PASS | PID 28744 (python.exe, ~772 MB) running. `gateway.log` fresh (**06:52** today). `hermes status` = running; 36 active / 55 total jobs. |
| Telegram adapter | ✅ PASS | Token valid (getMe). Polling healthy; no polling conflict today. |
| Telegram network | ⚠️ WARN | IPv4-literal `ConnectError/ConnectTimeout` flapping (06:04/06:06) on both 149.154.166.110 & 149.154.167.220 → **self-recovered** via sticky path / hostname (06:07). Host-level flakiness, not credential or redirection. |
| Topic 20 (Memory Review) | ✅ PASS | `getChat -1003784520976` → **supergroup `Agent Hermes`, is_forum=true**, send perms OK. 5 cron jobs target this topic. |
| WhatsApp | ✅ PASS | **Functional**: delivery `status=delivered` + text-batch flushes today (06:18). Paired. |
| Cron silent delivery | ⚠️ WARN | **24/55** silent: 8 `local` + 16 `origin`. Same as prior window. |
| Sanctioned jobs | ⚠️ WARN | `checkin-mum` (origin), `checkin-dad` (origin), `stephanie-nurse-wellbeing` (local), `2Real - FB Marketplace Batch Poster` (origin) all enabled + silent delivery. |

## 3. Recent Security Events

- ✅ **No credential-compromise markers**: No `InvalidToken`, no provider 401/403/402/429 key rejections this window or today (checked `agent.log` + `errors.log`).
- ✅ **MATRIX_HOME_ROOM not a live issue**: 67,700 `UnscopedSecretError` hits exist in the **STDIO capture log** (`gateway-stdio.log`), but all historical — last timestamped occurrence **Dec 5 03:14**, last 40 lines of that file contain **0**, and **`gateway.log` has 0**. The single Dec 7 07:01:19 hit was this audit's own grep echo via tool_executor, not a live event. Prior-window clean status holds.
- ✅ **No polling conflict** today (absent since Dec 5).
- ⚠️ Telegram API IPv4-flap (Dec 7 06:04/06:06) — host-network, self-healing, monitored.

## 4. Trend Summary (vs 2026-12-06)

| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent debt) |
| Backup `.env` copies (0) | ✅ PASS | No Change (sustained clean) |
| Workspace refs to legacy sheets creds | ✅ PASS | **Improved** (3 → 0) |
| WhatsApp functional | ✅ PASS | No Change (deliveries confirmed) |
| Polling conflict | ✅ RESOLVED | No Change (absent) |
| MATRIX_HOME_ROOM | ✅ RESOLVED | No Change (historical only) |
| Telegram API network flakiness | ⚠️ WARN | Minor IPv4 flap today; self-recovered |
| Silent cron delivery 24/55 | ⚠️ WARN | No Change (persistent debt) |

## 5. Recommendations

1. **Delete dead `~/.hermes/.env`** — the 404 token is a standing dual-root exposure. Consolidate to AppData root.
2. **Unlink/migrate `.openclaw/google-sheets-creds*.json`** — now referenced by 0 scripts; safe to archive or rotate the service account.
3. **Confirm `allow_all_users: true`** is intentional for multiplexed profiles.
4. **Re-evaluate `deliver=origin/local` on 24 jobs** — verify `checkin-mum`, `checkin-dad`, `stephanie-nurse-wellbeing`, and `2Real - FB Marketplace Batch Poster` deliver their output visibly to a channel.
5. Monitor Telegram IPv4 flap — if it widens across providers, treat as host-DNS/ISP.
