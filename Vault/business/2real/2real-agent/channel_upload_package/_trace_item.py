# Trace a single wa_add_item run with intermediate state diagnostics.
from wa_cdp_run import js, TAB, cdp, WS, _send, page_text
import json, os, time, sys
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
src=open(os.path.join(pkg,'wa_catalog_lib.py'),encoding='utf-8').read()
exec(compile(src,'lib','exec'), globals())

def snap(tag):
    body=js("(document.body.innerText||'')") or ''
    drawer=js("(() => (document.body.innerText||'').includes('Add images'))()")
    name=js("(() => {const ed=[...document.querySelectorAll('div[contenteditable=true][aria-label=Name]')].filter(e=>e.offsetParent!==null); return ed.length? (ed[0].innerText||'').slice(0,30): 'none'})()")
    imgs=js("(() => document.querySelectorAll('[data-testid=preview-image], [role=img] img:not([src=\"\"]), .v06vwrd7, img[src^=blob]').length)()")
    disa=js("(() => {const b=[...document.querySelectorAll('div[role=button],button')].find(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='Add to catalogue'); return b? (b.getAttribute('aria-disabled')||'none') : 'nobtn'})()")
    menu=js("(() => document.querySelectorAll('[role=menu]').length)()")
    print(f"[{tag}] drawer={drawer} name='{name}' blobs={imgs} commitDisabled={disa} menus={menu}")
    print(f"   bodyhead: {body[:120].replace(chr(10),' ')}")

target=sys.argv[1]
queue=json.load(open(os.path.join(pkg,'wa_queue.json')))
item=next(x for x in queue if str(x['jiji_id'])==target)
title=item['wa_title']; photo=os.path.join(pkg,item['photo'])
print(">>> opening tools")
snap("start")
print("TOOLS:", js(WA_OPEN_TOOLS)); time.sleep(3); snap("after tools")
print("CAT:", js(WA_OPEN_CATALOGUE)); time.sleep(3); snap("after cat")
r=js(WA_ADD_ITEM_CARD); print("ADDCARD:", r)
if r!='gone':
    p=json.loads(r); cdp('Input.dispatchMouseEvent',type='mousePressed',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
    cdp('Input.dispatchMouseEvent',type='mouseReleased',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
    time.sleep(4); snap("after addcard")
    print("drawer_open:", wa_drawer_open())
    cond=item.get('condition','USED'); base=title.rsplit(' ',1)[0]
    line='Brand New, Sealed' if cond=='NEW' else 'UK Pre-Owned, Tested Working'
    desc=f"{base}. {line}. Delivery available across Accra. Call/WhatsApp 0204252252"
    print("FILL:", wa_fill_fields(title,desc,photo)); time.sleep(2); snap("after fill")
    print("COUNTRY:", wa_set_country('Ghana')); snap("after country")
    print("COMMIT:", wa_commit()); snap("after commit")