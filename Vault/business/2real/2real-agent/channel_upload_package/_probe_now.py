import sys, json, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
print("CURRENT URL:", C.js('location.href'))
print("has file input:", C.js("!!document.querySelector('input[type=file]')"))
# check for create dialog
print("any dialog:", C.js("!!document.querySelector('[role=dialog]')"))
print("body text start:", (C.js('document.body.innerText') or '')[:200].replace('\n',' | '))
