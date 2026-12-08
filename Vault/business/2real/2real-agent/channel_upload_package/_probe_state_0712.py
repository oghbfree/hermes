import sys, os, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
print('URL:', C.js('location.href'))
time.sleep(2)
print('TITLE:', C.js('document.title'))
fb=C.js("location.href.includes('facebook.com')")
print('is_fb:', fb)
print('logged_in_el:', C.js("!!document.querySelector('a[aria-label=\"Profile\"]') or !!document.querySelector('img[aria-label*=\"profile\"]')") if fb else 'skip')
print('any_file_input:', C.js("!!document.querySelector('input[type=file]')"))
print('file_input_count:', C.js("document.querySelectorAll('input[type=file]').length"))
