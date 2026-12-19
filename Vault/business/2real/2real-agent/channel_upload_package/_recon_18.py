import os,json,urllib.request
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
print('tabs:')
for t in tabs:
    if 'marketplace' in t.get('url',''): print(' ',t['url'][:75])
