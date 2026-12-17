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
time.sleep(12)
# Find the row for Ifeanyi and inspect ALL anchors/roles containing it
js = """(() => {
  const hits=[];
  [...document.querySelectorAll('a,div[role=row],div[role=link],div[role=button]')].forEach(e=>{
    if(e.offsetParent!==null && (e.innerText||'').includes('Ifeanyi') && (e.textContent||'').length<120){
      hits.push({tag:e.tagName, role:e.getAttribute('role'), href:(e.getAttribute('href')||'').slice(0,120), txt:(e.innerText||'').slice(0,60)});
    }
  });
  return JSON.stringify(hits.slice(0,8));
})()"""
r = send(2, 'Runtime.evaluate', {'expression': js, 'returnByValue': True})
print('HITS:', r.get('result', {}).get('result', {}).get('value'))
ws.close()