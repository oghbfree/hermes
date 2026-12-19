import os,json
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
print('URL:',C.js('location.href'))
print('has_file_input:',C.js("!!document.querySelector('input[type=file]')"))
print('has_publish_btn:',C.js("(()=>{const b=[...document.querySelectorAll('div[role=button],button')].filter(e=>e.offsetParent!==null).map(e=>(e.textContent||'').trim()).filter(t=>t==='Publish'||t==='Next');return b.length+' '+JSON.stringify(b)})()"))
# cookies identity
print('cookie:',C.js('(function(){var c=document.cookie;var has=function(n){return c.indexOf(n+"=")>=0};return JSON.stringify({c_user:has("c_user"),i_user:has("i_user"),xs:has("xs")})})()'))
