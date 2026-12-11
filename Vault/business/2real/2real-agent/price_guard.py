#!/usr/bin/env python3
"""price_guard.py — single-source price integrity for 2Real.

master_catalog.json (canonical_price) is the PRICE MASTER.
Everything else — Jiji listings, WhatsApp broadcast titles, invoices — is derived.

Usage:
  python price_guard.py check                 # master vs live Jiji scrape drift
  python price_guard.py queue                 # broadcast titles carrying stale prices
  python price_guard.py set <search> <price>  # update master + log + show fallout
  python price_guard.py quote <search> <price># validate a price BEFORE invoicing
"""
import json, re, sys, os
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(BASE, 'channel_upload_package')
MASTER = os.path.join(BASE, 'master_catalog.json')
LIVE = os.path.join(BASE, 'jiji_listings_full.json')
QUEUE = os.path.join(PKG, 'wa_queue.json')
NEXT50 = os.path.join(PKG, 'next50.json')
CHANGELOG = os.path.join(BASE, 'PRICE_CHANGELOG.md')

GH = '\u20b5'
TITLE_PRICE = re.compile(r'(\d[\d,]*)\s*(?:gh|ghs|gh\u20b5|cedis?)\b', re.I)


def load(p, default=None):
    try:
        return json.load(open(p, encoding='utf-8'))
    except Exception:
        return default


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


def master_items():
    d = load(MASTER, [])
    return d if isinstance(d, list) else []


def live_items():
    d = load(LIVE, {})
    if isinstance(d, dict):
        for v in d.values():
            if isinstance(v, list):
                return v
    return d if isinstance(d, list) else []


def live_price(it):
    p = it.get('price_obj') or {}
    if isinstance(p, dict) and p.get('value') is not None:
        return int(p['value'])
    return None


def find_master(q, limit=5):
    qn = norm(q)
    outs = []
    for it in master_items():
        t = norm(it.get('title'))
        jid = str(it.get('jiji_id') or '')
        if (qn and qn in t) or (jid and qn == jid):
            outs.append(it)
    return outs[:limit]


def cmd_check():
    m = {str(i.get('jiji_id')): i for i in master_items() if i.get('jiji_id')}
    drift, missing = [], 0
    for it in live_items():
        jid = str(it.get('guid') or '')
        lp = live_price(it)
        mi = m.get(jid) or next((x for x in master_items()
                                 if norm(x.get('title')) == norm(it.get('title'))), None)
        if mi is None:
            missing += 1
            continue
        mp = mi.get('canonical_price')
        if lp is not None and mp is not None and int(lp) != int(mp):
            drift.append((it.get('title'), int(mp), int(lp)))
    print(f'PRICE MASTER : {len(master_items())} items')
    print(f'LIVE SCRAPE  : {len(live_items())} ads')
    print(f'UNMATCHED    : {missing} ads have no master row')
    print(f'DRIFT        : {len(drift)} where master != live Jiji\n')
    for t, mp, lp in drift[:40]:
        arrow = 'LOWERED' if lp < mp else 'RAISED '
        print(f'  {arrow} master {mp:>7,} → live {lp:>7,}   {(t or "")[:62]}')
    if len(drift) > 40:
        print(f'  … {len(drift)-40} more')
    return drift


def cmd_queue():
    live = {}
    for it in live_items():
        live[str(it.get('guid'))] = live_price(it)
        live[norm(it.get('title'))] = live_price(it)
    stale, missing = [], 0
    q = load(QUEUE, {})
    ql = q if isinstance(q, list) else (q.get('items') or q.get('queue') or [])
    for e in ql:
        title = e.get('wa_title') or ''
        m = TITLE_PRICE.search(title)
        if not m:
            missing += 1
            continue
        shown = int(m.group(1).replace(',', ''))
        now = live.get(str(e.get('jiji_id')))
        if now is None:
            now = live.get(norm(e.get('wa_title')))
        if now is not None and now != shown:
            stale.append((title, shown, now, e.get('jiji_id')))
    print(f'QUEUE ENTRIES: {len(ql)}')
    print(f'TITLE PRICE  : {len(ql)-missing} carry a price, {missing} do not')
    print(f'STALE TITLES : {len(stale)} would post a price that no longer matches Jiji\n')
    for t, shown, now, jid in stale[:25]:
        print(f'  title says {shown:>7,} · Jiji now {now:>7,} · id {jid}  {t[:56]}')
    if len(stale) > 25:
        print(f'  … {len(stale)-25} more')
    return stale


def cmd_quote(q, price):
    price = int(float(price))
    hits = find_master(q)
    if not hits:
        print(f'NO MASTER MATCH for "{q}" — get from Jiji or H before quoting.')
        return 1
    bad = 0
    for h in hits:
        mp = h.get('canonical_price')
        flag = 'OK  ' if mp is not None and int(mp) == price else 'MISMATCH'
        if flag.strip() == 'MISMATCH':
            bad += 1
        print(f'  [{flag}] quoted {price:,} vs master {mp if mp is not None else "?"}  {h.get("title")[:60]}')
    print()
    print('VERDICT:', 'MATCHES master' if bad == 0 else f'{bad} of {len(hits)} disagree with master — confirm with H before invoicing')
    return 0


def cmd_set(q, price):
    price = int(float(price))
    hits = find_master(q)
    if not hits:
        print(f'NO MATCH for "{q}" — nothing changed')
        return 1
    if len(hits) > 1:
        print(f'{len(hits)} matches — be more specific:')
        for h in hits:
            print(f'  {h.get("jiji_id")}  {h.get("canonical_price")}  {h.get("title")[:60]}')
        return 1
    it = hits[0]
    old = it.get('canonical_price')
    it['canonical_price'] = price
    it['price_updated'] = datetime.now().strftime('%Y-%m-%d')
    load_all = master_items()
    json.dump(load_all, open(MASTER, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    with open(CHANGELOG, 'a', encoding='utf-8') as f:
        f.write(f'| {datetime.now():%d/%m/%y} | {it.get("jiji_id")} | {it.get("title")} | {old} | {price} |\n')
    print(f'MASTER UPDATED: {old} -> {price}  ({it.get("title")})')
    print('\nFALLOUT — these derived items still carry the old price:')
    q2 = load(QUEUE, {})
    ql = q2 if isinstance(q2, list) else (q2.get('items') or q2.get('queue') or [])
    n = 0
    for e in ql:
        if str(e.get('jiji_id')) == str(it.get('jiji_id')):
            t = e.get('wa_title') or ''
            m = TITLE_PRICE.search(t)
            if m and int(m.group(1).replace(',', '')) != price:
                n += 1
                print(f'  QUEUE ENTRY to regenerate: {t[:70]}')
    if n == 0:
        print('  (no queued broadcast uses this item)')
    print(f'\nREMAINING WORK: {n} queue title(s) to regenerate · Jiji listing edit is H\'s')
    return 0


def cmd_sync():
    """Adopt live Jiji prices into the master. Jiji is the source of truth because H edits there."""
    guid_map = load(os.path.join(PKG, 'jiji_guid_map.json'), {}) or {}
    g2id = {}
    for jid, v in guid_map.items():
        if isinstance(v, dict) and v.get('guid'):
            g2id[str(v['guid'])] = str(jid)
    master = master_items()
    by_id = {str(i.get('jiji_id')): i for i in master if i.get('jiji_id')}
    by_title = {norm(i.get('title')): i for i in master if i.get('title')}
    updated, added, ch = 0, 0, []
    today = datetime.now().strftime('%Y-%m-%d')
    for it in live_items():
        lp = live_price(it)
        if lp is None:
            continue
        jid = g2id.get(str(it.get('guid')))
        mi = by_id.get(jid) if jid else None
        if mi is None:
            mi = by_title.get(norm(it.get('title')))
        if mi is None:
            if not jid:
                continue
            row = {'jiji_id': jid, 'title': it.get('title'), 'url': it.get('url'),
                   'jiji_price': lp, 'canonical_price': lp, 'price_updated': today,
                   'source': 'jiji_sync'}
            master.append(row)
            by_id[jid] = row
            added += 1
            continue
        old = mi.get('canonical_price')
        if old is None or int(old) != lp:
            mi['canonical_price'] = lp
            mi['jiji_price'] = lp
            mi['price_updated'] = today
            updated += 1
            ch.append((mi.get('jiji_id'), mi.get('title'), old, lp))
    json.dump(master, open(MASTER, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    if ch:
        with open(CHANGELOG, 'a', encoding='utf-8') as f:
            for jid, title, old, new in ch:
                f.write(f'| {datetime.now():%d/%m/%y} | {jid} | {title} | {old} | {new} | jiji-sync |\n')
    print(f'SYNC: {updated} prices updated · {added} new items added · {len(master)} master rows')
    for jid, title, old, new in ch[:25]:
        arrow = 'DOWN' if new < (old or 0) else 'UP  '
        print(f'  {arrow} {old} -> {new}  {(title or "")[:58]}')
    if len(ch) > 25:
        print(f'  … {len(ch)-25} more recorded in PRICE_CHANGELOG.md')
    return 0


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    cmd = sys.argv[1]
    if cmd == 'check':
        cmd_check()
    elif cmd == 'queue':
        cmd_queue()
    elif cmd == 'sync':
        sys.exit(cmd_sync())
    elif cmd == 'quote' and len(sys.argv) > 3:
        sys.exit(cmd_quote(sys.argv[2], sys.argv[3]))
    elif cmd == 'set' and len(sys.argv) > 3:
        sys.exit(cmd_set(sys.argv[2], sys.argv[3]))
    else:
        print(__doc__)