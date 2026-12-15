# Try CDP-native DOM.setFileInputFiles for image upload instead of DataTransfer.
from wa_cdp_run import js, TAB, cdp, WS, _send
import json, os, time, sys
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
src=open(os.path.join(pkg,'wa_catalog_lib.py'),encoding='utf-8').read()
exec(compile(src,'lib','exec'), globals())

def close_drawer_unsaved():
    # close via X/Close button if a filled drawer is open
    r=js("""(() => {
      const b=[...document.querySelectorAll('button,[role=button]')].filter(e=>e.offsetParent!==null&&/close|back/i.test(e.getAttribute('aria-label')||''));
      if(!b.length) return 'noclose';
      const rc=b[0].getBoundingClientRect(); return JSON.stringify({x:rc.x+rc.width/2,y:rc.y+rc.height/2});
    })()""")
    if r and r!='noclose':
        p=json.loads(r); cdp('Input.dispatchMouseEvent',type='mousePressed',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
        cdp('Input.dispatchMouseEvent',type='mouseReleased',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
        time.sleep(2)
        print("close clicked:", r)

def set_file_cdp(photo_path):
    """Use DOM.setFileInputFiles on the image file input - native, no JS upload."""
    doc=_send('DOM.getDocument')
    root=doc['result']['root']['nodeId']
    # find input[type=file][accept~image]
    q=_send('DOM.querySelector', nodeId=root, selector='input[type=file]')
    nid=q['result'].get('nodeId')
    if not nid or nid in (0,):
        # use querySelectorAll via Runtime
        return 'nofile-input'
    _send('DOM.setFileInputFiles', nodeId=nid, files=[os.path.abspath(photo_path)])
    time.sleep(2)
    return 'ok'

print("TAB:", TAB["title"][:60])
close_drawer_unsaved()
target=sys.argv[1]
queue=json.load(open(os.path.join(pkg,'wa_queue.json')))
item=next(x for x in queue if str(x['jiji_id'])==target)
title=item['wa_title']; photo=os.path.join(pkg,item['photo'])
cond=item.get('condition','USED'); base=title.rsplit(' ',1)[0]
line='Brand New, Sealed' if cond=='NEW' else 'UK Pre-Owned, Tested Working'
desc=f"{base}. {line}. Delivery available across Accra. Call/WhatsApp 0204252252"

js(WA_OPEN_TOOLS); time.sleep(3)
js(WA_OPEN_CATALOGUE); time.sleep(3)
r=js(WA_ADD_ITEM_CARD); print("ADDCARD:",r)
if r=='gone': sys.exit("no add card")
p=json.loads(r); cdp('Input.dispatchMouseEvent',type='mousePressed',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
cdp('Input.dispatchMouseEvent',type='mouseReleased',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
time.sleep(4)
print("drawer_open:", wa_drawer_open())
# fill name/desc without image (skip DataTransfer image)
fr=js("""(async () => {
  const ed=[...document.querySelectorAll('div[contenteditable=true]')].filter(e=>e.offsetParent!==null);
  const name=ed.find(e=>(e.getAttribute('aria-label')||'')==='Name');
  const desc=ed.find(e=>(e.getAttribute('aria-label')||'')==='Description');
  if(!name) return 'noName';
  name.focus(); document.execCommand('insertText', false, %s);
  await new Promise(r=>setTimeout(r,300));
  if(desc){ desc.focus(); document.execCommand('insertText', false, %s); }
  return 'ok';
})()""" % (json.dumps(title), json.dumps(desc)))
print("FILL fields:", fr)
time.sleep(1)
print("SETFILE:", set_file_cdp(photo))
time.sleep(2)
blobs=js("(() => document.body.innerText.includes('Add images'), document.querySelectorAll('img[src^=blob]').length)")
print("blobs:", blobs)
print("COUNTRY:", wa_set_country('Ghana'))
print("COMMIT:", wa_commit())