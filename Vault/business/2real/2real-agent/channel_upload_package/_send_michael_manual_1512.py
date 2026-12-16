import sys, os, time, json
sys.path.insert(0, r"C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package")
import cdp_harness as C

MSG = "Sure - Asus X200MA laptop: Intel Celeron, 2GB RAM, 256GB HDD, Windows 10, charger included. Tested working, UK pre-owned. GHS 800. MoMo/cash only, no credit. Pickup Oyarifa by appointment or delivery arranged. WhatsApp 0204252252"

def inbox_ws():
    tabs = C.list_tabs()
    inbox = [t for t in tabs if "inbox" in t.get("url", "").lower()]
    if not inbox:
        C.goto_url("https://www.facebook.com/marketplace/inbox"); time.sleep(8)
        tabs = C.list_tabs(); inbox = [t for t in tabs if "inbox" in t.get("url", "").lower()]
    return inbox[0]["webSocketDebuggerUrl"] if inbox else None

ws = inbox_ws()
if not ws:
    print("NO_INBOX_TAB"); sys.exit(2)
C._ws = ws; C._conn = None; time.sleep(2)
C._send("Page.navigate", url="https://www.facebook.com/marketplace/inbox"); time.sleep(5)
C._send("Page.reload", ignoreCache=True); time.sleep(9)

# Open Michael's row
picked = False
for attempt in range(10):
    r = C.js("""(() => {
      const els=[].slice.call(document.querySelectorAll('[role=button]')).filter(e=>e.offsetParent!==null);
      const hits=els.filter(e=>{const t=(e.textContent||'').replace(/\\s+/g,' ').toLowerCase();
        return t.includes('x200ma') && t.includes('michael') && t.includes('·') && t.length<2000;});
      if(!hits.length) return 'NO_ROW';
      const el=hits.sort((a,b)=>b.getBoundingClientRect().width-a.getBoundingClientRect().width)[0];
      const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window});
      ['mousedown','mouseup','click'].forEach(t=>el.dispatchEvent(ME(t))); el.click && el.click();
      return 'DISPATCHED';
    })()""")
    if r == "DISPATCHED": picked = True; break
    time.sleep(2)
if not picked:
    print("SKIP no row"); sys.exit(0)
time.sleep(9)

# focus composer and type via execCommand
typed = "NO"
for att in range(8):
    typed = C.js("""(() => {
      const ed=[...document.querySelectorAll('[contenteditable=true]')].filter(e=>e.offsetParent!==null)[0];
      if(!ed) return 'NO_ED';
      ed.focus();
      document.execCommand('insertText', false, %s);
      return ed.innerText.trim().slice(0,50) || 'EMPTY';
    })()""" % json.dumps(MSG))
    if typed not in ("NO_ED", None, "EMPTY") and typed:
        break
    time.sleep(4)
print("TYPED:", repr(typed))

# Click the send button with a REAL CDP Input event at its coordinates
btn = C.js("""(() => {
  const btns=[...document.querySelectorAll('div[role=button], [aria-label]')].filter(e=>e.offsetParent!==null);
  const cand=btns.filter(e=>{
    const t=(e.getAttribute('aria-label')||'').toLowerCase();
    return t.includes('send') || (e.querySelector('svg') && /send|paper.?plane/i.test(e.outerHTML.slice(0,400)));
  });
  if(!cand.length) return null;
  const el=cand.sort((a,b)=>b.getBoundingClientRect().width-a.getBoundingClientRect().width)[0];
  const r=el.getBoundingClientRect();
  return {x: Math.round(r.x+r.width/2), y: Math.round(r.y+r.height/2), w: r.width, h: r.height};
})()""")
print("BTN:", btn)
if btn:
    for evt, opts in [("Input.dispatchMouseEvent", {"type":"mousePressed", "x":btn["x"], "y":btn["y"], "button":"left", "clickCount":1}),
                      ("Input.dispatchMouseEvent", {"type":"mouseReleased", "x":btn["x"], "y":btn["y"], "button":"left", "clickCount":1})]:
        C._send(evt, **opts)
        time.sleep(0.8)
    print("REAL CLICK SENT at", btn["x"], btn["y"])
time.sleep(6)

composer = C.js("""(() => { const e=[...document.querySelectorAll('[contenteditable=true]')].filter(x=>x.offsetParent!==null)[0]; return e?e.innerText.trim():'NO_ED'; })()""") or ""
txt = C.js("document.body.innerText") or ""
probe = MSG[:50]
print("COMPOSER_AFTER:", repr(composer[:60]))
sent_line = "Message sent" in txt and "by You" in txt
print("has_by_you:", "by You" in txt)
idx = txt.find("Conversation details")
print("TAIL:")
print(txt[max(0,idx-900): idx+2000] if idx > 0 else txt[:1500])
