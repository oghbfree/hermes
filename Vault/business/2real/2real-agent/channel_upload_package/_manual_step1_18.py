import os,json,time,base64
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
C.goto_url('https://www.facebook.com/marketplace/create/item')
time.sleep(7)
# upload via CDP setFileInputFiles (robust)
f=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package\photos\16546379.jpg'
try:
    fn=f.replace('\','/')
    line=f"__import__('os').path.realpath(r'{fn}')"
    r=C.send('DOM.getDocument')
    # find file input nodeId
    nr=C.js("(()=>{const fi=[...document.querySelectorAll('input[type=file]')].filter(f=>f.offsetParent!==null);return fi.length?JSON.stringify({n:fi.length,idx:[...document.querySelectorAll('input[type=file]')].indexOf(fi[0])}):'none'})()")
    print('file inputs:',nr)
except Exception as e:
    print('ERR',repr(e))
