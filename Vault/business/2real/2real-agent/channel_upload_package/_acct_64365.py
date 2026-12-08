import sys, os, time, json
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
# click the Account button
r = C.js("""(() => {
  const b=[...document.querySelectorAll('div[role=button]')].find(b=>b.getAttribute('aria-label')==='Account, your profile');
  if(!b) return 'no btn';
  const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window});
  ['mousedown','mouseup','click'].forEach(t=>b.dispatchEvent(ME(t)));
  return 'clicked';
})()""")
print('click:', r)
time.sleep(3)
# now list menu items
m = C.js("[...document.querySelectorAll('div[role=menuitem],div[role=button]')].map(e=>(e.innerText||e.getAttribute('aria-label')||'').trim().slice(0,40)).filter(x=>x).slice(0,40)")
print('MENU:', json.dumps(m, ensure_ascii=False)[:1200])
