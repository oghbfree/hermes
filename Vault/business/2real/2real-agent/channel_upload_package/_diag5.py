from wa_cdp_run import js, cdp
import json
# enumerate ALL file inputs with visibility + rect
r = json.dumps(js("""(() => Array.from(document.querySelectorAll('input[type=file]')).map((f,i)=>{
  const r=f.getBoundingClientRect();
  return {i, accept:f.accept, off:!!f.offsetParent, x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width),h:Math.round(r.height), id:f.id, cls:(f.className||'').toString().slice(0,30)};
}))()"""))
print("file inputs:", r)
# Look for the upload preview tile / "Add images" clickable area
r2 = json.dumps(js("""(() => {
  const els=[...document.querySelectorAll('[role=button],button,[tabindex],div')].filter(e=>e.offsetParent!==null);
  const hit=els.filter(e=>/add images|upload|add photo|add photos/i.test(e.getAttribute('aria-label')||e.getAttribute('data-testid')||e.getAttribute('title')||''));
  return hit.slice(0,6).map(e=>{const r=e.getBoundingClientRect();return{t:(e.getAttribute('aria-label')||e.getAttribute('data-testid')||'').slice(0,20),x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width),h:Math.round(r.height)}});
})()"""))
print("add-images areas:", r2)
# sample of page img srcs
r3 = js("""(() => Array.from(document.querySelectorAll('img')).map(i=>i.src.slice(0,40)).slice(0,15))()""")
print("img sources:", r3)