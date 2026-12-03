import sys, json, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
tabs = C.list_tabs()
target = None
for t in tabs:
    if 'marketplace/ineligible' in t['url']:
        target = t['webSocketDebuggerUrl']; print('READ ineligible tab (NO navigation)'); break
if not target:
    print('ineligible tab gone — listing may have recovered'); 
    print([t['url'] for t in tabs if 'marketplace' in t['url']]); sys.exit(0)
from websocket import create_connection
conn = create_connection(target, timeout=40, suppress_origin=True)
def send(expr, to=20):
    conn.send(json.dumps({"id":1,"method":"Runtime.evaluate","params":{"expression":expr,"returnByValue":True,"timeout":to*1000}}))
    while True:
        m=json.loads(conn.recv())
        if m.get("id")==1:
            if m.get("error"): return "ERR"
            if m.get("result",{}).get("exceptionDetails"): return "EXC"
            return m.get("result",{}).get("value")
print("URL:", send("location.href"))
print("full body text:")
print(send("document.body.innerText"))
print("current identity:", send("(document.querySelectorAll('[role=banner] span')[0]||{}).innerText||''"))
print("c_user:", send("document.cookie.split(';').map(c=>c.trim()).filter(c=>c.startsWith('c_user=')||c.startsWith('xs='))"))
