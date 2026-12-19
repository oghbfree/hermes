import json, os, sys
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
os.chdir(pkg); sys.path.insert(0,pkg)
# load registry
reg=json.load(open('../channel_posted_master.json'))
regids=set(str(x) for x in reg['channels']['facebook_marketplace']['posted_ids'])
fb=json.load(open('fb_posted.json')); fbs=set(str(x) for x in fb)
cb=set(str(x) for x in reg['cross_channel'].get('posted_on_both',[]))
posted=regids|fbs|cb
q=json.load(open('next50.json'))
specs=json.load(open('fb_post_specs.json'))
def has_photo(jid):
    p='photos/%s.jpg'%jid
    return os.path.exists(p) and os.path.getsize(p)>0
cand=[it for it in q if str(it['jiji_id']) not in posted and has_photo(it['jiji_id'])]
print('usable candidates', len(cand))
# show top 12 with spec coverage + condition tag
for it in cand[:12]:
    jid=it['jiji_id']
    print(jid,'| cond=',it.get('condition'),'| spec=',('Y' if str(jid) in specs else 'N'),'|',str(it.get('title'))[:50])
