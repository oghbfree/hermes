import os, json, sys, time
sys.path.insert(0, r"C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package")
import cdp_harness as C

try:
    C.connect("facebook.com/marketplace/inbox")
    C.goto_url("https://www.facebook.com/marketplace/inbox")
    time.sleep(12)
    tabs = C.list_tabs()
    inbox_tabs = [t for t in tabs if "inbox" in (t.get("url") or "")]
    print("inbox tabs:", len(inbox_tabs))
    for t in inbox_tabs:
        print("  ", t["url"][:120])
    # read thread rows
    text = C.js("document.body.innerText") or ""
    print("BODY LEN:", len(text))
    # print first portion around thread rows
    print(text[:4000])
except Exception as e:
    print("INBOX ERR:", repr(e))
