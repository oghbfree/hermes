import json, urllib.request, websocket, time
targets = json.load(urllib.request.urlopen("http://127.0.0.1:9222/json"))
page=None
for t in targets:
    if t['type']=='page' and 'facebook.com' in (t.get('url') or ''):
        page=t; break
ws = websocket.create_connection(page['webSocketDebuggerUrl'], origin='http://127.0.0.1:9222', suppress_origin=True, timeout=45)
def send(mid,m,params=None):
    ws.send(json.dumps({"id":mid,"method":m,"params":params or {}}))
    while True:
        r=json.loads(ws.recv())
        if r.get('id')==mid: return r
send(1,"Network.enable");send(2,"Runtime.enable")
# get inbox rows and their hrefs
r=send(3,"Runtime.evaluate",{"expression":"""(()=>{var rows=[...document.querySelectorAll('a[href*=marketplace]')]; return rows.map(a=>a.innerText.trim().slice(0,60)+' | '+a.href).filter(x=>x.length>70).slice(0,20).join('\n');})()""","returnByValue":True})
print("ROWS:\n", r['result']['result'].get('value'))
ws.close()
