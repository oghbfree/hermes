import json, urllib.request, websocket, time
tabs = json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
page_url = None
for t in tabs:
    if t['type'] == 'page' and '/marketplace/you/selling' in (t.get('url') or ''):
        page_url = t.get('webSocketDebuggerUrl'); break
if not page_url:
    print('NO SELLING TAB'); raise SystemExit(0)
ws = websocket.create_connection(page_url, origin='http://127.0.0.1:9222', suppress_origin=True, timeout=25)
def send(mid, m, params=None):
    ws.send(json.dumps({'id': mid, 'method': m, 'params': params or {}}))
    while True:
        r = json.loads(ws.recv())
        if r.get('id') == mid: return r
r = send(1, 'Runtime.evaluate', {'expression': 'document.body.innerText', 'returnByValue': True})
txt = r.get('result', {}).get('result', {}).get('value', '')
print('=== URL ===', tabs[0].get('url') if tabs else '')
print('=== LEN', len(txt))
print(txt[:800])
ws.close()