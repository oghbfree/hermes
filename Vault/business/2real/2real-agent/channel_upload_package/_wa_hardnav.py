import json, time, urllib.request, websocket
def tabs():
    with urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=10) as r:
        return json.load(r)
c=[t for t in tabs() if t.get("type")=="page" and t.get("url","").startswith("https://web.whatsapp.com")]
t=next((x for x in c if 'WhatsApp' in x.get('title','')),c[0])
w=websocket.create_connection(t["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"), timeout=60, suppress_origin=True)
seq=[0]
def cmd(method, **params):
    seq[0]+=1
    w.send(json.dumps({"id":seq[0],"method":method,"params":params}))
    while True:
        m=json.loads(w.recv())
        if m.get("id")==seq[0]: return m
# 1) blank out the tab to tear down the stuck WA client
cmd("Page.navigate", url="about:blank")
time.sleep(4)
# 2) navigate back
cmd("Page.navigate", url="https://web.whatsapp.com/")
print("navigated; waiting for load")
w.close()