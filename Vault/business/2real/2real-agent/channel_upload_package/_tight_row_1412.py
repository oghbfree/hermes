import sys, time, json
sys.path.insert(0, r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package')
import cdp_harness as C
C.connect('facebook.com/marketplace/inbox')
C.goto_url('https://www.facebook.com/marketplace/inbox'); time.sleep(9)
out = C.js("""(() => {
  const s='Derick is waiting for your response';
  const all=[...document.querySelectorAll('div,a,span,li')].filter(e=>e.offsetParent!==null && (e.innerText||'').includes(s));
  let best=null;
  for (const e of all) {
    const r=e.getBoundingClientRect();
    if(r.width<6 || r.height<6) continue;
    if(r.width>1000) continue;         // skip full-width shells
    if(!best || r.width<best.r.width || (Math.abs(r.width-best.r.width)<2 && r.height<best.r.height)) best={el:e,r:r};
  }
  if(!best) return 'none';
  const r=best.r;
  return JSON.stringify({x:(r.x+r.width/2)|0, y:(r.y+r.height/2)|0, w:(r.width|0), h:(r.height|0), tag:best.el.tagName});
})()""")
print('TIGHT:', out)