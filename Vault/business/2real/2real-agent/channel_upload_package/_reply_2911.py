import sys, time, json
pkg=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0,pkg)
import cdp_harness as C

def char_pt(txt):
    r=C.js("""(() => {
      const it=document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      let n; const s="""+json.dumps(txt)+""";
      while(n=it.nextNode()){ if(n.data && n.data.includes(s)){ break; } }
      if(!n) return 'nf';
      const b=document.createRange().selectNodeContents(n).getBoundingClientRect();
      return JSON.stringify({x:(b.x+b.width/2)|0, y:(b.y+b.height/2)|0});
    })()""")
    return r if r and r!='nf' else None

def goto_inbox():
    C.goto_url('https://www.facebook.com/marketplace/inbox'); time.sleep(9)

def open_thread(buyer):
    pt=char_pt(buyer)
    if not pt:
        print('  no coord for', buyer); return False
    p=json.loads(pt); C.click_at_xy(int(p['x']),int(p['y'])); time.sleep(7)
    return True

def composer_matches(buyer):
    t=C.js("document.body.innerText") or ''
    return ('Write to '+buyer) in t or ('Write to' in t and buyer in t)

def send(text):
    r=C.js("""(() => {
      const areas=[...document.querySelectorAll('div[role=textbox][contenteditable=true]')].filter(e=>e.offsetParent!==null);
      const ta=areas[areas.length-1];
      if(!ta) return 'noarea';
      ta.focus();
      const t="""+json.dumps(text)+""";
      document.execCommand('insertText',false,t);
      return 'typed';
    })()""")
    time.sleep(2)
    C.js("""(() => {
      const ta=[...document.querySelectorAll('div[role=textbox][contenteditable=true]')].filter(e=>e.offsetParent!==null).pop();
      if(!ta) return;
      ['keydown','keyup'].forEach(ev=>ta.dispatchEvent(new KeyboardEvent(ev,{key:'Enter',code:'Enter',keyCode:13,which:13,bubbles:true})));
    })()""")
    time.sleep(4)
    sent=C.js("document.body.innerText") or ''
    ok='Message sent' in sent or 'Sent' in sent
    print('  sendresult:', r, '| sent-confirm:', ok)
    return ok

def do_one(buyer,msg):
    goto_inbox(); 
    if not open_thread(buyer):
        print('OPEN FAIL', buyer); return 'open_fail'
    if composer_matches(buyer):
        r=send(msg); print('SENT' if r else 'SEND-NOCONFIRM','to',buyer)
        return 'sent' if r else 'no_confirm'
    print('SKIP composer mismatch:', buyer)
    return 'mismatch'

threads=[
 ('Stephanie','Hi, the Gaggenau Industrial Deep Fryer from UK is GHS 1,000, quality checked. MoMo or cash only - no credit. Pickup in Oyarifa by appointment. Call/WhatsApp 0204252252'),
 ('King','Hi, its the subwoofer only (not with the soundbar) - Sony SA-WCT180, GHS 630, UK imported, tested working. MoMo or cash only - no credit. Pickup Oyarifa. WhatsApp 0204252252'),
 ('Baafi','Hi, my WhatsApp is 0204252252. The Circular Saw 1020W 52mm blade is GHS 400, UK imported, tested working. MoMo or cash only - no credit. WhatsApp me anytime.'),
 ('Steve','Hi, yes the Magnusson Self-Levelling Cross Line Laser Level is still available - GHS 750, UK imported, tested working. MoMo or cash only - no credit. Pickup Oyarifa. WhatsApp 0204252252'),
]
for buyer,msg in threads:
    print('==',buyer,'==')
    do_one(buyer,msg)
    time.sleep(5)

def open_thread2(buyer):
    r=C.js("""(() => {
      const bk="""+json.dumps(buyer.lower())+""";
      const els=[].slice.call(document.querySelectorAll('[role=button],[role=listitem],div')).filter(e=>e.offsetParent!==null);
      // prefer elements whose text starts with buyer name
      const hit=els.filter(e=>{
        const tx=(e.textContent||'').replace(/\s+/g,' ').trim().toLowerCase();
        return tx.startsWith(bk) && tx.length<300;
      }).sort((a,b)=>a.textContent.length-b.textContent.length)[0];
      if(!hit) return 'NO_ROW';
      const b=hit.getBoundingClientRect();
      return JSON.stringify({x:(b.x+b.width/2)|0,y:(b.y+b.height/2)|0});
    })()""")
    if not r or r=='NO_ROW': return False
    p=json.loads(r); C.click_at_xy(int(p['x']),int(p['y'])); time.sleep(7); return True

def do_one2(buyer,msg):
    goto_inbox();
    if not open_thread2(buyer):
        print('OPEN FAIL (row) ', buyer); return 'open_fail'
    if composer_matches(buyer):
        ok=send(msg); print('SENT' if ok else 'SEND-NOCONFIRM','to',buyer)
        return 'sent' if ok else 'no_confirm'
    print('SKIP composer mismatch:', buyer, '| header:', (C.js('document.body.innerText') or '')[:80].replace(chr(10),' '))
    return 'mismatch'

print('=== ROW-CLICK PASS ===')
for buyer,msg in threads:
    print('==',buyer,'==')
    r=do_one2(buyer,msg)
    print('result:',r)
    time.sleep(5)
