import sys, time, json
sys.path.insert(0, r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package')
import cdp_harness as C

C.connect('facebook.com/marketplace/inbox')
C.goto_url('https://www.facebook.com/marketplace/inbox'); time.sleep(9)

# Find a clickable row element whose innerText contains the unique snippet
def find_clickable(snippet):
    r = C.js("""(() => {
      const s=%s;
      const all=[...document.querySelectorAll('div,li,a,[role=row],[role=listitem]')].filter(e=>e.offsetParent!==null);
      const hits=[];
      for (const e of all) {
        if((e.innerText||'').includes(s)){
          let el=e; let depth=0;
          // walk up to a reasonably-sized clickable
          let target=e;
          for(let up=0; up<12; up++){
            const r=target.getBoundingClientRect();
            if(r.width>100 && r.height>30 && target.offsetParent!==null){ break; }
            target=target.parentElement;
            if(!target) break;
          }
          const r=target.getBoundingClientRect();
          if(r.width>80 && r.height>20){
            hits.push({x:(r.x+r.width/2)|0, y:(r.y+r.height/2)|0, tag:target.tagName, cls:(target.className||'').toString().slice(0,60)});
            break;
          }
        }
      }
      return hits.length? JSON.stringify(hits[0]) : 'none';
    })()""" % json.dumps(snippet))
    return r

for name, snip in [('Derick','Derick is waiting for your response'),
                   ('Nana Kids','Nana is waiting for your response'),
                   ('Cecilia','Save one for me when I get the money')]:
    r = find_clickable(snip)
    print('ROW', name, '->', r)
    if r and r != 'none':
        p = json.loads(r)
        C.js('window.scrollTo(0,%d)' % max(0, int(p['y'])-200)); time.sleep(2)
        # recompute after scroll
        r2 = find_clickable(snip)
        print('  recompute after scroll:', r2)
        break