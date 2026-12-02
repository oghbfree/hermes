import json, urllib.request, websocket
def tabs():
    with urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=10) as r:
        return json.load(r)
c=[t for t in tabs() if t.get("type")=="page" and t.get("url","").startswith("https://web.whatsapp.com")]
t=next((x for x in c if 'WhatsApp' in x.get('title','')),c[0])
w=websocket.create_connection(t["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"), timeout=60, suppress_origin=True)
def js(e):
    w.send(json.dumps({'id':5,'method':'Runtime.evaluate','params':{'expression':e,'returnByValue':True}}))
    while True:
        m=json.loads(w.recv())
        if m.get('id')==5:
            r=m['result']['result']
            if r.get('type')=='object' and 'description' in r: return r['description']
            return r.get('value')
r=js("JSON.stringify({ready:document.readyState, appKids:document.querySelector('#app')?document.querySelector('#app').children.length:-1, htmlkids:document.documentElement.children.length, cls:document.body?document.body.className:'nobody'})")
print(r)
w.close()