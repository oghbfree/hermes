from wa_cdp_run import js, cdp
import json, time
# ensure All items grid open
def open_all():
    js("""(() => {const t=[...document.querySelectorAll('[aria-label=Tools],[title=Tools]')].filter(e=>e.offsetParent!==null)[0]; if(t){const rc=t.getBoundingClientRect(); const M=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2}); ['mousedown','mouseup','click'].forEach(x=>t.dispatchEvent(M(x)));} })()"""); time.sleep(2)
    js("""(() => {const c=[...document.querySelectorAll('*')].filter(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='Catalogue'&&e.children.length===0)[0]; if(c){const t=c.closest('[role=button],[tabindex],li')||c.parentElement; const rc=t.getBoundingClientRect(); const M=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2}); ['mousedown','mouseup','click'].forEach(x=>t.dispatchEvent(M(x)));} })()"""); time.sleep(2)
    rr=js("""(() => {const e=[...document.querySelectorAll('*')].filter(x=>x.offsetParent!==null&&(x.textContent||'').trim()==='All items'&&x.children.length===0)[0]; if(!e)return null; const t=e.closest('[role=button],[tabindex],li')||e.parentElement; const rc=t.getBoundingClientRect(); return JSON.stringify({x:rc.x+rc.width/2,y:rc.y+rc.height/2});})()""")
    if rr:
        p=json.loads(rr); cdp('Input.dispatchMouseEvent',type='mousePressed',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
        cdp('Input.dispatchMouseEvent',type='mouseReleased',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
        time.sleep(4)
open_all()
# find the scroll container (big, x<200) and sweep collecting tiles that mention title, with img presence
out=js("""(() => {
  const sc=[...document.querySelectorAll('div')].filter(e=>e.scrollHeight>e.clientHeight+50&&e.clientWidth>300&&e.getBoundingClientRect().x<200)[0];
  if(!sc) return 'no-scroll';
  const hits=[];
  for(let y=0;y<sc.scrollHeight;y+=450){ sc.scrollTop=y; }
  const tiles=[...document.querySelectorAll('[role=button],[role=listitem],li')].filter(e=>/Wickes Simeto/i.test(e.innerText||''));
  return {scrollH:sc.scrollHeight, tiles:tiles.length, hasImg: tiles.filter(t=>(t.querySelector('img[src]')||{}).src?true:false).length, sample:tiles.slice(0,3).map(t=>(t.innerText||'').slice(0,40))};
})()""")
print("tile scan:", out)