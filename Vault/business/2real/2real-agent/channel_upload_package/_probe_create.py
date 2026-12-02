"""Probe /marketplace/create/item: does the file input render? Check cookies for page-identity (i_user)."""
import sys, os, time, json
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C

C.goto_url('https://www.facebook.com/marketplace/create/item')
time.sleep(8)
url = C.js('location.href') or ''
has_file = C.js("!!document.querySelector('input[type=file]')")
cookie = C.js('document.cookie') or ''
print('URL:', url[:120])
print('HAS_FILE_INPUT:', has_file)
print('HAS_i_user:', 'i_user' in cookie)
print('HAS_c_user:', 'c_user' in cookie)
# ineligible check
body = (C.js('document.body.innerText') or '')[:300]
print('BODY_HINT:', body.replace('\n', ' | ')[:200])
