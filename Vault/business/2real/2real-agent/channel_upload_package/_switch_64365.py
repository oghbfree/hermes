import sys, os, time, json
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
# find avatar / menu button in top bar
r = C.js("[...document.querySelectorAll('div[role=button]')].map(b=>({ar:b.getAttribute('aria-label'),txt:(b.innerText||'').trim().slice(0,20)})).filter(o=>o.ar||o.txt).slice(0,50)")
print('B UTNS:', json.dumps(r, ensure_ascii=False)[:800])
