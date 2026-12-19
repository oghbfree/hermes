#!/usr/bin/env python3
"""Full TOP+ audit: page every active ad and record boosters_count.

Writes _topplus_audit.json with per-ad {id, title, price, boosters_count, slug,
impressions, views, chats} plus summary counts of stacked (>1) listings.
"""
import sys, os, json, time, urllib.request, urllib.parse
ROOT = 'http://127.0.0.1:9222'
BASE = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent'
from websocket import create_connection


def new_tab(url):
    req = urllib.request.Request(ROOT + '/json/new?' + urllib.parse.quote(url, safe=':/?=&'), method='PUT')
    return json.loads(urllib.request.urlopen(req, timeout=20).read())


class Tab:
    def __init__(self, ws_url):
        self.ws = create_connection(ws_url, timeout=45, suppress_origin=True)
        self.i = 0

    def send(self, method, **params):
        self.i += 1
        mid = self.i
        self.ws.send(json.dumps({"id": mid, "method": method, "params": params}))
        while True:
            m = json.loads(self.ws.recv())
            if m.get("id") == mid:
                if "error" in m:
                    raise RuntimeError(m["error"])
                return m.get("result", {})

    def js(self, expr):
        r = self.send("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
        return r.get("result", {}).get("value")


info = new_tab('https://jiji.com.gh/profile/adverts')
time.sleep(6)
t = Tab(info['webSocketDebuggerUrl'])
print("title:", t.js("document.title"))

rows = []
page = 1
while page <= 70:
    url = f"https://jiji.com.gh/api_web/v1/profile/my-ads.json?status=active&page={page}&size=25"
    body = t.js("(async () => { const r = await fetch(%s, {credentials:'include'}); return await r.text(); })()" % json.dumps(url))
    try:
        j = json.loads(body)
    except Exception:
        print(f"page {page}: non-JSON ({str(body)[:80]})")
        break
    lst = j.get('adverts_list') or []
    if not lst:
        print(f"page {page}: empty — stop")
        break
    for a in lst:
        top = a.get('top') or {}
        rows.append({
            "id": a.get('id'),
            "title": a.get('title'),
            "price": a.get('price_title'),
            "boosters_count": a.get('boosters_count') or 0,
            "slug": top.get('slug'),
            "label": top.get('label'),
            "impressions": (a.get('impressions') or {}).get('total'),
            "views": (a.get('count_views') or {}).get('total'),
            "chats": (a.get('chat_count') or {}).get('total'),
            "contacts": (a.get('count_contacts') or {}).get('total'),
            "status": a.get('status'),
        })
    print(f"page {page}: {len(lst)} (total {len(rows)})")
    page += 1
    time.sleep(0.7)

json.dump(rows, open(os.path.join(BASE, '_topplus_audit.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

from collections import Counter
c = Counter(r['boosters_count'] for r in rows)
print("\nBOOSTERS_COUNT distribution:", dict(sorted(c.items())))
stacked = [r for r in rows if r['boosters_count'] > 1]
print(f"STACKED ads (>1 TOP+): {len(stacked)}")
print(f"Single TOP+ ads: {sum(1 for r in rows if r['boosters_count']==1)}")
print(f"Zero TOP+ ads:   {sum(1 for r in rows if r['boosters_count']==0)}")
print(f"Total booster credits in use: {sum(r['boosters_count'] for r in rows)}")
print("\nStacked sample (top 15 by impressions):")
for r in sorted(stacked, key=lambda x: -(x['impressions'] or 0))[:15]:
    print(f"  {r['id']} x{r['boosters_count']} {r['label']:16} imp={r['impressions']} {(r['title'] or '')[:45]}")
