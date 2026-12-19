import os,json,time
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
# fill title+price to enable Next, photo already? Let's find the text inputs
print('inputs:', C.js("[...document.querySelectorAll('input')].filter(i=>i.offsetParent!==null).map(i=>({t:i.type||'',ph:i.placeholder||''}))"))
# find and click Next
r=C.js("""(()=>{const b=[...document.querySelectorAll('div[role=button],button')].filter(e=>e.offsetParent!==null).find(e=>(e.textContent||'').trim()==='Next'); if(!b) return 'none'; b.scrollIntoView({block:'center'}); const rc=b.getBoundingClientRect(); const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window}); ['mousedown','mouseup','click'].forEach(t=>b.dispatchEvent(ME(t))); return 'clicked '+rc.x+','+rc.y;})()""")
print('next click:',r)
time.sleep(6)
print('URL:',C.js('location.href'))
print('after buttons:',C.js("(()=>[...document.querySelectorAll('div[role=button],button')].filter(e=>e.offsetParent!==null).map(e=>(e.textContent||'').trim()).filter(Boolean))()"))
print('textarea:',C.js("(()=>{const t=document.querySelector('textarea');return t?('EXISTS:'+t.value.length):'none'})()"))
