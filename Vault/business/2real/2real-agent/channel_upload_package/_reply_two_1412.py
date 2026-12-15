import sys, time, json, os, datetime
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
sys.path.insert(0, os.path.join(pkg, '..'))
from fb_sales_ops import BuyerThreads

CTA = 'WhatsApp 0204252252'

# name, unique-row-snippet, composer-check-text, message, thread_id, listing_title, price
ITEMS = [
    ('Derick', 'Derick is waiting for your response', 'Write to Derick',
     'Hi Derick, thanks for your message! The Vintage Yamaha DX21 synth is available at GHS 1,950. UK imported, quality checked and tested working. MoMo or cash only, no credit. Pickup Oyarifa by appointment or delivery can be arranged. ' + CTA,
     'derick-yamaha-dx21', 'Vintage Yamaha DX21', 1950),
    ('Nana-Kids', 'Nana is waiting for your response', 'Write to Nana',
     'Hi Nana, sorry for the late reply! The Leapfrog kids tablet and laptop is available at GHS 250. UK imported and quality checked. MoMo or cash only, no credit. Pickup Oyarifa by appointment or delivery arranged. ' + CTA,
     'nana-kids-tablet', 'Kids Tablet and Laptop Foldable Leapfrog', 250),
    ('Cecilia', 'Save one for me when I get the money', 'Write to Cecilia',
     'Hi Cecilia, thanks for the message! The pre-owned skateboard is GHS 400, UK imported and available as seen. Take your time - when you are ready just message me here or ' + CTA + ' and I will confirm it is still available.',
     'cecilia-skateboard', 'Skate Board Pre Owned From Uk', 400),
    ('Barbara', 'Hi Barbara, yes the stainless steel', 'Write to Barbara',
     'Hi Barbara! Just checking in on the stainless steel table top you asked about - still available if you would like it. Happy to answer any questions. ' + CTA,
     'barbara-stainless-steel-table-top', 'Stainless Steel Table Top', 1000),
]

def goto_inbox():
    C.connect('facebook.com/marketplace/inbox')
    C.goto_url('https://www.facebook.com/marketplace/inbox'); time.sleep(9)

def find_clickable(snippet):
    r = C.js("""(() => {
      const s=%s;
      const all=[...document.querySelectorAll('div,li,a,[role=row],[role=listitem]')].filter(e=>e.offsetParent!==null);
      for (const e of all) {
        if((e.innerText||'').includes(s)){
          let target=e;
          for(let up=0; up<12; up++){
            const r=target.getBoundingClientRect();
            if(r.width>100 && r.height>30 && target.offsetParent!==null) break;
            target=target.parentElement;
            if(!target) break;
          }
          const r=target.getBoundingClientRect();
          if(r.width>80 && r.height>20) return JSON.stringify({x:(r.x+r.width/2)|0, y:(r.y+r.height/2)|0});
        }
      }
      return 'none';
    })()""" % json.dumps(snippet))
    return r

def send(text):
    r = C.js("""(() => {
      const areas=[...document.querySelectorAll('div[role=textbox][contenteditable=true]')].filter(e=>e.offsetParent!==null);
      const ta=areas[areas.length-1];
      if(!ta) return 'noarea';
      ta.focus();
      const t=""" + json.dumps(text) + """;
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
    return r

results = []
for name, snip, comp, msg, tid, lst, price in ITEMS:
    try:
        goto_inbox()
        rc = find_clickable(snip)
        if rc == 'none':
            results.append((name, 'ROW-NOT-FOUND')); continue
        p = json.loads(rc)
        C.js('window.scrollTo(0,%d)' % max(0, int(p['y'])-200)); time.sleep(2)
        rc2 = find_clickable(snip)
        if rc2 == 'none':
            results.append((name, 'ROW-NOT-FOUND-2')); continue
        q = json.loads(rc2)
        C.click_at_xy(int(q['x']), int(q['y']))
        time.sleep(8)
        body = C.js('document.body.innerText') or ''
        if comp not in body:
            results.append((name, 'COMPOSER-MISMATCH', (body[-200:]).replace('\n',' | ')))
            continue
        # disambiguate Nana: ensure Leapfrog listing header present, not the Asus one
        if name == 'Nana-Kids' and 'Leapfrog' not in body and 'Kids Tablet' not in body:
            results.append((name, 'WRONG-NANA-THREAD'))
            continue
        sr = send(msg)
        time.sleep(3)
        frag = 'GHS 1,950' if name == 'Derick' else ('GHS 250' if name == 'Nana-Kids' else ('GHS 400' if name == 'Cecilia' else 'checking in'))
        body2 = C.js('document.body.innerText') or ''
        sent = ('Are you interested' not in msg and frag in body2) or ('checking in' in body2)
        results.append((name, 'SENT' if sent else 'SEND-UNVERIFIED', 'sr='+str(sr)))
        bt = BuyerThreads()
        bt.upsert(tid, listing_title=lst, price=price, last_dir='out', status='open', last_out=datetime.datetime.now().isoformat())
        if name == 'Barbara':
            bt.mark_nudged(tid)
        time.sleep(6)
    except Exception as e:
        results.append((name, 'EXC', repr(e)))

print('=== REPLY/NUDGE RESULTS ===')
for r in results:
    print('|'.join(str(x) for x in r))