import json, urllib.request, websocket, time
tabs = json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
page_url = None
for t in tabs:
    if t['type'] == 'page' and ('marketplace/inbox' in (t.get('url') or '') or ('facebook' in (t.get('url') or '') and 'marketplace' in (t.get('url') or ''))):
        page_url = t.get('webSocketDebuggerUrl')
        if 'inbox' in (t.get('url') or ''):
            break
if not page_url:
    print('NO MARKETPLACE TAB'); raise SystemExit(0)
ws = websocket.create_connection(page_url, origin='http://127.0.0.1:9222', suppress_origin=True, timeout=25)
def send(mid, m, params=None):
    ws.send(json.dumps({'id': mid, 'method': m, 'params': params or {}}))
    while True:
        r = json.loads(ws.recv())
        if r.get('id') == mid: return r
send(1, 'Page.navigate', {'url': 'https://www.facebook.com/marketplace/inbox'})
time.sleep(12)
r = send(2, 'Runtime.evaluate', {'expression': 'document.body.innerText', 'returnByValue': True})
txt = r.get('result', {}).get('result', {}).get('value', '')
print('INBOX LEN:', len(txt))
lines = [l.strip() for l in txt.split('\n') if l.strip()]
# print lines that look like thread previews (name + short msgs)
print('--- first 60 lines ---')
for l in lines[:60]:
    print('|', l[:90])
ws.close()