import sys, os, time, json
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
C.goto_url('https://www.facebook.com/marketplace/you/inbox')
time.sleep(7)
print('URL:', C.js('location.href'))
body=C.js("document.body?document.body.innerText.slice(0,500):'none'")
print('BODY:', body)
