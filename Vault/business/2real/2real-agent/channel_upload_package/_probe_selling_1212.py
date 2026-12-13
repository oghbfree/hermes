import sys, os, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C

# 1) Scan the selling page for the failed b2 item title (killed-batch verification)
C.goto_url('https://www.facebook.com/marketplace/you/selling')
time.sleep(10)
body = C.js('document.body.innerText') or ''
print('SELLING page len:', len(body))
norm = body.lower()
print('has Control-Lock title:', 'control-lock' in norm)
print('has ControlLock (no hyphen):', 'controllock' in norm)
print('has Tape Measure:', 'tape measure' in norm or 'tape measure' in norm.replace('\u00a0',' '))
# count occurrences of Stanley 8m tape phrases
import re
for pat in ['control-lock', 'control lock', 'controllock', 'stht37236', '8m tape', '8 m tape']:
    print(f'  {pat!r}: {len(re.findall(pat, norm))}')

# 2) Create form renders a file input?
C.goto_url('https://www.facebook.com/marketplace/create/item')
time.sleep(10)
print('URL:', C.js('location.href'))
print('ineligible:', C.js('"ineligible" in location.href'))
print('file_input count:', C.js("document.querySelectorAll('input[type=file]').length"))
