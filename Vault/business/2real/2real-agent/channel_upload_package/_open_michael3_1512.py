import sys, os, time, json
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C

C.goto_url('https://www.facebook.com/marketplace/inbox')
time.sleep(3)
try: C.wait_for_load()
except Exception: pass
time.sleep(12)

# click row: role=row or div containing exact buyer name + item, with visible text
js = """(() => {
  const want = 'Michael';
  const nodes = [...document.querySelectorAll('div, [role="row"], [role="listitem"]')]
    .filter(e => e.offsetParent !== null)
    .filter(e => {
      const t = e.innerText || '';
      if (!t.includes(want) || t.length > 1200) return false;
      // must look like a chat row: name near start, has item text
      const lines = t.split('\\n').map(s=>s.trim()).filter(Boolean);
      return lines[0] === want || lines.some(l => l === want);
    });
  if (!nodes.length) return 'NO_ROW';
  nodes.sort((a,b) => a.innerText.length - b.innerText.length);
  const el = nodes[0];
  const r = el.getBoundingClientRect();
  const ok = r.width > 50 && r.height > 30;
  return {tag: el.tagName, role: el.getAttribute('role'), x: r.x + r.width/2, y: r.y + r.height/2, ok, text: el.innerText.slice(0,120).replace(/\\n/g,' | '), count: nodes.length};
})()"""
r = C.js(js)
print('ROW:', json.dumps(r, ensure_ascii=False)[:300])
if isinstance(r, dict) and r.get('ok'):
    time.sleep(0.5)
    try:
        C.click_at_xy(r['x'], r['y'])
        print('clicked at', r['x'], r['y'])
    except Exception as e:
        print('click err', repr(e))
        C.js("""(() => {...})()""")  # noop placeholder
    time.sleep(10)
    txt = C.js('document.body.innerText') or ''
    open(r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package\_michael_thread.txt','w',encoding='utf-8').write(txt)
    idx = txt.find('Conversation details')
    print('CONV TAIL:')
    print((txt[max(0,idx-2500): idx+2000] if idx>0 else txt[:1500]))
