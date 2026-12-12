import json, urllib.request, websocket

def list_tabs():
    with urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=8) as r:
        return json.load(r)

tabs = [t for t in list_tabs() if t.get("type")=="page"]
fb = [t for t in tabs if "facebook.com" in t.get("url","")]
print("FB tabs:", len(fb))
tgt = fb[0] if fb else None
if not tgt:
    print("NO_FB_TAB"); raise SystemExit(0)
ws = websocket.create_connection(tgt["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"), timeout=30, suppress_origin=True)
seq=[0]
def send(method, **params):
    seq[0]+=1
    ws.send(json.dumps({"id":seq[0],"method":method,"params":params}))
    while True:
        m=json.loads(ws.recv())
        if m.get("id")==seq[0]: return m
send("Network.enable")
r = send("Network.getAllCookies")
cookies = r.get("result",{}).get("cookies",[])
names = sorted(set(c.get("name") for c in cookies if 'facebook.com' in (c.get("domain","")) and c.get("name") in ("c_user","xs","i_user","datr","wd")))
print("FB auth cookies:", names)
