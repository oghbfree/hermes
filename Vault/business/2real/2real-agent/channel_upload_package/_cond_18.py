import json,os,sys
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
os.chdir(pkg);sys.path.insert(0,pkg)
jids=[16546379,16742834,16525040,16843923,16568375,16713049,16568399,16776575]
jf=json.load(open('../jiji_listings_full.json'))
items=jf if isinstance(jf,list) else jf.get('listings',jf.get('items',[]))
jm={}
for li in items:
    lid=li.get('id') or li.get('jiji_id')
    if lid is not None:
        try: jm[int(lid)]=li
        except: pass
for jid in jids:
    li=jm.get(jid)
    det=(li.get('details','') if li else '') or ''
    print('===',jid,'===')
    print('  title:',str(li.get('title'))[:70] if li else 'MISSING')
    print('  det:',det[:150])
