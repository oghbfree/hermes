import os,json,time
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
# click the AI label toggle if it's a yes/no; inspect its structure
# First inspect all interactive elements on create form
print('AI-LABEL area:', C.js("(()=>{const els=[...document.querySelectorAll('*')].filter(e=>e.offsetParent!==null && /AI label/i.test(e.textContent||'') && e.children.length<3 && e.getBoundingClientRect().height<60); return JSON.stringify(els.slice(0,5).map(e=>({tag:e.tagName,role:e.getAttribute('role'),txt:(e.textContent||'').trim().slice(0,40)})))})()"))
print('checkboxes:', C.js("[...document.querySelectorAll('input[type=checkbox]')].filter(i=>i.offsetParent!==null).length"))
try:
    C.js("""(()=>{const bb=[...document.querySelectorAll('div[role=button],button')].filter(e=>e.offsetParent!==null); return JSON.stringify(bb.map(e=>({t:(e.textContent||'').trim().slice(0,30)})))})()""")
except: pass
