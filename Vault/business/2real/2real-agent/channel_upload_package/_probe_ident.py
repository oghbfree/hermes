import os, sys, json, time
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0,pkg)
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
time.sleep(2)
# page text around header/profile
txt = C.js("document.body.innerText") or ''
# find Herbert-blankson
i = txt.lower().find('herbert')
print('herbert idx:', i)
if i>=0: print('CTX:', txt[max(0,i-80):i+80].replace(chr(10),' | '))
# selling page counts
for kw in ['Active','Expired','Inactive','Paused','Unsold','Sold']:
    c = txt.count(kw)
    print(kw, c)
print('len body:', len(txt))
