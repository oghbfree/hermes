import json, urllib.request
tabs=json.load(urllib.request.urlopen('http://127.0.0.1:9222/json'))
for t in tabs:
    u=t.get('url','')
    if 'facebook' in u:
        print(u[:90])
