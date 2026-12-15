from wa_cdp_run import js
import json, time
for k in range(8):
    state = json.dumps(js("""(() => {
      const b=[...document.querySelectorAll('div[role=button],button')].find(e=>e.offsetParent!==null&&(e.textContent||'').trim()==='Add to catalogue');
      return { dis:b? b.getAttribute('aria-disabled'):'nobtn',
               blobimg: document.querySelectorAll('img[src^=blob],"img[src*=data:image]"').length,
               preview: (()=>{const p=[...document.querySelectorAll('[data-testid=preview-image], [role=img], .v06rdw7')].filter(e=>e.offsetParent!==null).length; return p})() };
    })()"""))
    print(f"t={k*3}s commitState={state}")
    time.sleep(3)
# reload image input content check
print("photos to upload area:", js("""(() => {
  const a=document.querySelectorAll('input[type=file][accept*=image]')[0];
  return a? JSON.stringify({files:a.files.length, names:Array.from(a.files).map(f=>f.name)}) : 'no-input';
})()"""))