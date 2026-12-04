#!/usr/bin/env python3
"""
build_ledger.py — migrate 2Real's markdown logs into ONE transactions ledger.

Sources (read-only, never modified):
  business/2real/daily-sales-log.md
  business/2real/daily-expenses-log.md

Output:
  finance/ledger/transactions.csv   (canonical, one row per money movement)
  finance/ledger/parse_warnings.txt (rows the parser could not trust)

Design rules
  - Never invent an amount. Unparseable -> 0.00 and a warning.
  - Never guess a date. Unparseable date -> row skipped with a warning.
  - Currency: GH₵ unless the row says £ or GHS/GBP.
  - The ledger is append-only in spirit: rerunning rebuilds from source logs,
    so the logs remain the system of record until the ledger is trusted.

Run:  python build_ledger.py
"""
import csv
import re
import sys
from pathlib import Path

VAULT = Path(r"C:\Users\User\.hermes\workspace\Vault")
SALES = VAULT / "business/2real/daily-sales-log.md"
EXPENSES = VAULT / "business/2real/daily-expenses-log.md"
OUT_DIR = VAULT / "finance/ledger"
OUT_CSV = OUT_DIR / "transactions.csv"
OUT_WARN = OUT_DIR / "parse_warnings.txt"

DATE_RE = re.compile(r"(\d{1,2})/(\d{1,2})/(\d{2,4})")
MONEY_RE = re.compile(r"-?[\d,]+(?:\.\d+)?")


def iso_date(token):
    m = DATE_RE.search(token.strip())
    if not m:
        return None
    d, mo, y = (int(x) for x in m.groups())
    if y < 100:
        y += 2000
    if not (1 <= d <= 31 and 1 <= mo <= 12 and 2020 <= y <= 2035):
        return None
    return f"{y:04d}-{mo:02d}-{d:02d}"


def money(token):
    """First plausible number in a cell, or None. Ignores '—', '-', ''."""
    if token is None:
        return None
    t = token.replace("GH₵", "").replace("GHS", "").replace("£", "").strip()
    if t in ("", "—", "-", "–", "n/a", "N/A"):
        return None
    # reject cells that are clearly prose
    if len(t) > 24:
        return None
    m = MONEY_RE.search(t.replace(" ", ""))
    if not m:
        return None
    try:
        return float(m.group(0).replace(",", ""))
    except ValueError:
        return None


def cells(line):
    parts = line.split("|")
    while parts and not parts[0].strip():
        parts = parts[1:]
    while parts and not parts[-1].strip():
        parts = parts[:-1]
    return [p.strip() for p in parts]


def parse_sales(warnings):
    """Sales rows: DATE | TARGET | ACTUAL | COGS | MARGIN% | SKUs | NOTES"""
    rows = []
    if not SALES.exists():
        warnings.append(f"MISSING SOURCE: {SALES}")
        return rows
    for i, line in enumerate(SALES.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if not line.strip().startswith("|"):
            continue
        c = cells(line)
        if len(c) < 3:
            continue
        d = iso_date(c[0])
        if not d:
            continue
        actual = money(c[2]) if len(c) > 2 else None
        # COGS is column 4 — but only if it is genuinely a number. Narrative in that
        # position (e.g. "Standing fan (200)") is a note, not a cost.
        cogs = None
        if len(c) > 4 and re.fullmatch(r"[\d,\.\s]*", c[3].strip()):
            cogs = money(c[3])
        notes = c[6] if len(c) > 6 else (c[-1] if len(c) > 3 else "")
        if actual is None or actual == 0:
            warnings.append(f"sales:{i} no numeric ACTUAL (raw={c[2] if len(c)>2 else ''!r}) — row kept at 0.00 | {d} | {notes[:60]}")
            actual = 0.0
        rows.append({
            "date": d, "stream": "2real", "account": "cash-dome",
            "type": "income", "category": "stock-sales",
            "description": (notes or "sales takings")[:120],
            "amount": round(actual, 2), "currency": "GHS",
            "cogs": round(cogs, 2) if cogs else "",
            "source": "daily-sales-log.md", "source_line": i,
        })
    return rows


CATEGORY_MAP = {
    "business": "operating", "vehicle": "vehicle", "personal": "personal",
    "family": "family", "governance": "governance", "vehicle/governance": "vehicle",
}


def parse_expenses(warnings):
    rows = []
    if not EXPENSES.exists():
        warnings.append(f"MISSING SOURCE: {EXPENSES}")
        return rows
    for i, line in enumerate(EXPENSES.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if not line.strip().startswith("|"):
            continue
        c = cells(line)
        if len(c) < 3:
            continue
        d = iso_date(c[0])
        if not d:
            continue
        item = c[1]
        raw_amount = c[2]
        cat = (c[3] if len(c) > 3 else "business").lower().strip()
        notes = c[4] if len(c) > 4 else ""
        amt = money(raw_amount)
        if amt is None:
            # try notes for "1,000" style credits/paid splits
            warnings.append(f"expenses:{i} unparseable amount {raw_amount!r} — skipped | {d} | {item[:50]}")
            continue
        currency = "GBP" if "£" in (raw_amount + item) else "GHS"
        # "1000 (off, not paid)" is a credit against a balance, not cash out
        if "not paid" in raw_amount.lower() and "off" in raw_amount.lower():
            kind = "adjustment"
        else:
            kind = "expense"
        rows.append({
            "date": d, "stream": "2real", "account": "cash-dome",
            "type": kind, "category": CATEGORY_MAP.get(cat, cat),
            "description": item[:120],
            "amount": round(amt, 2), "currency": currency,
            "cogs": "",
            "source": "daily-expenses-log.md", "source_line": i,
        })
    return rows


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    warnings = []
    rows = parse_sales(warnings) + parse_expenses(warnings)
    rows.sort(key=lambda r: (r["date"], r["source"], r["source_line"]))

    fields = ["date", "stream", "account", "type", "category", "description",
              "amount", "currency", "cogs", "source", "source_line"]
    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    OUT_WARN.write_text("\n".join(warnings) or "no warnings\n", encoding="utf-8")

    # --- summary ---
    income = sum(r["amount"] for r in rows if r["type"] == "income" and r["currency"] == "GHS")
    spend = sum(r["amount"] for r in rows if r["type"] == "expense" and r["currency"] == "GHS")
    cogs = sum(r["cogs"] for r in rows if r["cogs"] not in ("", None))
    print(f"rows: {len(rows)}  warnings: {len(warnings)}")
    print(f"GH income: {income:,.2f} | GH recorded spend: {spend:,.2f} | recorded COGS: {cogs:,.2f}")
    print(f"-> {OUT_CSV}")
    by_month = {}
    for r in rows:
        if r["type"] not in ("income", "expense"):
            continue
        k = r["date"][:7]
        by_month.setdefault(k, {"in": 0.0, "out": 0.0})
        by_month[k]["in" if r["type"] == "income" else "out"] += r["amount"]
    print("\nmonth      income      spend      net")
    for k in sorted(by_month):
        m = by_month[k]
        print(f"{k}  {m['in']:>10,.2f}  {m['out']:>9,.2f}  {m['in']-m['out']:>10,.2f}")


if __name__ == "__main__":
    sys.exit(main())
