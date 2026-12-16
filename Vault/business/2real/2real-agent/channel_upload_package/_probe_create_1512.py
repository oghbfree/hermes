import json, urllib.request, websocket, time
targets = json.load(urllib.request.urlopen("http://127.0.0.1:9222/json"))
page = None
for t in targets:
    if t['type']=='page' and 'facebook.com' in (t.get('url') or ''):
        page=t; break
ws = websocket.create_connection(page['webSocketDebuggerUrl'], origin='http://127.0.0.1:9222', suppress_origin=True, timeout=30)
def send(mid, m, params=None):
    ws.send(json.dumps({"id":mid,"method":m,"params":params or {}}))
    while True:
        r=json.loads(ws.recv())
        if r.get('id')==mid: return r
send(1,"Network.enable"); send(2,"Runtime.enable"); send(3,"Page.enable")
send(4,"Page.navigate", {"url":"https://www.facebook.com/marketplace/create/item"})
time.sleep(6)
r = send(5,"Runtime.evaluate", {"expression":"(()=>{var inp=document.querySelector('input[type=file]'); var url=location.href; return JSON.stringify({url:url, hasFileInput:!!inp, ineligible:url.includes('ineligible')});})()","returnByValue":True})
print(r['result']['result'].get('value'))
ws.close()
