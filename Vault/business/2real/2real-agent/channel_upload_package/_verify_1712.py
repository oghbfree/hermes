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
send(1, 'Page.navigate', {'url': 'https://www.facebook.com/marketplace/you/selling'})
time.sleep(10)
for _ in range(10):
    send(0, 'Runtime.evaluate', {'expression': 'window.scrollBy(0,1400)', 'returnByValue': True})
    time.sleep(2)
r = send(2, 'Runtime.evaluate', {'expression': 'document.body.innerText', 'returnByValue': True})
txt = r.get('result', {}).get('result', {}).get('value', '')
low = txt.lower()
print('len:', len(txt))
print('cricket present:', 'cricket' in low)
print('chain present:', 'security chain' in low)
# count listing-ish cards: find active/expired
print('expired count:', low.count('expired'))
print('renew count:', low.count('renew'))
lines = [l.strip() for l in txt.split('\n') if l.strip()]
print('total non-empty lines:', len(lines))
ws.close()