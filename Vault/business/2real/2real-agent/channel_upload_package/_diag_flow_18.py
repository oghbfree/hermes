import os,json,time
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
C.goto_url('https://www.facebook.com/marketplace/create/item')
time.sleep(8)
print('URL:',C.js('location.href'))
print('has_file_input:',C.js("!!document.querySelector('input[type=file]')"))
print('BTNS:',C.js("(()=>[...document.querySelectorAll('div[role=button],button')].filter(e=>e.offsetParent!==null).map(e=>(e.textContent||'').trim()).filter(Boolean))()"))
print('inputs:',C.js("[...document.querySelectorAll('input')].filter(i=>i.offsetParent!==null).length"))
print('textarea:',C.js("(()=>{const t=document.querySelector('textarea');return t?t.value.slice(0,40):'none'})()"))
print('body_tail:',C.js("(()=>{const parts=document.body.innerText.split('\n').filter(x=>x.trim()).slice(-25);return JSON.stringify(parts)})()"))
