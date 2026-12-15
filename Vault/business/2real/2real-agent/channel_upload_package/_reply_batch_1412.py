import os, json, sys, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C

CTA = 'WhatsApp 0204252252'

REPLIES = [
    ('Derick', 'Vintage Yamaha DX21 synth', 'Hi Derick, thanks for your message! The Vintage Yamaha DX21 synth is available at GHS 1,950. UK imported, quality checked and tested working. MoMo or cash only, no credit. Pickup Oyarifa by appointment or delivery can be arranged. ' + CTA),
    ('Nana Kids Tablet', 'Kids Tablet and Laptop Foldable Leapfrog', 'Hi Nana, sorry for the late reply! The Leapfrog kids tablet and laptop is available at GHS 250. UK imported and quality checked. MoMo or cash only, no credit. Pickup Oyarifa by appointment or delivery arranged. ' + CTA),
    ('Mohammed', 'Titan 210mm Electric Sliding Mitre Saw', 'Hi Mohammed, yes! The Titan 210mm sliding mitre saw is GHS 1,400, UK imported and tested working. MoMo or cash only, no credit. Pickup Oyarifa by appointment or delivery arranged. ' + CTA),
    ('Cecilia', 'Skate Board Pre Owned From Uk', 'Hi Cecilia, thanks for the message! The pre-owned skateboard is GHS 400, UK imported and available as seen. Take your time - when you are ready just message me here or ' + CTA + ' and I will confirm it is still available.'),
]
NUDGES = [
    ('Barbara', 'Stainless Steel Table Top', 0),
    ('Nyoja', 'Minelab GO-FIND 22 Metal Detector', 0),
]

def goto_inbox():
    C.goto_url('https://www.facebook.com/marketplace/inbox'); time.sleep(9)

def click_row(name):
    js = """
    (() => {
      const rows=[...document.querySelectorAll('[role=row],a[href*="/marketplace/inbox"]')].filter(e=>e.offsetParent!==null);
      const hit=rows.find(e=>(e.innerText||'').includes(%s));
      if(!hit) return 'none';
      const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window});
      ['mousedown','mouseup','pointerdown','pointerup','click'].forEach(t=>hit.dispatchEvent(ME(t)));
      return 'clicked: '+(hit.innerText||'').replace(/\\n/g,' ').slice(0,70);
    })()
    """ % json.dumps(name)
    return C.js(js)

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
for buyer, listing, text in [(b, l, t) for b, l, t in REPLIES]:
    goto_inbox()
    clickres = click_row(buyer.split()[0] if buyer.startswith('Nana ') else buyer)
    time.sleep(7)
    body = C.js('document.body.innerText') or ''
    ok = ('Write to' in body) or (buyer.split()[0] in body and 'marketplace/inbox' in (C.js('location.href') or ''))
    if clickres == 'none' or 'Write to' not in body:
        results.append(('REPLY-SKIP', buyer, clickres, body[-150:].replace('\n', ' ')))
        continue
    sr = send(text)
    # confirm sent: check last message appears
    time.sleep(3)
    body2 = C.js('document.body.innerText') or ''
    sent = text.split('. ')[0] in body2
    results.append(('REPLY', buyer, sr, 'SENT' if sent else 'CHECK-MANUAL'))
    time.sleep(6)

for buyer, listing, n in NUDGES:
    goto_inbox()
    clickres = click_row(buyer)
    time.sleep(7)
    body = C.js('document.body.innerText') or ''
    if clickres == 'none' or 'Write to' not in body:
        results.append(('NUDGE-SKIP', buyer, clickres, body[-150:].replace('\n', ' ')))
        continue
    t = ('Hi! Just checking in on the %s you asked about - still available if you would like it. Happy to answer any questions. %s' % (listing, CTA)) if n == 0 else ('Hi again - the %s is still here if you are still interested. No rush, just let me know. %s' % (listing, CTA))
    sr = send(t)
    time.sleep(3)
    body2 = C.js('document.body.innerText') or ''
    sent = ('checking in' in body2) or ('still here' in body2)
    results.append(('NUDGE', buyer, sr, 'SENT' if sent else 'CHECK-MANUAL'))
    time.sleep(6)

print('=== RESULTS ===')
for r in results:
    print('|'.join(str(x) for x in r))
