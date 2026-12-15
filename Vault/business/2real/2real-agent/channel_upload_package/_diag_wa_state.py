from wa_cdp_run import js, attach_wa_tab, list_tabs, TAB, WS, CDP_HTTP
import json, os
print("TAB:", TAB["title"][:80])
body = (js("document.body.innerText") or "")
print("bodylen:", len(body))
print("head:", body[:200].replace("\n"," "))
# any drawer open?
n = js("document.querySelectorAll('[role=dialog], div[data-testid=catalog-item-drawer], div[role=application]').length")
print("dialogs-ish:", n)
# Tools/Catalogue rail visible?
tools = js("(document.querySelector('[aria-label=Tools]')||{}).getBoundingClientRect? JSON.stringify(document.querySelector('[aria-label=Tools]').getBoundingClientRect()): 'none'")
print("tools rect:", tools)
# commit buttons disabled?
disa = js("Array.from(document.querySelectorAll('button')).filter(b=>/add to catalogue|save/i.test((b.getAttribute('aria-label')||'')+(b.innerText||''))).map(b=>({t:(b.getAttribute('aria-label')||b.innerText||'').slice(0,30), dis:b.getAttribute('aria-disabled'), r: (()=>{const x=b.getBoundingClientRect();return [Math.round(x.x),Math.round(x.y)]})()}))")
print("commit btns:", json.dumps(disa))
# imgs on page
imgs = js("document.querySelectorAll('img[data-testid]').length")
print("imgs:", imgs)