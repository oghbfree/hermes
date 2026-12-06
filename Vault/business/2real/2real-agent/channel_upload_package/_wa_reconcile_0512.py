# Reconcile: harvest LIVE WhatsApp catalogue titles on the dynamic port, compare vs posted state.
# Port is dynamic (64365 now, via DevToolsActivePort). Do NOT trust 9222.
import json, time, sys, urllib.request, websocket

def _real_port():
    import urllib.request as ur
    def _probe(port):
        try:
            with ur.urlopen("http://127.0.0.1:%d/json" % port, timeout=3) as r:
                tabs = json.load(r)
            if any(t.get("url","").startswith("https://web.whatsapp.com") for t in tabs if t.get("type")=="page"):
                return True
        except Exception:
            pass
        return False
    try:
        p = open(r"C:\Users\User\AppData\Local\hermes\browser-profile\chrome\DevToolsActivePort").read().split()[0].strip()
        if p and _probe(int(p)): return int(p)
    except Exception:
        pass
    for cand in (64365, 9222):
        if _probe(cand): return cand
    return 9222

PORT=_real_port()
CDP_HTTP="http://127.0.0.1:%d" % PORT
print("port:", PORT)

def list_tabs():
    with urllib.request.urlopen(CDP_HTTP+"/json", timeout=10) as r:
        return json.load(r)
cands=[t for t in list_tabs() if t.get("type")=="page" and t.get("url","").startswith("https://web.whatsapp.com")]
if not cands:
    print("[CRON_FAILURE] no web.whatsapp.com tab"); sys.exit(1)
TAB=None
for t in cands:
    if "WhatsApp" in t.get("title",""): TAB=t; break
if not TAB: TAB=cands[0]
print("TAB:", TAB["title"][:60])
WS=websocket.create_connection(TAB["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"), timeout=60, suppress_origin=True)
_seq=[0]
def _send(method, **params):
    _seq[0]+=1
    WS.send(json.dumps({"id":_seq[0],"method":method,"params":params}))
    deadline=time.time()+90
    while time.time()<deadline:
        msg=json.loads(WS.recv())
        if msg.get("id")==_seq[0]: return msg
    raise TimeoutError(method)
def js(expr):
    r=_send("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True, timeout=80000)
    res=r.get("result",{})
    if "exceptionDetails" in res:
        return "EXC:"+str(res["exceptionDetails"].get("exception",{}).get("description",""))[:200]
    return res.get("result",{}).get("value")

WA_OPEN_TOOLS=("(() => {"
 "  const t=[...document.querySelectorAll('[aria-label=Tools],[title=Tools]')].filter(e=>e.offsetParent!==null)[0];"
 "  if(!t) return 'noTools';"
 "  const rc=t.getBoundingClientRect();"
 "  const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2});"
 "  ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev)));"
 "  return 'ok';})()")
WA_OPEN_CATALOGUE=("(() => {"
 "  const c=[...document.querySelectorAll('*')].filter(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='Catalogue'&&e.children.length===0)[0];"
 "  if(!c) return 'noCat';"
 "  const t=c.closest('[role=button],[tabindex],li')||c.parentElement;"
 "  const rc=t.getBoundingClientRect();"
 "  const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2});"
 "  ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev)));"
 "  return 'ok';})()")

print("open tools:", js(WA_OPEN_TOOLS)); time.sleep(4)
print("open cat:", js(WA_OPEN_CATALOGUE)); time.sleep(4)
# open All items view
op=js("""(() => {
  const c=[...document.querySelectorAll('*')].filter(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='All items'&&e.children.length===0)[0];
  if(!c) return 'noAll';
  const t=c.closest('[role=button],[role=radio],[tabindex],li')||c.parentElement;
  const rc=t.getBoundingClientRect();
  const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2});
  ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev)));
  return 'ok';})()"""); print("openAll:", op); time.sleep(4)
head=(js("(document.body.innerText||'')") or "")[:250].replace("\n"," ")
print("head:", head)

ctr=js("""(() => {
  const sw=[...document.querySelectorAll('div')].filter(e=>e.offsetParent!==null&&e.scrollHeight>e.clientHeight+40&&e.clientWidth>400&&e.getBoundingClientRect().x<200)[0];
  if(!sw) return 'noContainer';
  window.__sw=sw; return JSON.stringify({sh:sw.scrollHeight,ch:sw.clientHeight});
})()""")
print("container:", ctr)
collected=set()
if not ctr.startswith("no"):
    info=json.loads(ctr); sh=info["sh"]
    y=0; step=420
    while y<=sh+step:
        js("window.__sw.scrollTop="+str(y)); time.sleep(1.4)
        txt=js("""(() => {
          const out=[];
          [...document.querySelectorAll('*')].forEach(e=>{
            if(e.offsetParent===null||e.children.length) return;
            const t=(e.textContent||'').trim(); if(!t) return;
            if(/gh(s|c|)$/i.test(t)) out.push(t);
          });
          return out;
        })()""")
        if txt:
            for t in txt: collected.add(t)
        y+=step
    js("window.__sw.scrollTop=0")
print("harvested:", len(collected))
with open(r"C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package\_live_harvest_0512.txt","w",encoding="utf-8") as f:
    for t in sorted(collected): f.write(t+"\n")
for t in sorted(collected): print(" -", t)