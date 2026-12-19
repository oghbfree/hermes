import os,json,time
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
print('URL:',C.js('location.href')[:80])
r=C._send('Page.captureScreenshot',format='png')
open(r'C:\Users\User\AppData\Local\hermes\cache\scratch\create_state_18.png','wb').write(__import__('base64').b64decode(r['data']))
print('saved')
# also list all buttons again
print('btns:',C.js("(()=>[...document.querySelectorAll('div[role=button],button')].filter(e=>e.offsetParent!==null).map(e=>(e.textContent||'').trim()).filter(Boolean))()"))
