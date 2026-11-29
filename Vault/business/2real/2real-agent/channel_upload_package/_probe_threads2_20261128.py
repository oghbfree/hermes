"""Read-only: open inbox threads by (item_kw, buyer_kw) and dump the conversation tail (28 Nov 26)."""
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

def open_thread(item_kw, buyer_kw):
    picked = False
    for attempt in range(6):
        r = C.js("""(() => {
          const ik=%s, bk=%s;
          const els=[].slice.call(document.querySelectorAll('[role=button]')).filter(e=>e.offsetParent!==null);
          const hits=els.filter(e=>{const t=(e.textContent||'').replace(/\\s+/g,' ').toLowerCase();
            return t.includes(ik) && t.includes(bk) && t.includes('·') && t.length<2000;});
          if(!hits.length) return 'NO_ROW';
          const el=hits.sort((a,b)=>b.getBoundingClientRect().width-a.getBoundingClientRect().width)[0];
          const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window});
          ['mousedown','mouseup','click'].forEach(t=>el.dispatchEvent(ME(t)));
          el.click && el.click();
          return 'DISPATCHED';
        })()""" % (json.dumps(item_kw), json.dumps(buyer_kw)))
        if r == "DISPATCHED":
            picked = True
            break
        time.sleep(2)
    if not picked:
        print("=== %s/%s : NO_ROW ===" % (item_kw, buyer_kw))
        return
    time.sleep(8)
    guard = C.js("""(() => {
      const z=[...document.querySelectorAll('[aria-label]')].filter(e=>e.offsetParent!==null && /conversation titled/i.test(e.getAttribute('aria-label')||'')).map(e=>e.getAttribute('aria-label'));
      return z[0]||'';
    })()""") or ""
    body = C.js("document.body.innerText") or ""
    lines = [l.strip() for l in body.split('\n') if l.strip()]
    # conversation window: find "Message sent"/timestamps in the tail, print last ~25 lines around conversation details
    print("=== %s/%s | header: %s ===" % (item_kw, buyer_kw, guard[:100]))
    # print last 22 lines (conversation tail)
    tail = lines[-22:] if len(lines) > 22 else lines
    for l in tail:
        print('   ', l[:130])
    print()

pairs = [
    ('circular saw', 'baafi'),
    ('dyson', 'qorby'),
    ('lg tallboy', 'benevolent'),
    ('genuine lego blocks', 'rapheal'),
    ('magnusson', 'steve'),
]
for ik, bk in pairs:
    try:
        open_thread(ik, bk)
    except Exception as e:
        print("ERR", ik, bk, repr(e))
