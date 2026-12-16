import json, urllib.request, websocket, threading, time
targets = json.load(urllib.request.urlopen("http://127.0.0.1:9222/json"))
page = None
for t in targets:
    if t['type']=='page' and 'facebook.com' in (t.get('url') or ''):
        page=t; break
if not page:
    print("NO_FACEBOOK_PAGE"); raise SystemExit
ws = websocket.create_connection(page['webSocketDebuggerUrl'], origin='http://127.0.0.1:9222', suppress_origin=True, timeout=20)
def send(mid, m, params=None):
    ws.send(json.dumps({"id":mid,"method":m,"params":params or {}}))
    while True:
        r=json.loads(ws.recv())
        if r.get('id')==mid: return r
send(1,"Network.enable")
cookies_result = send(2,"Network.getAllCookies")
cookies = [c for c in cookies_result.get('result',{}).get('cookies',[]) if 'facebook' in c.get('domain','')]
names = [c['name'] for c in cookies]
c_user = 'c_user' in names
i_user = 'i_user' in names
xs = 'xs' in names
print(f"c_user={c_user} i_user={i_user} xs={xs}")
print("cookie name sample:", [n for n in names if n in ('c_user','i_user','xs','sb')])
ws.close()
