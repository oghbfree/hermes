import json, urllib.request, subprocess
tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
fb=[t for t in tabs if 'facebook' in t.get('url','')]
t=fb[-1]
ws=t['webSocketDebuggerUrl']
code='''(function(){var c=document.cookie; var has=function(n){return c.indexOf(n+'=')>=0}; return JSON.stringify({c_user:has('c_user'),i_user:has('i_user'),xs:has('xs'),cookie_ok:c.length>0});})()'''
print(t['url'][:60])
print(code)
