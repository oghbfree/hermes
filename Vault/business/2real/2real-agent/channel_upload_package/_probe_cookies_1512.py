import json, urllib.request, websocket
tabs = json.load(urllib.request.urlopen("http://127.0.0.1:9222/json"))
page = None
for t in tabs:
    if t['type']=='page' and ('facebook.com' in (t.get('url') or '') or 'web.facebook.com' in (t.get('url') or '')):
        if 'ineligible' not in t.get('url',''):
            page=t
            break
if not page:
    print("NO FB TAB"); raise SystemExit(0)
ws = websocket.create_connection(page['webSocketDebuggerUrl'], origin='http://127.0.0.1:9222', suppress_origin=True, timeout=20)
def send(mid, m, params=None):
    ws.send(json.dumps({"id":mid,"method":m,"params":params or {}}))
    while True:
        r=json.loads(ws.recv())
        if r.get('id')==mid: return r
send(1,"Network.enable")
cr = send(2,"Network.getAllCookies")
cookies = cr.get('result',{}).get('cookies',[])
fbc = [c['name'] for c in cookies if 'facebook.com' in (c.get('domain') or '')]
print("has c_user:", 'c_user' in fbc)
print("has xs:", 'xs' in fbc)
print("has i_user:", 'i_user' in fbc)
print("has c_user_val:", any(c['name']=='c_user' and c.get('value') for c in cookies))
ws.close()
