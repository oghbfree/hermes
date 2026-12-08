import sys, os, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
print('URL:', C.js('location.href'))
# Try to get account name
for sel in ['span[dir="auto"]', 'div[role="banner"] span', 'circle text']:
    pass
body=C.js("document.body ? document.body.innerText.slice(0,600) : 'NO BODY'")
print('BODY:', body)
import json
av=C.js("[...document.querySelectorAll('a')].map(a=>a.href).filter(h=>h&&h.includes('/profile.php')||(h&&h.includes('/facebook.com/')) ).slice(0,10)")
print('LINKS:', av)
