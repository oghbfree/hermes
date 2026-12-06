# Retry harvest: dismiss any open drawer/menu first, then open Tools>Catalogue>All items and sweep.
import json, time, sys, urllib.request, websocket

def _real_port():
    import urllib.request as ur
    def _probe(port):
        try:
            with ur.urlopen("http://127.0.0.1:%d/json" % port, timeout=3) as r:
                tabs=json.load(r)
            if any(t.get("url","").startswith("https://web.whatsapp.com") for t in tabs if t.get("type")=="page"): return True
        except Exception: pass
        return False
    try:
        p=open(r"C:\Users\User\AppData\Local\hermes\browser-profile\chrome\DevToolsActivePort").read().split()[0].strip()
        if p and _probe(int(p)): return int(p)
    except Exception: pass
    for cand in (64365,9222):
        if _probe(cand): return cand
    return 9222

PORT=_real_port(); CDP_HTTP="http://127.0.0.1:%d"%PORT
print("port:",PORT)
with urllib.request.urlopen(CDP_HTTP+"/json",timeout=10) as r: tabs=json.load(r)
cands=[t for t in tabs if t.get("type")=="page" and t.get("url","").startswith("https://web.whatsapp.com")]
if not cands: print("[CRON_FAILURE] no wa tab"); sys.exit(1)
TAB=next((t for t in cands if "WhatsApp" in t.get("title","")), cands[0])
print("TAB:", TAB["title"][:60])
WS=websocket.create_connection(TAB["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"),timeout=60,suppress_origin=True)
_seq=[0]
def _send(m,**pa):
    _seq[0]+=1; WS.send(json.dumps({"id":_seq[0],"method":m,"params":pa}))
    dl=time.time()+90
    while time.time()<dl:
        msg=json.loads(WS.recv())
        if msg.get("id")==_seq[0]: return msg
    raise TimeoutError(m)
def js(expr):
    r=_send("Runtime.evaluate",expression=expr,returnByValue=True,awaitPromise=True,timeout=80000)
    res=r.get("result",{})
    if "exceptionDetails" in res: return "EXC:"+str(res["exceptionDetails"].get("exception",{}).get("description",""))[:200]
    return res.get("result",{}).get("value")

# 1. Dismiss open menus/drawers
d=js("document.querySelectorAll('[role=menu]').length")
print("open menus:",d)
js("document.body.click()")
js("(()=>{window.dispatchEvent(new Event('keydown',{key:'Escape'}));})()")
time.sleep(2)
# look for visible close/back buttons in a drawer
close=js("""(() => {
  const b=[...document.querySelectorAll('button[aria-label],[role=button]')].filter(e=>e.offsetParent!==null);
  const c=b.find(e=>{const t=(e.getAttribute('aria-label')||'').toLowerCase();return /close|back|dismiss/i.test(t);});
  if(!c) return 'noClose';
  const rc=c.getBoundingClientRect();
  const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2});
  ['mousedown','mouseup','click'].forEach(ev=>c.dispatchEvent(ME(ev)));
  return 'ok '+(c.getAttribute('aria-label')||'')+' '+JSON.stringify([rc.x,rc.y]);
})()""")
print("close:",close); time.sleep(3)
menu_c=js("document.querySelectorAll('[role=menu]').length")
print("menus after dismiss:",menu_c)

# 2. open tools -> catalogue
WA_OPEN_TOOLS=("(() => {" "  const t=[...document.querySelectorAll('[aria-label=Tools],[title=Tools]')].filter(e=>e.offsetParent!==null)[0];"
 "  if(!t) return 'noTools'; const rc=t.getBoundingClientRect();"
 "  const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2});"
 "  ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev))); return 'ok';})()")
print("tools:",js(WA_OPEN_TOOLS)); time.sleep(4)
print("cat:",js("""(() => {const c=[...document.querySelectorAll('*')].filter(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='Catalogue'&&e.children.length===0)[0];
  if(!c) return 'noCat'; const t=c.closest('[role=button],[tabindex],li')||c.parentElement; const rc=t.getBoundingClientRect();
  const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2});
  ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev))); return 'ok';})()""")); time.sleep(4)
print("all:",js("""(() => {const c=[...document.querySelectorAll('*')].filter(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='All items'&&e.children.length===0)[0];
  if(!c) return 'noAll'; const t=c.closest('[role=button],[role=radio],[tabindex],li')||c.parentElement; const rc=t.getBoundingClientRect();
  const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2});
  ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev))); return 'ok';})()""")); time.sleep(4)
print("head:",(js("(document.body.innerText||'')") or "")[:200].replace("\n"," "))

# 3. sweep
ctr=js("""(() => {const sw=[...document.querySelectorAll('div')].filter(e=>e.offsetParent!==null&&e.scrollHeight>e.clientHeight+40&&e.clientWidth>400&&e.getBoundingClientRect().x<200)[0];
  if(!sw) return 'noContainer'; window.__sw=sw; return JSON.stringify({sh:sw.scrollHeight,ch:sw.clientHeight});})()""")
print("container:",ctr)
collected=set()
if not ctr.startswith("no"):
    info=json.loads(ctr); sh=info["sh"]; y=0; step=420
    while y<=sh+step:
        js("window.__sw.scrollTop="+str(y)); time.sleep(1.4)
        txt=js("""(() => {const out=[];[...document.querySelectorAll('*')].forEach(e=>{if(e.offsetParent===null||e.children.length) return;const t=(e.textContent||'').trim();if(!t)return;if(/gh(s|c|)$/i.test(t))out.push(t);});return out;})()""")
        if txt:
            for t in txt: collected.add(t)
        y+=step
    js("window.__sw.scrollTop=0")
print("harvested:",len(collected))
with open(r"C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package\_live_harvest_0512.txt","w",encoding="utf-8") as f:
    for t in sorted(collected): f.write(t+"\n")
for t in sorted(collected): print(" -",t)