#!/usr/bin/env python3
"""Reconcile failed/uncertain nudge sends: open each unsent lead's thread and check
whether the nudge message actually landed (avoid double-nudge). If delivered, log to
sent log + drop from queue. If not, leave in queue for retry.

Checks for the message's distinctive content: 'Hi <name>' greeting + CTA phone.
"""
import sys, os, time, json
BASE = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent'
sys.path.insert(0, BASE)
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C

QUEUE = os.path.join(BASE, 'nudge_queue.json')
SENT = os.path.join(BASE, 'nudge_sent_log.json')
CTA = '0204252252'

def load(p):
    return json.load(open(p, encoding='utf-8'))
def save(p, obj):
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, p)

sent = load(SENT)
ss = {str(x.get('user_id')) for x in sent}
queue = load(QUEUE)
unsent = [l for l in queue if str(l.get('user_id')) not in ss]
print("Reconciling unsent leads:", [(l.get('name'), l.get('user_id')) for l in unsent])

try:
    C.connect(substr='jiji.com.gh', exclude_substr=None)
    print("connected OK")
except Exception as e:
    print("CONNECT FAIL:", e)
    sys.exit(1)

import datetime
now = lambda: datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
newly_logged = []
left = []
for l in unsent:
    name = (l.get('name') or '').strip()
    chat = l.get('chat_url') or ''
    if not chat or not name:
        left.append((l.get('name'), 'no-chat/name'))
        continue
    try:
        C.goto_url('https://jiji.com.gh' + chat)
        try: C.wait_for_load()
        except: pass
        time.sleep(6)
        probe = C.js("(() => { const t=(document.body.innerText||''); return JSON.stringify({hasHi:t.includes(%s), hasCta:(t.includes(%s))}); })()" % (json.dumps('Hi '+name), json.dumps(CTA)))
        import json as J
        try:
            v = J.loads(probe or '{}')
        except:
            v = {}
        if v.get('hasHi') and v.get('hasCta'):
            sent.append({"name": name, "user_id": l.get('user_id'),
                         "chat_id": str(l.get('user_id')) + '_' + str(l.get('advert_id') or ''),
                         "timestamp": now(), "state": "sent",
                         "msg": (l.get('message') or '')[:80], "via": "reconcile"})
            save(SENT, sent)
            queue = [x for x in queue if str(x.get('user_id')) != str(l.get('user_id'))]
            save(QUEUE, queue)
            newly_logged.append((name, 'DELIVERED->logged'))
            print(f"  DELIVERED -> logged: {name}")
        else:
            left.append((name, probe))
            print(f"  NOT in thread, leave for retry: {name} | {probe}")
    except Exception as e:
        left.append((name, str(e)[:80]))
        print(f"  ERROR checking {name}: {e}")
print("\nNEWLY LOGGED:", [n for n,_ in newly_logged])
print("LEFT IN QUEUE:", [(n,st) for n,st in left])
print("sent log rows now:", len(load(SENT)))
print("queue rows now:", len(load(QUEUE)))