#!/usr/bin/env python3
"""Audit live Jiji ads for stacked TOP+ boosters (more than one per listing).

Reads api_web/v1/profile/my-ads.json through the logged-in business browser and
prints every ad whose booster count exceeds 1, plus the raw shape of the booster
fields so the count can be confirmed rather than inferred.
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
        self.ws = create_connection(ws_url, timeout=40, suppress_origin=True)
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

page = 1
all_ads = []
first_shape = None
while page <= 30:
    url = f"https://jiji.com.gh/api_web/v1/profile/my-ads.json?status=active&page={page}&size=50"
    body = t.js("(async () => { const r = await fetch(%s, {credentials:'include'}); return await r.text(); })()" % json.dumps(url))
    try:
        j = json.loads(body)
    except Exception:
        print(f"page {page}: NOT JSON -> {str(body)[:120]}")
        break
    res = j.get('result') or j
    ads = res.get('ads') or res.get('adverts') or []
    if page == 1 and ads:
        first_shape = ads[0]
        print("\nSAMPLE AD KEYS:", sorted(first_shape.keys()))
        for k in ('boosters', 'boosters_count', 'booster', 'top', 'services'):
            if k in first_shape:
                print(f"  {k}: {json.dumps(first_shape[k])[:300]}")
    if not ads:
        break
    all_ads.extend(ads)
    nxt = res.get('next_url') or res.get('next')
    print(f"page {page}: {len(ads)} ads (total {len(all_ads)}) next={bool(nxt)}")
    if not nxt:
        break
    page += 1
    time.sleep(0.8)

json.dump(all_ads, open(os.path.join(BASE, '_live_ads_booster.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f"\nsaved {len(all_ads)} ads -> _live_ads_booster.json")
