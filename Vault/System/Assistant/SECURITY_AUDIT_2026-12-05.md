# Hermes Security Audit — 2026-12-05 (07:00)

**Overall: 🟡 ATTENTION (trending toward 🟢)** — No FAIL items this window. Live Telegram token valid, gateway healthy with fresh logs, WhatsApp paired, 0 backup `.env` copies, no credential caches, no credential compromise events. Persistent WARNs remain: dual-root token divergence, 24/55 silent cron targets, `allow_all_users: true`. Notable **improvements**: `MATRIX_HOME_ROOM` error absent this window (unresolved for 4+ prior cycles), and workspace `.env`-reader scripts returned **0** matches.

Active config root: `C:\Users\User\AppData\Local\hermes\` (jobs.json + gateway.log live here).

---

## 1. Credential Exposure

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — @Ogaitchhermesbot, id 8277244378. Valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | Token carries same bot id 82772443 but returns HTTP 404 (`Not Found`) — revoked/dead. Live gateway uses AppData 46-char token. **Persistent dual-root deviation.** |
| Backup `.env` copies | ✅ PASS | **0** across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`, AppData `backups/`. Sustained clean. |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None present. |
| `.env`-reader scripts (root + workspace) | ✅ PASS | **0** matches. `~/.hermes/apply_no_prefix_patch.py` false-positive (`Path.home()` on installs tree, no env access). Improved vs 12-02 (21). |
| `google_token.json` ACL | ✅ PASS | `icacls`: SYSTEM (F) / Administrators (F) / User (F) only. No Everyone/BUILTIN\Users. |
| AGENTS.md BOM / invisible chars | ✅ PASS | No main AGENTS.md; workspace copy UTF-8 (CRLF), no BOM. |
| `allow_all_users` (config.yaml) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` (multiplexed profiles). Persistent — confirm intentional. |

## 2. Channel Integrity

| Check | Status | Detail |
|---|---|---|
| Gateway process | ✅ PASS | Running; `gateway.log` fresh (07:02 today, ~1 min before audit run); `hermes status` = running. 36 active / 55 total jobs. |
| Telegram adapter | ✅ PASS | Token valid (getMe). Polling healthy — recovered to **generation 10** this window. 60 commands registered. |
| Telegram network | ⚠️ WARN | Transient `ConnectTimeout` on Telegram API IPs (149.154.166.110 / .167.220) this window — host-network, **self-recovered**. Not credential/multi-provider. |
| Telegram polling conflict | ⚠️ WARN | `Conflict: terminated by other getUpdates request` at 05:34 in agent.log — a second polling instance ran. Likely dual-root/stale gateway racing the live one. Investigate. |
| WhatsApp | ✅ PASS | `creds.json` present + fresh (06:55 today) → paired. gateway_state reports connected. |
| Cron silent delivery | ⚠️ WARN | **24/55** silent: 8 `local` + 16 `origin`. 5 jobs target topic 20 (`telegram:-1003784520976:20`). |
| Sanctioned jobs | ⚠️ WARN | `checkin-mum` (daily 10:18, deliver=origin) and `2Real - FB Marketplace Batch Poster` (daily 10:00, deliver=origin) still enabled. No longer ~1/min spam, but both deliver=origin (silent). |

## 3. Recent Security Events

- ✅ **No credential-compromise markers**: No `InvalidToken`, no provider 401/403/402/429 rejected-key events this window.
- ✅ **Matrix recurrence resolved**: `MATRIX_HOME_ROOM` UnscopedSecretError **absent** today (recurred 12-02 and 12-03). Improvement — watch next cycle.
- ⚠️ Telegram getUpdates `Conflict` (dual polling) — see §2. Recommend ensuring only the AppData-root gateway polls.
- ⚠️ `Cron receipt recovery deferred` messages this window — scheduler receipts pending; expected under load, monitor.

## 4. Trend Summary (vs 2026-12-03)

| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent) |
| Backup `.env` copies (0) | ✅ PASS | No Change (sustained clean) |
| `.env`-reader scripts (0) | ✅ PASS | No Change (clean) |
| WhatsApp paired | ✅ PASS | No Change (connected) |
| MATRIX_HOME_ROOM error | ✅ RESOLVED | **Improved** (absent this window) |
| Silent cron delivery 24/55 | ⚠️ WARN | Persistent security/perf debt |

## 5. Recommendations

1. **Rotate/remove the dead `~/.hermes/.env` token** — revoke and delete the stale `~/.hermes/.env` to end dual-root divergence and its getUpdates polling conflict. Consolidate to AppData root only.
2. **Confirm `allow_all_users: true` is intentional** for multiplexed profiles.
3. **Reconsider `deliver=origin` on 24 jobs** if any should reach a user.
4. Verify `checkin-mum` / FB Batch Poster output — silent (`origin`) delivery means results only visible on-machine.
