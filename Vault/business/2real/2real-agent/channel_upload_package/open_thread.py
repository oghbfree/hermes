import os, json, sys, time
sys.path.insert(0, r"C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package")
import cdp_harness as C

buyer = sys.argv[1] if len(sys.argv) > 1 else ""
try:
    C.connect("facebook.com/marketplace/inbox")
    # navigate to inbox root
    C.goto_url("https://www.facebook.com/marketplace/inbox")
    time.sleep(10)
    # use the buyer name row to click; match by text
    js_buy = """
    (() => {
      const rows=[...document.querySelectorAll('[role=row],a[href*="/marketplace/inbox"]')].filter(e=>e.offsetParent!==null);
      const hit=rows.find(e=>(e.innerText||'').includes(%s));
      if(!hit) return 'none';
      const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window});
      ['mousedown','mouseup','pointerdown','pointerup','click'].forEach(t=>hit.dispatchEvent(ME(t)));
      return 'clicked '+(hit.innerText||'').slice(0,60);
    })()
    """ % json.dumps(buyer)
    print("click:", C.js(js_buy))
    time.sleep(8)
    wtext = C.js("document.body.innerText") or ""
    # print the conversation pane portion
    print("BODY LEN:", len(wtext))
    print(wtext[-3500:])
except Exception as e:
    print("OPEN THREAD ERR:", repr(e))