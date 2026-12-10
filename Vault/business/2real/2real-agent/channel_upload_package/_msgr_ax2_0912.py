import os, sys, json, time
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0,pkg)
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
C.goto_url('https://www.facebook.com/messages/t/')
time.sleep(7)
rows = C.js("(()=>{const els=[...document.querySelectorAll('div[role=row]')].filter(e=>e.offsetParent!==null);return els.length;})()")
print('row count:', rows)
# try direct messages marketplace thread - Messenger Marketplace uses these
print('try asus thread...')
C.goto_url('https://www.facebook.com/messages/t/')
time.sleep(3)
# click the marketplace unread row by coordinates from earlier (172,253)
C.click_at_xy(172,253); time.sleep(6)
print('URL after click:', C.js('location.href'))
t=C.js('document.body.innerText') or ''
print('LEN',len(t))
print(t[:700].replace(chr(10),' | '))
