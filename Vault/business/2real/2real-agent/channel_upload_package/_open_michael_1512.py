import sys, os, time, json
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C

# 1) navigate inbox root (rows live in the list view), wait for render
C.goto_url('https://www.facebook.com/marketplace/inbox')
time.sleep(2)
try: C.wait_for_load()
except Exception: pass
time.sleep(10)

# 2) find the row whose text has BOTH 'Michael' and 'Asus' — click it
js_click = """(() => {
  const rows = [...document.querySelectorAll('[role="row"], [role="listitem"], a, div')];
  const cands = rows.filter(e => {
    const t = (e.innerText || '');
    return t.length < 600 && /Michael/i.test(t) && /Asus|X200MA/i.test(t) && e.querySelectorAll('*').length < 60;
  });
  if (!cands.length) return 'NO_ROW';
  // pick smallest matching element
  cands.sort((a,b) => (a.innerText||'').length - (b.innerText||'').length);
  const el = cands[0];
  el.scrollIntoView({block:'center'});
  return 'FOUND:' + (el.innerText||'').slice(0,200).replace(/\n/g,' | ');
})()"""
res = C.js(js_click)
print('MATCH:', res)
if res != 'NO_ROW':
    # click via coordinates
    rect = C.js("""(() => { const els=[...document.querySelectorAll('[role="row"], [role="listitem"], a, div')].filter(e=>{const t=(e.innerText||''); return t.length<600 && /Michael/i.test(t) && /Asus|X200MA/i.test(t) && e.querySelectorAll('*').length<60;}); if(!els.length) return null; els.sort((a,b)=>(a.innerText||'').length-(b.innerText||'').length); const r=els[0].getBoundingClientRect(); return {x:r.x+r.width/2, y:r.y+r.height/2}; })()""")
    if rect:
        time.sleep(1)
        try:
            C.click_at_xy(rect['x'], rect['y'])
        except Exception as e:
            print('click err', e)
            # fallback: dispatch click on element
            C.js("""(() => { const els=[...document.querySelectorAll('[role="row"], [role="listitem"], a, div')].filter(e=>{const t=(e.innerText||''); return t.length<600 && /Michael/i.test(t) && /Asus|X200MA/i.test(t) && e.querySelectorAll('*').length<60;}); if(!els.length) return; els.sort((a,b)=>(a.innerText||'').length-(b.innerText||'').length); const el=els[0]; el.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true,view:window})); })()""")
    time.sleep(9)
    txt = C.js('document.body.innerText')
    open(r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package\_michael_thread.txt', 'w', encoding='utf-8').write(txt or '')
    print('THREAD CHARS:', len(txt or ''))
    # print the conversation tail
    if txt:
        idx = txt.find('Conversation details')
        print((txt[idx-3000:idx+1500] if idx>0 else txt[:3000]))
