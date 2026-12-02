"""Read a specific buyer thread conversation from marketplace inbox by buyer name."""
import sys, os, time, json
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C

tabs = C.list_tabs()
inbox = [t for t in tabs if 'inbox' in (t.get('url') or '').lower()]
if not inbox:
    C.goto_url('https://www.facebook.com/marketplace/inbox'); time.sleep(8)
    tabs = C.list_tabs(); inbox = [t for t in tabs if 'inbox' in (t.get('url') or '').lower()]
if not inbox:
    print('RESULT: NO_INBOX_TAB'); sys.exit(2)
C._ws = inbox[0]['webSocketDebuggerUrl']; C._conn = None
time.sleep(2)
C._send('Page.navigate', url='https://www.facebook.com/marketplace/inbox'); time.sleep(6)
C._send('Page.reload', ignoreCache=True); time.sleep(10)

buyer = sys.argv[1]

# find the row whose innerText contains the buyer name, click it
r = C.js("""(() => {
  const rows=[...document.querySelectorAll('[role=row],[role=link],[role=button]')].filter(e=>e.offsetParent!==null);
  const tgt=%s.toLowerCase();
  const hit=rows.find(e=>(e.innerText||'').toLowerCase().includes(tgt) && (e.innerText||'').trim().length<300);
  if(!hit) return null;
  hit.scrollIntoView({block:'center'});
  const rc=hit.getBoundingClientRect();
  return JSON.stringify({x:rc.x+rc.width/2,y:rc.y+rc.height/2});
})()""" % json.dumps(buyer))
if not r:
    print('RESULT: NO_ROW', buyer); sys.exit(3)
p = json.loads(r)
C.click_at_xy(int(p['x']), int(p['y']))
time.sleep(6)
txt = C.js('document.body.innerText') or ''
print('URL:', (C.js('location.href') or '')[:120])
# Find the conversation pane portion
i = txt.lower().find(buyer.lower())
print('BUYER_IDX:', i)
start = max(0, i - 800)
print(txt[start:start + 2200])
