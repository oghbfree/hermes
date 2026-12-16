import json, urllib.request, websocket
targets = json.load(urllib.request.urlopen("http://127.0.0.1:9222/json"))
page = None
for t in targets:
    if t['type']=='page' and 'facebook.com' in (t.get('url') or ''):
        page=t; break
ws = websocket.create_connection(page['webSocketDebuggerUrl'], origin='http://127.0.0.1:9222', suppress_origin=True, timeout=20)
def send(mid, m, params=None):
    ws.send(json.dumps({"id":mid,"method":m,"params":params or {}}))
    while True:
        r=json.loads(ws.recv())
        if r.get('id')==mid: return r
r = send(1,"Network.deleteCookies", {"name":"i_user","domain":".facebook.com"})
print("deleted i_user:", r.get('result'))
# re-check
send(2,"Network.enable")
cr = send(3,"Network.getAllCookies")
cookies = cr.get('result',{}).get('cookies',[])
names=[c['name'] for c in cookies if 'facebook' in c.get('domain','')]
print("after: c_user=", 'c_user' in names, "i_user=", 'i_user' in names)
ws.close()
