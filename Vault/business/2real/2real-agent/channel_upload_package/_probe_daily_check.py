import os, sys, json, time
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0,pkg)
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
C.goto_url('https://www.facebook.com/marketplace/you/selling')
time.sleep(6)
print('URL:', C.js('location.href'))
try:
    print('PROFILE:', C.js("(()=>{const el=[...document.querySelectorAll('span')].find(e=>{const t=e.textContent||'';return t.length>6&&t.length<40&&/Herbert|blank/.test(t.toLowerCase())});return el?el.textContent:''})()"))
except Exception as e:
    print('prof err',repr(e))
print('TITLE:', C.js('document.title'))
