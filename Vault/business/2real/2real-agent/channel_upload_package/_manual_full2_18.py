import os,json,time
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
# category dialog may still be open from prior script; pick 'Tools'
def pick(want):
    r=C.js("""(() => { const want=%r.toLowerCase(); let leaves=[...document.querySelectorAll('[role=dialog],[role=listbox]')].filter(d=>d.offsetParent!==null).flatMap(d=>[...d.querySelectorAll('*')]); if(!leaves.length) leaves=[...document.querySelectorAll('*')]; leaves=leaves.filter(e=>e.children.length===0&&(e.textContent||'').trim().toLowerCase()===want&&e.offsetParent!==null); if(!leaves.length) return null; const el=leaves[leaves.length-1]; el.scrollIntoView({block:'center'}); const rc=el.getBoundingClientRect(); return JSON.stringify({x:rc.x+rc.width/2,y:rc.y+rc.height/2}); })()""" % want)
    if not r: return 'noopt'
    p=json.loads(r)
    C.js("""(() => { const x=%d,y=%d; const t=document.elementFromPoint(x,y); if(!t) return 'noel'; const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:x,clientY:y}); ['mousedown','mouseup','click'].forEach(e=>t.dispatchEvent(ME(e))); return 'ok'; })()""" % (int(p['x']),int(p['y'])))
    time.sleep(2)
    return pick_want_chk=want
print('pick Tools:', pick('Tools'))
time.sleep(1)
# condition - open
print('cond btn?', C.js("(()=>[document.querySelectorAll('[role=button],[role=combobox]')].map(l=>[...l].filter(e=>e.offsetParent!==null).find(e=>(e.textContent||'').trim().startsWith('Condition'))?'yes':'no'))()"))
