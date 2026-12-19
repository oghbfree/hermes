#!/usr/bin/env python3
"""Probe: pick a NON-Cloudflare jiji tab and read the three lead buckets."""
import sys, os, json
sys.path.insert(0, r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent')
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C

tabs = C.list_tabs()
print("JIJI TABS:")
for i, t in enumerate(tabs):
    if 'jiji' in t['url']:
        print(f"  [{i}] title={t.get('title','')[:40]!r} url={t['url'][:70]}")

# choose the first non-challenged tab
target = None
for t in tabs:
    if 'jiji.com.gh' in t['url'] and 'Just a moment' not in (t.get('title') or ''):
        target = t
        break
if target is None:
    print("NO HEALTHY JIJI TAB")
    sys.exit(1)
print("\nUSING:", target.get('title'), target['url'][:70])

from websocket import create_connection
conn = create_connection(target['webSocketDebuggerUrl'], timeout=90, suppress_origin=True)

def js(expr, timeout=45):
    conn.send(json.dumps({"id": 1, "method": "Runtime.evaluate",
                          "params": {"expression": expr, "returnByValue": True, "awaitPromise": True}}))
    while True:
        m = json.loads(conn.recv())
        if m.get("id") == 1:
            if "error" in m:
                raise RuntimeError(m["error"])
            return m.get("result", {}).get("result", {}).get("value")

print("\nPAGE:", js("location.href"))
for typ, label in ((56, 'contact_views'), (67, 'saved_ads'), (58, 'callbacks')):
    body = js(f"(async () => {{ const r = await fetch('https://jiji.com.gh/api_web/v1/potential-clients?type={typ}', {{credentials:'include'}}); return (await r.text()).slice(0,300); }})()")
    print(f"\ntype={typ} {label}: {str(body)[:200]}")
