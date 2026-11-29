"""Map inbox DOM rows + links for reliable thread opening (28 Nov 26)."""
import sys, os, json, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C

C.goto_url('https://www.facebook.com/marketplace/inbox')
time.sleep(8)
info = C.js("""(() => {
  const out={links:[],rows:[]};
  document.querySelectorAll('a').forEach(a=>{
    const h=a.getAttribute('href')||'';
    if(h.includes('/marketplace/inbox/') && a.offsetParent!==null){
      out.links.push({href:h.slice(0,120), txt:(a.innerText||'').replace(/\\n/g,' | ').slice(0,140)});
    }
  });
  document.querySelectorAll('div[role=row]').forEach(r=>{
    if(r.offsetParent!==null) out.rows.push((r.innerText||'').replace(/\\n/g,' | ').slice(0,160));
  });
  return out;
})()""")
print('LINKS:', len(info.get('links',[])))
for l in info.get('links',[])[:25]:
    print(' ', l['href'], '|', l['txt'])
print('ROWS:', len(info.get('rows',[])))
for r in info.get('rows',[])[:25]:
    print(' ', r)
