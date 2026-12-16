import sys, os, time, json
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C

C.goto_url('https://www.facebook.com/marketplace/inbox')
time.sleep(3)
try: C.wait_for_load()
except Exception: pass
time.sleep(10)

# find the buyer-name node with exact 'Michael' and click its row/ancestor
js_find = """(() => {
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const hits = [];
  while (walker.nextNode()) {
    const n = walker.currentNode;
    const t = (n.textContent||'').trim();
    if ((t === 'Michael' || t.startsWith('Michael')) && t.length < 20) {
      let el = n.parentElement;
      let cur = el;
      for (let i=0;i<6 && cur;i++, cur=cur.parentElement) {
        const txt = (cur.innerText||'');
        if (/Asus|X200MA|Laptop/i.test(txt) && txt.length < 800) { return {found:true, level:i, text: txt.slice(0,300)}; }
      }
      return {found:true, level:-1, text:(el.innerText||'').slice(0,200)};
    }
  }
  return {found:false};
})()"""
r = C.js(js_find)
print('FIND:', json.dumps(r, ensure_ascii=False)[:400])

# direct click on text node parent
js_click = """(() => {
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const n = walker.currentNode;
    const t = (n.textContent||'').trim();
    if (t === 'Michael' && t.length <= 10) {
      let el = n.parentElement;
      const rect = el.getBoundingClientRect();
      if (rect.width === 0) el = el.parentElement;
      const r2 = el.getBoundingClientRect();
      el.dispatchEvent(new MouseEvent('mousedown',{bubbles:true,cancelable:true,view:window,clientX:r2.x+r2.width/2,clientY:r2.y+r2.height/2}));
      el.dispatchEvent(new MouseEvent('mouseup',{bubbles:true,cancelable:true,view:window,clientX:r2.x+r2.width/2,clientY:r2.y+r2.height/2}));
      el.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true,view:window,clientX:r2.x+r2.width/2,clientY:r2.y+r2.height/2}));
      return 'CLICKED';
    }
  }
  return 'NO_MICHAEL';
})()"""
print('CLICK:', C.js(js_click))
time.sleep(10)
txt = C.js('document.body.innerText')
open(r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package\_michael_thread.txt','w',encoding='utf-8').write(txt or '')
print('CHARS:', len(txt or ''))
idx = (txt or '').find('Michael')
print((txt or '')[max(0,idx-1500): idx+2000] if idx>0 else (txt or '')[:1000])
