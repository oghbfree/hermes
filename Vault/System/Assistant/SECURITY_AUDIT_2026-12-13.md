# Hermes Security Audit — 2026-12-13 (07:00)

**Overall: 🟡 STABLE with persistent debt** — No FAIL, no credential-compromise markers this window (8th consecutive clean window for live credential exposure). Live Telegram token valid (`getMe ok` → @Ogaitchhermesbot, 46-char, AppData root). Live gateway healthy (PID 7824, Telegram polling recovered generation 59; one transient resolver bounce at 01:12 recovered). 0 backup `.env` copies, 0 `InvalidToken`, 0 flooder/denied events. Persistent WARNs carried over, with **one ELEVATED finding now 3rd-cycle and escalated to persistent security debt** (checkin scripts still read the stale dead `~/.hermes/.env` token).

Active config root: `C:\Users\User\AppData\Local\hermes\` (live gateway.log updated 06:57 today, jobs.json live, WhatsApp session present). `~/.hermes/` holds a stale dead root.

---

## 1. Credential Exposure

| Check | Status | Detail |
|---|---|---|
| Telegram bot token (live, AppData root) | ✅ PASS | `getMe` → `{"ok":true}` — @Ogaitchhermesbot, id 8277244378, 46-char, valid via direct API. |
| Stale token (`~/.hermes/.env`) | ⚠️ WARN | Same token format prefix `827724...`, HTTP 404 (`Not Found`) via `getMe` in the Home/root `.env`. Live gateway uses the AppData token. Persistent dual-root divergence. |
| **Checkin scripts read DEAD token** | 🔴 ESCALATED (3-cyc) | The 4 workspace checkin scripts (`ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`) open `Path.home()/.hermes/.env` — the **dead 404 token**. Their Telegram deliveries likely FAIL. Exposure + probable functional break. Persistent since Dec 11 → now escalated to **persistent security debt**. |
| Backup `.env` copies | ✅ PASS | 0 across `~/.hermes/backups`, `state-snapshots`, `~/hermes-backup`, `~/.openclaw`. Sustained clean (8th consecutive window). |
| Credential caches (`bws_cache.json` / `.secret_cache`) | ✅ PASS | None present in AppData or `~/.hermes` cache dirs. |
| Live-tree/root `.env` readers | ⚠️ WARN | The 4 named checkin scripts + `mission_control.py` (Vault/business/2real/MissionControl/, line reads `open(os.path.join(HERMES,"profiles","sat-nav",".env"))`) read `.env` directly. Root-level `apply_no_prefix_patch.py` uses `os.environ` (legit, not a file-read leak). |
| Legacy Google Sheets creds | ⚠️ WARN | `.openclaw/google-sheets-creds.json` + `openclaw.json` plaintext on disk (persistent carryover). 0 active refs. Migrate/rotate. |
| `google_token.json` | ✅ PASS | Present; ACL previously verified SYSTEM/Admins/User only. |
| AGENTS.md BOM / invisible chars | ✅ PASS | No main `~/.hermes/AGENTS.md`; no BOM issues this window. |
| `allow_all_users` (config) | ⚠️ WARN | `GATEWAY_ALLOW_ALL_USERS: true`. Persistent — confirm intentional. |

## 2. Channel Integrity

| Check | Status | Detail |
|---|---|---|
| Gateway process | ✅ PASS | PID 7824 running. 55 jobs / 35 active. Live AppData logs current (gateway.log mtime 06:57 today). |
| Telegram adapter | ✅ PASS | Live token valid; polling recovered generation 59 after transient timeout at 01:11-01:12 (recovered 01:12). Sticky IPv4 path 149.154.166.110/149.154.167.220 with transport re-walk. 0 `InvalidToken`. |
| **WhatsApp** | ⚠️ WARN | `creds.json` present (Dec 11 15:28, session file). But gateway log today 01:12 `Home-channel startup notification failed for whatsapp: Cannot connect to host 127.0.0.1:3000` — bridge/node NOT running; WhatsApp not actively serving. |
| Topic 20 (Memory Review) | ✅ PASS | `telegram:-1003784520976:20` confirmed in channel_directory.json (thread_id 20). 5 jobs target it. Group is supergroup+forum (verified prior). |
| Cron silent delivery | ⚠️ WARN | 24/55 silent: 8 `local` + 16 `origin`. Topic-targeted: 5×:20, 7×:14, 5×:1, 3×:10, 4×:4, etc. Same as prior window. |
| Duplicate telegram credential | ⚠️ WARN | profiles `content-buddy` and `sat-nav` show `fatal duplicate_credential` — only main gateway serves telegram (persistent). |

## 3. Recent Security Events

- ⚠️ **Nous Portal session not re-authenticated** (persistent). `nous_auth_keepalive: No access token found for Nous Portal login` (03:35, 03:50, 04:05 today). `hermes auth add nous` required.
- ⚠️ **xAI-OAuth credential pool exhausted** (persistent). `credential pool xai-oauth: no available entries (all exhausted or empty)` ×3 (03:31-03:33 today). xai-video/generation tools degraded.
- ⚠️ **WhatsApp home-channel startup notification failing** — `Cannot connect to host 127.0.0.1:3000` (01:12 today). Node bridge down; WhatsApp not actively serving.
- ✅ **No credential-compromise markers**: 0 `InvalidToken` / `Unauthorized` / 401 / `rejected by the server` in live AppData logs today.
- ✅ **No flooder/denied/suspicious access events** today (0 `blocked`/`flood`/`rate.limit` matches) — the long-running flooder kill appears sustained.
- ✅ Single transient Telegram resolver/polling dropout 01:11-01:12 — recovered same minute, not a security event.

## 4. Trend Summary (vs 2026-12-12)

| Item | Status | Trend |
|---|---|---|
| Live token valid | ✅ PASS | No Change (good) |
| Stale `~/.hermes/.env` 404 token | ⚠️ WARN | No Change (persistent debt) |
| Checkin scripts read dead token | 🔴 ESCALATED | **WORSENED** — 3rd consecutive cycle → escalated to persistent security debt |
| Backup `.env` copies (0) | ✅ PASS | No Change (sustained clean) |
| WhatsApp active | ⚠️ WARN | No Change (creds present, node bridge down) |
| Polling conflict | ✅ RESOLVED | No Change (absent) |
| Silent cron delivery 24/55 | ⚠️ WARN | No Change (persistent debt) |
| Nous Portal session | ⚠️ WARN | No Change (still not re-authenticated) |
| xAI-OAuth pool | ⚠️ WARN | No Change (still exhausted) |
| Flooder / suspicious access | ✅ PASS | No Change (none today) |

## 5. Recommendations

- **Priority:** Point the 4 checkin scripts (`ghana_telegram_report.py`, `h_evening_checkin_send.py`, `memory_review_telegram.py`, `mum_evening_checkin.py`) at the live AppData token, or better, load the token via Hermes env injection instead of `open(Path.home()/.hermes/.env)`. They are currently both leaking a token path and delivering nowhere.
- Rotate/delete the dead `~/.hermes/.env` root or migrate its token to match AppData to end the dual-root divergence.
- Re-auth Nous Portal (`hermes auth add nous`); top up xAI-OAuth pool.
- Restart the WhatsApp node bridge on :3000 to restore WhatsApp serving.
- Confirm `GATEWAY_ALLOW_ALL_USERS: true` is intentional.
