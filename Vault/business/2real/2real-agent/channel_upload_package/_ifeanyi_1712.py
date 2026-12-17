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
# click the Ifeanyi row (txn list) - find by text and click
js = """(() => {
  const rows=[...document.querySelectorAll('div[role=row], a[role=link], [role=button]')].filter(e=>e.offsetParent!==null);
  const r=rows.find(e=>(e.innerText||'').includes('Ifeanyi'));
  if(!r) return 'no row';
  r.click(); return 'clicked: '+r.innerText.slice(0,50);
})()"""
r = send(1, 'Runtime.evaluate', {'expression': js, 'returnByValue': True})
print('ROW:', r.get('result', {}).get('result', {}).get('value'))
time.sleep(8)
r2 = send(2, 'Runtime.evaluate', {'expression': 'document.body.innerText', 'returnByValue': True})
txt = r2.get('result', {}).get('result', {}).get('value', '')
print('=== THREAD LEN', len(txt))
# find the conversation content
lines = [l.strip() for l in txt.split('\n') if l.strip()]
for l in lines:
    if any(k in l for k in ['Ifeanyi','Conversation details','Message sent','Laptop','GHS','sold','available','SOLD']):
        print('|', l[:100])
ws.close()