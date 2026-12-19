import os,json
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
print('=buttons=')
print(C.js("(()=>[...document.querySelectorAll('div[role=button],button')].filter(e=>e.offsetParent!==null).map(e=>(e.textContent||'').trim()).filter(Boolean).slice(0,18))()"))
print('=textinputs=',C.js("[...document.querySelectorAll('input')].filter(i=>i.offsetParent!==null).length"))
print('=textarea=',C.js("(()=>{const t=document.querySelector('textarea');return t?t.value.slice(0,80):'none'})()"))
print('=condition=',C.js("(()=>[...document.querySelectorAll('div[role=dialog] span,span')].map(e=>e.textContent.trim()).filter(t=>t==='Used'||t==='New').slice(0,4))()"))
