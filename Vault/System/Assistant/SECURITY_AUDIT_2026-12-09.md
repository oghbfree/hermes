# Hermes Security Audit — 2026-12-09 (20:00)

**Overall: 🟢 STABLE** — No FAIL items this window (4th consecutive stable window). Live Telegram token valid (`getMe ok` → @Ogaitchhermesbot), gateway healthy with fresh logs (20:00, PID 11748), Telegram adapter connected (polling confirmed, 60 commands registered), topic 20 verified as supergroup+forum, 0 backup `.env` copies, no credential caches, no `InvalidToken` in current logs. New/persistent WARNs: **4 workspace checkin scripts open `~/.hermes/.env` directly**, `mission_control.py` reads sat-nav profile `.env`, WhatsApp gateway in reconnect-timeout loop (bridge up, SessionError decrypts), dead `~/.hermes/.env` dual-root token, silent cron delivery (24/55), Nous portal still not re-authenticated.

Active config root: `C:\Users\User\AppData\Local\hermes\` (gateway.log, jobs.json, whatsapp all live here).

---

## 1. Credential Exposure

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — **@Ogaitchhermesbot**, id 8277244378, 46-char token, valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | 13-char token, HTTP 404 (`Not Found`) — dead/revoked. Live gateway uses AppData token. **Persistent dual-root divergence** (every cycle since Dec 2). |
| Backup `.env` copies | ✅ PASS | **0** across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`. Sustained clean (4th consecutive window). |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None present in AppData or `~/.hermes` cache dirs. |
| Live-tree `.env` readers | ⚠️ WARN | **4 scripts in `workspace/scripts/` open `Path.home()/.hermes/.env` directly** to extract `TELEGRAM_BOT_TOKEN`: `ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`. Leak token to process table/logs. **Also** `mission_control.py` still reads `profiles/sat-nav/.env` (line 113). |
| Legacy Google Sheets creds | ⚠️ WARN | `.openclaw/google-sheets-creds.json` + `-fixed.json` + `openclaw.json` (37KB) plaintext on disk. 0 workspace refs. Migrate/rotate. |
| `google_token.json` ACL | ✅ PASS | `icacls`: SYSTEM (F) / Administrators (F) / User (F) only. No Everyone/BUILTIN\Users. |
| AGENTS.md BOM / invisible chars | ✅ PASS | No main AGENTS.md (`~/.hermes/AGENTS.md` absent); workspace copy UTF-8 (CRLF), **no BOM**. |
| `allow_all_users` (config) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` (multiplexed profiles), also set in `.hermes/config.yaml`. Persistent — confirm intentional. |

## 2. Channel Integrity

| Check | Status | Detail |
|---|---|---|
| Gateway process | ✅ PASS | PID 11748 (python.exe, ~622 MB) alive via tasklist. `gateway.log` fresh (**20:00** today). 55 jobs / 6 profiles scheduled. |
| Telegram adapter | ✅ PASS | Live token valid; gateway log: `Connected to Telegram (polling mode)` (19:53), `✓ telegram connected`, sticky IPv4 149.154.166.110, `set_my_commands` OK (60 cmds), getUpdates progressing. |
| Telegram network | ✅ PASS | No IPv4-literal flap logged this window; single sticky path stable. |
| Topic 20 (Memory Review) | ✅ PASS | `getChat` → supergroup **Agent Hermes**, `is_forum=true`, thread 20 present in channel_directory. Send perm OK. |
| WhatsApp | ⚠️ WARN | Bridge process found, `creds.json` present (**19:56** today). BUT gateway reconnect-loop: `connect timed out after 30s` (attempts 2–4, 19:55–20:00, backoff to 240s). `bridge.log` shows `SessionError: No matching sessions found` decrypt failures (a bridge message decrypt issue, not credential). Not confirmed connected this window. |
| Cron silent delivery | ⚠️ WARN | **24/55** silent: 8 `local` + 16 `origin`. 31 topic-targeted (valid). Same as prior window. |
| Duplicate telegram credential | ⚠️ WARN | gateway.log: profiles `default` & `content-buddy`, `default` & `sat-nav` configure the **same** telegram credential — duplicates refused to start (one credential can't be consumed twice). Main gateway runs unaffected, but the multiplexed profiles' telegram is not served. |

## 3. Recent Security Events

- ⚠️ **Persistent: Nous Portal session still not re-authenticated.** `auth.json` credential_pool contains only openrouter + gemini (both source bitwarden); **no nous entry**. Refresh-token-reuse revocation flagged since Dec 8 remains unresolved — Nous-managed tooling offline until `hermes auth add nous`.
- ✅ **No credential-compromise markers**: 0 `InvalidToken` in `agent.log`, `errors.log`, `gateway.log`. The `Unauthorized`/403-hit files (`bootstrap-installer.log`, `desktop.log`, `gateway-stdio.log`) are stale — last modified outside current window, bridge/installer-auth only.
- ✅ **No polling conflict** (absent since Dec 5).

## 4. Trend Summary (vs 2026-12-08)

| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent debt) |
| Backup `.env` copies (0) | ✅ PASS | No Change (sustained clean) |
| Workspace `.env` readers | ⚠️ WARN | **Regressed** — 4 checkin scripts open `~/.hermes/.env` directly (new finding); `mission_control.py` still reads sat-nav `.env` |
| WhatsApp functional | ⚠️ WARN | **Regressed from PASS** — was connected (12-08), now reconnect-timeout loop with SessionError decrypts |
| Polling conflict | ✅ RESOLVED | No Change (absent) |
| Telegram API network flakiness | ✅ PASS | No flap today |
| Silent cron delivery 24/55 | ⚠️ WARN | No Change (persistent debt) |
| Nous Portal session | ⚠�� WARN | No Change (still not re-authenticated) |

## 5. Recommendations

1. **Delete dead `~/.hermes/.env`** (and `.env.bak-*`) — the 404 token is a standing dual-root exposure. Consolidate to AppData root.
2. **Refactor the 4 workspace checkin scripts** (`ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`) — stop opening `~/.hermes/.env` directly; read the token from Hermes env/cred store or the live AppData root. Removes 4 live-tree `.env` readers.
3. **Refactor `mission_control.py`** — stop reading `profiles/sat-nav/.env` directly (line 113). Inject via Hermes cred store.
4. **Re-authenticate Nous Portal** (`hermes auth add nous`) — refresh-token-reuse revoked the session; Nous tooling offline pending this.
5. **Resolve WhatsApp disconnect** — gateways bridge connect keeps timing out (SessionError decrypts on `233548685490`/`190825514406049`). Check bridge state; worst case it needs a re-pair. Channel not currently confirmed functional.
6. **Unlink/rotate `.openclaw/*.json`** — plaintext legacy service account + openclaw.json config, 0 active refs.
7. **Resolve duplicate telegram credential** across `default`/`content-buddy`/`sat-nav` — give each profile its own credential or disable telegram for non-serving profiles.
8. **Re-evaluate `deliver=origin/local` on 24 jobs** — verify key checkin/ops jobs (`checkin-mum`, `checkin-dad`, `stephanie-nurse-wellbeing`, `2Real` batch posters) deliver visibly.

---
*Audit performed 2026-12-09 20:00 GMT by internal security-audit cron. Non-destructive inspection only. No secrets echoed in this report.*
