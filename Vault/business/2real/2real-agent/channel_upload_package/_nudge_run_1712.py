"""Send due nudges for 2026-12-17 run via guarded _fb_reply3.py; mark only on SENT."""
import subprocess, sys, os, json, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg); sys.path.insert(0, os.path.dirname(pkg))
from fb_sales_ops import BuyerThreads
PY = r'C:\Users\User\AppData\Local\Programs\Python\Python314\python.exe'
bt = BuyerThreads()
due = bt.due_for_nudge()
print("DUE:", [(d.get('id')) for d in due])
targets = [
    ("michael-x200ma-800", "Michael", None),
    ("barbara-stainless-steel-table-top", "Barbara", None),
    ("nana-asus-x200ma", "Nana", None),
    ("nyoja-minelab-go-find-22", "Nyoja", None),
]
statuses = {}
for tid, buyer_kw, custom in targets:
    t = next((x for x in due if x.get("id") == tid), None)
    if t is None:
        statuses[tid] = "NOT_DUE"; continue
    n = (t.get("nudges_sent") or 0) + 1
    text = custom or bt.nudge_text(t, n)
    print(f"SENDING nudge {n} to {buyer_kw} for {tid}")
    r = subprocess.run([PY, os.path.join(pkg, "_fb_reply3.py"), buyer_kw, text],
                       capture_output=True, text=True, timeout=180, cwd=pkg)
    out = (r.stdout or "") + (r.stderr or "")
    tail = [ln for ln in out.splitlines() if ln.startswith("RESULT") or ln.startswith("HEADER")]
    print(f"  tail={tail}")
    print("  last:", out.strip().splitlines()[-1][:120] if out.strip() else "NO_OUTPUT")
    if "RESULT: SENT" in out:
        bt = BuyerThreads(); bt.mark_nudged(tid); statuses[tid] = "MARKED"
    else:
        statuses[tid] = "NOT_SENT"
    time.sleep(10)
print("\nNUDGE SUMMARY:")
for tid, s in statuses.items():
    print(f"  {tid}: {s}")