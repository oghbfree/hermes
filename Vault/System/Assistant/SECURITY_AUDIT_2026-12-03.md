# Security Audit — 2026-12-03

**Generated:** 2026-12-03 08:00 by Hermes security-audit cron (*security-policy-check* job)
**Scope:** Credential exposure · Channel integrity · Recent security events
**Overall: 🟡 ATTENTION** — Live Telegram token (AppData root, 46-char) VALID via direct `getMe` (@Ogaitchhermesbot id 8277244378). Gateway PID **24352** running (stable since ~11-29, unchanged from 12-02), `gateway_state.json` (fresh) reports **Telegram connected, WhatsApp connected**. Telegram polling confirmed healthy (60 commands registered; getUpdates generation-1 progressing 07:56). WhatsApp actively delivering (read/delivered/server_ack statuses 07:57 today). **0 backup `.env` copies**, no credential caches, `google_token.json` ACL clean (SYSTEM/Administrators/User only), AGENTS.md no BOM. **No current-window `InvalidToken` / provider 401/403/402/429.** Persistent WARNs: dual-root token divergence (stale `~/.hermes/.env` 404 token), 24/55 silent cron targets, FB Poster `5128ceaa` + checkin-mum `c3db50f4` still enabled, multiplex duplicate-credential (content-buddy & sat-nav sub-profile telegram **fatal**), `allow_all_users: true`, **Nous Portal revoked**. **Unremediated recurrence:** `MATRIX_HOME_ROOM` UnscopedSecretError **recurred again today (07:57–07:58, inside this audit window)** — 4+ audit cycles unresolved.

---

## 1. Credential Exposure

| Check | Status | Detail |
|-------|--------|--------|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` (@Ogaitchhermesbot, id 8277244378). Valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | 13-char divergent token returns HTTP 404. Live gateway uses AppData root 46-char token. Persistent dual-root deviation. |
| Backup `.env` copies | ✅ PASS | **0** across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`, AppData `backups/`. Sustained clean. |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None in `~/.hermes/cache` or AppData `cache/`. |
| `.env`-reader scripts (workspace) | ✅ PASS* | Current-scope grep of `workspace/*.py` returned **0** `open(…env)`/`dotenv`/token matches (prior audits flagged these — improvement, verify). |
| `/tmp` ad-hoc scripts | ⚠️ WARN | 6 `/tmp/*.py` match token/env patterns (browser/CDP probes incl. `fb_login_probe.py`). Runtime probes only, not scheduled senders; recommend purging at next cleanup. |
| `google_token.json` ACL (both roots) | ✅ PASS | `icacls` both: SYSTEM (I)(F) / Administrators (I)(F) / User (I)(F) only. No Everyone/BUILTIN\Users. |
| AGENTS.md BOM / invisible chars | ✅ PASS | No main AGENTS.md (`~/.hermes` and AppData); workspace copy UTF-8 (CRLF), no BOM. |
| `allow_all_users` (config.yaml) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` (multiplexed profiles). Persistent — confirm intentional. |
| Sub-profile `.env` count | ⚠️ WARN | Live `.env` files exist for `coach`, `content-buddy`, `harold`, `sat-nav`, `taiwah` profiles. Expected for multiplexing, but content-buddy/sat-nav telegram duplicate-credential (see §3). |

## 2. Channel Integrity

| Channel | Status | Detail |
|---------|--------|--------|
| Gateway process | ✅ PASS | Running PID **24352**, `gateway_state.json` PID 24352 (`gateway_state: running`, active_agents 3), start_time 179609634578 stable. `hermes status` = gateway running. |
| Telegram adapter | ✅ PASS | Token valid (getMe). Polling healthy — 60 commands registered, getUpdates generation-1 confirmed 07:56, inbound/outbound flowing. |
| WhatsApp | ✅ PASS | `gateway_state` = connected (updated 12-01, no attention). Active delivery confirmed 07:57 (read/delivered/server_ack statuses, text batches flushing). |
| Topic 20 (Memory Review) | ✅ PASS | Valid token → this job's `telegram:-1003784520976:20` delivery succeeds. |
| Cron silent delivery | ⚠️ WARN | **24/55** jobs → `origin` (16) or `local` (8); 31 telegram-targeted (topics 1,2,4,5,10,14,16,20,28 + chat). Persistent. |
| Sub-profile telegram (content-buddy, sat-nav) | ⚠️ WARN | Both **fatal** — `duplicate_credential`: share `default` profile's token. Multiplex duplicate-credential unresolved; sub-profile UIs off. |
| **Flooder `5128ceaa`** | ⚠️ WARN | `2Real - FB Marketplace Batch Poster` **enabled=True, schedule `0 10 * * *`, deliver=origin**. Still running (sanctioned 5/day). 3+ cycles (persistent debt). |
| **checkin-mum `c3db50f4`** | 🔴 WARN | enabled daily (`18 10 * * *`), deliver=origin (silent). Known EMPTY-WA flooder per memory → **recommend kill.** |
| checkin-dad `f21f8326` | ℹ️ NEW | enabled `4 10 * * 0,1,4`, deliver=origin (silent). Same pattern family. |
| WhatsApp Catalogue Poster `18cee69a` | ⚠️ WARN | enabled `0 9 * * *`, deliver=local (silent). Route through H. |
| stephanie-nurse `f747316d` | ℹ️ NEW | enabled `0 9 * * 2`, deliver=local (silent). |

## 3. Recent Security Events

- ✅ **No current-window `InvalidToken` / token rejection** — live token valid via getMe; no rejections in today's logs. All Telegram token-reject tracebacks in gateway.log are **historical (Aug–Oct)**, none from the live AppData log.
- ✅ **No provider 401/403/402/429 / InvalidKey today** (0 credential-rejection matches in `errors.log`).
- ✅ **No unauthorized-access / breach markers** this window. Last blocked-user event 08-13 (historical).
- 💚 **Gateway lifecycle** — PID 24352 stable since ~11-29; no unclean-exit/crash this window. API-key health shows providers OK.
- 🔴 **`MATRIX_HOME_ROOM` UnscopedSecretError RECURRED today 07:57–07:58 (inside this run)** — internal multiplexed-gateway profile-scoping bug, persists across 4+ audit cycles despite prior `hermes gateway restart` recommendation. Internal only, not a credential leak. **Escalated — now persistent debt.**
- 🔴 **Nous Portal revoked** — `Not logged in`: "**detected refresh-token reuse and revoked this session**". Single-use refresh-token misuse; re-auth with `hermes auth add nous`. Still unresolved (persistent).
- ℹ️ Minor: cron receipt-recovery deferral entries at 04:07 today (scheduler housekeeping, self-handled).

---

## Trend vs 2026-12-02

| Item | 12-02 | 12-03 | Direction |
|------|-------|-------|-----------|
| Telegram token (live) | PASS | PASS | No Change |
| Gateway | PASS (PID 24352) | PASS (PID 24352) | Stable, no restart |
| WhatsApp | PASS (connected) | PASS (connected, delivering 07:57) | Stable |
| MATRIX_HOME_ROOM err | RECURRED (08:39) | **RECURRED (07:57)** | **Unremediated / escalated to persistent debt** |
| Sub-profile telegram | fatal | fatal | No Change |
| Nous Portal | revoked (pending) | **revoked (refresh-token reuse)** | Unremediated — now confirmed root cause |
| Dual-root token divergence | WARN | WARN | No Change (persistent) |
| Backup `.env` copies | PASS (0) | PASS (0) | No Change |
| Workspace `.env`-readers | WARN (21) | PASS (0 matched) | **Improved** (verify) |
| Cron silent delivery | 24/55 | 24/55 | No Change (persistent) |
| Flooder `5128ceaa` | WARN (enabled) | WARN (enabled) | No Change (persistent, 3+ cycles) |
| checkin-mum `c3db50f4` | WARN (enabled) | 🔴 WARN (enabled) | No Change (still enabled) |

**Persistent security debt (3+ cycles):** dual-root token divergence, 24/55 silent cron targets, Nous Portal revocation, multiplex duplicate-credential, `allow_all_users: true`, FB Poster `5128ceaa`, MATRIX_HOME_ROOM error (escalated). **Improved:** workspace `.env`-reader scripts.

## 🔧 Remediation Priority
1. **Kill checkin-mum `c3db50f4`** (EMPTY-WA flooder, silent) and **pause FB Poster `5128ceaa`** — route through H approval. Review new checkin-dad `f21f8326` / nurse `f747316d`.
2. **Re-auth Nous Portal** — `hermes auth add nous` (single-use refresh token misused → revoked; persistent).
3. **Resolve multiplex duplicate-credential** — content-buddy/sat-nav need own Telegram tokens (sub-profile telegram currently **fatal**).
4. `hermes gateway restart` to clear recurring `MATRIX_HOME_ROOM` UnscopedSecretError (persists 4+ cycles; if it keeps happening use `hermes debug share`).
5. Delete stale `~/.hermes/.env` 13-char placeholder → single authoritative AppData root.
6. Re-review 24/55 silent cron targets (16 origin + 8 local); route Catalogue Poster `18cee69a` (local) through H.

## Retention Note
Rolling 7-day window (12-03 back): 11-26, 11-28, 11-29, 12-02 present + adding 12-03. Oldest 11-25 (and earlier 11-20…11-23 already removed) eligible for removal to keep ≤7.

---
*Generated 2026-12-03 by Hermes security-audit cron.*
