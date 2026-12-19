import os,json,time,base64
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
# force connect to create tab
tabs=[t for t in C.list_tabs() if 'create/item' in t.get('url','')]
print('create tab found', bool(tabs))
if tabs:
    C.connect(substr='/marketplace/create/item', exclude_substr=None)
    time.sleep(3)
    print('url', C.js('location.href'))
    r=C._send('Page.captureScreenshot',format='png',fromSurface=True)
    open(r'C:\Users\User\AppData\Local\hermes\cache\scratch\create_18.png','wb').write(base64.b64decode(r['data']))
    print('shot saved')
