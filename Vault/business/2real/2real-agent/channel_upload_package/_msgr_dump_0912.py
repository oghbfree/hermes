import os, sys, json, time
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0,pkg)
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
C.goto_url('https://www.facebook.com/messages/t/')
time.sleep(6)
# list chat rows
rows = C.js("""
(()=>{const els=[...document.querySelectorAll('a[href*="/messages/t/"]')].filter(e=>e.offsetParent!==null);const out=[];for(const e of els){const t=(e.innerText||'').trim();if(t&&t.length<120)out.push({t, href:e.href.split('?')[0]});}return JSON.stringify(out.slice(0,15));})()
""")
print('CHATS:', rows)
t=C.js('document.body.innerText') or ''
print('SNIP:', t[280:900].replace(chr(10),' | '))
