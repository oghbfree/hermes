import sys, time, json
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0,pkg)
import cdp_harness as C

# fixed buyer names exactly as they appear in the inbox left pane
threads=[
 ('Stephanie','Hi, the Gaggenau Industrial Deep Fryer from UK is GHS 1,000, quality checked. MoMo or cash only - no credit. Pickup in Oyarifa by appointment. Call/WhatsApp 0204252252'),
 ('King','Hi, its the subwoofer only (not with the soundbar) - Sony SA-WCT180, GHS 630, UK imported, tested working. MoMo or cash only - no credit. Pickup Oyarifa. WhatsApp 0204252252'),
 ('Baafi','Hi, my WhatsApp is 0204252252. The Circular Saw 1020W 52mm blade is GHS 400, UK imported, tested working. MoMo or cash only - no credit. WhatsApp me anytime.'),
 ('Steve','Hi, yes the Magnusson Self-Levelling Cross Line Laser Level is still available - GHS 750, UK imported, tested working. MoMo or cash only - no credit. Pickup Oyarifa. WhatsApp 0204252252'),
]

def goto_inbox():
    C.goto_url('https://www.facebook.com/marketplace/inbox'); time.sleep(10)

def find_row(buyer):
    code = '''(() => {
      const bk = "%s";
      const els=[].slice.call(document.querySelectorAll('div[role=button],[role=listitem]')).filter(e=>e.offsetParent!==null);
      // a row whose text starts with the buyer name and is short (a card row)
      const hit=els.filter(e=>{
        const tx=(e.textContent||'').replace(/\\s+/g,' ').trim().toLowerCase();
        return tx.indexOf(bk)===0 && tx.length<300;
      }).sort((a,b)=>a.textContent.length-b.textContent.length)[0];
      if(!hit) return 'NO_ROW';
      const b=hit.getBoundingClientRect();
      return JSON.stringify({x:(b.x+b.width/2)|0, y:(b.y+b.height/2)|0});
    })()''' % buyer.lower()
    r = C.js(code)
    if not r or r=='NO_ROW':
        return None
    return json.loads(r)

def composer_matches(buyer):
    t = C.js('document.body.innerText') or ''
    return ('Write to ' + buyer) in t

def send(text):
    C.js('''(() => {
      const areas=[].slice.call(document.querySelectorAll('div[role=textbox][contenteditable=true]')).filter(e=>e.offsetParent!==null);
      const ta=areas[areas.length-1];
      if(!ta) return 'noarea';
      ta.focus();
      document.execCommand('insertText',false,"%s");
      return 'typed';
    })()''' % text.replace('"','\\"'))
    time.sleep(2)
    C.js('''(() => {
      const ta=[].slice.call(document.querySelectorAll('div[role=textbox][contenteditable=true]')).filter(e=>e.offsetParent!==null).pop();
      if(!ta) return;
      ['keydown','keyup'].forEach(ev=>ta.dispatchEvent(new KeyboardEvent(ev,{key:'Enter',code:'Enter',keyCode:13,which:13,bubbles:true})));
    })()''')
    time.sleep(4)
    return 'typed'

for buyer,msg in threads:
    print('==', buyer, '==', flush=True)
    goto_inbox()
    rt = find_row(buyer)
    if not rt:
        print('  NO_ROW:', buyer, flush=True); continue
    C.click_at_xy(int(rt['x']), int(rt['y'])); time.sleep(8)
    if composer_matches(buyer):
        send(msg); print('  SENT to', buyer, flush=True)
    else:
        hdr = (C.js('document.body.innerText') or '')[:100].replace(chr(10),' ')
        print('  MISMATCH:', buyer, '| header:', hdr, flush=True)
    time.sleep(5)
print('DONE')