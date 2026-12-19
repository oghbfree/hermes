import os,json,time
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
# inspect AI label structure
print('AIlabel:',C.js("(()=>{const els=[...document.querySelectorAll('[role=button],div[role=switch],label')].filter(e=>e.offsetParent!==null&&/AI label/i.test(e.textContent||'')&&e.getBoundingClientRect().height<80);return JSON.stringify(els.slice(0,6).map(e=>({tag:e.tagName,role:e.getAttribute('role'),h:e.getBoundingClientRect().height,txt:(e.textContent||'').trim().slice(0,50)})))})()"))
# current conditions in body
print('body_tail:',C.js("(()=>{const p=document.body.innerText.split('\n').filter(x=>x.trim()).slice(-30);return JSON.stringify(p)})()"))
