import sys, os, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
C.goto_url('https://www.facebook.com/marketplace/create/item')
time.sleep(8)
print('URL:', C.js('location.href'))
print('ineligible:', C.js("\"ineligible\" in location.href"))
print('file_input:', C.js("document.querySelectorAll('input[type=file]').length"))
