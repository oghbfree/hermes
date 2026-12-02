# Fix attempt: click the visible 'Add new item' element (even though y<40) and verify drawer opens.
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
            return m.get("result",{}).get("result",{}).get("value")
def click(x,y):
    WS.send(json.dumps({"id":201,"method":"Input.dispatchMouseEvent","params":{"type":"mousePressed","x":int(x),"y":int(y),"button":"left","clickCount":1}})); WS.recv()
    WS.send(json.dumps({"id":202,"method":"Input.dispatchMouseEvent","params":{"type":"mouseReleased","x":int(x),"y":int(y),"button":"left","clickCount":1}})); WS.recv()

# find all visible leaves with text 'Add new item' and their clickable ancestor rects
r=js("""(() => {
  const leaves=[...document.querySelectorAll('*')].filter(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='Add new item'&&e.children.length===0);
  return leaves.map(l=>{
    const cont=l.closest('[role=button],[tabindex],li,div[aria-label]')||l.parentElement;
    const rc=cont.getBoundingClientRect();
    return {x:rc.x+rc.width/2, y:rc.y+rc.height/2, w:rc.width,h:rc.height, tag:cont.tagName};
  });
})()""")
print("leaves:", r)
cand=json.loads(r)
# pick a leaf with x within viewport (positive x) 
target=next((c for c in cand if c['x']>0), cand[0])
print("clicking at", target['x'], target['y'])
click(target['x'], target['y'])
time.sleep(4)
drawer=js("(() => (document.body.innerText||'').includes('Add images'))()")
print("drawer_open:", drawer)
print("head after:", ((js("(document.body.innerText||'')")[:160]).replace(chr(10),' | ')))
WS.close()