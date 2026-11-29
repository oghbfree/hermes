"""Dump raw inbox page state (28 Nov 26)."""
import sys, os, json, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C

C.goto_url('https://www.facebook.com/marketplace/inbox')
time.sleep(8)
url = C.js('location.href')
print('URL:', url)
body = C.js('document.body.innerText') or ''
print('BODY LEN:', len(body))
print(body[:1800])
