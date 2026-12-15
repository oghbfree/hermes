import sys, time, json
sys.path.insert(0, r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package')
import cdp_harness as C
C.connect('facebook.com/marketplace/inbox')
C.goto_url('https://www.facebook.com/marketplace/inbox')
time.sleep(10)
print('URL:', C.js('location.href'))
body = C.js('document.body.innerText') or ''
print('BODY LEN:', len(body))
print('==== FULL BODY (first 9000) ====')
print(body[:9000])