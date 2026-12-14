#!/usr/bin/env python3
"""
queue_gap_items.py — close the Jiji -> WhatsApp catalogue coverage gap.

Why this exists: feed_wa_queue.py suppresses a candidate when its symmetric-Jaccard title test (0.6)
matches ANY catalogue row. That test produces false positives on short/shared product names
("Parkside 20v Cordless Drill Driver" was suppressed as a duplicate of "Parkside 20V Cordless Circular
Saw"). This script re-tests only the *unposted* live ads with a stricter rule and queues the genuine
misses, building entries exactly the way feed_wa_queue.py does.

Strict duplicate rule (both parts must agree):
  1. model tokens (tokens containing a digit, e.g. gbh24, pl02, c310, m40eurt) must intersect, AND
     core-token Jaccard >= 0.75; or
  2. the normalised core title is a contiguous substring of the catalogue row (pure retitle).

Usage:
  python queue_gap_items.py            # report only
  python queue_gap_items.py --apply    # append genuine misses to wa_queue.json
"""
import json, os, re, sys, shutil, datetime

PKG = os.path.dirname(os.path.abspath(__file__))
COV = os.path.join(PKG, '_coverage_jiji_vs_wa.json')
HARVEST = os.path.join(PKG, '..', 'jiji_ads_performance.json')
QUEUE = os.path.join(PKG, 'wa_queue.json')
POSTED = os.path.join(PKG, 'wa_catalog_posted.json')
EXISTING = os.path.join(PKG, 'wa_catalog_existing.json')

PRICE_SUFFIX = re.compile(r'\s*\d+\s*(gh|ghs|ghc|₵)\s*$', re.I)


def norm(s):
    s = PRICE_SUFFIX.sub('', str(s or '')).lower()
    s = re.sub(r'[^a-z0-9 ]+', ' ', s)
    return [t for t in s.split() if t]


def model_tokens(toks):
    """Tokens that carry a digit — model numbers, sizes, capacities. These discriminate products."""
    return {t for t in toks if any(c.isdigit() for c in t) and len(t) >= 3}


def jaccard(a, b):
    A, B = set(a), set(b)
    if not A or not B:
        return 0.0
    return len(A & B) / len(A | B)


def strict_duplicate(title, catalogue):
    """Return the catalogue row that genuinely duplicates this title, or None."""
    toks = norm(title)
    if not toks:
        return None
    core = ' '.join(toks)
    mt = model_tokens(toks)
    for row in catalogue:
        rtoks = norm(row)
        if not rtoks:
            continue
        rcore = ' '.join(rtoks)
        # 2. pure retitle — the whole core title appears inside the catalogue row
        if len(toks) >= 3 and core in rcore:
            return row
        # 1. same model numbers AND high core overlap
        if mt and model_tokens(rtoks) & mt and jaccard(toks, rtoks) >= 0.75:
            return row
    return None


def load(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def price_num(p):
    if isinstance(p, (int, float)):
        return float(p)
    m = re.sub(r'[^0-9.]', '', str(p or ''))
    try:
        return float(m) if m else 0.0
    except ValueError:
        return 0.0


def main():
    apply = '--apply' in sys.argv
    cov = load(COV)
    posted = {str(x) for x in load(POSTED)}
    live = [str(x) for x in cov['live']]
    catalogue = [x for x in load(EXISTING) if isinstance(x, str)]
    queue = load(QUEUE)
    in_queue = {str(x.get('jiji_id')) for x in queue}

    harv = load(HARVEST)
    meta = {str(a['id']): (a.get('title', ''), price_num(a.get('price'))) for a in harv['ads']}

    missing = [i for i in live if i not in posted]
    zero, dups, gaps = [], [], []
    for i in missing:
        title, price = meta.get(i, ('', 0.0))
        if price <= 0:
            zero.append((i, title))
            continue
        row = strict_duplicate(title, catalogue)
        if row:
            dups.append((i, title, price, row))
        else:
            gaps.append((i, title, price))

    print('live Jiji ads           : %d' % len(live))
    print('in poster ledger        : %d' % len(set(live) & posted))
    print('not in poster ledger    : %d' % len(missing))
    print('  service / zero-price  : %d' % len(zero))
    print('  TRUE duplicates       : %d' % len(dups))
    print('  GENUINE GAPS          : %d' % len(gaps))

    print('\nTRUE duplicates (correctly not on the catalogue):')
    for i, t, p, row in sorted(dups, key=lambda x: -x[2]):
        print('  %-3s GH%7.0f  %-46s  == %s' % ('DUP', p, t[:46], row[:44]))

    print('\nGENUINE GAPS (unique products missing from the catalogue):')
    gaps.sort(key=lambda x: -x[2])
    for i, t, p in gaps:
        flag = ' [already in queue]' if i in in_queue else ''
        print('  GH%7.0f  %-58s id=%s%s' % (p, t[:58], i, flag))

    json.dump([{'jiji_id': int(i), 'title': t, 'price': p} for i, t, p in gaps],
              open(os.path.join(PKG, '_gap_items.json'), 'w', encoding='utf-8'), indent=1)

    todo = [g for g in gaps if str(g[0]) not in in_queue]
    print('\nto queue: %d (already queued: %d)' % (len(todo), len(gaps) - len(todo)))
    if not apply:
        print('\nreport only — re-run with --apply to write them into wa_queue.json')
        return 0

    # ── build entries the same way feed_wa_queue.py does ──
    try:
        src = open(os.path.join(PKG, 'feed_wa_queue.py'), encoding='utf-8').read()
        src = src.replace('if __name__ == "__main__":', 'if False:')
        g = {'__name__': 'f'}
        exec(compile(src, 'f', 'exec'), g)
        assign_collection, classify_condition = g['assign_collection'], g['classify_condition']
    except Exception as e:
        print('WARN: could not import helpers (%s) — collection will be blank' % e)
        assign_collection = lambda t: ''
        classify_condition = lambda t, c=None: 'used'

    fresh = []
    for i, title, price in todo:
        wa_price = int(round(price * 1.2 / 10.0) * 10)
        photo_rel = os.path.join('photos', '%s.jpg' % i)
        if not (os.path.exists(os.path.join(PKG, photo_rel)) and
                os.path.getsize(os.path.join(PKG, photo_rel)) > 1000):
            print('  !! no photo on disk for %s (%s) — queued but must be fixed before posting'
                  % (i, title[:40]))
        wa_title = re.sub(r'\s+', ' ', '%s %dgh' % (title.strip(), wa_price))
        fresh.append({
            'jiji_id': int(i),
            'wa_title': wa_title,
            'jiji_price': int(price),
            'wa_price': wa_price,
            'photo': photo_rel,
            'condition': classify_condition(title, None),
            'collection': assign_collection(title) or '',
            'source': 'gap_fix',
            'score': 0,
        })

    if not fresh:
        print('nothing to add')
        return 0

    bak = os.path.join(PKG, 'wa_queue.json.bak_gapfix_' +
                       datetime.datetime.now().strftime('%Y%m%d_%H%M%S'))
    shutil.copy(os.path.join(PKG, QUEUE), bak)
    with open(QUEUE, 'w', encoding='utf-8') as f:
        json.dump(fresh + queue, f, indent=1)
    print('\nbackup: %s' % os.path.basename(bak))
    print('added %d items to wa_queue.json (now %d)' % (len(fresh), len(fresh) + len(queue)))
    for e in fresh:
        print('  + %-6s %-52s GH%s' % (e['jiji_id'], e['wa_title'][:52], e['wa_price']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
