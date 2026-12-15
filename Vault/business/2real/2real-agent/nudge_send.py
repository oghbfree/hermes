#!/usr/bin/env python3
"""nudge_send.py — send nudges from nudge_queue.json to Jiji leads, verified.

Uses the PROVEN send mechanic (verified 22/10/26 on chang wan):
  goto chat_url -> focus contenteditable composer -> insert message text ->
  single keydown+keyup Enter -> verify composer empty + message text in thread ->
  append to nudge_sent_log.json + remove from queue (timeout-proof per-item).

Cap: NATE default 50/day (system ceiling). Pace ~30s between sends (anti-velocity).

Usage: python nudge_send.py [--max 50] [--dry N]
"""
import sys, os, time, json, subprocess
from datetime import datetime

BASE = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent'
sys.path.insert(0, BASE)
os.environ['FB_CDP_URL'] = 'http://127.0.0.1:9222'
import cdp_harness as C

QUEUE = os.path.join(BASE, 'nudge_queue.json')
SENT = os.path.join(BASE, 'nudge_sent_log.json')
CTA = '0204252252'

COMP = '.qa-messenger-send-message-textarea[contenteditable=true], .b-messenger-input[contenteditable=true]'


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


def is_verified(entry):
    """True only when the log entry carries real proof the message landed in the thread.

    The November/December agent-driven runs logged {state: 'sent'} with NO verification,
    which produced ~1,100 unproven entries. Those blocked re-sends permanently, so Jiji's
    own lead dashboard kept showing untouched leads the log called done.
    """
    v = entry.get('verified')
    if isinstance(v, dict):
        return bool(v.get('inThread'))
    if isinstance(v, str):
        s = v.lower().replace(' ', '')
        return '"inthread":true' in s
    return entry.get('state') == 'verified'


def send_one(lead):
    """Send one nudge. Returns ('ok'|'already'|'skip'|err, detail)."""
    chat_url = lead.get('chat_url') or ''
    uid = lead.get('user_id')
    # contact_view leads often arrive with an empty chat_url; the URL is derivable
    if not chat_url and uid and lead.get('advert_id'):
        chat_url = '/profile-messages/%s_%s?utm_source=from_leads' % (uid, lead['advert_id'])
    if not chat_url or not uid:
        return 'skip', 'no chat_url/user_id'
    msg = lead.get('message') or ''
    if not msg:
        msg = f"Hi {lead.get('name','')}! The {lead.get('item','item')} is available — pickup Oyarifa or Dome, delivery arranged. WhatsApp {CTA}. Ready to assist!"
    try:
        C.goto_url('https://jiji.com.gh' + chat_url)
        try: C.wait_for_load()
        except Exception: pass
        time.sleep(5)
        # RECIPIENT-MISMATCH guard (critical, 27/10/26): assert the open room's header
        # matches this lead BEFORE typing. Jiji's SPA can show a stale cached room whose
        # header is a DIFFERENT lead than the URL navigated to.
        # 15/12/26: harvested leads can carry a literal 'None' surname ("Holy None"), so the
        # full-name header guard never matched. Guard on the FIRST name only.
        name = ((lead.get('name') or '').strip().split() or [''])[0]
        if name.lower() == 'none': name = ''
        if name:
            guard = "(() => { const w=document.querySelector('.qa-messenger-room-wrapper'); if(!w) return 'NOROOM'; const t=(w.innerText||''); return t.includes(%s); })()" % json.dumps(name)
            g = C.js(guard)
            if g is not True:
                return 'fail', f'room header mismatch (guard: {g})'
        # open thread if not auto (click the room row)
        if C.js(f"(() => !!document.querySelector('{COMP}'))()") is not True:
            # find a clickable element containing the lead name and click it
            C.js("""(() => {
              const el=[...document.querySelectorAll('div,li,a,span')].find(e=>(e.innerText||'').trim().startsWith(%s) && e.offsetParent!==null);
              if(!el) return; const rc=el.getBoundingClientRect(); const ME=t=>new MouseEvent(t,{bubbles:true,cancelable:true,view:window,clientX:rc.x+rc.width/2,clientY:rc.y+rc.height/2}); ['mousedown','mouseup','click'].forEach(t=>el.dispatchEvent(ME(t)));
            })()""" % json.dumps(lead.get('name','')))
            time.sleep(4)
        # ALREADY-SENT guard: if our CTA is already in this thread we have nudged this lead
        # before, whatever the log claims. Mark done and never send twice (H's one-nudge rule).
        ALREADY = "(() => { const t=(document.body.innerText||''); return t.includes(%s); })()" % json.dumps(CTA)
        if C.js(ALREADY) is True:
            return 'already', 'CTA already in thread'
        # set text
        SET = "(() => { const c=document.querySelector('%s'); if(!c) return 'NOCOMP'; c.focus(); c.innerHTML=''; c.appendChild(document.createTextNode(%s)); c.dispatchEvent(new InputEvent('input',{bubbles:true})); return c.innerText.length>0?'OK-BUT-PLACEHOLDER':'empty'; })()" % (COMP, json.dumps(msg))
        # fix placeholder: return len count properly
        SET = "(() => { const c=document.querySelector('%s'); if(!c) return 'NOCOMP'; c.focus(); c.innerHTML=''; c.appendChild(document.createTextNode(%s)); c.dispatchEvent(new InputEvent('input',{bubbles:true})); return 'SET-'+c.innerText.length; })()" % (COMP, json.dumps(msg))
        r = C.js(SET)
        if not r or not str(r).startswith('SET-'):
            return 'fail', f'set text: {r}'
        time.sleep(1.2)
        # single Enter
        ENT = "(() => { const c=document.querySelector('%s'); if(!c) return 'NOCOMP'; const kd=new KeyboardEvent('keydown',{key:'Enter',code:'Enter',which:13,keyCode:13,bubbles:true,cancelable:true}); const ku=new KeyboardEvent('keyup',{key:'Enter',code:'Enter',which:13,keyCode:13,bubbles:true,cancelable:true}); c.dispatchEvent(kd); c.dispatchEvent(ku); return (c.innerText||'').trim().length===0?'EMPTY':'HAS-'+c.innerText.length; })()" % COMP
        r2 = C.js(ENT)
        time.sleep(4)
        # verify
        # 15/12/26: the composed message greets by FIRST NAME ("Hi Joseph!") but this check
        # looked for the full name ("Hi Joseph Amansan"), so a successful send was scored
        # 'uncertain' and re-attempted on the next run. Accept either form.
        _fname = ((lead.get('name') or '').split() or [''])[0]
        VER = "(() => { const comps=document.querySelectorAll('%s'); const empty=[...comps].every(e=>!(e.innerText||'').trim()); const hasCta=(document.body.innerText||'').includes('%s'); const t=(document.body.innerText||''); const hasName=t.includes('Hi %s')||t.includes('Hi %s'); return JSON.stringify({compEmpty:empty,hasCta:hasCta,hasName:hasName}); })()" % (COMP, CTA, lead.get('name',''), _fname)
        v = C.js(VER)
        try:
            vj = json.loads(v or '{}')
            if vj.get('compEmpty') and vj.get('hasCta') and vj.get('hasName'):
                return 'ok', 'verified in thread'
            return 'uncertain', f'verify: {v}'
        except Exception:
            return 'uncertain', f'verify parse: {v}'
    except Exception as e:
        return 'fail', str(e)[:120]


def main():
    cap = 50
    if '--max' in sys.argv:
        try: cap = int(sys.argv[sys.argv.index('--max')+1])
        except Exception: pass
    dry = 0
    if '--dry' in sys.argv:
        try: dry = int(sys.argv[sys.argv.index('--dry')+1])
        except Exception: dry = 1

    sent = load(SENT)
    # ONLY verified log entries count as done. The ~1,100 unverified entries written by the
    # agent-driven runs are re-checked against the room itself before anything is sent, so a
    # lead is never double-nudged but also never silently skipped.
    verified_ids = {str(x.get('user_id')) for x in sent if x.get('user_id') and is_verified(x)}
    verified_ids |= {str(x.get('chat_id') or '').split('_')[0] for x in sent if x.get('chat_id') and is_verified(x)}
    logged_ids = {str(x.get('user_id')) for x in sent if x.get('user_id')}
    # H's live manual negotiations are off-limits (nudge_leads.json = hot leads)
    hot = load(os.path.join(BASE, 'nudge_leads.json'))
    hot_ids = set()
    if isinstance(hot, list):
        hot_ids = {str(x.get('user_id')) for x in hot if isinstance(x, dict) and x.get('user_id')}
    elif isinstance(hot, dict):
        hot_ids = {str(k) for k in hot.keys()}
    queue = load(QUEUE)
    todo = [x for x in queue
            if x.get('user_id')
            and str(x.get('user_id')) not in verified_ids
            and str(x.get('user_id')) not in hot_ids]
    recheck = [x for x in todo if str(x.get('user_id')) in logged_ids]

    ok = skipped = failed = already = 0
    print(f"TODO: {len(todo)} leads need attention (cap {cap}); {len(recheck)} of them were logged but never verified")

    C.connect(substr='jiji.com.gh', exclude_substr=None)
    # ensure on a jiji page first
    C.goto_url('https://jiji.com.gh/profile/my-clients')
    try: C.wait_for_load()
    except Exception: pass
    time.sleep(3)

    sent_this_run = []
    for i, lead in enumerate(todo[:cap]):
        if dry and len(sent_this_run) >= dry:
            print(f"[DRY stopping at {dry}] remaining would send {len(todo[:cap])-dry}")
            break
        rc, detail = send_one(lead)
        print(f"[{i+1}/{min(len(todo),cap)}] {rc}: {lead.get('name','')} | {detail[:60]}")
        if rc in ('ok', 'already'):
            if rc == 'ok':
                ok += 1
                sent_this_run.append(lead)
            else:
                already += 1
            sent.append({
                "name": lead.get('name',''), "user_id": lead.get('user_id'),
                "chat_id": str(lead.get('user_id')) + '_' + str(lead.get('advert_id') or ''),
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "state": "verified",
                "verified": {"inThread": True, "how": "send-verified" if rc == 'ok' else "cta-already-present"},
                "msg": (lead.get('message') or '')[:80],
            })
            save(SENT, sent)
            # drop from queue
            queue = [x for x in queue if str(x.get('user_id')) != str(lead.get('user_id'))]
            save(QUEUE, queue)
        elif rc == 'skip':
            skipped += 1
        else:
            failed += 1
        if i < min(len(todo), cap) - 1 and rc == 'ok':
            time.sleep(28)  # anti-velocity

    print(f"\nDONE: {ok} sent, {already} already-nudged (marked done), {skipped} skipped, {failed} failed. Queue now {len(load(QUEUE))}")
    return 0 if failed == 0 else 1

if __name__ == '__main__':
    sys.exit(main())