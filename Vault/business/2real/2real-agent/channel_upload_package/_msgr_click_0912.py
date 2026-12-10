import os, sys, json, time
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0,pkg)
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
C.goto_url('https://www.facebook.com/messages/t/')
time.sleep(6)
# click the Marketplace row (3 new messages)
r = C.js("""
(()=>{const row=[...document.querySelectorAll('div[role=row]')].find(e=>/Marketplace|new messages/i.test(e.textContent||'')&&e.offsetParent!==null);if(!row)return 'none';const r=row.getBoundingClientRect();return JSON.stringify({x:Math.round(r.x+r.width/2),y:Math.round(r.y+r.height/2)});})()
""")
print('row center:', r)
if r not in ('none',):
    c=json.loads(r)
    C.click_at_xy(c['x'],c['y'])
    time.sleep(6)
print('URL:', C.js('location.href'))
t=C.js('document.body.innerText') or ''
print('LEN', len(t))
print(t[:900].replace(chr(10),' | '))
