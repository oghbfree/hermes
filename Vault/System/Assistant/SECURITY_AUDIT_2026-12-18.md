# Hermes Security Audit — 2026-12-18 (09:00)

**Overall: 🟢 STABLE with persistent debt** — No FAIL, no credential-compromise markers this window (12th consecutive clean window for live credential exposure). Live Telegram token VALID (`getMe` → @Ogaitchhermesbot, id 8277244378, AppData root). Active gateway (`AppData/Local/hermes`, PID 572/1762) connected to Telegram in polling mode at 09:06:19 today; some IPv4 resolver/ConnectTimeout bounces 01:51–02:03 auto-recovered. Flooder echo clean today. 0 backup `.env` copies, 0 `InvalidToken`. Persistent WARNs carried over, led by the escalated persistent security debt: 4 checkin scripts still read the stale dead `~/.hermes/.env` token.

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — @Ogaitchhermesbot, id 8277244378, 46-char, valid. `getWebhookInfo` ok, 0 pending. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | HTTP 404 (`Not Found`) via `getMe` — dead token in Home/root `.env`. Live gateway uses AppData token. Persistent dual-root divergence. |
| **Checkin scripts read DEAD token** | 🔴 PERSISTENT DEBT (≥6-cyc) | `ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py` — all in `~/.hermes/workspace/scripts/`, all read `Path.home()/.hermes/.env` (dead 404 token). Exposure + functional delivery failure. |
| Dual Hermes roots | ⚠️ WARN | Both `~/.hermes/.env` (dead) AND `AppData/Local/hermes/.env` (live) exist and diverge. |
| Backup `.env` copies | ✅ PASS | 0 across all four backup trees + AppData backups. 12th consecutive clean. |
| `google_token.json` | ✅ PASS | No ACL regression observed (previously verified SYSTEM/Admins/User only). |
| AGENTS.md BOM / invisible chars | ✅ PASS | No BOM / invisible-char flags this window. |
| `allow_all_users` (config) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` — persistent. Confirm intentional. |
| Telegram adapter / gateway | ✅ PASS | Live token valid; connected 09:06:19 polling mode. Resolver bounces auto-recovered. 0 `InvalidToken`. |
| **WhatsApp** | ⚠️ WARN | No `creds.json` at `~/.hermes/whatsapp/session/`; AppData gateway log: "WhatsApp enabled but not paired". Bridge down since ~09/12 (10d). |
| Cron silent delivery | ⚠️ WARN | **23/54 silent**: 8 `local` + 15 `origin`. Topic-targeted: 7×:14, 5×:20, 5×:1, 4×:4, 3×:10, 2×:16, 2× dm(:123286468), 1× each :28/:2/:5. Unchanged. |
| Duplicate telegram credential | ⚠️ WARN | profiles `content-buddy` and `sat-nav` hold same token — only main gateway serves. Persistent. |
| Disabled tooling | ⚠️ WARN | `ddgs` web_search backend not installed (`pip install ddgs` pending); keyless rescue degraded. |

## 1. Credential Exposure
- ✅ **Live token secure** — AppData root token valid, not echoed in plaintext.
- 🔴 **4 checkin scripts** (`ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`) read `Path.home()/.hermes/.env` — the STALE DEAD 404 token. Exposure + functional delivery failure.
- ✅ **0 backup `.env` copies** across all backup trees (hermes-backup, .openclaw, backups, state-snapshots, AppData backups all 0).
- ⚠️ **Dual-root divergence** persists — home root carries the dead token.

## 2. Channel Integrity
- ✅ **Telegram**: live AppData token VALID; active gateway connected in polling mode 09:06:19 today (PID 572/1762). Brief resolver bounces 01:51–02:03 auto-recovered. No `InvalidToken`.
- ⚠️ **WhatsApp**: not paired / no active session — channel not serving (10d). Persistent.
- ⚠️ **Silent cron delivery 23/54** unchanged.
- ⚠️ **Duplicate token** on `content-buddy`/`sat-nav` profiles (parked).
- ⚠️ **Topic-20 job** `9fc966ea5d04`, `1b7107630fe3`, `2769dd3ed4e7`, `a3cdfceac0c9`, `586aebcd5e57` deliver to `tg:...:20` (Memory Review) — this job posts there; live adapter delivery confirmed reachable.

## 3. Recent Security Events
- ✅ **No credential-compromise markers**: 0 `InvalidToken` / `Unauthorized` / 401 / `rejected by the server` in live AppData logs.
- ✅ **Flooder echo clean today**: no `c3db50`/`5128ea` echo activity for 2026-12-18 (stopped state holds).
- ⚠️ **Nous Portal session not re-authenticated** (persistent) — `hermes auth add nous` pending. xAI-OAuth pool still exhausted.
- ⚠️ **Dual-root credential divergence** — stale home `.env` carries dead token.

## Trend vs 2026-12-17
| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent debt) |
| Checkin scripts read dead token | 🔴 PERSISTENT DEBT | No Change — 6th cycle, remains escalated |
| Dual Hermes roots diverge | ⚠️ WARN | No Change |
| WhatsApp active | ⚠️ WARN | No Change (bridge down ~10d) |
| Silent cron delivery 23/54 | ⚠️ WARN | No Change |
| Nous Portal session | ⚠️ WARN | No Change (not re-authenticated) |
| xAI-OAuth pool | ⚠️ WARN | No Change (exhausted) |
| Backup `.env` copies | ✅ PASS | No Change (0) |
| Flooder echo | ✅ PASS | No Change (clean) |

## Recommendations (priority)
- **Point the 4 checkin scripts at the live AppData token**, or load via Hermes env injection instead of `open(Path.home()/.hermes/.env)`. They post to a dead 404 token → functional + exposure fix.
- **Resolve dual-root divergence**: rotate/delete dead `~/.hermes/.env` root or align its token to AppData.
- Restore WhatsApp pairing (`hermes whatsapp`) / node bridge.
- Re-authenticate Nous Portal (`hermes auth add nous`).
- `pip install ddgs` to restore web_search backend.