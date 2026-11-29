"""Open specific inbox threads and dump direction + listing-card state (28 Nov 26)."""
import sys, os, json, time, re
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C

def dump_thread(kw, label):
    C.goto_url('https://www.facebook.com/marketplace/inbox')
    time.sleep(6)
    hit = C.js("""(() => {
      const rs=[...document.querySelectorAll('div[role=row], a, div[role=link]')].filter(e=>e.offsetParent!==null);
      const el=rs.find(e=>(e.innerText||'').includes(%s));
      if(!el) return null;
      const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window});
      ['mousedown','mouseup','click'].forEach(t=>el.dispatchEvent(ME(t)));
      return 'clicked';
    })()""" % json.dumps(kw))
    print('=== %s | click: %s ===' % (label, hit))
    time.sleep(6)
    body = C.js('document.body.innerText') or ''
    lines = [l.strip() for l in body.split('\n') if l.strip()]
    # print conversation-relevant tail
    start = 0
    for i, l in enumerate(lines):
        if 'Conversation details' in l:
            start = max(0, i-60)
            break
    seg = lines[start:start+70]
    print('\n'.join(seg))

for kw, label in [('Magnusson','Steve/Magnusson'), ('Dog Agility Hurdle','Atanga/DogAgility'), ('Genuine Lego Blocks','Rapheal/Lego')]:
    try:
        dump_thread(kw, label)
    except Exception as e:
        print('ERR', label, repr(e))
    print()
