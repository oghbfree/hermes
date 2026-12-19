import json,urllib.request,websocket,base64,time
tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
t=[x for x in tabs if 'create/item' in x.get('url','')][-1]
ws=websocket.create_connection(t['webSocketDebuggerUrl'],timeout=30,suppress_origin=True)
def send(m,**p):
    ws.send(json.dumps({"id":1,"method":m,"params":p}))
    while True:
        m2=json.loads(ws.recv())
        if m2.get("id")==1: return m2
send('Page.captureScreenshot',format='png',fromSurface=True)
m=send('Runtime.evaluate',expression='location.href',returnByValue=True)
r=ws.recv() # second reply
data=m.get('result',{}).get('result',{}).get('value')
for i in range(3):
    m=json.loads(ws.recv())
    if 'result' in m and 'data' in str(m.get('result',{}))! : pass
ws.close()
# search the png in the earlier screenshot data
print('href',data)
