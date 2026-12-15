import sys, time, json
sys.path.insert(0, r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package')
import cdp_harness as C
C.connect('facebook.com/marketplace/inbox')
C.goto_url('https://www.facebook.com/marketplace/inbox'); time.sleep(9)
out = C.js("""(() => {
  const s='Derick is waiting for your response';
  const all=[...document.querySelectorAll('div,a,li')].filter(e=>e.offsetParent!==null && (e.innerText||'').includes(s));
  const rects=[];
  for (const e of all) {
    const r=e.getBoundingClientRect();
    rects.push({tag:e.tagName, x:(r.x|0), y:(r.y|0), w:(r.width|0), h:(r.height|0), href:(e.getAttribute('href')||'').slice(0,90), role:(e.getAttribute('role')||'')});
  }
  // dedupe by nesting: keep smallest per x/window area roughly
  const smalls = rects.filter(r=>r.h>15 && r.h<250 && r.w<500);
  return JSON.stringify(smalls.slice(0,20));
})()""")
print('RECTS:', out)
# also dump any anchors with conversation-ish hrefs near the list
out2 = C.js("""(() => {
  const as=[...document.querySelectorAll('a[href]')].filter(e=>e.offsetParent!==null).map(a=>({t:(a.innerText||'').slice(0,40).replace(/\\n/g,' '), h:a.getAttribute('href').slice(0,100), x:(a.getBoundingClientRect().x|0)}));
  return JSON.stringify(as.filter(a=>/inbox|thread|messenger/i.test(a.h)).slice(0,25));
})()""")
print('LINKS:', out2)