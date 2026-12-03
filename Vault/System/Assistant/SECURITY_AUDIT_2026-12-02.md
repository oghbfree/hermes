# Security Audit — 2026-12-02

**Generated:** 2026-12-02 08:42 by Hermes security-audit cron (*security-policy-check* job)
**Scope:** Credential exposure · Channel integrity · Recent security events
**Overall: 🟡 ATTENTION** — Live Telegram token (AppData root, 46-char) VALID via direct `getMe` (@Ogaitchhermesbot id 8277244378). Gateway PID **24352** running, `gateway_state.json` (AppData, fresh 08:39 today) reports Telegram **connected**, WhatsApp **connected**, api_server connected. **0 backup `.env` copies**, no credential caches, `google_token.json` ACL clean (SYSTEM/Administrators/User only), AGENTS.md no BOM. **No `InvalidToken` / provider 401/403/429 this window**; transmitted transient OpenRouter connection errors early-morning (08:33, host-network, self-recovered). Persistent WARNs: dual-root token divergence, 24/55 silent cron targets, FB Poster `5128ceaa` + checkin-mum `c3db50f4` still enabled, multiplex duplicate-credential (content-buddy & sat-nav sub-profile telegram **fatal**), `allow_all_users: true`. **Regression:** `MATRIX_HOME_ROOM` UnscopedSecretError **recurred today (08:39–08:40)** despite restart history.

---

## 1. Credential Exposure

| Check | Status | Detail |
|-------|--------|--------|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` (@Ogaitchhermesbot, id 8277244378). Valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | 13-char divergent token returns HTTP 404 (`Not Found`). Live gateway uses AppData root 46-char token. Persistent dual-root deviation. |
| Backup `.env` copies | ✅ PASS | **0** across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`, and AppData `backups/`. Sustained clean. |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None in `~/.hermes/cache` or AppData `cache/`. |
| `.env`-reader scripts | ⚠️ WARN | 21 workspace `*.py` scripts use `open(…env)`/`getenv`/`dotenv` (e.g. `test_creds.py`, `test_sheets.py`, `fetch_sheet.py`, `transcribe_groq.py`, dated send helpers). Runtime senders read tokens at process time. Persistent. |
| `google_token.json` ACL | ✅ PASS | `icacls`: SYSTEM (I)(F) / Administrators (I)(F) / User (I)(F) only. No Everyone/BUILTIN\Users. |
| AGENTS.md BOM / invisible chars | ✅ PASS | Workspace AGENTS.md UTF-8 (CRLF), no BOM. Main `~/.hermes/AGENTS.md` absent. |
| `allow_all_users` (config.yaml) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` (multiplexed profiles). Persistent; confirm intentional. |

## 2. Channel Integrity

| Channel | Status | Detail |
|---------|--------|--------|
| Gateway process | ✅ PASS | Running PID **24352**, `gateway_state.json` updated 08:39 today, `hermes status` shows gateway running. Photo-size process healthy (850MB RSS). |
| Telegram adapter | ✅ PASS | Token valid (getMe). Polling healthy — 60 commands registered, inbound/outbound messages flowing today (08:35–08:38). |
| WhatsApp | ✅ PASS | `gateway_state` = connected. NOTE: today 08:35 home-channel startup notif failed "Not connected to WhatsApp" while state shows connected — flaky at boot, functional since (08:36/08:37 inbound processed). |
| Topic 20 (Memory Review) | ✅ PASS | Valid token (getMe ok). This job delivers to `telegram:-1003784520976:20`. Delivery succeeds. |
| Cron silent delivery | ⚠️ WARN | **24/55** jobs → `origin` (16) or `local` (8); 31 telegram-targeted. Persistent. |
| Sub-profile telegram (content-buddy, sat-nav) | ⚠️ WARN | Both **fatal** — `duplicate_credential`: share `default` profile's token. Multiplex duplicate-credential unresolved; sub-profile UIs off. |
| **Flooder `5128ceaa`** | ⚠️ WARN | `2Real - FB Marketplace Batch Poster` **enabled=True, schedule `0 10 * * *`, deliver=origin**. Still running (sanctioned 5/day). 3+ cycles (persistent debt). |
| **checkin-mum `c3db50f4`** | ⚠️ WARN | enabled daily (18 10 * * *), deliver=origin (silent). Known EMPTY-WA flooder per memory → recommend kill. |
| WhatsApp Catalogue Poster `18cee69a` | ⚠️ WARN | enabled `0 9 * * *`, deliver=local (silent). Route through H. |

## 3. Recent Security Events

- ✅ **No current-window `InvalidToken` / token rejection** — live token valid via getMe; no rejections in today's logs. All Telegram token-reject tracebacks in gateway.log are **historical (Aug–Oct)**.
- ✅ **No provider 401/403/402/429 / InvalidKey** today. (401s on sub-profile sessions are Desktop-API auth-scoping on content-buddy/sat-nav — blocked by the fatal duplicate-credential.)
- ✅ **No unauthorized-access / breach markers** this window. Last blocked-user event 08-13 (historical). WhatsApp blocked-number auto-reply skips are normal spam handling.
- 💚 **Gateway lifecycle** — PID 24352 stable since ~11-29 (writer start 179609634578). No unclean-exit/crash this window.
- ⚠️ **`MATRIX_HOME_ROOM` UnscopedSecretError RECURRED today (08:39–08:40)** — internal multiplexed-gateway profile-scoping bug, persists despite prior `hermes gateway restart` recommendation. Internal only, not credential leak.
- ℹ️ **Transient OpenRouter connection errors 08:33 today** — `Connection error` / `All connection attempts failed` (~8 occurrences over 30s), API calls retried and succeeded (auto-recovery cycle 1/5). Host-network blip (dual-stack path failed, self-healed), not credential.
- ⚠️ **Nous Portal** — not reverified this cycle; prior audits report revoked (PERSISTENT). Requires `hermes auth add nous`.

---

## Trend vs 2026-11-29

| Item | 11-29 | 12-02 | Direction |
|------|-------|-------|-----------|
| Telegram token (live) | PASS | PASS | No Change |
| Gateway | PASS (PID 28596) | PASS (PID 24352) | PID changed (restart) |
| WhatsApp | PASS | PASS (connected) | Stable (boot flake) |
| MATRIX_HOME_ROOM err | RECURRED | **RECURRED (08:39 today)** | **Unremediated / persistent** |
| Sub-profile telegram (content-buddy/sat-nav) | WARN | **fatal** (dup-credential) | **Worsened to fatal** |
| Nous Portal | revoked | (not rechecked) | Persistently pending |
| Multiplex dup-credential | WARN | WARN | No Change (persistent) |
| Dual-root token divergence | WARN | WARN | No Change (persistent) |
| Backup `.env` copies | PASS (0) | PASS (0) | No Change |
| Cron silent delivery | 24/55 | 24/55 | No Change (persistent) |
| Flooder `5128ceaa` | WARN (enabled) | WARN (enabled) | No Change (persistent, 3+ cycles) |
| checkin-mum `c3db50f4` | WARN NEW | WARN | No Change (still enabled) |

**Persistent security debt (3+ cycles):** dual-root token divergence, 24/55 silent cron targets, Nous Portal revocation, multiplex duplicate-credential, `allow_all_users: true`, FB Poster `5128ceaa`. **Persistent recurring:** MATRIX_HOME_ROOM error. **New/worsened:** sub-profile telegram now fatal (content-buddy/sat-nav).

## 🔧 Remediation Priority
1. **Kill checkin-mum `c3db50f4`** (EMPTY-WA flooder, silent) and **pause FB Poster `5128ceaa`** — route through H approval.
2. `hermes gateway restart` to clear recurring `MATRIX_HOME_ROOM` UnscopedSecretError (persistent despite prior restarts; if it keeps happening use `hermes debug share`).
3. **Resolve multiplex duplicate-credential** — give content-buddy and sat-nav their own Telegram tokens (sub-profile telegram currently **fatal**).
4. Delete stale `~/.hermes/.env` 13-char placeholder token → single authoritative AppData root.
5. Restore Nous Portal — `hermes auth add nous`.
6. Re-review 24/55 silent cron targets (16 origin + 8 local) and route WhatsApp Catalogue Poster `18cee69a` (local) for delivery.

## Retention Note
Rolling 7-day window: 11-26 … 11-29 on record; adding 12-02. Oldest (11-20, 11-21, 11-22, 11-23, 11-25) eligible for removal to keep 7 files.

---
*Generated 2026-12-02 by Hermes security-audit cron.*