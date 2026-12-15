from wa_cdp_run import js, cdp
import json, time
WA_OPEN_TOOLS = """(() => {const t=[...document.querySelectorAll('[aria-label=Tools],[title=Tools]')].filter(e=>e.offsetParent!==null)[0]; if(!t)return 'noTools'; const rc=t.getBoundingClientRect(); const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2}); ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev))); return 'ok';})()"""
WA_OPEN_CATALOGUE = """(() => {const c=[...document.querySelectorAll('*')].filter(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='Catalogue'&&e.children.length===0)[0]; if(!c)return 'noCat'; const t=c.closest('[role=button],[tabindex],li')||c.parentElement; const rc=t.getBoundingClientRect(); const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2}); ['mousedown','mouseup','click'].forEach(ev=>t.dispatchEvent(ME(ev))); return 'ok';})()"""
js(WA_OPEN_TOOLS); time.sleep(2)
js(WA_OPEN_CATALOGUE); time.sleep(2)
r=js("""(() => {const e=[...document.querySelectorAll('*')].filter(x=>x.offsetParent!==null&&(x.textContent||'').trim()==='All items'&&x.children.length===0)[0]; if(!e)return 'noAll'; const t=e.closest('[role=button],[tabindex],li')||e.parentElement; const rc=t.getBoundingClientRect(); return JSON.stringify({x:rc.x+rc.width/2,y:rc.y+rc.height/2});})()""")
print("All items btn:", r)
if r and r!='noAll':
    p=json.loads(r); cdp('Input.dispatchMouseEvent',type='mousePressed',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
    cdp('Input.dispatchMouseEvent',type='mouseReleased',x=int(p['x']),y=int(p['y']),button='left',clickCount=1)
    time.sleep(4)
# search body for the item
b=(js("(document.body.innerText||'')") or "")
for kw in ["Wickes Simeto","Master Lock","Stanley Staple"]:
    i=b.find(kw)
    print(kw, "->", "FOUND" if i!=-1 else "not in view")
# full catalogue sweep? just check recent additions at top. dump tail
i=b.find('Recent')
print("bodylen:", len(b))