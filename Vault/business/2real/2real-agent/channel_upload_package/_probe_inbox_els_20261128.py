"""Find the DOM elements behind inbox thread rows (28 Nov 26)."""
import sys, os, json, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C

C.goto_url('https://www.facebook.com/marketplace/inbox')
time.sleep(8)
info = C.js("""(() => {
  const out=[];
  const els=[...document.querySelectorAll('div,span,a')].filter(e=>e.offsetParent!==null && (e.innerText||'').includes('Magnusson'));
  // report the smallest visible elements containing Magnusson text
  els.sort((a,b)=>a.innerText.length-b.innerText.length);
  for (const e of els.slice(0,6)){
    const r=e.getBoundingClientRect();
    out.push({tag:e.tagName, role:e.getAttribute('role'), aria:e.getAttribute('aria-label'),
              x:Math.round(r.x), y:Math.round(r.y), w:Math.round(r.width), h:Math.round(r.height),
              txt:(e.innerText||'').replace(/\\n/g,' | ').slice(0,120)});
  }
  return out;
})()""")
for i in info or []:
    print(i)
