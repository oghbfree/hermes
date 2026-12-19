#!/usr/bin/env python3
"""Open a jiji tab, force it to the foreground, poll until Cloudflare clears,
then immediately read the three lead buckets."""
import sys, os, json, time, urllib.request, urllib.parse
ROOT = 'http://127.0.0.1:9222'
from websocket import create_connection

def new_tab(url):
    req = urllib.request.Request(ROOT + '/json/new?' + urllib.parse.quote(url, safe=':/?=&'), method='PUT')
    return json.loads(urllib.request.urlopen(req, timeout=20).read())

class Tab:
    def __init__(self, ws_url):
        self.ws = create_connection(ws_url, timeout=25, suppress_origin=True); self.i = 0
    def send(self, method, **params):
        self.i += 1; mid = self.i
        self.ws.send(json.dumps({"id": mid, "method": method, "params": params}))
        while True:
            try:
                m = json.loads(self.ws.recv())
            except Exception as e:
                return {"__err__": str(e)[:60]}
            if m.get("id") == mid:
                if "error" in m: return {"__err__": m["error"]}
                return m.get("result", {})
    def js(self, expr):
        r = self.send("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
        return r.get("result", {}).get("value")

info = new_tab('https://jiji.com.gh/profile/my-clients')
t = Tab(info['webSocketDebuggerUrl'])
t.send("Page.bringToFront")
print("tab:", info['id'])

for i in range(18):  # up to ~90s
    time.sleep(5)
    title = t.js("document.title")
    print(f"  [{i*5:>2}s] {title}")
    if title and "Just a moment" not in title:
        print("CLEARED")
        break
else:
    print("STILL BLOCKED after 90s")
    sys.exit(2)

res = t.js("""(async()=>{
  const out={};
  for(const [k,ty] of [['contact_views',56],['saved_ads',67],['callbacks',58]]){
    try{
      const r=await fetch('https://jiji.com.gh/api_web/v1/potential-clients?type='+ty,{credentials:'include'});
      const txt=await r.text();
      let j=null; try{j=JSON.parse(txt);}catch(e){}
      out[k]={status:r.status, n:(j&&j.result&&j.result.leads||[]).length,
              total: j&&j.result?(j.result.total??j.result.count??null):null};
    }catch(e){ out[k]={err:String(e).slice(0,80)}; }
  }
  return JSON.stringify(out);
})()""")
print("BUCKETS:", res)
