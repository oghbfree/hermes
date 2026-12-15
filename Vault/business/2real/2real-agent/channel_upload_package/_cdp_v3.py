from wa_cdp_run import js, TAB, cdp, _send
import json, os, time, sys
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
src=open(os.path.join(pkg,'wa_catalog_lib.py'),encoding='utf-8').read()
exec(compile(src,'lib','exec'), globals())

def close_drawer():
    r=js("""(() => {const b=[...document.querySelectorAll('button,[role=button]')].filter(e=>e.offsetParent!==null&&/^close$/i.test(e.getAttribute('aria-label')||'')); if(!b.length)return 'noclose'; const rc=b[0].getBoundingClientRect(); return JSON.stringify({x:rc.x+rc.width/2,y:rc.y+rc.height/2});})()""")
    if r and r!='noclose':
        p=json.loads(r); cdp('Input.dispatchMouseEvent',type='mousePressed',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
        cdp('Input.dispatchMouseEvent',type='mouseReleased',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
        time.sleep(2); return "closed:"+r
    return r

# click the file input's parent area via elementFromPoint? Instead, dispatch change and re-check files
def set_image(photo_path):
    doc=_send('DOM.getDocument'); root=doc['result']['root']['nodeId']
    nid=_send('DOM.querySelector',nodeId=root,selector='input[type=file]')['result'].get('nodeId')
    _send('DOM.setFileInputFiles',nodeId=nid,files=[os.path.abspath(photo_path)])
    time.sleep(2)
    # check files length now
    return js("(() => {const f=document.querySelector('input[type=file]'); return f? {n:f.files.length, names:Array.from(f.files).map(x=>x.name)} : 'noinput'})()")

# also DataTransfer fallback
def set_image_dt(photo_path):
    import base64
    b64=base64.b64encode(open(photo_path,'rb').read()).decode()
    r=js("""(async()=>{const inp=document.querySelector('input[type=file]'); if(!inp)return 'noinput'; const bin=atob('%s'); const b=new Uint8Array(bin.length); for(let i=0;i<bin.length;i++)b[i]=bin.charCodeAt(i); const dt=new DataTransfer(); dt.items.add(new File([b],'p.jpg',{type:'image/jpeg'})); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true})); await new Promise(r=>setTimeout(r,2000)); return inp.files.length;})()""" % b64)
    return r

print("TAB:",TAB["title"][:60])
print("close:", close_drawer())
target=sys.argv[1]
queue=json.load(open(os.path.join(pkg,'wa_queue.json')))
item=next(x for x in queue if str(x['jiji_id'])==target)
title=item['wa_title']; photo=os.path.join(pkg,item['photo']); cond=item.get('condition','USED')
js(WA_OPEN_TOOLS); time.sleep(3); js(WA_OPEN_CATALOGUE); time.sleep(3)
r=js(WA_ADD_ITEM_CARD); print("ADDCARD:",r)
if r=='gone': sys.exit(0)
p=json.loads(r); cdp('Input.dispatchMouseEvent',type='mousePressed',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
cdp('Input.dispatchMouseEvent',type='mouseReleased',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
time.sleep(4); print("drawer:", wa_drawer_open())
base=title.rsplit(' ',1)[0]; line='Brand New, Sealed' if cond=='NEW' else 'UK Pre-Owned, Tested Working'
desc=f"{base}. {line}. Delivery available across Accra. Call/WhatsApp 0204252252"
fr=js("""(async()=>{const ed=[...document.querySelectorAll('div[contenteditable=true]')].filter(e=>e.offsetParent!==null); const name=ed.find(e=>(e.getAttribute('aria-label')||'')==='Name'); const descf=ed.find(e=>(e.getAttribute('aria-label')||'')==='Description'); if(!name)return 'noName'; name.focus(); document.execCommand('insertText',false,%s); await new Promise(r=>setTimeout(r,300)); /* price */ const pr=ed.find(e=>(e.getAttribute('aria-label')||'')==='Price'); if(pr){pr.focus(); document.execCommand('insertText',false,'%s');} await new Promise(r=>setTimeout(r,300)); if(descf){descf.focus(); document.execCommand('insertText',false,%s);} return 'ok';})()""" % (json.dumps(title), title.rsplit(' ',1)[1].replace('gh',''), json.dumps(desc)))
print("fill:", fr)
print("set_img_cdp:", set_image(photo))
time.sleep(2)
print("set_img_dt:", set_image_dt(photo))
time.sleep(2)
blobs=js("(() => document.querySelectorAll('img[src^=blob]').length)()")
print("blobs:", blobs)
print("COUNTRY:", wa_set_country('Ghana'))
print("COMMIT:", wa_commit())