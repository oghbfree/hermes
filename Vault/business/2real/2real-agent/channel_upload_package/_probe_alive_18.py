import json,urllib.request,websocket,time
tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
print('tabs responding:',len(tabs))
t=[x for x in tabs if 'web.facebook.com' in x.get('url','') or 'facebook.com' in x.get('url','')]
print('fb tabs:',len(t))
# pick the /marketplace/ selling or homepage tab, not create (which may be hung)
tgt=[x for x in tabs if 'marketplace/you/selling' in x.get('url','')]
print('selling tab', bool(tgt))
sel=(tgt or [x for x in tabs if x.get('type')=='page' and 'facebook' in x.get('url','')])[-1]
print('connecting to', sel['url'][:70])
ws=websocket.create_connection(sel['webSocketDebuggerUrl'],timeout=45,suppress_origin=True)
ws.send(json.dumps({"id":1,"method":"Runtime.evaluate","params":{"expression":"document.readyState+' | '+location.host","returnByValue":True}}))
m=json.loads(ws.recv())
print('ALIVE:',m.get('result',{}).get('result',{}).get('value'))
ws.close()
