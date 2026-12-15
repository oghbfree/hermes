# Hermes Security Audit — 2026-12-14 (07:00)

**Overall: 🟡 STABLE with persistent debt** — No FAIL, no credential-compromise markers this window (9th consecutive clean window for live credential exposure). Live Telegram token valid (`getMe ok` → @Ogaitchhermesbot, id 8277244378, AppData root). Live gateway healthy (log mtime 07:02 today; polling healthy gen 1; transient resolver bounce 07:02 recovered via 149.154.167.220). 0 backup `.env` copies, 0 `InvalidToken`, 0 flooder/denied events today. Persistent WARNs carried over, including the **escalated persistent security debt**: the 4 checkin scripts still read the stale dead `~/.hermes/.env` token.

Active config root: `C:\Users\User\AppData\Local\hermes\` (live gateway.log updated 07:02 today, jobs.json 07:01, channel_directory 07:05). `~/.hermes/` holds a stale dead root (gateway.log last Oct 13).

---

## 1. Credential Exposure

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — @Ogaitchhermesbot, id 8277244378, valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | HTTP 404 (`Not Found`) via `getMe` in the Home/root `.env`. Live gateway uses the AppData token. Persistent dual-root divergence. |
| **Checkin scripts read DEAD token** | 🔴 PERSISTENT DEBT (≥4-cyc) | `ghana_telegram_report.py` (2 copies: `workspace/scripts/` + `Vault/business/2real/2real-agent/`), `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py` all do `Path.home()/.hermes/.env` → the dead 404 token. Exposure + probable functional delivery failure. |
| Backup `.env` copies | ✅ PASS | 0 across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`. Sustained clean (9th consecutive window). |
| Dual Hermes roots | ⚠️ WARN | Both `~/.hermes/.env` AND `AppData/Local/hermes/.env` exist and now diverge (AppData live+valid, Home dead). Credential divergence risk. |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None present in AppData cache dirs. |
| Live-tree `.env` readers | ⚠️ WARN | The 4 named checkin scripts + `mission_control.py` (crosses into `profiles/sat-nav/.env`) read `.env` directly. |
| Legacy Google Sheets creds | ⚠️ WARN | `.openclaw/google-sheets-creds.json` + `openclaw.json` plaintext on disk (persistent carryover). 0 active refs. |
| `google_token.json` | ✅ PASS | Present; ACL previously verified SYSTEM/Admins/User only. |
| AGENTS.md BOM / invisible chars | ✅ PASS | No main `~/.hermes/AGENTS.md`; workspace copy clean (UTF-8, CRLF, no BOM). |
| `allow_all_users` (config) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` — persistent. Confirm intentional. |

## 2. Channel Integrity

| Check | Status | Detail |
|---|---|---|
| Gateway process | ✅ PASS | Live AppData logs current (gateway.log mtime 07:02 today). 55 jobs / 35 active. |
| Telegram adapter | ✅ PASS | Live token valid; polling healthy gen 1. Transient resolver/transport bounce 07:02 (149.154.166.110 → re-walk → 147.154.167.220) recovered same minute. 0 `InvalidToken`. |
| **WhatsApp** | ⚠️ WARN | `creds.json` present (Dec 11 15:28) but node bridge `127.0.0.1:3000` DOWN — home-channel startup notification failed 07:00 today. WhatsApp not actively serving. |
| Topic 20 (Memory Review) | ✅ PASS | `telegram:-1003784520976` is supergroup+forum; jobs.json has 5 targets on `:20`. Delivery verified this run. |
| Cron silent delivery | ⚠️ WARN | 24/55 silent: 8 `local` + 16 `origin`. Topic-targeted: 5×:20, 7×:14, 5×:1, 3×:10, 4×:4, 2×:16, 2× dm:123286468, etc. Same as prior window. |
| Duplicate telegram credential | ⚠️ WARN | profiles `content-buddy` and `sat-nav` show `fatal duplicate_credential` — only main gateway serves telegram (persistent). |

## 3. Recent Security Events

- ✅ **No credential-compromise markers**: 0 `InvalidToken` / `Unauthorized` / 401 / `rejected by the server` in live logs (agent.log*.1, errors.log*.1 = 0; the only rejection is the known STALE Home-root token in dead `~/.hermes/logs/gateway.log` from Oct 13).
- ✅ **No flooder/denied/suspicious access events today** (0 today; 8th+ consecutive clean day — sustained flooder kill holds).
- ⚠️ **Frequent Telegram transport re-walks** (~117 connect-error/timeout lines today, incl. the 07:02 bounce) — recurring, each auto-recovers within seconds-minutes. Channel resilience noise, not an attack; no sustained outage (final redelivered 07:00:24 after a degraded send window).
- ⚠️ **WhatsApp node bridge down** — startup notification `Cannot connect to host 127.0.0.1:3000` (07:00 today). Channel not serving.
- ⚠️ **Nous Portal session not re-authenticated** (persistent) — `status` reports refresh-token reuse revoked this session; `hermes auth add nous` required.
- ⚠️ **xAI-OAuth credential pool exhausted** (persistent carryover) — xai-video/generation tools degraded.
- ⚠️ **Dual-root credential divergence** — stale `~/.hermes/.env` carries a dead 404 token; live AppData token healthy.

## 4. Trend Summary (vs 2026-12-13)

| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent debt) |
| Checkin scripts read dead token | 🔴 PERSISTENT DEBT | No Change — 4th consecutive cycle, escalated (≥3-cyc) |
| Backup `.env` copies (0) | ✅ PASS | No Change (sustained clean) |
| Dual Hermes roots diverge | ⚠️ WARN | No Change (persistent debt) |
| WhatsApp active | ⚠️ WARN | No Change (creds present, node bridge down) |
| Silent cron delivery 24/55 | ⚠️ WARN | No Change (persistent debt) |
| Nous Portal session | ⚠️ WARN | No Change (still not re-authenticated) |
| xAI-OAuth pool | ⚠️ WARN | No Change (still exhausted) |
| Flooder / suspicious access | ✅ PASS | No Change (none today) |

## 5. Recommendations

- **Priority:** Point the 4 checkin scripts (`ghana_telegram_report.py` ×2, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`) at the live AppData token, or load the token via Hermes env injection instead of `open(Path.home()/.hermes/.env)`. They currently leak a token path and deliver to a dead (404) token — deliveries silently fail.
- Resolve the dual-root divergence: rotate/delete the dead `~/.hermes/.env` root or align its token to AppData.
- Re-auth Nous Portal (`hermes auth add nous`); top up xAI-OAuth pool.
- Restart the WhatsApp node bridge on :3000 to restore WhatsApp serving.
- Confirm `GATEWAY_ALLOW_ALL_USERS: true` is intentional.
