from wa_cdp_run import js, cdp, _send
import json
# Is drawer open?
print("drawer has 'Add images':", js("document.body.innerText.includes('Add images')"))
print("has contenteditable Name:", js("(() => [...document.querySelectorAll('div[contenteditable=true][aria-label=Name]')].length)()"))
# file inputs
print("file inputs:", json.dumps(js("""(() => Array.from(document.querySelectorAll('input[type=file]')).map(f=>({accept:f.accept, cls:(f.className||'').slice(0,40), off:!!f.offsetParent})))()""")))
# image preview areas inside drawer: any img elements or "upload" text
print("imgs on page:", js("document.querySelectorAll('img').length"))
# body around Add images
b=js("(document.body.innerText||'')")
i=b.find('Add images')
print("--- around Add images ---")
print(b[max(0,i-200):i+300].replace("\n"," | ") if i!=-1 else "no Add images text")
# any error/toast
print("toast Item saved:", "Item saved" in b, "| toast Err:", js("(() => (document.body.innerText.match(/couldn.t add|error|failed|not saved/i)||['none'])[0])()"))