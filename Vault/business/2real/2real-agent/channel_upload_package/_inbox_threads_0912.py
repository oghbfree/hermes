import os, sys, json, time
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0,pkg)
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import fb_sales_ops as S
# due nudges
try:
    d = S.BuyerThreads().due_for_nudge()
    print('DUE NUDGES:', d if d else 'none')
except Exception as e:
    print('nudge err', repr(e))
import cdp_harness as C
C.goto_url('https://www.facebook.com/marketplace/you/inbox')
time.sleep(8)
print('URL2:', C.js('location.href'))
t=C.js('document.body.innerText') or ''
print('len2',len(t))
print(t[:800].replace(chr(10),' | '))
