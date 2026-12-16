import sys, os, time, json
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C

# find inbox tab; navigate it fresh
tabs = C.get_tabs() if hasattr(C, 'get_tabs') else None
print('tabs via harness:', type(tabs))
url = 'https://www.facebook.com/marketplace/inbox'
try:
    C.goto_url(url)
    time.sleep(1)
    C.wait_for_load()
    time.sleep(10)  # rows need ~9-12s to render
    txt = C.js('document.body.innerText')
    open(r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package\_inbox_dump_1512.txt', 'w', encoding='utf-8').write(txt or '')
    print('chars:', len(txt or ''))
    print((txt or '')[:2500])
except Exception as e:
    import traceback; traceback.print_exc()
