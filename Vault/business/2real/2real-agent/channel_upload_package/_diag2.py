from wa_cdp_run import js, TAB
import json
# contenteditable name/description present? (drawer open)
ed = js("Array.from(document.querySelectorAll('[contenteditable=true][aria-label]')).map(e=>e.getAttribute('aria-label')+':'+(e.getAttribute('data-tab')||'')).filter(x=>/name|description/i.test(x))")
print("editable name/desc:", ed)
# any drawer container
dr = js("Array.from(document.querySelectorAll('[role=dialog], [data-testid*=drawer], [aria-modal=true]')).map(e=>e.className.slice(0,40)).slice(0,10)")
print("drawer-like:", dr)
# scroll containers with big scroll
sc = js("Array.from(document.querySelectorAll('div')).filter(d=>d.scrollHeight>d.clientHeight+50).map(d=>({sh:d.scrollHeight,ch:d.clientHeight,st:d.scrollTop,y:Math.round(d.getBoundingClientRect().y),x:Math.round(d.getBoundingClientRect().x),w:Math.round(d.getBoundingClientRect().width)})).slice(0,15)")
print("scrollables:", json.dumps(sc))
# the add new item card location
card = js("(()=>{const els=Array.from(document.querySelectorAll('[aria-label=\"Add new item\"], [role=gridcell], [role=button]')).filter(e=>/add new item/i.test(e.getAttribute('aria-label')||e.innerText||'')); return els.map(e=>{const r=e.getBoundingClientRect();return {t:(e.getAttribute('aria-label')||e.innerText||'').slice(0,20),x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width),h:Math.round(r.height)}})})()")
print("add-new-item candidates:", json.dumps(card))