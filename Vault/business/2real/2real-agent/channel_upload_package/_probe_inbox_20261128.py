"""Probe FB Marketplace inbox: dump thread rows + Nyoja thread state (28 Nov 26 cron)."""
import sys, os, json, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C

C.goto_url('https://www.facebook.com/marketplace/inbox')
time.sleep(6)

rows = C.js("""(() => {
  const out=[];
  const rs=[...document.querySelectorAll('div[role=row], div[role=link], a')].filter(e=>e.offsetParent!==null);
  for (const r of rs){
    const t=(r.innerText||'').trim();
    if (t && t.length>8 && /(min|hr|d|h) ago|yesterday|Message sent/i.test(t) === false && (t.includes('Nyoja')||t.includes('Minelab')||t.includes('WhatsApp')||t.includes('GHS')) && out.length<30){
      out.push(t.split('\\n').slice(0,5).join(' | '));
    }
  }
  return out.slice(0,30);
})()""")
print('=== INBOX ROWS ===')
for r in rows or []:
    print('-', r[:150])

# Find Nyoja thread: try to open it via search of listing
nyoja_ok = C.js("""(() => {
  const rs=[...document.querySelectorAll('div[role=row], a')].filter(e=>e.offsetParent!==null);
  const hit=rs.find(e=>((e.innerText||'').includes('Nyoja')||((e.innerText||'').includes('Minelab'))));
  if(!hit) return 'no_row';
  const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window});
  ['mousedown','mouseup','click'].forEach(t=>hit.dispatchEvent(ME(t)));
  return 'clicked';
})()""")
print('nyoja open:', nyoja_ok)
time.sleep(5)
print('=== NYOJA THREAD STATE ===')
st = C.js("document.body.innerText")
# find conversation details + listing card state
import re
for kw in ['SOLD','Minelab','GO-FIND','Conversation details','Message sent']:
    for line in st.split('\n'):
        if kw in line:
            print('*', line.strip()[:140])
            break
