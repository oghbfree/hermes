import sys, os, time, json
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C
# click "Oman Ghan Herbert-blankson" profile item
r = C.js("""(() => {
  const items=[...document.querySelectorAll('div[role=menuitem],div[role=button],a')].filter(e=>e.offsetParent!==null && (e.innerText||'').trim()==='Oman Ghan Herbert-blankson');
  if(!items.length) return 'no target';
  const b=items[0];
  const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window});
  ['mousedown','mouseup','click'].forEach(t=>b.dispatchEvent(ME(t)));
  return 'clicked';
})()""")
print('click result:', r)
time.sleep(6)
print('URL:', C.js('location.href'))
body=C.js("document.body?document.body.innerText.slice(0,200):'none'")
print('BODY:', body)
