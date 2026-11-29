# Security Audit — 2026-11-28

**Generated:** 2026-11-28 09:10 by Hermes security-audit cron (*security-policy-check* job)
**Scope:** Credential exposure · Channel integrity · Recent security events
**Overall: 🟢 STABLE** — Live Telegram token (AppData root, 46-char `...1UJE`) VALID via direct `getMe` (@Ogaitchhermesbot id 8277244378). Gateway PID **22768** confirmed alive (cmdline `--profile default gateway run`), fresh logs (09:10 today), Telegram polling healthy generation 1 at 09:05. WhatsApp delivering (server_ack/delivered 09:09). **0 backup `.env` copies**, no credential caches, both `google_token.json` ACLs clean. All `InvalidToken`/token rejections **historical** (Oct) — none current window. No provider 401/403/402/429 this window. **`MATRIX_HOME_ROOM` UnscopedSecretError RECOVERED** (absent last 2 days; was recurring). Persistent WARNs unchanged: dual-root token divergence, 24/55 silent cron targets (16 origin + 8 local), 2 dead-thread jobs (123286468), Nous Portal revocation, multiplex duplicate-credential, `allow_all_users: true`. **NEW WARN:** flooder `5128ceaa` (FB Batch Poster) is enabled + scheduled 10:00 daily despite prior "pause" recommendation. Desktop backend 30s timeouts on sat-nav profile session (08:13–09:09) — health signal, non-security.

---

## 1. Credential Exposure

| Check | Status | Detail |
|-------|--------|--------|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` (@Ogaitchhermesbot, id 8277244378). Valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | 13-char divergent token returns HTTP 404. Live gateway uses AppData root (46-char). Persistent dual-root deviation. |
| Backup `.env` copies | ✅ PASS | **0** across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`. Sustained clean. |
| Credential caches | ✅ PASS | No `bws_cache.json` / `.secret_cache` in either root. |
| `.env`-reader scripts | ⚠️ WARN | Runtime workspace senders read tokens at process time (`scripts/{ghana_telegram_report, memory_review_telegram, ...}.py`, `~/.hermes/care_checkin.py`) + legacy test artifacts. Persistent. |
| `google_token.json` ACL | ✅ PASS | Both roots `icacls`: SYSTEM / Administrators / User only. No Everyone/BUILTIN\Users. |
| AGENTS.md BOM / invisible chars | ✅ PASS | UTF-8, no BOM. Main `~/.hermes/AGENTS.md` absent. |
| `allow_all_users` (config.yaml) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` + `allow_all_users: true` (3 sites). Persistent; confirm intentional. |

## 2. Channel Integrity

| Channel | Status | Detail |
|---------|--------|--------|
| Gateway process | ✅ PASS | Running PID **22768** (confirmed via CIM cmdline `gateway run --quiet`, default profile). Fresh logs. |
| Telegram adapter | ✅ PASS | Token valid (getMe). Polling healthy generation 1 (09:05); confirmed `Connected (polling mode)`. |
| WhatsApp | ✅ PASS | Delivering today — `server_ack`/`delivered` at 09:09. (creds.json timestamp 07-19; session functional in memory/separate path.) |
| Topic 20 (Memory Review) | ✅ PASS | `getChat` → supergroup, is_forum=True. This job delivers to `telegram:-1003784520976:20`. Token valid → delivery succeeds. |
| Cron silent delivery | ⚠️ WARN | **24/55** jobs → `origin` (16) or `local` (8); 31 telegram-targeted (5 to thread 20). Persistent. |
| Defunct-thread jobs (`telegram:123286468`) | ⚠️ WARN | 2 jobs target dead DM thread. Not remediated. |
| Multiplex duplicate-credential | ⚠️ WARN | default/content-buddy and default/sat-nav share same `TELEGRAM_BOT_TOKEN`. Persistent. |
| **Flooder `5128ceaa` state** | ⚠️ WARN | `2Real - FB Marketplace Batch Poster` **enabled=True**, schedule `0 10 * * *`, deliver=origin. Runs visible in gateway-restart.log (`in-process pid 17840`). Prior recommendation was PAUSE pending H-go. |

## 3. Recent Security Events

- ✅ **No current-window `InvalidToken` / token rejection** — live token validated `getMe` (2026-11-28). All `rejected by the server` entries historical (Oct 1/6/13), pre-recovery.
- ✅ **No provider 401/403/402/429 / InvalidKey failures** this window (OpenRouter 402 hits are 10-30 historical).
- ✅ **No unauthorized-access / breach markers** this window (last blocked-user event 08-13, historical).
- 💚 **`MATRIX_HOME_ROOM` UnscopedSecretError RECOVERED** — absent in last 2 days of logs (was recurring every cycle through 11-26). Improvement.
- ⚠️ **Nous Portal still revoked (PERSISTENT).** Requires `hermes auth add nous`. Nous-managed providers offline.
- ℹ️ **Telegram morning transport flapping** — 05:14/05:15/05:17 IP failover (149.154.166.110 ↔ .220), 08:14 heartbeat timeout; all self-healed via sticky IP. Recurring pattern, non-critical.
- ℹ️ **Desktop backend 30s timeouts** on `sat-nav` profile session reads (08:13–09:09) — UI polling timeouts, health/performance signal, not a security event.

---

## Trend vs 2026-11-26

| Item | 11-26 | 11-28 | Direction |
|------|-------|-------|-----------|
| Telegram token (live) | PASS | PASS | No Change |
| Gateway | PASS (PID 17840) | PASS (PID 22768) | PID changed (restart) |
| WhatsApp | PASS | PASS (delivering) | Stable |
| MATRIX_HOME_ROOM err | WARN (recurring) | **CLEARED** | **Improved** |
| Nous Portal | revoked | revoked | **Unremediated** |
| Multiplex dup-credential | WARN | WARN | No Change |
| Dual-root token divergence | WARN | WARN | No Change (persistent) |
| Backup `.env` copies | PASS (0) | PASS (0) | No Change |
| Cron silent delivery | 24/55 | 24/55 | No Change (persistent) |
| Flooder `5128ceaa` | WARN (held) | WARN (enabled+scheduled) | Re-emphasized pause |
| `telegram:123286468` thread | WARN (2) | WARN (2) | Not remediated |

**Persistent security debt (3+ cycles):** dual-root token divergence, 24/55 silent cron targets, `telegram:123286468` thread loss, Nous Portal revocation, multiplex duplicate-credential, `allow_all_users: true`. **Improved:** MATRIX_HOME_ROOM error cleared. **Recurring:** Telegram morning transport flapping (self-heals).

## 🔧 Remediation Priority
1. **Restore Nous Portal** — `hermes auth add nous`; all Nous-managed tools offline.
2. **Pause flooder `5128ceaa` (FB Batch Poster)** — enabled + scheduled 10:00 daily despite prior hold recommendation; route through H approval.
3. Resolve multiplex duplicate-credential (content-buddy/sat-nav own tokens).
4. Delete stale `~/.hermes/.env` 13-char placeholder token → single authoritative AppData root.
5. Fix 2 Mom exercise-reminder jobs targeting dead thread `123286468`.
6. Re-review 24/55 silent cron targets.
7. Confirm `allow_all_users: true` intentional (3 config sites).

## Retention Note
Rolling 7-day window. Added 2026-11-28; deleting oldest (2026-11-19) to keep 7 on record.

---
*Generated 2026-11-28 by Hermes security-audit cron.*