import json, urllib.request, websocket, time
tabs = json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
page_url = None
for t in tabs:
    if t['type'] == 'page' and 'marketplace/inbox' in (t.get('url') or ''):
        page_url = t.get('webSocketDebuggerUrl'); break
if not page_url:
    print('NO INBOX TAB'); raise SystemExit(0)
ws = websocket.create_connection(page_url, origin='http://127.0.0.1:9222', suppress_origin=True, timeout=25)
def send(mid, m, params=None):
    ws.send(json.dumps({'id': mid, 'method': m, 'params': params or {}}))
    while True:
        r = json.loads(ws.recv())
        if r.get('id') == mid: return r
send(1, 'Page.navigate', {'url': 'https://www.facebook.com/marketplace/inbox'})
time.sleep(13)
# Click the Ifeanyi row via DOM click
clickjs = """(() => {
  const rows=[...document.querySelectorAll('div[role=button]')].filter(e=>e.offsetParent!==null);
  const r=rows.find(e=>(e.innerText||'').includes('Ifeanyi'));
  if(!r) return 'no row';
  ['pointerdown','mousedown','mouseup','click'].forEach(t=>r.dispatchEvent(new MouseEvent(t,{bubbles:true,cancelable:true,view:window})));
  return 'clicked';
})()"""
r = send(2, 'Runtime.evaluate', {'expression': clickjs, 'returnByValue': True})
print('CLICK:', r.get('result', {}).get('result', {}).get('value'))
time.sleep(9)
r2 = send(3, 'Runtime.evaluate', {'expression': 'document.body.innerText', 'returnByValue': True})
txt = r2.get('result', {}).get('result', {}).get('value', '')
print('=== LEN', len(txt))
lines = [l.strip() for l in txt.split('\n') if l.strip()]
print('--- relevant lines ---')
for l in lines:
    if any(k in l.lower() for k in ['ifeanyi','message sent','conversation','also available','interested','pickup','price','ghs','is it','still available']):
        print('|', l[:110])
ws.close()