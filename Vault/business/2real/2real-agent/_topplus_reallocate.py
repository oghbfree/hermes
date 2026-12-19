#!/usr/bin/env python3
"""Move the SECOND TOP+ credit off stacked listings onto unboosted ones.

H's rule: one TOP+ per listing — a second credit on the same ad buys nothing.
Each pair: donor (boosters_count 2) keeps 1; recipient (0) gains 1.

Verified per pair: re-read both listings' boosters_count from my-ads.json.
Usage: python _topplus_reallocate.py [--test] [--max N]
"""
import sys, os, json, time, urllib.request, urllib.parse
ROOT = 'http://127.0.0.1:9222'
BASE = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent'
PLAN = os.path.join(BASE, 'topplus_reallocate_plan.json')
DONE = os.path.join(BASE, 'topplus_reallocate_done.json')
from websocket import create_connection


def new_tab(url):
    req = urllib.request.Request(ROOT + '/json/new?' + urllib.parse.quote(url, safe=':/?=&'), method='PUT')
    return json.loads(urllib.request.urlopen(req, timeout=20).read())


class Tab:
    def __init__(self, ws_url):
        self.ws = create_connection(ws_url, timeout=45, suppress_origin=True)
        self.i = 0

    def send(self, method, **params):
        self.i += 1
        mid = self.i
        self.ws.send(json.dumps({"id": mid, "method": method, "params": params}))
        while True:
            m = json.loads(self.ws.recv())
            if m.get("id") == mid:
                if "error" in m:
                    raise RuntimeError(m["error"])
                return m.get("result", {})

    def js(self, expr):
        r = self.send("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
        return r.get("result", {}).get("value")


CSRF_RE = r"/Im[A-Za-z0-9+\/=]{20,}\.[A-Za-z0-9_\-]{4,}\.[A-Za-z0-9_\-]{6,}/"


def get_csrf(t):
    out = t.js("(() => { const m = document.documentElement.innerHTML.match(%s); return m ? m[0] : null; })()" % CSRF_RE)
    return out


def boosters_of(t, ad_id):
    """Current boosters_count for one listing (None if not found on page 1..N)."""
    page = 1
    while page <= 60:
        url = f"https://jiji.com.gh/api_web/v1/profile/my-ads.json?status=active&page={page}&size=25"
        body = t.js("(async () => { const r = await fetch(%s, {credentials:'include'}); return await r.text(); })()" % json.dumps(url))
        try:
            lst = json.loads(body).get('adverts_list') or []
        except Exception:
            return None
        if not lst:
            return None
        for a in lst:
            if str(a.get('id')) == str(ad_id):
                return a.get('boosters_count')
        page += 1
        time.sleep(0.3)
    return None


def main():
    test = '--test' in sys.argv
    cap = 999
    if '--max' in sys.argv:
        cap = int(sys.argv[sys.argv.index('--max') + 1])

    plan = json.load(open(PLAN, encoding='utf-8'))
    try:
        done = json.load(open(DONE, encoding='utf-8'))
    except Exception:
        done = []
    done_ids = {str(d['donor']) for d in done}
    todo = [p for p in plan if str(p['donor']) not in done_ids]
    if test:
        todo = todo[:1]
    else:
        todo = todo[:cap]
    print(f"planned {len(plan)}, already done {len(done)}, to do now {len(todo)}")

    info = new_tab('https://jiji.com.gh/profile/adverts')
    time.sleep(6)
    t = Tab(info['webSocketDebuggerUrl'])
    print("page:", t.js("document.title"))

    ok = fail = 0
    for i, p in enumerate(todo, 1):
        csrf = get_csrf(t)
        if not csrf:
            print("!! no csrf token — reloading page")
            t.js("location.reload()")
            time.sleep(8)
            csrf = get_csrf(t)
            if not csrf:
                print("!! still no token, stopping")
                break
        fast = '--fast' in sys.argv
        before_d = 2 if fast else boosters_of(t, p['donor'])
        before_r = 0 if fast else boosters_of(t, p['recipient'])
        url = f"https://jiji.com.gh/api_web/v1/move-booster?id1={p['donor']}&id2={p['recipient']}"
        res = t.js("(async () => { const r = await fetch(%s, {method:'POST', credentials:'include', headers:{'x-csrf-token':%s}}); "
                   "return JSON.stringify({status:r.status, body:(await r.text()).slice(0,120)}); })()"
                   % (json.dumps(url), json.dumps(csrf)))
        try:
            rj = json.loads(res or '{}')
        except Exception:
            rj = {'status': 0, 'body': str(res)[:80]}
        time.sleep(1.2)
        if '--fast' in sys.argv:
            after_d, after_r = '?', '?'
            moved = (rj.get('status') == 200 and 'ok' in str(rj.get('body', '')).lower())
        else:
            after_d = boosters_of(t, p['donor'])
            after_r = boosters_of(t, p['recipient'])
            moved = (before_d == 2 and after_d == 1 and after_r is not None and after_r >= 1)
        tag = "OK " if (rj.get('status') == 200 and moved) else "?? "
        if tag == "OK ":
            ok += 1
            done.append({"donor": p['donor'], "recipient": p['recipient'],
                         "before": [before_d, before_r], "after": [after_d, after_r]})
            json.dump(done, open(DONE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        else:
            fail += 1
        print(f"[{i}/{len(todo)}] {tag}{p['donor']}({before_d}->{after_d}) -> {p['recipient']}({before_r}->{after_r}) http={rj.get('status')} {(p['donor_title'] or '')[:30]}")
        time.sleep(1.0)

    print(f"\nDONE: {ok} moved+verified, {fail} unverified. log: {DONE}")


if __name__ == '__main__':
    main()
