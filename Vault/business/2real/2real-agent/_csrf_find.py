#!/usr/bin/env python3
"""Locate the Jiji x-csrf-token without clicking anything that applies a promotion.

The token is minted per session and attached by the site's own request layer. We try,
in order:
  1. any string in window/localStorage/sessionStorage/script text that looks like the token
  2. the token embedded in an ofetch/axios default header
No UI action is performed, so nothing is applied to any listing.
"""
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

probe = r"""
(() => {
  const out = {found: null, where: null};
  const RE = /Im[A-Za-z0-9+\/=]{20,}\.[A-Za-z0-9_\-]{4,}\.[A-Za-z0-9_\-]{6,}/;

  const scan = (obj, label, depth) => {
    if (out.found || obj == null || depth > 4) return;
    try {
      if (typeof obj === 'string') {
        const m = obj.match(RE);
        if (m) { out.found = m[0]; out.where = label; }
        return;
      }
      if (typeof obj === 'object') {
        for (const k of Object.keys(obj).slice(0, 200)) {
          scan(obj[k], label + '.' + k, depth + 1);
          if (out.found) return;
        }
      }
    } catch (e) {}
  };

  scan(window.__NUXT__, 'nuxt', 0);
  scan(window.__NUXT_DATA__, 'nuxt_data', 0);
  if (!out.found) {
    for (let i = 0; i < localStorage.length && !out.found; i++) {
      scan(localStorage.getItem(localStorage.key(i)), 'ls:' + localStorage.key(i), 0);
    }
  }
  if (!out.found) {
    for (let i = 0; i < sessionStorage.length && !out.found; i++) {
      scan(sessionStorage.getItem(sessionStorage.key(i)), 'ss:' + sessionStorage.key(i), 0);
    }
  }
  if (!out.found) {
    const s = document.documentElement.innerHTML.match(RE);
    if (s) { out.found = s[0]; out.where = 'html'; }
  }
  if (!out.found) {
    out.where = 'cookies=' + document.cookie.slice(0, 120);
  }
  return JSON.stringify(out);
})()
"""
print(t.js(probe))
