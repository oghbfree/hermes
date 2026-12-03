import sys, json, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
tabs = C.list_tabs()
# Target the professional_dashboard tab (personal profile context)
ws = None
for t in tabs:
    if 'professional_dashboard' in t['url']:
        ws = t['webSocketDebuggerUrl']; print('USING personal-context tab: professional_dashboard'); break
if not ws:
    print('no professional_dashboard tab'); sys.exit(0)
from websocket import create_connection
conn = create_connection(ws, timeout=90, suppress_origin=True)
def send(expr, ap=False, to=60):
    conn.send(json.dumps({"id":1,"method":"Runtime.evaluate","params":{"expression":expr,"returnByValue":True,"awaitPromise":ap,"timeout":to*1000}}))
    while True:
        m=json.loads(conn.recv())
        if m.get("id")==1:
            if m.get("error"): return "ERR"
            if m.get("result",{}).get("exceptionDetails"): return "EXC"
            return m.get("result",{}).get("value")
print("c_user:", send("document.cookie.split(';').map(c=>c.trim()).find(c=>c.startsWith('c_user='))||'NONE'"))
print("navigating to create/item...")
send("window.location.href='https://www.facebook.com/marketplace/create/item'")
time.sleep(9)
print("URL now:", send("location.href"))
print("has file input:", send("!!document.querySelector('input[type=file]')"))
print("any dialog:", send("!!document.querySelector('[role=dialog]')"))
bt=(send("document.body.innerText") or "")[:250].replace('\n',' | ')
print("body:", bt)
# current user name probe
send("document.cookie")  # noop
cookies=send("document.cookie")
print("has c_user?", 'c_user' in (cookies or ''))
