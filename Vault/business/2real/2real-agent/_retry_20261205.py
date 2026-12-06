#!/usr/bin/env python3
"""Retry the 4 genuinely-undelivered nudges from 05/12 run + log 2 confirmed-delivered uncertains."""
import sys, os, time, json
from datetime import datetime
BASE = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent'
sys.path.insert(0, BASE)
import nudge_send as NS

QUEUE = NS.QUEUE
SENT = NS.SENT


def load(p):
    try:
        return json.load(open(p, encoding='utf-8'))
    except Exception:
        return []


def save(p, obj):
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, p)


def log_sent(sent, lead):
    sent.append({
        "name": lead.get('name', ''), "user_id": lead.get('user_id'),
        "chat_id": str(lead.get('user_id')) + '_' + str(lead.get('advert_id') or ''),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "state": "sent", "msg": (lead.get('message') or '')[:80],
    })
    save(SENT, sent)


# 1) Log the 2 confirmed delivered (thread showed CTA + message) and drop from queue
DELIVERED_UIDS = {'3299581', '1595141'}  # Aka Atins, CRADOCK Tv
sent = load(SENT)
queue = load(QUEUE)
remaining = []
dropped_delivered = 0
for x in queue:
    if str(x.get('user_id')) in DELIVERED_UIDS:
        log_sent(sent, x)
        dropped_delivered += 1
    else:
        remaining.append(x)
save(QUEUE, remaining)
print(f"Logged {dropped_delivered} confirmed-delivered uncertains, queue now {len(remaining)}", flush=True)

# 2) Retry the 4 undelivered
RETRY_UIDS = {'6755722', '6588652', '5447769', '3636483'}  # David Mawufemor Tsatsaku, Kwadwo, kwame annor, Benjamin Akwei Junior
todo = [x for x in remaining if str(x.get('user_id')) in RETRY_UIDS]
print(f"Retrying {len(todo)} undelivered leads", flush=True)

sent_ids = {str(x.get('user_id')) for x in sent} | {str(x.get('chat_id') or '').split('_')[0] for x in sent}
NS.C.connect(substr='jiji.com.gh', exclude_substr=None)
NS.C.goto_url('https://jiji.com.gh/profile/my-clients')
try:
    NS.C.wait_for_load()
except Exception:
    pass
time.sleep(3)

ok = failed = 0
for i, lead in enumerate(todo):
    if str(lead.get('user_id')) in sent_ids:
        print(f"[{i+1}] SKIP (already logged): {lead.get('name')}", flush=True)
        continue
    rc, detail = NS.send_one(lead)
    print(f"[{i+1}/{len(todo)}] {rc}: {lead.get('name','')} | {detail[:70]}", flush=True)
    if rc == 'ok':
        ok += 1
        log_sent(sent, lead)
        queue = [x for x in load(QUEUE) if str(x.get('user_id')) != str(lead.get('user_id'))]
        save(QUEUE, queue)
    else:
        failed += 1
    if i < len(todo) - 1:
        time.sleep(28)

print(f"\nRETRY DONE: {ok} sent, {failed} failed. Queue now {len(load(QUEUE))}", flush=True)
