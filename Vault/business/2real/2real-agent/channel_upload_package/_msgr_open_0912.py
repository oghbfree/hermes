import os, sys, json, time
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0,pkg)
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
C.goto_url('https://www.facebook.com/messages/t/')
time.sleep(6)
# Find clickable chat rows via role or aria
rows = C.js("""
(()=>{const out=[];const els=[...document.querySelectorAll('div[role=row],div[role=listitem],a')].filter(e=>e.offsetParent!==null);for(const e of els){const t=(e.innerText||'').trim();if(t&&t.length<150&&t.length>5){const href=(e.href||'');if(href.includes('/messages/t/')||e.getAttribute('role')==='row')out.push({t:t.slice(0,80),role:e.getAttribute('role'),href:href});}}return JSON.stringify(out.slice(0,20));})()
""")
print('ROWS:', rows)
