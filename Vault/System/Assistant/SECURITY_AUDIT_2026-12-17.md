# Hermes Security Audit — 2026-12-17 (07:00)

**Overall: 🟢 STABLE with persistent debt** — No FAIL, no credential-compromise markers this window (11th consecutive clean window for live credential exposure). Live Telegram token valid (`getMe` → @Ogaitchhermesbot, id 8277244378, AppData root, 46-char). Gateway healthy (PID 18396, running; logs current to 07:01 today; brief IPv4 resolver ConnectTimeout bounces 06:58–07:01 auto-recovered). Flooder echo **not observed** in today's logs (clean). 0 backup `.env` copies, 0 `InvalidToken`. Persistent WARNs carried over, led by the escalated persistent security debt: 4 checkin scripts still read the stale dead `~/.hermes/.env` token.

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — @Ogaitchhermesbot, id 8277244378, 46-char, valid via direct API. `has_topics_enabled:true`. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | HTTP 404 (`Not Found`) via `getMe` — 13-char dead token in Home/root `.env`. Live gateway uses AppData token. Persistent dual-root divergence. |
| **Checkin scripts read DEAD token** | 🔴 PERSISTENT DEBT (≥5-cyc) | `ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py` — all present in `~/.hermes/workspace/scripts/`, all use the dead 404 home token. Exposure + probable functional delivery failure. |
| Dual Hermes roots | ⚠️ WARN | Both `~/.hermes/.env` (dead) AND `AppData/Local/hermes/.env` (live) exist and diverge. Credential divergence risk. |
| Backup `.env` copies | ✅ PASS | 0 across `backups/`, `state-snapshots/`, `hermes-backup/`, `.openclaw/`. 11th consecutive clean. |
| `google_token.json` | ✅ PASS | Present; ACL previously verified SYSTEM/Admins/User only. |
| AGENTS.md BOM / invisible chars | ✅ PASS | No BOM / invisible-char flags this window. |
| `allow_all_users` (config) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` — persistent. Confirm intentional. |
| Telegram adapter | ✅ PASS | Live token valid; 0 `InvalidToken`. IPv4 resolver bounces auto-recover. |
| **WhatsApp** | ⚠️ WARN | `creds.json` present (Dec 11 15:28) but WA chat bridge DOWN (node bridge offline since ~09/12). Not actively serving. |
| Cron silent delivery | ⚠️ WARN | **23/54 silent**: 8 `local` + 15 `origin`. Topic-targeted: 7×:14, 5×:20, 5×:1, 4×:4, 3×:10, 2×:16, 2× dm(:123286468), 1× each :28/:2/:5. Unchanged from prior window. |
| Duplicate telegram credential | ⚠️ WARN | profiles `content-buddy` and `sat-nav` hold the same TELEGRAM_BOT_TOKEN — only main gateway serves Telegram; others parked. Persistent. |

## 1. Credential Exposure
- ✅ **Live token secure** — AppData root token valid, never echoed in plaintext in this report.
- 🔴 **4 checkin scripts** (`ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`) read `Path.home()/.hermes/.env` — the STALE DEAD 404 token. This is both an exposure vector (token path in scripts) and a functional delivery failure (they post to a revoked credential).
- ✅ **0 backup `.env` copies** across all four backup trees.
- ⚠️ **Dual-root divergence** persists — home root carries the dead token.

## 2. Channel Integrity
- ✅ **Telegram**: live AppData token VALID; gateway running (PID 18396); health confirmed via direct `getMe`. IPv4 sticky-path ConnectTimeout bounces 06:58–07:01 each auto-recovered within ~15s (no persistent outage).
- ⚠️ **WhatsApp**: `creds.json` present but node bridge `:3000` DOWN — channel not serving (persistent).
- ⚠️ **Silent cron delivery 23/54** unchanged.
- ⚠️ **Duplicate token** on `content-buddy`/`sat-nav` profiles — parked adapters (persistent).

## 3. Recent Security Events
- ✅ **No credential-compromise markers**: 0 `InvalidToken` / `Unauthorized` / 401 / `rejected by the server` in live logs.
- ✅ **Flooder echo clean today**: no `c3db50`/`5128ea` echo activity in gateway/agent logs for 2026-12-1x. Confirms the stopped state (no activity since Dec 14).
- ⚠️ **Nous Portal session not re-authenticated** (persistent) — `hermes auth add nous` pending. xAI-OAuth pool still exhausted.
- ⚠️ **Dual-root credential divergence** — stale home `.env` carries dead token.

## Trend vs 2026-12-16
| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent debt) |
| Checkin scripts read dead token | 🔴 PERSISTENT DEBT | No Change — 6th cycle, remains escalated |
| Dual Hermes roots diverge | ⚠️ WARN | No Change (persistent debt) |
| WhatsApp active | ⚠️ WARN | No Change (creds present, bridge down) |
| Silent cron delivery 23/54 | ⚠️ WARN | No Change (persistent debt) |
| Nous Portal session | ⚠️ WARN | No Change (not re-authenticated) |
| xAI-OAuth pool | ⚠️ WARN | No Change (still exhausted) |
| Backup `.env` copies | ✅ PASS | No Change (0) |
| Flooder echo | ✅ PASS | No Change (clean) |

## Recommendations (priority)
- **Point the 4 checkin scripts at the live AppData token**, or load via Hermes env injection instead of `open(Path.home()/.hermes/.env)`. They deliver to a dead 404 token → functional + exposure fix.
- **Resolve dual-root divergence**: rotate/delete dead `~/.hermes/.env` root or align its token to AppData.
- Restore WA chat bridge (node `:3000`).
- Re-authenticate Nous Portal (`hermes auth add nous`).