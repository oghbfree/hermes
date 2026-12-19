import os,json,base64,time,urllib.request,websocket
tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
t=[x for x in tabs if 'marketplace/inbox' in x.get('url','')][-1]
ws=websocket.create_connection(t['webSocketDebuggerUrl'],timeout=20,suppress_origin=True)
cnt=0
def send(m,**p):
    global cnt; cnt+=1; ws.send(json.dumps({"id":cnt,"method":m,"params":p}))
    while True:
        m2=json.loads(ws.recv())
        if m2.get("id")==cnt: return m2
r=send('Runtime.evaluate',expression='document.body.innerText.slice(0,500)',returnByValue=True)
print('INBOX BODY:',r.get('result',{}).get('result',{}).get('value'))
ws.close()
