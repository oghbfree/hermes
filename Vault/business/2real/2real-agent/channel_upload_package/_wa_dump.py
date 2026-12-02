import json, urllib.request, websocket
def tabs():
    with urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=10) as r:
        return json.load(r)
c=[t for t in tabs() if t.get("type")=="page" and t.get("url","").startswith("https://web.whatsapp.com")]
t=next((x for x in c if 'WhatsApp' in x.get('title','')),c[0])
w=websocket.create_connection(t["webSocketDebuggerUrl"].replace("localhost","127.0.0.1"), timeout=60, suppress_origin=True)
def js(e):
    w.send(json.dumps({'id':9,'method':'Runtime.evaluate','params':{'expression':e,'returnByValue':True}}))
    while True:
        m=json.loads(w.recv())
        if m.get('id')==9:
            r=m['result']['result']
            if 'value' in r: return r['value']
            if 'type' in r: return '<'+r['type']+'>'
            return repr(r)
r=js("JSON.stringify({iw:innerWidth,ih:innerHeight,body:(document.body.innerText||'').slice(0,500),buttons:document.querySelectorAll('[role=button]').length,icons:[...document.querySelectorAll('[data-icon]')].slice(0,25).map(e=>e.getAttribute('data-icon')),hasInstall:!!document.querySelector('[data-testid=install]')})")
print(r)
w.close()