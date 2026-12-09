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

## Rules baked into both jobs

- Never open with a time-of-day greeting
- Never repeat previous wording (each job reads its own last message)
- **Never say, hint or imply where H is** — no "in Ghana", no "abroad"
- Never invent an amount, a balance or a due date
- Report the messageId each run; a failed send must be reported, never swallowed
