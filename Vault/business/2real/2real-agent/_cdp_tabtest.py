#!/usr/bin/env python3
"""Test responsiveness of each Jiji tab on the business browser (9222)."""
import sys, os, json
sys.path.insert(0, r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent')
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C
from websocket import create_connection

tabs = [t for t in C.list_tabs() if 'jiji.com.gh' in t['url']]
for t in tabs:
    label = f"{t.get('title','')[:35]!r} {t['url'][:60]}"
    try:
        ws = create_connection(t['webSocketDebuggerUrl'], timeout=8, suppress_origin=True)
        ws.send(json.dumps({"id": 1, "method": "Runtime.evaluate",
                            "params": {"expression": "location.href + ' | ' + document.readyState",
                                       "returnByValue": True}}))
        got = None
        for _ in range(3):
            m = json.loads(ws.recv())
            if m.get("id") == 1:
                got = m.get("result", {}).get("result", {}).get("value")
                break
        ws.close()
        print(f"OK    {label} -> {str(got)[:80]}")
    except Exception as e:
        print(f"DEAD  {label} -> {type(e).__name__}: {str(e)[:60]}")
