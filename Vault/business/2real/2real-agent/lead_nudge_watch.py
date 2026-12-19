#!/usr/bin/env python3
"""lead_nudge_watch.py — wait out the Jiji Cloudflare challenge, then harvest + nudge.

Opens a fresh jiji tab on the business browser, polls until the Cloudflare
"Just a moment..." interstitial clears, then:
    1. runs nudge_harvest.py --max 60   (pull contact views / saved ads / chats)
    2. runs nudge_send.py  --max 60     (send, with CTA-in-thread one-nudge guard)

Every step is appended to lead_nudge_watch.log so progress survives a timeout.
Usage: python lead_nudge_watch.py [--max-wait-min 45]
"""
import sys, os, json, time, urllib.request, urllib.parse, subprocess

BASE = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent'
ROOT = 'http://127.0.0.1:9222'
PY = sys.executable
LOG = os.path.join(BASE, 'lead_nudge_watch.log')
from websocket import create_connection


def log(msg):
    line = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(line + '\n')


class Tab:
    def __init__(self, ws_url):
        self.ws = create_connection(ws_url, timeout=25, suppress_origin=True)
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

    def close(self):
        try:
            self.ws.close()
        except Exception:
            pass


def new_jiji_tab():
    url = 'https://jiji.com.gh/profile/my-clients'
    req = urllib.request.Request(ROOT + '/json/new?' + urllib.parse.quote(url, safe=':/?=&'), method='PUT')
    info = json.loads(urllib.request.urlopen(req, timeout=20).read())
    return Tab(info['webSocketDebuggerUrl'])


def is_clear(t):
    """STRICT gate: the leads API must return real JSON, not a Cloudflare page.

    A title check is not enough — the interstitial title flickers during the JS
    handshake, so an earlier version 'passed' while still blocked and burned a run.
    """
    try:
        body = t.js(
            "(async () => { try { const r = await fetch('https://jiji.com.gh/api_web/v1/potential-clients?type=56',"
            " {credentials:'include'}); let txt = await r.text();"
            " let ok = false; try { const j = JSON.parse(txt); ok = !!(j && j.result); } catch(e) {}"
            " return JSON.stringify({status: r.status, ok: ok}); } catch(e) { return JSON.stringify({status: 0, ok: false}); } })()"
        )
        d = json.loads(body or '{}')
        return d.get('status') == 200 and d.get('ok') is True
    except Exception:
        return False


def run(cmd):
    log('RUN: ' + ' '.join(cmd))
    p = subprocess.run(cmd, cwd=BASE, capture_output=True, text=True, timeout=3600)
    out = (p.stdout or '')[-4000:]
    err = (p.stderr or '')[-1500:]
    log(f'  exit={p.returncode}')
    for line in out.strip().splitlines()[-25:]:
        log('  | ' + line[:200])
    if err.strip():
        for line in err.strip().splitlines()[-8:]:
            log('  ! ' + line[:200])
    return p.returncode


def main():
    max_wait = 45
    if '--max-wait-min' in sys.argv:
        try:
            max_wait = int(sys.argv[sys.argv.index('--max-wait-min') + 1])
        except Exception:
            pass

    log(f'=== watcher start (max wait {max_wait} min) ===')
    deadline = time.time() + max_wait * 60
    t = None
    cleared = False
    while time.time() < deadline:
        try:
            if t is None:
                t = new_jiji_tab()
                t.send('Page.bringToFront')
                log('opened fresh jiji tab')
            if is_clear(t):
                cleared = True
                break
            # reload every 5th poll to re-trigger the challenge handshake
            log('still challenged')
        except Exception as e:
            log(f'poll error: {str(e)[:100]}')
            t = None
        time.sleep(60)

    if not cleared:
        log('=== GAVE UP: Cloudflare still challenging after wait ===')
        return 3

    log('CLOUDFLARE CLEARED — starting harvest')
    if t:
        t.close()

    rc = run([PY, 'nudge_harvest.py', '--max', '60'])
    log(f'harvest exit {rc}')

    rc = run([PY, 'nudge_send.py', '--max', '60'])
    log(f'send exit {rc}')

    log('=== watcher done ===')
    return 0


if __name__ == '__main__':
    sys.exit(main())
