# Focused diagnosis: does "Add new item" open the drawer? Check for stale menu overlays too.
import json, time, urllib.request, websocket

def tabs():
    with urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=10) as r:
        return json.load(r)

cands = [t for t in tabs() if t.get("type")=="page" and t.get("url","").startswith("https://web.whatsapp.com")]
tab = next((t for t in cands if "WhatsApp" in t.get("title","")), cands[0])
WS = websocket.create_connection(tab["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"), timeout=90, suppress_origin=True)
_sep=[0]
def js(expr):
    _sep[0]+=1
    WS.send(json.dumps({"id":_sep[0],"method":"Runtime.evaluate","params":{"expression":expr,"returnByValue":True,"awaitPromise":True}}))
    while True:
        m=json.loads(WS.recv())
        if m.get("id")==_sep[0]:
            res=m.get("result",{})
            if "exceptionDetails" in res:
                return "EXC:"+json.dumps(res["exceptionDetails"].get("exception",{}).get("description",""))[:200]
            return res.get("result",{}).get("value")
def click(x,y):
    WS.send(json.dumps({"id":101,"method":"Input.dispatchMouseEvent","params":{"type":"mousePressed","x":int(x),"y":int(y),"button":"left","clickCount":1}}))
    WS.recv()
    WS.send(json.dumps({"id":102,"method":"Input.dispatchMouseEvent","params":{"type":"mouseReleased","x":int(x),"y":int(y),"button":"left","clickCount":1}}))
    WS.recv()

# 1. any open [role=menu] overlay?
print("menu overlays:", js("document.querySelectorAll('[role=menu]').length"))
print("pagehead:", (js("(document.body.innerText||'')")[:200]).replace(chr(10),' | '))
# 2. tools open
r=js("""(() => { const t=[...document.querySelectorAll('[aria-label=Tools],[title=Tools]')].filter(e=>e.offsetParent!==null)[0];
 if(!t) return 'noTools'; const rc=t.getBoundingClientRect();
 const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2});
 ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev))); return 'ok'; })()""")
print("open tools:", r); time.sleep(3)
# 3. catalogue open
r=js("""(() => { const c=[...document.querySelectorAll('*')].filter(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='Catalogue'&&e.children.length===0)[0];
 if(!c) return 'noCat'; const t=c.closest('[role=button],[tabindex],li')||c.parentElement; const rc=t.getBoundingClientRect();
 const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2});
 ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev))); return 'ok'; })()""")
print("open catalogue:", r); time.sleep(3)
print("post-cat head:", (js("(document.body.innerText||'')")[:250]).replace(chr(10),' | '))
# 4. add item card coords
r=js("""(() => { const buts=[...document.querySelectorAll('[aria-label="Add new item"]')].filter(e=>e.offsetParent!==null).map(e=>{const r=e.getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2,vis:r.x>10&&r.y>40&&r.y<innerHeight-40&&r.width>20&&r.height>10};});
 const bv=buts.find(o=>o.vis)||buts[0]; if(!bv) return 'addr:'+JSON.stringify(buts);
 const cand=[...document.querySelectorAll('*')].filter(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='Add new item'&&e.children.length===0).map(e=>{const r=e.getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2,vis:r.x>10&&r.y>40&&r.y<innerHeight-40}});
 return 'btn:'+JSON.stringify(bv)+' leaf:'+JSON.stringify(cand); })()""")
print("addcard:", r)
WS.close()