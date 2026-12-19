import os,json,time
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
C.goto_url('https://www.facebook.com/marketplace/create/item')
time.sleep(7)
# 1) upload photo via CDP setFileInputFiles
f=r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package\photos\16546379_v16546379.jpg'
r=C._send('DOM.getDocument',depth=0)
doc=r['root']['nodeId']
r2=C._send('DOM.querySelectorAll',nodeId=doc,selector='input[type=file]')
nid=r2['nodeIds'][0]
C._send('DOM.setFileInputFiles',nodeId=nid,files=[f])
print('photo set')
time.sleep(4)
# 2) fill title + price (two text inputs)
setter="Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype,'value').set"
title="Gorilla Heavy Duty Expanding Foam (353ml) — UK Imported, Quality Checked"
res=C.js("""(() => {
  const setter=Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype,'value').set;
  const tis=[...document.querySelectorAll('input[type=text]')].filter(i=>i.offsetParent!==null);
  if(tis.length<2) return 'only '+tis.length;
  setter.call(tis[0],%s); tis[0].dispatchEvent(new Event('input',{bubbles:true}));
  setter.call(tis[1],'220'); tis[1].dispatchEvent(new Event('input',{bubbles:true}));
  return 'filled';
})()""" % json.dumps(title))
print('fill:',res)
time.sleep(2)
print('preview:',C.js("(()=>{const imgs=[...document.querySelectorAll('[aria-label=\"Photo thumbnail\"],img[src*=\"scontent\"]')].filter(e=>e.offsetParent!==null);return imgs.length})()"))
# 3) check what next does now with fields filled
print('btns:',C.js("(()=>[...document.querySelectorAll('div[role=button],button')].filter(e=>e.offsetParent!==null).find(e=>(e.textContent||'').trim()==='Next')?'Next present':'no Next')()"))
print('textarea now:',C.js("(()=>{const t=document.querySelector('textarea');return t?'EXISTS len'+t.value.length:'none'})()"))
