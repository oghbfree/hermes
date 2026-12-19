#!/usr/bin/env python3
"""Check Cloudflare state + cookies on the business browser."""
import sys, os, json, time, urllib.request, urllib.parse
ROOT = 'http://127.0.0.1:9222'
from websocket import create_connection

def new_tab(url):
    req = urllib.request.Request(ROOT + '/json/new?' + urllib.parse.quote(url, safe=':/?=&'), method='PUT')
    return json.loads(urllib.request.urlopen(req, timeout=20).read())

class Tab:
    def __init__(self, ws_url):
        self.ws = create_connection(ws_url, timeout=30, suppress_origin=True); self.i = 0
    def send(self, method, **params):
        self.i += 1; mid = self.i
        self.ws.send(json.dumps({"id": mid, "method": method, "params": params}))
        while True:
            m = json.loads(self.ws.recv())
            if m.get("id") == mid:
                if "error" in m: raise RuntimeError(m["error"])
                return m.get("result", {})
    def js(self, expr):
        r = self.send("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
        return r.get("result", {}).get("value")

info = new_tab('https://jiji.com.gh/')
time.sleep(5)
t = Tab(info['webSocketDebuggerUrl'])
print("home title:", t.js("document.title"))
print("home url:", t.js("location.href"))

cookies = t.send("Storage.getCookies")  # may not exist
names = []
for c in cookies.get("cookies", []):
    if 'jiji' in c.get('domain', ''):
        names.append(f"{c['name']}{'(H)' if c.get('httpOnly') else ''}")
print("\nJIJI COOKIES:", sorted(set(names)))
print("has cf_clearance:", any(n.startswith('cf_clearance') for n in names))

# now try the profile page in this tab
t.js("location.href='https://jiji.com.gh/profile/my-clients'")
time.sleep(8)
print("\nafter nav title:", t.js("document.title"))
print("body:", str(t.js("document.body.innerText.slice(0,200)"))[:200])
