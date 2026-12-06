#!/usr/bin/env python3
"""Resolve uncertain/failed nudge sends: open each thread, check if message landed."""
import sys, os, time, json
BASE = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent'
sys.path.insert(0, BASE)
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C

LEADS = [
    {"name": "Aka Atins", "user_id": 3299581, "chat_url": "/profile-messages/3299581_?utm_source=from_leads"},
    {"name": "CRADOCK Tv", "user_id": 1595141, "chat_url": "/profile-messages/1595141_?utm_source=from_leads"},
    {"name": "David Mawufemor Tsatsaku", "user_id": 6755722, "chat_url": "/profile-messages/6755722_?utm_source=from_leads"},
    {"name": "Kwadwo", "user_id": 6588652, "chat_url": "/profile-messages/6588652_?utm_source=from_leads"},
    {"name": "kwame annor", "user_id": 5447769, "chat_url": "/profile-messages/5447769_?utm_source=from_leads"},
    {"name": "Benjamin Akwei Junior", "user_id": 3636483, "chat_url": "/profile-messages/3636483_?utm_source=from_leads"},
]

# Load queue to get exact chat_url + message for each
q = json.load(open(os.path.join(BASE, 'nudge_queue.json'), encoding='utf-8'))
by_uid = {str(x.get('user_id')): x for x in q}

C.connect(substr='jiji.com.gh', exclude_substr=None)

for lead in LEADS:
    uid = str(lead['user_id'])
    row = by_uid.get(uid)
    if not row:
        print(f"=== {lead['name']} | NO QUEUE ROW (already pruned?)", flush=True)
        continue
    chat_url = row.get('chat_url') or lead['chat_url']
    msg = row.get('message') or ''
    try:
        C.goto_url('https://jiji.com.gh' + chat_url)
        try:
            C.wait_for_load()
        except Exception:
            pass
        time.sleep(6)
        # read room wrapper text
        room = C.js("(() => { const r=document.querySelector('.qa-messenger-room-wrapper'); return r ? r.innerText : document.body.innerText; })()")
        txt = room or ''
        has_cta = '0204252252' in txt
        # check a distinctive fragment: the CTA line or first 30 chars of msg
        frag = msg[:40]
        has_msg = frag in txt or any(k in txt for k in ['still available', 'still looking', 'position you enquired', 'job/position'])
        # first line = recipient header
        first = txt.strip().split('\n')[0][:60] if txt.strip() else ''
        print(f"=== {lead['name']} (uid {uid})", flush=True)
        print(f"   header: {first}", flush=True)
        print(f"   hasCta={has_cta} hasMsgFragment={has_msg} bodylen={len(txt)}", flush=True)
    except Exception as e:
        print(f"=== {lead['name']} | ERROR {str(e)[:120]}", flush=True)
    time.sleep(4)
