"""Probe the FB session identity via CDP: cookies c_user / i_user / xs on a facebook tab."""
import sys, os, json, time
pkg = r'C:\Users\User\.hermes\workspace\Vault\business\2real\2real-agent\channel_upload_package'
sys.path.insert(0, pkg)
import cdp_harness as C

# Ensure we're on a facebook tab
C.js("window.location.href") if False else None

# Read cookies via document.cookie
try:
    cookie = C.js("document.cookie")
    print("COOKIE_DOC:", (cookie or "")[:600])
except Exception as e:
    print("cookie err:", repr(e))

# Network.getAllCookies via CDP
try:
    ck = C.get_cookies() if hasattr(C, 'get_cookies') else None
    if ck is None:
        print("NO get_cookies helper")
except Exception as e:
    print("get_cookies err:", repr(e))

# Report current URL
try:
    print("URL:", C.js("location.href"))
except Exception as e:
    print("url err:", repr(e))
