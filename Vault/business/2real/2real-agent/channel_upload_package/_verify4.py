from wa_cdp_run import js, cdp
import json, time
# current body — is drawer/data fine
b=(js("(document.body.innerText||'')") or "")
print("bodylen:",len(b))
# search all text for Wickes and Masters — count occurrences
import re
kw="Wickes Simeto"
idx=[m.start() for m in re.finditer(kw,b)]
print("Wickes occurrences:", idx)
for i in idx[:5]:
    print("  ctx:", b[max(0,i-40):i+40].replace("\n"," "), "| src-before:", b[max(0,i-120):i-40][-60:].replace("\n"," "))
# Are we in All items grid? body has category header 'All items'
print("has 'All items':","All items" in b)
i=b.find("All items")
print("allitems ctx:", b[i-20:i+100].replace("\n"," "))