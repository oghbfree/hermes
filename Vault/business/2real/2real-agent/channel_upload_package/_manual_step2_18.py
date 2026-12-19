import os,json,time
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
# fields already filled in prior state? reopen to be safe
# click Next
r=C.js("""(() => { const b=[...document.querySelectorAll('div[role=button],button')].filter(e=>e.offsetParent!==null).find(e=>(e.textContent||'').trim()==='Next'); if(!b) return 'none'; b.scrollIntoView({block:'center'}); const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window}); ['mousedown','mouseup','click'].forEach(t=>b.dispatchEvent(ME(t))); return 'clicked';})()""")
print('next:',r)
time.sleep(6)
print('URL:',C.js('location.href')[:70])
print('buttons now:',C.js("(()=>[...document.querySelectorAll('div[role=button],button')].filter(e=>e.offsetParent!==null).map(e=>(e.textContent||'').trim()).filter(Boolean))()"))
print('textarea:',C.js("(()=>{const t=document.querySelector('textarea');return t?('len'+t.value.length):'none'})()"))
# body text of current view
print('body:',C.js("(()=>[{t:(document.body.innerText||'').slice(0,400)}])()"))
