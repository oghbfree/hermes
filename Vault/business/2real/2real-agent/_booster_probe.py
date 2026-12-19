#!/usr/bin/env python3
"""Probe the my-ads API shape so booster counts can be read from real fields."""
import sys, os, json, time, urllib.request, urllib.parse
ROOT = 'http://127.0.0.1:9222'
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

for url in [
    "https://jiji.com.gh/api_web/v1/profile/my-ads.json?status=active&page=1&size=5",
    "https://jiji.com.gh/api_web/v1/profile/my-ads.json?page=1&size=5",
]:
    body = t.js("(async () => { const r = await fetch(%s, {credentials:'include'}); return JSON.stringify({s:r.status, t:(await r.text()).slice(0,1200)}); })()" % json.dumps(url))
    print("\nURL:", url)
    print(str(body)[:1400])
