import json, time, urllib.request, websocket
def tabs():
    with urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=10) as r:
        return json.load(r)
cands=[t for t in tabs() if t.get("type")=="page" and t.get("url","").startswith("https://web.whatsapp.com")]
tab=next((t for t in cands if "WhatsApp" in t.get("title","")), cands[0])
WS=websocket.create_connection(tab["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"), timeout=90, suppress_origin=True)
WS.send(json.dumps({"id":1,"method":"Page.reload","params":{"ignoreCache":True}}))
time.sleep(2); WS.close()
print("reloaded", tab["title"])