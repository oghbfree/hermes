import json, urllib.request, websocket, base64
def tabs():
    with urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=10) as r:
        return json.load(r)
c=[t for t in tabs() if t.get("type")=="page" and t.get("url","").startswith("https://web.whatsapp.com")]
t=next((x for x in c if 'WhatsApp' in x.get('title','')),c[0])
w=websocket.create_connection(t["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"), timeout=60, suppress_origin=True)
w.send(json.dumps({'id':1,'method':'Page.captureScreenshot','params':{'format':'png','fromSurface':True}}))
res=None
while True:
    m=json.loads(w.recv())
    if m.get('id')==1: res=m; break
data=res['result']['data']
open(r"C:/Users/User/.hermes/workspace/Vault/business/2real/2real-agent/channel_upload_package/_wa_state_20261129.png","wb").write(base64.b64decode(data))
print("shot saved", len(data))
w.close()