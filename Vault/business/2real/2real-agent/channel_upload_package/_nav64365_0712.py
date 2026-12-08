import sys, os, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
try:
    C.goto_url('https://www.facebook.com/')
    time.sleep(8)
    print('URL:', C.js('location.href'))
    body=C.js("document.body?document.body.innerText.slice(0,300):'none'")
    print('BODY:', body)
except Exception as e:
    print('EXC:', repr(e))
