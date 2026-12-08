import sys, os, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
C.goto_url('https://www.facebook.com/')
time.sleep(8)
print('URL:', C.js('location.href'))
print('TITLE:', C.js('document.title'))
body=C.js("document.body?document.body.innerText.slice(0,400):'none'")
print('BODY:', body)
av=C.js("[...document.querySelectorAll('a')].map(a=>a.getAttribute('href')).filter(h=>h&&h.includes('facebook.com')).slice(0,15)")
print('LINKS:', av)
