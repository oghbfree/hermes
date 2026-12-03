import sys, json, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
# For each FB page tab, report the URL and logged-in identity (c_user cookie / homepage meta)
tabs = C.list_tabs()
for t in tabs:
    u = t['url']
    if 'facebook.com' in u:
        print('TAB:', u[:90])
# Connect to the ineligible tab explicitly and read who we are
ws = None
for t in tabs:
    if 'facebook.com' in t['url']:
        ws = t['webSocketDebuggerUrl']; print('using tab:', t['url'][:80]); break
from websocket import create_connection
conn = create_connection(ws, timeout=60, suppress_origin=True)
def send(expr):
    conn.send(json.dumps({"id":1,"method":"Runtime.evaluate","params":{"expression":expr,"returnByValue":True,"awaitPromise":False}}))
    while True:
        m=json.loads(conn.recv())
        if m.get("id")==1:
            if m.get("error"): return "ERR:"+str(m["error"])
            if m.get("result",{}).get("exceptionDetails"): return "EXC"
            return m.get("result",{}).get("value")
print("c_user cookie:", send("document.cookie.split(';').map(c=>c.trim()).find(c=>c.startsWith('c_user='))||'NONE'"))
print("logged in name:", send("(document.querySelector('[data-testid=current_profile_picture], [aria-label*=\"Your profile\"], .x1i10hfl span')||{}).innerText?.slice(0,40)||''"))
