#!/usr/bin/env python3
"""Dump the raw JSON of one listing plus the raw move-booster response, to see why
a 2x listing refuses to give up its second credit."""
import sys, os, json, time, urllib.request, urllib.parse
ROOT = 'http://127.0.0.1:9222'
from websocket import create_connection

AD = sys.argv[1] if len(sys.argv) > 1 else '16805604'
TARGET = sys.argv[2] if len(sys.argv) > 2 else '16234184'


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

page = 1
found = None
while page <= 60 and not found:
    url = f"https://jiji.com.gh/api_web/v1/profile/my-ads.json?status=active&page={page}&size=25"
    body = t.js("(async () => { const r = await fetch(%s, {credentials:'include'}); return await r.text(); })()" % json.dumps(url))
    try:
        lst = json.loads(body).get('adverts_list') or []
    except Exception:
        break
    if not lst:
        break
    for a in lst:
        if str(a.get('id')) == str(AD):
            found = a
            break
    page += 1
    time.sleep(0.3)

print("AD RAW:")
print(json.dumps(found, ensure_ascii=False, indent=1)[:2500] if found else "not found")

csrf = t.js("(() => { const m = document.documentElement.innerHTML.match(/Im[A-Za-z0-9+\\/=]{20,}\\.[A-Za-z0-9_\\-]{4,}\\.[A-Za-z0-9_\\-]{6,}/); return m ? m[0] : null; })()")
print("\ncsrf:", (csrf or '')[:20], "...")

for variant in [
    f"https://jiji.com.gh/api_web/v1/move-booster?id1={AD}&id2={TARGET}",
    f"https://jiji.com.gh/api_web/v1/move-booster?id1={AD}&id2={TARGET}&direction=down",
]:
    r = t.js("(async () => { const r = await fetch(%s, {method:'POST', credentials:'include', headers:{'x-csrf-token':%s}}); "
             "return JSON.stringify({status:r.status, body:(await r.text()).slice(0,300)}); })()" % (json.dumps(variant), json.dumps(csrf)))
    print("\n", variant)
    print(" ", r)
    time.sleep(2)
