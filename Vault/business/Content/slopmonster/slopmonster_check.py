#!/usr/bin/env python3
"""
2Real copy linter — wraps SlopMonster (github.com/ItsssssJack/SlopMonster).
Flags AI-tells in customer-facing copy (Jiji listings, WhatsApp captions,
FB descriptions, Status posts) and scores out of 5.

USAGE (via content_tool.py or direct):
  python slopmonster_check.py "<text>"          -> score + flagged tells (exit 1 if <5/5)
  python slopmonster_check.py --text "<text>"   -> same
  python slopmonster_check.py --file <path>     -> read text from a file
  python slopmonster_check.py --silent          -> exit code only (for CI gating)

EXIT CODES:
  0  = 5/5 CLEAN (no scored AI-tells)
  1  = <5/5 (AI tells found — needs de-slopping before shipping)
  If the input is empty, SlopMonster exits 1.

HOW TO WIRE:
  Run this on EVERY customer-facing copy before it ships (Jiji desc, WhatsApp
  caption, FB listing, Status post). If exit != 0, rewrite to remove the flagged
  tells (or run the cleanse prompt via the slopmonster SKILL) and re-check.
"""
import subprocess
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DESLOP = os.path.join(HERE, "tools", "deslop.py")
PYTHON = r"C:/Users/User/AppData/Local/Programs/Python/Python314/python.exe"


def main():
    args = sys.argv[1:]
    # normalize: accept bare text or --text
    text = None
    file = None
    silent = False
    i = 0
    while i < len(args):
        if args[i] == "--text" and i + 1 < len(args):
            text = args[i + 1]; i += 2
        elif args[i] == "--file" and i + 1 < len(args):
            file = args[i + 1]; i += 2
        elif args[i] == "--silent":
            silent = True; i += 1
        elif not args[i].startswith("--"):
            text = args[i]; i += 1
        else:
            i += 1
    if file and text is None:
        text = open(file, encoding="utf-8").read()
    if text is None:
        print("usage: slopmonster_check.py 'text' | --text '...' | --file path [--silent]")
        return 2
    r = subprocess.run([PYTHON, DESLOP, "--text", text], capture_output=True, text=True, timeout=60)
    out = r.stdout
    if not silent:
        print(out)
    # exit: SlopMonster exits 1 when <5/5 (tells found), 0 when clean
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())