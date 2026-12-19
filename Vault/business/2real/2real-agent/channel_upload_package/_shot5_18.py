import os,json,base64,time,urllib.request,websocket
tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
t=[x for x in tabs if 'create/item' in x.get('url','')][-1]
ws=websocket.create_connection(t['webSocketDebuggerUrl'],timeout=20,suppress_origin=True)
cnt=0
def send(m,**p):
    global cnt; cnt+=1; ws.send(json.dumps({"id":cnt,"method":m,"params":p}))
    while True:
        m2=json.loads(ws.recv())
        if m2.get("id")==cnt: return m2
# reload fresh
send('Page.reload',ignoreCache=True,bypassCache=True)
time.sleep(9)
r=send('Page.captureScreenshot',format='png',fromSurface=True)
data=r.get('result',{}).get('data','')
open(r'C:\Users\User\AppData\Local\hermes\cache\scratch\create_18.png','wb').write(base64.b64decode(data))
print('shot bytes',len(base64.b64decode(data)))
h=send('Runtime.evaluate',expression='document.body.innerText.length',returnByValue=True)
print('bodylen',h.get('result',{}).get('result',{}).get('value'))
ws.close()
