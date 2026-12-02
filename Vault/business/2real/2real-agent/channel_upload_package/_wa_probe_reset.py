# Probe + reset WhatsApp Web page state after an interrupted run.
# Opens CDP to the persistent :9222 browser, finds the web.whatsapp.com tab.
import json, time, urllib.request, websocket

def tabs():
    with urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=10) as r:
        return json.load(r)

cands = [t for t in tabs() if t.get("type")=="page" and t.get("url","").startswith("https://web.whatsapp.com")]
tab = next((t for t in cands if "WhatsApp" in t.get("title","")), cands[0])
WS = websocket.create_connection(tab["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"), timeout=90, suppress_origin=True)
_seq=[0]
def js(expr):
    _seq[0]+=1
    WS.send(json.dumps({"id":_seq[0],"method":"Runtime.evaluate","params":{"expression":expr,"returnByValue":True,"awaitPromise":True}}))
    while True:
        m=json.loads(WS.recv())
        if m.get("id")==_seq[0]:
            return m.get("result",{}).get("result",{}).get("value")

txt = js("(document.body.innerText||'')")
drawer_open = "Add images" in txt
print("drawer_open:", drawer_open)
print("title sample:", js("document.title"))
# If drawer open, close via Close/back button
if drawer_open:
    r = js("""(() => {
      const b=[...document.querySelectorAll('button[aria-label],div[aria-label],[role=button]')]
        .filter(e=>e.offsetParent!==null && /close|back/i.test(e.getAttribute('aria-label')||''));
      const t=b[b.length-1];
      if(!t) return 'noclosebtn';
      const rc=t.getBoundingClientRect();
      const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2});
      ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev)));
      return 'clicked '+b.length+' close buttons found';
    })()""")
    print("close:", r)
    time.sleep(3)
    print("drawer still open:", "Add images" in (js("(document.body.innerText||'')") or ""))
else:
    print("No drawer open. An 'Add images' string present anywhere:", "Add images" in txt)
WS.close()