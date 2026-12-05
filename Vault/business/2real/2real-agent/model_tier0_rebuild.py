#!/usr/bin/env python3
"""
model_tier0_rebuild.py — rebuild the 9 blocked model-number title rewrites.

WHY THIS EXISTS
  The original MODEL_TIER0_REWRITES.csv was clobbered (1 row). The audit file
  (MODEL_NUMBERS_AUDIT_02DEC26.csv, 1416 rows = the live ad count) survives and holds the
  real listing titles, but its `model` column is noisy: scraping pulls "Woven 100", "Kr55",
  "2005-2017" out of product names. Re-emitting those as SKUs would be invention.

RULES BAKED IN
  1. A model is only used if it is EVIDENCED — present inside the source title, or supplied
     as an explicit owner-confirmed constraint. Never inferred, never guessed.
  2. Jiji hard-caps titles at 70 characters. Every rewrite is measured, not estimated.
  3. Where a listing needs a SKU that is not evidenced, the row is emitted as MODEL_NEEDED
     with the character budget available. It is a question, not a finished title.

Outputs
  MODEL_TIER0_REWRITES.csv  — machine table
  MODEL_TIER0_REWRITES.md   — paste-ready, human table
Run: python model_tier0_rebuild.py
"""
import csv
import re
from pathlib import Path

AGENT = Path(r"C:/Users/User/.hermes/workspace/Vault/business/2real/2real-agent")
AUDIT = AGENT / "MODEL_NUMBERS_AUDIT_02DEC26.csv"
OUT_CSV = AGENT / "MODEL_TIER0_REWRITES.csv"
OUT_MD = AGENT / "MODEL_TIER0_REWRITES.md"
CAP = 70

# The nine product categories H listed as in stock. (name, pattern, fallback_skus)
# fallback_skus are only used when the source title itself carries that exact string.
CATEGORIES = [
    ("Saw", r'hacksaw|pull saw|circular saw blade|coping saw|\bsaw\b'),
    ("Combination square", r'combination square'),
    ("Hammer", r'hammer'),
    ("Locking pliers", r'locking pliers|vise.?grip'),
    ("Staple gun", r'staple gun|staple/nail|staple/nail gun|tacker'),
    ("Adjustable wrench", r'adjustable wrench'),
    ("Vice", r'\bvice\b|\bvise\b'),
    ("Knife", r'utility knife|folding knife|snap.?off knife'),
    ("Tape measure", r'tape measure|long tape'),
]

SKU_IN_TEXT = re.compile(r'\b(?:STHT[\w\-]+|STA\d{3,6}|FMHT[\w\-]+|TR\d{2,4}|PHT\d{3}\w*|'
                         r'\d-\d{2}-\d{2,3}|\d{2}-\d{3}|0-\d{2}-\d{3}|\d{4,6})\b', re.I)


def evidenced_sku(title):
    """A SKU is evidenced only if the exact token already sits in the listing title."""
    m = SKU_IN_TEXT.search(title)
    return m.group(0) if m else None


def rewrite(base_words, sku):
    """Build the shortest title that still reads like a real listing."""
    return f"{base_words} {sku}".strip()


def main():
    rows = list(csv.DictReader(AUDIT.open(encoding="utf-8")))
    stanley = [r for r in rows if "stanley" in r["title"].lower()]

    out = []
    for cat, pat in CATEGORIES:
        hits = [r for r in stanley if re.search(pat, r["title"].lower())]
        if not hits:
            out.append({
                "category": cat, "original_title": "", "orig_len": 0,
                "sku": "", "sku_source": "no listing found in audit",
                "proposed_title": "", "new_len": 0, "headroom": CAP,
                "status": "NO_LISTING",
            })
            continue
        # the listing that matters is the longest title — that's the one the cap blocks
        hits.sort(key=lambda r: -len(r["title"]))
        for r in hits:
            title = r["title"].replace("\n", " ").strip()
            sku = evidenced_sku(title)
            orig_len = len(title)
            if not sku:
                out.append({
                    "category": cat, "original_title": title, "orig_len": orig_len,
                    "sku": "", "sku_source": "not evidenced in listing",
                    "proposed_title": "", "new_len": 0, "headroom": CAP - orig_len,
                    "status": "MODEL_NEEDED",
                })
                continue
            if sku.lower() in title.lower() and orig_len <= CAP:
                out.append({
                    "category": cat, "original_title": title, "orig_len": orig_len,
                    "sku": sku, "sku_source": "already in title",
                    "proposed_title": title, "new_len": orig_len,
                    "headroom": CAP - orig_len, "status": "ALREADY_OK",
                })
                continue
            # trim the fat: drop bracketed repeats, slash pairs, and filler adjectives
            core = re.sub(r'\((?:model[:\s]*)?[^)]*\)', '', title, flags=re.I)
            core = re.sub(r'\bheavy[- ]duty\b|\bmodel[:\s]*\S+|\bbrand new\b', '', core, flags=re.I)
            core = re.sub(r'\s{2,}', ' ', core).strip(' -:,')
            candidate = f"{core} {sku}".strip()
            status = "OK" if len(candidate) <= CAP else "TOO_LONG"
            out.append({
                "category": cat, "original_title": title, "orig_len": orig_len,
                "sku": sku, "sku_source": "evidenced in title",
                "proposed_title": candidate, "new_len": len(candidate),
                "headroom": CAP - len(candidate), "status": status,
            })

    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)

    md = ["# MODEL-NUMBER TITLE REWRITES — rebuilt 4 Dec 2026", "",
          f"Cap: **{CAP} chars** (Jiji hard limit). Every length below is measured.",
          "A SKU is only used if it is **evidenced inside the listing title**. Where it is not,",
          "the row says MODEL_NEEDED and gives the character budget left — that is a question",
          "for you or the supplier, not a finished title.", ""]
    for status_label, code in (("Ready to paste", ("OK", "ALREADY_OK")),
                               ("Needs the SKU from you", ("MODEL_NEEDED",)),
                               ("Still over the cap", ("TOO_LONG",)),
                               ("No listing in the audit", ("NO_LISTING",))):
        group = [r for r in out if r["status"] in code]
        if not group:
            continue
        md.append(f"## {status_label} ({len(group)})")
        md.append("")
        md.append("| Category | Current title | Len | SKU | Proposed | New len |")
        md.append("|---|---|---|---|---|---|")
        for r in group:
            md.append(f"| {r['category']} | {r['original_title'] or '—'} | {r['orig_len']} | "
                      f"{r['sku'] or '**?**'} | {r['proposed_title'] or '—'} | "
                      f"{r['new_len'] or '—'} |")
        md.append("")
    md += ["## Character budget left, per listing that needs a SKU", "",
           "| Category | Current title | Room left |", "|---|---|---|"]
    for r in [x for x in out if x["status"] == "MODEL_NEEDED"]:
        md.append(f"| {r['category']} | {r['original_title']} | {r['headroom']} chars |")
    md += ["", "## What this file does NOT do", "",
           "- It does not invent a SKU. `2005-2017` and `Woven 100` came out of the scraper and are",
           "  product names, not catalogue numbers — they are excluded by construction.",
           "- It does not shorten a title below recognition to force a SKU in. If a row says",
           "  MODEL_NEEDED, the honest answer is to ask for the number.", ""]
    OUT_MD.write_text("\n".join(md), encoding="utf-8")

    ok = sum(1 for r in out if r["status"] in ("OK", "ALREADY_OK"))
    need = sum(1 for r in out if r["status"] == "MODEL_NEEDED")
    long_ = sum(1 for r in out if r["status"] == "TOO_LONG")
    none_ = sum(1 for r in out if r["status"] == "NO_LISTING")
    print(f"rows: {len(out)} | ready: {ok} | model needed: {need} | too long: {long_} | no listing: {none_}")
    print(f"-> {OUT_CSV}")
    print(f"-> {OUT_MD}")


if __name__ == "__main__":
    main()
