import sys, time, json
sys.path.insert(0, r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package')
import cdp_harness as C

def char_pt(txt):
    r = C.js("""(() => {
      const it=document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      let n; const s=%s;
      const found=[];
      while(n=it.nextNode()){ if(n.data && n.data.includes(s)){ found.push(n); } }
      if(found.length===0) return 'nf';
      const b=document.createRange().selectNodeContents(found[0]).getBoundingClientRect();
      return JSON.stringify({x:(b.x+b.width/2)|0, y:(b.y+b.height/2)|0});
    })()""" % json.dumps(txt))
    return r if r and r != 'nf' else None

C.connect('facebook.com/marketplace/inbox')
C.goto_url('https://www.facebook.com/marketplace/inbox'); time.sleep(9)
pt = char_pt('Derick')
print('Derick coord:', pt)
if pt:
    p = json.loads(pt)
    C.click_at_xy(int(p['x']), int(p['y']))
    time.sleep(8)
    body = C.js('document.body.innerText') or ''
    print('URL:', C.js('location.href'))
    print('HAS Write to Derick:', 'Write to Derick' in body)
    # show conversation tail
    idx = body.find('Derick')
    print('--- body around Derick ---')
    print(body[max(0,idx-50):idx+700].replace('\n', ' | '))