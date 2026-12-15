from wa_cdp_run import js, cdp
import json, time
WA_OPEN_TOOLS = """(() => {const t=[...document.querySelectorAll('[aria-label=Tools],[title=Tools]')].filter(e=>e.offsetParent!==null)[0]; if(!t)return 'noTools'; const rc=t.getBoundingClientRect(); const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2}); ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev))); return 'ok';})()"""
WA_OPEN_CATALOGUE = """(() => {const c=[...document.querySelectorAll('*')].filter(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='Catalogue'&&e.children.length===0)[0]; if(!c)return 'noCat'; const t=c.closest('[role=button],[tabindex],li')||c.parentElement; const rc=t.getBoundingClientRect(); const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2}); ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev))); return 'ok';})()"""
# In the All items grid, find Wickes card and check it has a thumbnail img
js(WA_OPEN_TOOLS); time.sleep(2); js(WA_OPEN_CATALOGUE); time.sleep(2)
# click All items
r=js("""(() => {const e=[...document.querySelectorAll('*')].filter(x=>x.offsetParent!==null&&(x.textContent||'').trim()==='All items'&&x.children.length===0)[0]; if(!e)return null; const t=e.closest('[role=button],[tabindex],li')||e.parentElement; const rc=t.getBoundingClientRect(); return JSON.stringify({x:rc.x+rc.width/2,y:rc.y+rc.height/2});})()""")
if r:
    p=json.loads(r); cdp('Input.dispatchMouseEvent',type='mousePressed',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
    cdp('Input.dispatchMouseEvent',type='mouseReleased',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
    time.sleep(4)
# scroll grid to find Wickes and check its img
out=js("""(() => {
  const sc=[...document.querySelectorAll('div')].filter(e=>e.scrollHeight>e.clientHeight+50&&e.clientWidth>400&&e.getBoundingClientRect().x<200)[0];
  let found=null;
  if(sc){ const step=500; for(let y=0;y<sc.scrollHeight;y+=step){ sc.scrollTop=y; } }
  // simply scan whole DOM for a card containing Wickes Simeto and check img descendant
  const cards=[...document.querySelectorAll('[role=button]')].filter(e=>/Wickes Simeto/i.test(e.innerText||''));
  return {n:cards.length, hasImg: cards.some(c=>!!(c.querySelector('img[src]')&&/blob|media/.test(c.querySelector('img[src]').getAttribute('src')||'')))};
})()""")
print("wickes card scan:", out)