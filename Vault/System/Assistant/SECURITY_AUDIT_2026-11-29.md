# Security Audit — 2026-11-29

**Generated:** 2026-11-29 12:13 by Hermes security-audit cron (*security-policy-check* job)
**Scope:** Credential exposure · Channel integrity · Recent security events
**Overall: 🟢 STABLE** — Live Telegram token (AppData root, 46-char) VALID via direct `getMe` (@Ogaitchhermesbot id 8277244378). Gateway PID **28596** running, `gateway_state.json` reports Telegram **connected** (12:12 today) and WhatsApp **connected** (11-28 17:23; creds.json present). **0 backup `.env` copies**, no credential caches, `google_token.json` ACL clean, AGENTS.md no BOM. **No current-window `InvalidToken` / provider 401/403/429** — all token rejections historical (Oct). Persistent WARNs unchanged: dual-root token divergence, 24/55 silent cron targets, FB Poster flooder `5128ceaa` still **enabled + scheduled 10:00 daily**, dead-thread jobs, Nous Portal revoked, `MATRIX_HOME_ROOM` UnscopedSecretError **recurred today**. New flag: checkin-mum `c3db50f4` (deliver=origin, silent) is a known EMPTY-WA flooder per memory — recommend kill.

---

## 1. Credential Exposure

| Check | Status | Detail |
|-------|--------|--------|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` (@Ogaitchhermesbot, id 8277244378). Valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | 13-char divergent token returns HTTP 404. Live gateway uses AppData root (46-char). Persistent dual-root deviation. |
| Backup `.env` copies | ✅ PASS | **0** across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`. Sustained clean. |
| Credential caches | ✅ PASS | No `bws_cache.json` / `.secret_cache` in either root. |
| `.env`-reader scripts | ⚠️ WARN | Runtime workspace senders read tokens at process time (`scripts/{ghana_telegram_report, memory_review_telegram, mum_evening_checkin, ...}.py`, `~/.hermes/{apply_no_prefix_patch, care_checkin}.py`) + many dated `Vault/family/*` send helpers. Persistent. |
| `google_token.json` ACL | ✅ PASS | `icacls`: SYSTEM / Administrators / User only. No Everyone/BUILTIN\Users. |
| AGENTS.md BOM / invisible chars | ✅ PASS | Workspace AGENTS.md UTF-8, no BOM. Main `~/.hermes/AGENTS.md` absent. |
| `allow_all_users` (config.yaml) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` (multiplexed profiles). Persistent; confirm intentional. |

## 2. Channel Integrity

| Channel | Status | Detail |
|---------|--------|--------|
| Gateway process | ✅ PASS | Running PID **28596** (`gateway_state.json` pid; fresh gateway.log today 12:08). |
| Telegram adapter | ✅ PASS | Token valid (getMe). Polling healthy — `Connected (polling mode)`, `getUpdates progressing (generation 1)`, 60 commands registered. |
| WhatsApp | ✅ PASS | `gateway_state.json` = connected (11-28 17:23); creds.json present (11-29 12:07). NOTE: today's startup home-channel notif failed "Not connected to WhatsApp" (12:07) but state shows connected — flaky at boot, functional since. |
| Topic 20 (Memory Review) | ✅ PASS | Valid token (getMe ok). This job delivers to `telegram:-1003784520976:20`. Delivery succeeds. |
| Cron silent delivery | ⚠️ WARN | **24/55** jobs → `origin` (16) or `local` (8); 31 telegram-targeted. Persistent. |
| Defunct-thread jobs (`telegram:123286468`) | ⚠️ WARN | Job `aebf7e736923` — origin thread 424 lost at delivery (deliver=telegram:123286468, thread None). Not remediated. |
| Multiplex duplicate-credential | ⚠️ WARN | default/content-buddy and default/sat-nav share same `TELEGRAM_BOT_TOKEN`. Persistent. |
| **Flooder `5128ceaa`** | ⚠️ WARN | `2Real - FB Marketplace Batch Poster` **enabled=True, schedule `0 10 * * *`, deliver=origin**. Still running despite prior pause recommendation. 3+ cycles (persistent debt). |
| **checkin-mum `c3db50f4`** | ⚠️ NEW | deliver=origin (silent). Known EMPTY-WA flooder per memory → recommend **kill** to stop wasted runs. |

## 3. Recent Security Events

- ✅ **No current-window `InvalidToken` / token rejection** — agent.log InvalidToken count = 0. All `rejected by the server` entries historical (pre-recovery).
- ✅ **No provider 401/403/402/429 / InvalidKey failures** in gateway.log this window. (401s seen today are multiplexed-profile backend auth to Desktop API on harold/sat-nav — profile-scoping, not credential breach.)
- ✅ **No unauthorized-access / breach markers** this window. Last blocked-user event 08-13 (historical). Blocked-number auto-reply skips (WhatsApp `93575...`, 11-24) are normal spam handling.
- 💚 **Gateway lifecycle** — prior gateway (pid 17840) exited UNCLEANLY (SIGKILL/OOM) 11-27; replaced by PID 28596. Fresh stable.
- ⚠️ **`MATRIX_HOME_ROOM` UnscopedSecretError RECURRED today** (12:10). Was cleared through 11-28; now back. Internal multiplexing scoping bug — run `hermes gateway restart`.
- ⚠️ **Nous Portal still revoked (PERSISTENT).** Requires `hermes auth add nous`. Nous-managed providers offline.
- ℹ️ **Telegram transport flapping** — IPv4 IP failover (149.154.166.110 ↔ .220 ↔ getaddrinfo DNS fail) at 12:08 today and 11-27/11-28. All self-healed via sticky IP. Recurring, non-critical.
- ℹ️ **Desktop backend 30s timeouts / 401** on harold/sat-nav profile sessions (11-29 07:47) — UI polling/auth-scoping, health signal, not credential.

---

## Trend vs 2026-11-28

| Item | 11-28 | 11-29 | Direction |
|------|-------|-------|-----------|
| Telegram token (live) | PASS | PASS | No Change |
| Gateway | PASS (PID 22768) | PASS (PID 28596) | PID changed (restart) |
| WhatsApp | PASS | PASS (connected) | Stable |
| MATRIX_HOME_ROOM err | CLEARED | **RECURRED** | **Regression** |
| Nous Portal | revoked | revoked | **Unremediated** |
| Multiplex dup-credential | WARN | WARN | No Change |
| Dual-root token divergence | WARN | WARN | No Change (persistent) |
| Backup `.env` copies | PASS (0) | PASS (0) | No Change |
| Cron silent delivery | 24/55 | 24/55 | No Change (persistent) |
| Flooder `5128ceaa` | WARN (enabled) | WARN (enabled) | No Change (persistent, 3+ cycles) |
| checkin-mum flooder `c3db50f4` | — | WARN NEW | **NEW flag** |

**Persistent security debt (3+ cycles):** dual-root token divergence, 24/55 silent cron targets, `123286468` thread loss, Nous Portal revocation, multiplex duplicate-credential, `allow_all_users: true`, FB Poster flooder `5128ceaa`. **Regression:** MATRIX_HOME_ROOM error. **Recurring:** Telegram morning transport flapping (self-heals).

## 🔧 Remediation Priority
1. **Restore Nous Portal** — `hermes auth add nous`.
2. **Kill checkin-mum `c3db50f4`** (EMPTY-WA flooder) and **pause FB Poster `5128ceaa`** (enabled daily despite hold) — route through H approval.
3. `hermes gateway restart` to clear recurring `MATRIX_HOME_ROOM` UnscopedSecretError.
4. Delete stale `~/.hermes/.env` 13-char placeholder token → single authoritative AppData root.
5. Fix dead-thread job `aebf7e736923` (thread 424 lost at delivery; deliver=telegram:123286468 thread None).
6. Resolve multiplex duplicate-credential (content-buddy/sat-nav own tokens).
7. Re-review 24/55 silent cron targets (16 origin + 8 local).

## Retention Note
Rolling 7-day window: 11-20 … 11-28 on record; adding 11-29. Oldest (11-20) eligible for removal next cycle.

---
*Generated 2026-11-29 by Hermes security-audit cron.*
