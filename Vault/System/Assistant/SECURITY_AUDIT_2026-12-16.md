# Hermes Security Audit — 2026-12-16 (07:00)

**Overall: 🟢 STABLE with persistent debt** — No FAIL, no credential-compromise markers this window (10th consecutive clean window for live credential exposure). Live Telegram token valid (`getMe ok` → @Ogaitchhermesbot, id 8277244378, AppData root, 46-char). Live gateway healthy (logs current to 06:14 today; polling recovered gen 2; transient resolver bounce 06:02–06:03 auto-recovered). **FLOODER echo no longer active** — no flooder/echo events logged since Dec 14 (improvement over prior 10-day ~1/min pattern). 0 backup `.env` copies, 0 `InvalidToken`. Persistent WARNs carried over, notably the **escalated persistent security debt**: checkin scripts still read the stale dead `~/.hermes/.env` token.

Active config root: `C:\Users\User\AppData\Local\hermes\` (live gateway.log update 06:14 today). `~/.hermes/` holds a stale dead root.

---

## 1. Credential Exposure

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — @Ogaitchhermesbot, id 8277244378, 46-char, valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | HTTP 404 (`Not Found`) via `getMe` — 13-char dead token in Home/root `.env`. Live gateway uses AppData token. Persistent dual-root divergence. |
| **Checkin scripts read DEAD token** | 🔴 PERSISTENT DEBT (≥5-cyc) | `ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py` — all use `Path.home()/.hermes/.env` → dead 404 token. Exposure + probable functional delivery failure. |
| Backup `.env` copies | ✅ PASS | 0 across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`. Sustained clean (10th consecutive window). |
| Dual Hermes roots | ⚠️ WARN | Both `~/.hermes/.env` (dead) AND AppData/Local/hermes/.env (live) exist and diverge. Credential divergence risk. |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None present. |
| Live-tree `.env` readers | ⚠️ WARN | The 4 named checkin scripts + `cron_detail.py` reference `.env` paths in AppData workspace tree. |
| `google_token.json` | ✅ PASS | Present; ACL previously verified SYSTEM/Admins/User only. |
| AGENTS.md BOM / invisible chars | ✅ PASS | Clean (no BOM / invisible chars flagged). |
| `allow_all_users` (config) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true` — persistent. Confirm intentional. |

## 2. Channel Integrity

| Check | Status | Detail |
|---|---|---|
| Gateway process | ✅ PASS | Live AppData logs current (gateway.log mtime 06:14 today). 54 jobs total. |
| Telegram adapter | ✅ PASS | Live token valid; polling recovered gen 2 after 06:02 ConnectTimeout bounce. 0 `InvalidToken`. |
| **WhatsApp** | ⚠️ WARN | `creds.json` present (Dec 11 15:28) but node bridge `127.0.0.1:3000` DOWN — startup notification failed 06:03 today. Not actively serving. |
| Topic 20 (Memory Review) | ✅ PASS | `telegram:-1003784520976` supergroup+forum; jobs.json has 5 targets on `:20`. |
| Cron silent delivery | ⚠️ WARN | 23/54 silent: 8 `local` + 15 `origin`. Topic-targeted: 7×:14, 5×:20, 5×:1, 4×:4, 3×:10, 2×:16, 2× dm, 1× each :28/:2/:5. Same as prior window. |
| Duplicate telegram credential | ⚠️ WARN | profiles `content-buddy` and `sat-nav` show `fatal duplicate_credential` — only main gateway serves telegram (persistent). |

## 3. Recent Security Events

- ✅ **No credential-compromise markers**: 0 `InvalidToken` / `Unauthorized` / 401 / `rejected by the server` in live logs.
- ✅ **Flooder echo STOPPED**: no flooder/echo/suspicious-access events since Dec 14 (was ~1/min for ~10 days through Dec 14). Cleaning verified vs prior audit.
- ⚠️ **Frequent Telegram transport re-walks** (ConnectTimeout at 06:02–06:03, auto-recovered via 149.154.167.220 / sticky path) — recurring resilience noise, not an attack.
- ⚠️ **WhatsApp node bridge down** — startup notification `Cannot connect to host 127.0.0.1:3000` (06:03 today). Channel not serving.
- ⚠️ **Nous Portal session not re-authenticated** (persistent) — `status` reports refresh-token reuse revoked; `hermes auth add nous` required.
- ⚠️ **xAI-OAuth credential pool exhausted** (persistent carryover) — xai-video/generation tools degraded.
- ⚠️ **Dual-root credential divergence** — stale `~/.hermes/.env` carries dead 404 token; live AppData token healthy.

## 4. Trend Summary (vs 2026-12-14)

| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent debt) |
| Checkin scripts read dead token | 🔴 PERSISTENT DEBT | No Change — 5th consecutive cycle, escalated (≥3-cyc) |
| Backup `.env` copies (0) | ✅ PASS | No Change (sustained clean) |
| Dual Hermes roots diverge | ⚠️ WARN | No Change (persistent debt) |
| WhatsApp active | ⚠️ WARN | No Change (creds present, node bridge down) |
| Silent cron delivery 23/54 | ⚠️ WARN | No Change (persistent debt) |
| Nous Portal session | ⚠️ WARN | No Change (not re-authenticated) |
| xAI-OAuth pool | ⚠️ WARN | No Change (still exhausted) |
| **Flooder echo** | ✅ PASS | **IMPROVED — stopped** since Dec 14 |

## 5. Recommendations

- **Priority:** Point the 4 checkin scripts (`ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`) at the live AppData token, or load the token via Hermes env injection instead of `open(Path.home()/.hermes/.env)`. They currently leak a token path and deliver to a dead (404) token.
- Resolve dual-root divergence: rotate/delete dead `~/.hermes/.env` root or align its token to AppData.
- Re-auth Nous Portal (`hermes auth add nous`); top up xAI-OAuth pool.
- Restart the WhatsApp node bridge on :3000 to restore WhatsApp serving.
- Confirm `GATEWAY_ALLOW_ALL_USERS: true` is intentional.
- Flooder suppression held — keep current kill/monitor in place.