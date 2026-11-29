"""Dump the FULL inbox text and the tracked-thread set for mapping (28 Nov 26)."""
import sys, os, json, time, re
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C

C.goto_url('https://www.facebook.com/marketplace/inbox')
time.sleep(9)
body = C.js('document.body.innerText') or ''
open('_inbox_dump_20261128.txt','w',encoding='utf-8').write(body)
print('LEN', len(body))
# Print from 'Inbox' section onwards
idx = body.find('\nInbox\n')
print(body[idx:idx+5000] if idx>=0 else body[:3000])
