# MONEY OWED TO MUM — TRACKER

Two people owe Mum money. Both are chased **politely and weekly** by cron, always greeting
first and asking how the family are before the money question. No threats, no legal language,
no invented figures.

---

## 1. Philip — Mum's former landlord

| | |
|---|---|
| WhatsApp | **+233 24 502 3935** |
| Owes | A **balance** — amount not recorded anywhere in the vault |
| Cron | `2169fba55753` — weekly, Tuesdays 11:00 |
| Tone | Warm and respectful. A former landlord, not a debtor to be hounded. |

**Ask each week:** greet → how is he and the family → is the balance ready, and if not,
when does he expect it.

⬜ **Action:** record the actual balance and what it relates to, so the message can be
specific instead of general.

---

## 2. Emmanuel — Mum's tenant

| | |
|---|---|
| WhatsApp | **+233 24 461 6146** |
| Owes | **This year's rent** |
| Cron | `3ecd496b45df` — weekly, Wednesdays 11:00 |
| Tone | Friendly and respectful — he is a sitting tenant, so the relationship matters more than speed. |

**Ask each week:** greet → how is he and his family → how he is getting on with this year's
rent, and can he give a date.

⬜ **Action:** record the rent amount, the property, and the period the arrears cover.

---

## Run log

- **02/12/26** — Emmanuel: weekly follow-up sent (msg `3EB074E22508630576E96F`). No reply yet.
- **08/12/26** — Philip: weekly follow-up sent (msg `3EB0BA21B93CC8B433E8FF`). General ask (balance amount not recorded). No reply yet.
- **09/12/26** — Emmanuel: weekly follow-up **NOT SENT — bridge down**. wa_send exit 1: `bridge health HTTP 401 {"error":"Unauthorized"}`. Root cause: token-rotation race (documented 2026-12-04) — old bridge held port 3000 with stale token, `.bridge-token` rotated 19:55, gateway logged "non-retryable error … removing from retry queue" and dropped whatsapp. Watchdog (manual + cron) killed the stale bridge but respawn did not survive; no bridge on 3000. Message composed and ready. **Recovery needed: bounce Hermes Desktop** (respawn gateway + bridge with matching token), then re-run cron.
- **15/12/26** — Philip: weekly follow-up **NOT SENT — bridge still down**. wa_send exit 1: `bridge unreachable at http://127.0.0.1:3000 (WinError 10061 connection refused)`. No node bridge process, no listener on 3000; gateway `whatsapp` state stale "connected" (updated 11/12), gateway.log shows continuous `Cannot connect to host 127.0.0.1:3000` since at least 12/12; watchdog last TRIGGER A 13/12 10:11 with no successful respawn. Message composed and ready (general ask, no figure). **Recovery still pending: bounce Hermes Desktop app** to respawn gateway + WhatsApp bridge, then re-run this cron.
- **16/12/26** — Emmanuel: weekly follow-up **NOT SENT — bridge still down (3rd week)**. wa_send exit 1: `bridge unreachable at http://127.0.0.1:3000 (WinError 10061 connection refused)`. Verified live: no node bridge process, no listener on any port (3000/3001 dead), health returns 000; gateway.log 10:24 logged `Home-channel startup notification failed for whatsapp:…Cannot connect to host 127.0.0.1:3000…refused the network connection`. Whole WhatsApp platform down since ~09/12. Message composed fresh (general ask, no figure, no location hint) at `profiles/sat-nav/cache/scratch/emmanuel_rent_20261216.txt`. **Recovery still pending: bounce Hermes Desktop** (respawn gateway + bridge with matching token) — the only sanctioned fix; cannot hand-restart gateway per AGENTS.md. Now 3 Wednesday cycles missed (09, 16 / +02 sent ok).

## Rules baked into both jobs

- Never open with a time-of-day greeting
- Never repeat previous wording (each job reads its own last message)
- **Never say, hint or imply where H is** — no "in Ghana", no "abroad"
- Never invent an amount, a balance or a due date
- Report the messageId each run; a failed send must be reported, never swallowed
