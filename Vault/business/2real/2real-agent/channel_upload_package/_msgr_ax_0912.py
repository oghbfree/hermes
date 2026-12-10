import os, sys, json, time
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0,pkg)
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
C.goto_url('https://www.facebook.com/messages/t/')
time.sleep(7)
# dump role=row positions via AX via js bounding rect on the marketplace row
pos = C.js("""
(()=>{const rows=[...document.querySelectorAll('div[role=row]')].filter(e=>e.offsetParent!==null);const out=[];for(const r of rows){const b=r.getBoundingClientRect();const t=(r.textContent||'').slice(0,60).replace(/\n/g,' ');out.push({t,x:Math.round(b.x+b.width/2),y:Math.round(b.y+b.height/2),w:Math.round(b.width)});}return JSON.stringify(out);})()
""")
print('ROWS:',pos)
