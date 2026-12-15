from wa_cdp_run import js, cdp
import json, base64
# Full innerText of drawer region
txt = js("(document.body.innerText||'')")
i = txt.find('Add to catalogue')
print("--- drawer region text ---")
print(txt[i:i+900].replace("\n"," | "))
# Are there price input fields?
print("input[type]s in drawer:", json.dumps(js("""(() => Array.from(document.querySelectorAll('input')).filter(e=>e.offsetParent!==null).map(e=>({t:e.type,ph:e.getAttribute('placeholder')||'',aria:e.getAttribute('aria-label')||''})))()""")))
# More fields expander?
print("has 'More fields':", "More fields" in txt)
# editable contenteditable list
print("contenteditables:", json.dumps(js("""(() => Array.from(document.querySelectorAll('div[contenteditable=true]')).filter(e=>e.offsetParent!==null).map(e=>({a:e.getAttribute('aria-label'),t:(e.innerText||'').slice(0,20)})))()""")))
# screenshot
shot = cdp('Page.captureScreenshot', format='png')
if shot.get('result',{}).get('data'):
    open(r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package\_drawer.png','wb').write(base64.b64decode(shot['result']['data']))
    print("saved drawer png")