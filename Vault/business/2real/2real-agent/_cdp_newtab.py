#!/usr/bin/env python3
"""Open a FRESH tab on the business browser and read Jiji lead buckets from it."""
import sys, os, json, time, urllib.request
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
ROOT = 'http://127.0.0.1:9222'
from websocket import create_connection

def new_tab(url):
    req = urllib.request.Request(ROOT + '/json/new?' + urllib.parse.quote(url, safe=':/?=&'), method='PUT')
    return json.loads(urllib.request.urlopen(req, timeout=20).read())

class Tab:
    def __init__(self, ws_url):
        self.ws = create_connection(ws_url, timeout=30, suppress_origin=True)
        self.i = 0
    def js(self, expr, await_promise=True, timeout=30):
        self.i += 1
        mid = self.i
        self.ws.send(json.dumps({"id": mid, "method": "Runtime.evaluate",
                                 "params": {"expression": expr, "returnByValue": True,
                                            "awaitPromise": await_promise}}))
        while True:
            m = json.loads(self.ws.recv())
            if m.get("id") == mid:
                if "error" in m:
                    raise RuntimeError(m["error"])
                return m.get("result", {}).get("result", {}).get("value")

import urllib.parse
info = new_tab('https://jiji.com.gh/profile/my-clients')
print("new tab:", info.get('id'), info.get('url'))
time.sleep(6)
t = Tab(info['webSocketDebuggerUrl'])
print("href:", t.js("location.href"))
print("title:", t.js("document.title"))
for i in range(5):
    if "Just a moment" not in (t.js("document.title") or ""):
        break
    time.sleep(5)
print("title after wait:", t.js("document.title"))
print("body:", str(t.js("document.body.innerText.slice(0,300)"))[:300])

res = t.js("""(async()=>{
  const out={};
  for(const [k,ty] of [['contact_views',56],['saved_ads',67],['callbacks',58]]){
    try{
      const r=await fetch('https://jiji.com.gh/api_web/v1/potential-clients?type='+ty,{credentials:'include'});
      const txt=await r.text();
      let j=null; try{j=JSON.parse(txt);}catch(e){}
      out[k]={status:r.status, n: j&&j.result&&j.result.leads?j.result.leads.length:0,
              total: j&&j.result?(j.result.total??j.result.count??null):null,
              raw: j?null:txt.slice(0,100)};
    }catch(e){ out[k]={err:String(e).slice(0,80)}; }
  }
  return JSON.stringify(out);
})()""")
print("BUCKETS:", res)
