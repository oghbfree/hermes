# FINANCE — the one picture

**Owner:** `@sat-nav` (business operations). There is no separate finance bot; accounts live here.
**Created:** 3 Dec 2026
**Scope (H, 3 Dec 26): #3 — everything.** 2Real + UK property + personal, in one picture.

---

## The problem this fixes

Sales lived in `2real/daily-sales-log.md`. Spend lived in `daily-expenses-log.md`. Wages lived in
`staff/PAYROLL_LEDGER.md`. Property lived in prose inside `insights/real-estate-portfolio.md`.
Personal and family spend was mixed into the business log.

Five places, none of which ever met. Nothing could reconcile because nothing was ever in the same
column. This folder is where they meet.

## Folder contract

| File | Job | Do not |
|---|---|---|
| `README.md` | doctrine — how the system works | hold balances |
| `CHART_OF_ACCOUNTS.md` | the vocabulary: streams, categories | change without moving history |
| `ACCOUNTS.md` | **where the money actually sits** + opening balances | be left stale |
| `COMMITMENTS.md` | what leaves every month, known and unknown | hide an unknown |
| `ledger/transactions.csv` | **the ledger** — one row per money movement | be edited by hand where a source exists |
| `RECON_YYYY-MM.md` | the monthly verdict, generated | be hand-written |
| `scripts/build_ledger.py` | markdown logs → ledger | invent an amount |
| `scripts/recon_report.py` | ledger → recon report | round away a gap |

## The rule that makes this work

> **Two books, not one.** The source logs stay where they are and stay authoritative.
> The ledger is a derived copy. If they disagree, the source wins and the parser gets fixed.

That is why `build_ledger.py` is re-runnable: delete the ledger and it rebuilds from source.

## Monthly cadence

1. **Statements in** — MoMo and bank exports for the month land in `inbox/`
2. **Rebuild** — `python scripts/build_ledger.py`
3. **Reconcile** — match ledger against statement; every unmatched line is a missing entry or an error, and both get named
4. **Report** — `python scripts/recon_report.py` → `RECON_YYYY-MM.md`
5. **Verdict** — one paragraph: did the month make money, where did it leak, what changes

## Currency

Two currencies, never mixed. GH₵ for Ghana, £ for UK. Conversion is a **memo only** at a stated rate
(default 15 GH₵/£), never a booked transaction.

## Honesty rules

- No amount is ever estimated into the ledger. Unknown is `?`, not a guess.
- A balance you cannot evidence is not a balance.
- A recon that shows a big surplus while payroll is missing is a **lie**, and the report must say so
  out loud — see `RECON_2026-12.md` §6.
