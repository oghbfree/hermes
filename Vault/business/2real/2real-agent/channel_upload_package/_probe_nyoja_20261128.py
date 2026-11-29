"""Open Nyoja thread (Minelab GO-FIND 22) and dump state for nudge decision (28 Nov 26)."""
import sys, json, time
sys.path.insert(0, r"C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package")
import cdp_harness as C

def inbox_ws():
    tabs = C.list_tabs()
    inbox = [t for t in tabs if "inbox" in t.get("url", "").lower()]
    if not inbox:
        C.goto_url("https://www.facebook.com/marketplace/inbox")
        time.sleep(8)
        tabs = C.list_tabs()
        inbox = [t for t in tabs if "inbox" in t.get("url", "").lower()]
    if not inbox:
        return None
    return inbox[0]["webSocketDebuggerUrl"]

ws = inbox_ws()
if not ws:
    print("RESULT: NO_INBOX_TAB"); sys.exit(2)
C._ws = ws; C._conn = None
time.sleep(2)
C._send("Page.navigate", url="https://www.facebook.com/marketplace/inbox")
time.sleep(5)
C._send("Page.reload", ignoreCache=True)
time.sleep(9)

picked = False
for attempt in range(8):
    r = C.js("""(() => {
      const ik='minelab', bk='nyoja';
      const els=[].slice.call(document.querySelectorAll('[role=button]')).filter(e=>e.offsetParent!==null);
      const hits=els.filter(e=>{const t=(e.textContent||'').replace(/\\s+/g,' ').toLowerCase();
        return t.includes(ik) && t.includes(bk) && t.includes('·') && t.length<2000;});
      if(!hits.length) return 'NO_ROW';
      const el=hits.sort((a,b)=>b.getBoundingClientRect().width-a.getBoundingClientRect().width)[0];
      const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window});
      ['mousedown','mouseup','click'].forEach(t=>el.dispatchEvent(ME(t)));
      el.click && el.click();
      return 'DISPATCHED';
    })()""" )
    print("CLICK:", r)
    if r == "DISPATCHED":
        picked = True
        break
    time.sleep(2)
if not picked:
    print("RESULT: SKIP no_row"); sys.exit(0)
time.sleep(9)
guard = C.js("""(() => {
  const z=[...document.querySelectorAll('[aria-label]')].filter(e=>e.offsetParent!==null && /conversation titled/i.test(e.getAttribute('aria-label')||'')).map(e=>e.getAttribute('aria-label'));
  return z[0]||'';
})()""") or ""
print("HEADER:", guard[:160])
body = C.js("document.body.innerText") or ""
open('_nyoja_thread_20261128.txt','w',encoding='utf-8').write(body)
lines = [l.strip() for l in body.split('\n') if l.strip()]
# find SOLD marker / conversation tail
print("SOLD in thread:", 'SOLD' in body)
idx = body.lower().rfind('minelab')
print("--- tail ---")
print('\n'.join(lines[-35:]))
