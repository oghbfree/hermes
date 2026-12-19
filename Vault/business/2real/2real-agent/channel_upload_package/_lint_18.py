import os,sys,json
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
os.chdir(pkg);sys.path.insert(0,pkg)
sys.path.insert(0,os.path.join(pkg,'..'))
from channel_dedup import Registry
import fb_post_lib as F
q=json.load(open('next50.json'))
specs=json.load(open('fb_post_specs.json'))
byid={str(it['jiji_id']):it for it in q}
jids=['16546379','16742834','16525040','16843923','16568375','16713049','16568399','16776575']
reg=Registry()
for jid in jids:
    it=byid[jid]
    title=F.enrich_title(it['title'])
    cond=it.get('condition') or F.detect_condition(title,'')
    desc=F.make_desc(title,details='',condition=cond,spec=specs.get(jid,''))
    print('===CAND===',jid,'cond=',cond)
    print(desc)
    print()
