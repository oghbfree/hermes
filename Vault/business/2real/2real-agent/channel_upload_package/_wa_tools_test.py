import json, urllib.request, websocket
def tabs():
    with urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=10) as r:
        return json.load(r)
c=[t for t in tabs() if t.get("type")=="page" and t.get("url","").startswith("https://web.whatsapp.com")]
t=next((x for x in c if 'WhatsApp' in x.get('title','')),c[0])
w=websocket.create_connection(t["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"), timeout=60, suppress_origin=True)
def js(e):
    w.send(json.dumps({'id':3,'method':'Runtime.evaluate','params':{'expression':e,'returnByValue':True}}))
    while True:
        m=json.loads(w.recv())
        if m.get('id')==3: return m['result']['result'].get('value')
# open tools
r=js("""(() => { const t=[...document.querySelectorAll('[aria-label=Tools],[title=Tools]')].filter(e=>e.offsetParent!==null)[0];
 if(!t) return 'noTools'; const rc=t.getBoundingClientRect();
 const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2});
 ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev))); return 'ok at '+(rc.x+rc.width/2)+','+(rc.y+rc.height/2); })()""")
print("open tools:", r)
import time; time.sleep(3)
r=js("(document.body.innerText||'').slice(0,200)")
print("after tools:", r.replace(chr(10),' | '))
w.close()