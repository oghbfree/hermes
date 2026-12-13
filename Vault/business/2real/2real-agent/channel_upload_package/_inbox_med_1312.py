import json, os, sys, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C
# reload inbox root first
try: C.goto_url('https://www.facebook.com/marketplace/inbox')
except Exception as e: print('nav err', repr(e))
time.sleep(12)
# click the Med row (Titan mitre saw) via JS text match on row content
r = C.js("""(() => {
  const rows=[...document.querySelectorAll('[role=row],div[role=link],a')].filter(e=>e.offsetParent!==null);
  for(const r of rows){
    const t=(r.innerText||'').toLowerCase();
    if(t.includes('med') && t.includes('mitre')){ r.scrollIntoView({block:'center'}); const ME=x=>new MouseEvent(x,{bubbles:true,cancelable:true,view:window}); ['mousedown','mouseup','click'].forEach(x=>r.dispatchEvent(ME(x))); return 'clicked'; }
  }
  return 'no_row';
})()""")
time.sleep(6)
txt = C.js('document.body.innerText') or ''
print('MED_THREAD:', txt[:4000])