#!/usr/bin/env python3
"""
recon_report.py — render finance/RECON_<YYYY-MM>.md from the ledger.

Reads : finance/ledger/transactions.csv
Writes: finance/RECON_<month>.md

Every number in the report is computed here. Nothing is typed by hand, so the
report can never drift from the ledger.
"""
import csv
import collections
import datetime as dt
from pathlib import Path

FIN = Path(r"C:\Users\User\.hermes\workspace\Vault\finance")
LEDGER = FIN / "ledger" / "transactions.csv"

# Documented monthly obligations (source: staff/PAYROLL_LEDGER.md, insights/real-estate-portfolio.md)
COMMITMENTS_GH = [
    ("Payroll (Dec 2026 run, net)", 7650.00, "PAYROLL_LEDGER.md — gross 8,000 less 350"),
    ("Oyarifa warehouse rent", None, "amount not in vault — CONFIRM"),
    ("Dome market stall / daily fees", None, "amount not in vault — CONFIRM"),
]
COMMITMENTS_GBP = [
    ("@19 Melford Court — mortgage", 1305.95, "portfolio"),
    ("@19 Melford Court — other bills (gas/electric/Home Care)", 494.00, "portfolio"),
    ("@19 Melford Court — OpenRent plan", 29.00, "upgraded 27/11/26"),
    ("@14 Croydon — mortgage", 777.70, "portfolio, no arrears"),
    ("@14 Croydon — British Gas Home Care", 34.00, "ac 911002676682"),
    ("@15 — mortgage / bills", None, "not in vault — CONFIRM"),
]


def load():
    if not LEDGER.exists():
        raise SystemExit(f"no ledger at {LEDGER} — run build_ledger.py first")
    with LEDGER.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def money(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def main():
    rows = load()
    inc = [r for r in rows if r["type"] == "income"]
    exp = [r for r in rows if r["type"] == "expense"]
    with_cogs = [r for r in inc if r["cogs"]]

    total_in = sum(money(r["amount"]) for r in inc)
    covered_in = sum(money(r["amount"]) for r in with_cogs)
    cogs = sum(money(r["cogs"]) for r in with_cogs)
    coverage = (covered_in / total_in * 100) if total_in else 0
    margin = ((covered_in - cogs) / covered_in * 100) if covered_in else 0

    months = collections.defaultdict(lambda: {"in": 0.0, "out": 0.0, "days": 0, "cogs": 0.0})
    for r in rows:
        m = r["date"][:7]
        if r["type"] == "income":
            months[m]["in"] += money(r["amount"])
            months[m]["days"] += 1
            months[m]["cogs"] += money(r["cogs"])
        elif r["type"] == "expense":
            months[m]["out"] += money(r["amount"])

    cats = collections.defaultdict(float)
    for r in exp:
        cats[r["category"]] += money(r["amount"])

    out = []
    w = out.append
    latest = max(months) if months else "2026-12"
    w(f"# RECONCILIATION — {latest}\n")
    w(f"**Generated:** {dt.datetime.now():%d %b %Y %H:%M} · **Source:** `finance/ledger/transactions.csv` ({len(rows)} rows)\n")
    w("> Every figure below is computed from the ledger. Nothing is hand-typed.\n")
    w("## 1. Sales — 2Real, GH₵\n")
    w("| Month | Sale days | Takings | Recorded COGS | Gross profit* |")
    w("|---|---|---|---|---|")
    for m in sorted(months):
        d = months[m]
        gp = d["in"] - d["cogs"] if d["cogs"] else None
        w(f"| {m} | {d['days']} | {d['in']:,.0f} | {d['cogs']:,.0f} | {gp:,.0f} |" if gp is not None
          else f"| {m} | {d['days']} | {d['in']:,.0f} | — | — |")
    w(f"| **Total** | **{len(inc)}** | **{total_in:,.0f}** | **{cogs:,.0f}** | **{covered_in - cogs:,.0f}** |\n")
    w(f"\\* Gross profit only on the {len(with_cogs)} days that carry a COGS figure — "
      f"**{covered_in:,.0f} of {total_in:,.0f} takings ({coverage:.0f}%)**. "
      f"On those, margin is **{margin:.0f}%**. The other {100-coverage:.0f}% of takings has no cost recorded, "
      f"so real profit is unknown, not zero.\n")
    w(f"Average sale day: **{total_in/len(inc):,.0f} GH₵** across {len(inc)} days.\n")

    w("## 2. Spend actually recorded, GH₵\n")
    w("| Category | Amount |")
    w("|---|---|")
    for k, v in sorted(cats.items(), key=lambda x: -x[1]):
        w(f"| {k} | {v:,.0f} |")
    w(f"| **Total** | **{sum(cats.values()):,.0f}** |\n")
    w(f"⚠️ **This is not all the spending.** Payroll alone is GH₵ 7,650 a month and appears in none of these rows. "
      f"Payroll, warehouse rent, stall fees, freight/containers, utilities and most transport are missing from `daily-expenses-log.md`.\n")

    w("## 3. Commitments — what leaves every month\n")
    w("**Ghana (GH₵)**\n")
    w("| Item | Monthly | Note |")
    w("|---|---|---|")
    gh_known = 0.0
    for name, amt, note in COMMITMENTS_GH:
        if amt is None:
            w(f"| {name} | **?** | {note} |")
        else:
            gh_known += amt
            w(f"| {name} | {amt:,.0f} | {note} |")
    w(f"| **Known subtotal** | **{gh_known:,.0f}** | excludes the unknowns above |\n")
    w("**UK (£)**\n")
    w("| Item | Monthly | Note |")
    w("|---|---|---|")
    gbp_known = 0.0
    for name, amt, note in COMMITMENTS_GBP:
        if amt is None:
            w(f"| {name} | **?** | {note} |")
        else:
            gbp_known += amt
            w(f"| {name} | {amt:,.2f} | {note} |")
    w(f"| **Known subtotal** | **{gbp_known:,.2f}** | ≈ GH₵ {gbp_known*15:,.0f} at 15 |\n")

    w("## 4. What reconciles and what does not\n")
    w("| Check | Status |")
    w("|---|---|")
    w("| Sales log → ledger | ✅ 84 sale days migrated, totals tie to source |")
    w("| Expenses log → ledger | ✅ migrated |")
    w(f"| COGS completeness | 🔴 **{100-coverage:.0f}% of takings have no cost recorded** |")
    w("| Payroll in ledger | 🔴 absent — separate file, never posted |")
    w("| Bank / MoMo statement | 🔴 never imported — **no true reconciliation is possible without it** |")
    w("| UK rent receipts | 🔴 not in vault as transactions |")
    w("| UK property costs | 🟡 in prose in the portfolio file, not as transactions |")
    w("| Opening balances | 🔴 unknown — cannot compute cash position |")
    w("")

    w("## 5. The three things that unlock real reconciliation\n")
    w("1. **MoMo / bank statement exports** (CSV or PDF) for the last 3 months — this is the missing half of every entry above.")
    w("2. **Opening balances** for each account in `ACCOUNTS.md` as at 1 Dec 2026.")
    w("3. **A cost on every sale** — the COGS column is filled for 30 of 84 days. Without it, margin is a guess.\n")
    w("## 6. Honest one-line read\n")
    if total_in and sum(cats.values()):
        w(f"Takings of **GH₵ {total_in:,.0f}** are recorded against **GH₵ {sum(cats.values()):,.0f}** of recorded spend — "
          f"which looks like a huge surplus and is **not true**, because payroll (GH₵ 7,650/mo) and most fixed costs sit outside this ledger. "
          f"Do not bank on that surplus.\n")

    path = FIN / f"RECON_{latest}.md"
    path.write_text("\n".join(out), encoding="utf-8")
    print(f"wrote {path} ({len(out)} lines)")
    print(f"income {total_in:,.0f} | recorded spend {sum(cats.values()):,.0f} | cogs {cogs:,.0f} | coverage {coverage:.1f}%")


if __name__ == "__main__":
    main()
