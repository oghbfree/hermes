import os,json,base64,time
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
ws=C.connect('/marketplace/create/item')
time.sleep(2)
r=C._send('Page.captureScreenshot',format='png',fromSurface=True)
open(r'C:\Users\User\AppData\Local\hermes\cache\scratch\create_18.png','wb').write(base64.b64decode(r['data']))
print('ok',len(r.get('data','')))
