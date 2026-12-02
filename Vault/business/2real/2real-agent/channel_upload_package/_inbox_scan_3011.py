"""Scan FB Marketplace inbox: list thread rows with last message + time tokens."""
import sys, os, time, json
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C

# ensure an inbox tab exists
tabs = C.list_tabs()
inbox = [t for t in tabs if 'inbox' in (t.get('url') or '').lower()]
if not inbox:
    C.goto_url('https://www.facebook.com/marketplace/inbox')
    time.sleep(8)
    C._ws = inbox_ws if False else None
    tabs = C.list_tabs()
    inbox = [t for t in tabs if 'inbox' in (t.get('url') or '').lower()]
if inbox:
    # switch harness to the inbox tab's WS
    C._ws = inbox[0]['webSocketDebuggerUrl']; C._conn = None
    time.sleep(2)
    C._send('Page.navigate', url='https://www.facebook.com/marketplace/inbox')
    time.sleep(7)
    txt = C.js('document.body.innerText') or ''
    print('URL:', (C.js('location.href') or '')[:110])
    print('LEN:', len(txt))
    print(txt[:3500])
else:
    print('RESULT: NO_INBOX_TAB')
