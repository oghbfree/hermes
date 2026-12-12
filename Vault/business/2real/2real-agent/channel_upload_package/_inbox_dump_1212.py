import json, urllib.request, websocket, time

def list_tabs():
    with urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=8) as r:
        return json.load(r)

tabs = [t for t in list_tabs() if t.get("type")=="page"]
inbox = [t for t in tabs if "marketplace/inbox" in t.get("url","")]
if not inbox:
    print("NO_INBOX_TAB; fb tabs:", [t.get("url","")[:60] for t in tabs if "facebook" in t.get("url","")])
    raise SystemExit(0)
tgt = inbox[0]
ws = websocket.create_connection(tgt["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"), timeout=60, suppress_origin=True)
seq=[0]
def send(method, **params):
    seq[0]+=1
    ws.send(json.dumps({"id":seq[0],"method":method,"params":params}))
    while True:
        m=json.loads(ws.recv())
        if m.get("id")==seq[0]: return m
def js(expr):
    r=send("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
    res=r.get("result",{})
    if "exceptionDetails" in res:
        return "EXC:"+json.dumps(res["exceptionDetails"].get("exception",{}).get("description",""))[:150]
    return res.get("result",{}).get("value")

# navigate to marketplace inbox root (reload to drop stale)
send("Page.navigate", url="https://www.facebook.com/marketplace/inbox")
time.sleep(12)
txt = js("document.body.innerText") or ""
print("PAGE LEN:", len(txt))
print(txt[:4500])
