import os,json,time
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
C.goto_url('https://www.facebook.com/marketplace/create/item')
time.sleep(7)
# DOM nodeId for first visible file input
r=C._send('DOM.getDocument',depth=1)
doc=r['root']['nodeId']
# find file inputs via querySelector
r2=C._send('DOM.querySelectorAll',nodeId=doc,selector='input[type=file]')
nodeids=r2.get('nodeIds',[])
print('file input nodeIds:',nodeids)
