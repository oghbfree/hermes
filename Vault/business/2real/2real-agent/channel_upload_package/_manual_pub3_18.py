import os,json,time
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness as C
def pick(want,timeout=3):
    for k in range(timeout):
        r=C.js("""(() => { const want=%r.toLowerCase(); let leaves=[...document.querySelectorAll('[role=dialog],[role=listbox]')].filter(d=>d.offsetParent!==null).flatMap(d=>[...d.querySelectorAll('*')]); if(!leaves.length) leaves=[...document.querySelectorAll('*')]; leaves=leaves.filter(e=>e.children.length===0&&(e.textContent||'').trim().toLowerCase()===want&&e.offsetParent!==null); if(!leaves.length) return null; const el=leaves[leaves.length-1]; el.scrollIntoView({block:'center'}); const rc=el.getBoundingClientRect(); return JSON.stringify({x:rc.x+rc.width/2,y:rc.y+rc.height/2}); })()""" % want)
        if not r: time.sleep(1.5); continue
        p=json.loads(r)
        C.js("""(() => { const x=%d,y=%d; const t=document.elementFromPoint(x,y); if(!t) return 'noel'; const ME=ev=>new MouseEvent(ev,{bubbles:true,cancelable:true,view:window,clientX:x,clientY:y}); ['mousedown','mouseup','click'].forEach(e=>t.dispatchEvent(ME(e))); return 'ok'; })()""" % (int(p['x']),int(p['y'])))
        time.sleep(2); return 'picked'
    return 'notfound'
def open_ctrl(name):
    r=C.js("""(() => { const c=[...document.querySelectorAll('[role=button],[role=combobox],[aria-haspopup]')].filter(e=>e.offsetParent!==null).find(e=>(e.textContent||'').trim().startsWith(%r)); if(!c) return 'noc'; const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window}); ['mousedown','mouseup','click'].forEach(t=>c.dispatchEvent(ME(t))); return 'ok'; })()""" % name)
    time.sleep(2.5); return r
# Category -> Tools
print('cat:',open_ctrl('Category'))
print('pick Tools:',pick('Tools'))
# Condition -> New
print('cond:',open_ctrl('Condition'))
time.sleep(1)
print('cond opts:',C.js("(()=>[...document.querySelectorAll('[role=dialog],[role=listbox]')].filter(d=>d.offsetParent!==null).flatMap(d=>[...d.querySelectorAll('*')]).filter(e=>e.children.length===0&&/^(New|Used|Brand New)$/i.test((e.textContent||'').trim())).map(e=>e.textContent.trim()).slice(0,5))()"))
