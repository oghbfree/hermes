import json, os, sys, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C
try:
    C.goto_url('https://www.facebook.com/marketplace/inbox')
except Exception as e:
    print('nav err', repr(e))
time.sleep(12)
try:
    txt = C.js('document.body.innerText')
except Exception as e:
    print('read err', repr(e)); txt = ''
print('INBOX_TEXT_LEN:', len(txt) if txt else 0)
if txt:
    # extract thread-like rows: lines that look like conversation previews
    lines = [l.strip() for l in txt.split('\n') if l.strip()]
    # print last ~80 lines which usually hold thread rows + times
    for l in lines[-90:]:
        print('|', l[:150])