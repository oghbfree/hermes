import json,urllib.request,websocket,time
tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
tgt=[x for x in tabs if 'web.facebook.com' in x.get('url','') and x.get('type')=='page']
print('page fb tabs',len(tgt))
sel=tgt[-1]
print('trying',sel['url'][:60])
ws=websocket.create_connection(sel['webSocketDebuggerUrl'],timeout=90,suppress_origin=True)
t0=time.time()
ws.send(json.dumps({"id":1,"method":"Runtime.evaluate","params":{"expression":"String(location.href)","returnByValue":True}}))
try:
    m=json.loads(ws.recv())
    print('REPLY after %.1fs:'%(time.time()-t0), m.get('result',{}).get('result',{}).get('value'))
except Exception as e:
    print('NO REPLY',repr(e))
ws.close()
