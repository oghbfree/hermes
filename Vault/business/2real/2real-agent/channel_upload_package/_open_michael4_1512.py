import sys, os, time, json
sys.path.insert(0, r"C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package")
import cdp_harness as C

# proven v6 row matching, then READ instead of send
def inbox_ws():
    tabs = C.list_tabs()
    inbox = [t for t in tabs if "inbox" in t.get("url", "").lower()]
    if not inbox:
        C.goto_url("https://www.facebook.com/marketplace/inbox")
        time.sleep(8)
        tabs = C.list_tabs()
        inbox = [t for t in tabs if "inbox" in t.get("url", "").lower()]
    return inbox[0]["webSocketDebuggerUrl"] if inbox else None

ws = inbox_ws()
if not ws:
    print("RESULT: NO_INBOX_TAB"); sys.exit(2)
C._ws = ws; C._conn = None
time.sleep(2)
C._send("Page.navigate", url="https://www.facebook.com/marketplace/inbox")
time.sleep(5)
C._send("Page.reload", ignoreCache=True)
time.sleep(9)

item_kw = "mxma".lower()  # X200MA
picked = False
for attempt in range(8):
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
    })()""" % (json.dumps(item_kw), json.dumps("michael")))
    print("CLICK:", r)
    if r == "DISPATCHED":
        picked = True
        break
    time.sleep(2)
if not picked:
    print("RESULT: SKIP no_row michael/x200ma"); sys.exit(0)
time.sleep(9)

txt = C.js('document.body.innerText') or ''
open(r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package\_michael_thread.txt','w',encoding='utf-8').write(txt)
idx = txt.find('Conversation details')
print('CONV:')
print(txt[max(0,idx-3000): idx+2500] if idx > 0 else txt[:2000])
