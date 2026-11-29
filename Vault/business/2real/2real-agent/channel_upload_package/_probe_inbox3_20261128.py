"""Full inbox dump: thread rows with buyer + listing + last msg (28 Nov 26)."""
import sys, os, json, time, re
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C

C.goto_url('https://www.facebook.com/marketplace/inbox')
time.sleep(8)
body = C.js('document.body.innerText') or ''
lines = [l.strip() for l in body.split('\n') if l.strip()]
# Print the full inbox list section
out = []
for i, l in enumerate(lines):
    out.append(l)
print('\n'.join(out[:260]))
