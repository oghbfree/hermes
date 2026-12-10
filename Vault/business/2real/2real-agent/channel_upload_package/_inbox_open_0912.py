import os, sys, json, time
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0,pkg)
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
# try message/threads direct routes
for u in ['https://www.facebook.com/messages/t/','https://www.facebook.com/marketplace/inbox','https://m.facebook.com/marketplace/inbox']:
    try:
        C.goto_url(u); time.sleep(5)
        t=C.js('document.body.innerText') or ''
        print('TRY',u,'->',C.js('location.href'),'len',len(t))
        if 'inbox' in (C.js('location.href') or '').lower() or 'messages' in (C.js('location.href') or '').lower():
            print(t[:300].replace(chr(10),' | '))
            break
    except Exception as e:
        print('try err',u,repr(e))
