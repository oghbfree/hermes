from wa_cdp_run import js, cdp
import json, time, re
# Open All items (already may be)
def open_all():
    js("""(() => {const t=[...document.querySelectorAll('[aria-label=Tools],[title=Tools]')].filter(e=>e.offsetParent!==null)[0]; if(t){const rc=t.getBoundingClientRect(); const M=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2}); ['mousedown','mouseup','click'].forEach(x=>t.dispatchEvent(M(x)));} })()"""); time.sleep(2)
    js("""(() => {const c=[...document.querySelectorAll('*')].filter(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='Catalogue'&&e.children.length===0)[0]; if(c){const t=c.closest('[role=button],[tabindex],li')||c.parentElement; const rc=t.getBoundingClientRect(); const M=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2}); ['mousedown','mouseup','click'].forEach(x=>t.dispatchEvent(M(x)));} })()"""); time.sleep(2)
    rr=js("""(() => {const e=[...document.querySelectorAll('*')].filter(x=>x.offsetParent!==null&&(x.textContent||'').trim()==='All items'&&x.children.length===0)[0]; if(!e)return null; const t=e.closest('[role=button],[tabindex],li')||e.parentElement; const rc=t.getBoundingClientRect(); return JSON.stringify({x:rc.x+rc.width/2,y:rc.y+rc.height/2});})()""")
    if rr:
        p=json.loads(rr); cdp('Input.dispatchMouseEvent',type='mousePressed',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
        cdp('Input.dispatchMouseEvent',type='mouseReleased',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
        time.sleep(5)
open_all()
# Sweep the x<200 scrollable collecting leaf tile texts + whether each has an img
titles=set(); wick=None
for y in range(0,10800,400):
    js("document.querySelectorAll('div').forEach(d=>{if(d.scrollHeight>d.clientHeight+50&&d.scrollWidth>300){d.scrollTop=%d;}})"%y)
    time.sleep(1.2)
    t=js("""(() => {
      const col={}; 
      document.querySelectorAll('div[role=listitem],[role=button],li').forEach(e=>{const r=e.getBoundingClientRect(); if(r.width>100&&r.width<600&&e.offsetParent!==null){const t=(e.innerText||'').trim(); if(t.length>10&&t.length<120 && !col[t]){col[t]={img:!!(e.querySelector('img')&&e.querySelector('img').src)}};}});
      return col;
    })()""")
    if isinstance(t,dict): titles.update(t.keys())
    # check wickes
    for k in t:
        if 'Wickes Simeto' in k: wick=(k,t[k])
# report
print("distinct tiles:", len(titles))
print("has img sample:", sum(1 for k in titles if 'gh' in k))
wlk=[ (k) for k in titles if 'Wickes' in k or 'Master Lock' in k]
print("target tiles:", wlk)
print("wickes info:", wick)