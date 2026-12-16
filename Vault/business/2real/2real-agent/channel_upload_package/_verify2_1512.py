import json, urllib.request, websocket, time
targets = json.load(urllib.request.urlopen("http://127.0.0.1:9222/json"))
page=None
for t in targets:
    if t['type']=='page' and 'facebook.com' in (t.get('url') or ''):
        page=t; break
ws = websocket.create_connection(page['webSocketDebuggerUrl'], origin='http://127.0.0.1:9222', suppress_origin=True, timeout=40)
def send(mid,m,params=None):
    ws.send(json.dumps({"id":mid,"method":m,"params":params or {}}))
    while True:
        r=json.loads(ws.recv())
        if r.get('id')==mid: return r
send(1,"Network.enable");send(2,"Runtime.enable");send(3,"Page.enable")
send(4,"Page.navigate",{"url":"https://www.facebook.com/marketplace/you/selling"})
time.sleep(12)
# scroll to load more
send(5,"Runtime.evaluate",{"expression":"for(let i=0;i<40;i++){window.scrollBy(0,2000);}"})
time.sleep(5)
r=send(6,"Runtime.evaluate",{"expression":"document.body.innerText","returnByValue":True})
txt=r['result']['result'].get('value','')
print("len", len(txt))
print("URL now:", send(7,"Runtime.evaluate",{"expression":"location.href","returnByValue":True})['result']['result'].get('value'))
for kw in ["Diablo","Reciprocat","Riveter","STANLEY Heavy"]:
    print(kw,"->",kw in txt)
ws.close()
