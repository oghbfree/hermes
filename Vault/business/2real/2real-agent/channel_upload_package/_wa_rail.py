# Enumerate visible rail buttons with labels on the current WA view.
import json, urllib.request, websocket
def tabs():
    with urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=10) as r:
        return json.load(r)
c=[t for t in tabs() if t.get("type")=="page" and t.get("url","").startswith("https://web.whatsapp.com")]
t=next((x for x in c if 'WhatsApp' in x.get('title','')),c[0])
print("title:", t["title"])
w=websocket.create_connection(t["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"), timeout=60, suppress_origin=True)
def js(e):
    w.send(json.dumps({'id':7,'method':'Runtime.evaluate','params':{'expression':e,'returnByValue':True}}))
    while True:
        m=json.loads(w.recv())
        if m.get('id')==7: return m['result']['result'].get('value')
print("tab url:", t["url"])
r=js("""(() => {
  const out=[];
  for(const e of document.querySelectorAll('[aria-label],[title],[data-icon]')){
    const lb=(e.getAttribute('aria-label')||e.getAttribute('title')||'').trim();
    const di=e.getAttribute('data-icon')||'';
    if(!lb&&!di) continue;
    const rc=e.getBoundingClientRect();
    if(rc.width<5||rc.height<5) continue;
    // left rail: x<120
    if(rc.x<120 && rc.x>-10){
      out.push({label:lb.slice(0,30),icon:di, x:Math.round(rc.x+rc.width/2), y:Math.round(rc.y+rc.height/2), w:Math.round(rc.width),tag:e.tagName});
    }
  }
  // dedupe by y within 3px
  const seen={}; const uniq=[];
  for(const o of out){ const k=Math.round(o.y/3); if(!(k in seen)){seen[k]=1; uniq.push(o);} }
  return JSON.stringify(uniq);
})()""")
print("rail buttons:", r)
w.close()