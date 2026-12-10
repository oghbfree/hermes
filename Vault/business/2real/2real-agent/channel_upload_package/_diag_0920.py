import os, sys, json, time
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0,pkg)
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
C.goto_url('https://www.facebook.com/marketplace/create/item')
time.sleep(7)
print('URL:', C.js('location.href'))
t = C.js('document.body.innerText') or ''
print('len', len(t))
print('has file input:', C.js("!!document.querySelector('input[type=file]')"))
print('title:', C.js('document.title'))
print('SNIP:', t[:400].replace(chr(10),' | '))
