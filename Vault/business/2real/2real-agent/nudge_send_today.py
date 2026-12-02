#!/usr/bin/env python3
"""nudge_send_today.py — one-off driver for 2026-12-01 cron run.

Reuses nudge_send.py's PROVEN send_one() (goto chat_url -> focus composer ->
insert text -> single Enter -> verify composer empty + text in thread) and its
per-item timeout-proof logging. Excludes leads in SKIP_USER_IDS (job ads that
nudge_harvest mis-tagged as 'goods' with a goods-frame price message — never
force a goods-price nudge onto a job ad; leave unsent so harvest produces
job-appropriate copy). Cap 50/day, pace ~30s.
"""
import sys, os, time, json
from datetime import datetime

BASE = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent'
sys.path.insert(0, BASE)
import nudge_send as NS  # noqa: E402  (provides send_one + CTA constants)

QUEUE = NS.QUEUE
SENT = NS.SENT

# Job ads mis-tagged as goods: skip sending this run (correct copy via harvest)
SKIP_USER_IDS = {5768519}  # Appiah David - Elite Construction Team Wanted (JOB)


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


def main():
    cap = 50
    if '--max' in sys.argv:
        try:
            cap = int(sys.argv[sys.argv.index('--max') + 1])
        except Exception:
            pass

    sent = load(SENT)
    sent_ids = {str(x.get('user_id')) for x in sent if x.get('user_id')} | \
               {str(x.get('chat_id') or '').split('_')[0] for x in sent if x.get('chat_id')}
    queue = load(QUEUE)
    skip_str = {str(u) for u in SKIP_USER_IDS}
    todo = [x for x in queue
            if x.get('chat_url') and str(x.get('user_id')) not in sent_ids
            and str(x.get('user_id')) not in skip_str]
    todo = todo[:cap]

    ok = skipped = failed = 0
    print(f"TODO: {len(todo)} nudgable leads (cap {cap})", flush=True)

    NS.C.connect(substr='jiji.com.gh', exclude_substr=None)
    NS.C.goto_url('https://jiji.com.gh/profile/my-clients')
    try:
        NS.C.wait_for_load()
    except Exception:
        pass
    time.sleep(3)

    for i, lead in enumerate(todo):
        rc, detail = NS.send_one(lead)
        print(f"[{i + 1}/{len(todo)}] {rc}: {lead.get('name', '')} | {detail[:70]}", flush=True)
        if rc == 'ok':
            ok += 1
            sent.append({
                "name": lead.get('name', ''), "user_id": lead.get('user_id'),
                "chat_id": str(lead.get('user_id')) + '_' + str(lead.get('advert_id') or ''),
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "state": "sent", "msg": (lead.get('message') or '')[:80],
            })
            save(SENT, sent)
            queue = [x for x in queue if str(x.get('user_id')) != str(lead.get('user_id'))]
            save(QUEUE, queue)
        elif rc == 'skip':
            skipped += 1
        else:
            failed += 1
        if i < len(todo) - 1:
            time.sleep(28 if rc == 'ok' else 12)

    print(f"\nDONE: {ok} sent, {skipped} skipped, {failed} failed. Queue now {len(load(QUEUE))}", flush=True)
    return 0 if failed == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
