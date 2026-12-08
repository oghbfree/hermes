import sys, os, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
# Try the profile switcher on home
C.js("[...document.querySelectorAll('div[role=button]')].find(b=>(b.getAttribute('aria-label')||'').toLowerCase().includes('account')).click()")
time.sleep(3)
body=C.js("document.body?document.body.innerText.slice(0,700):'none'")
print('AFTER SWITCHER CLICK:', body)
