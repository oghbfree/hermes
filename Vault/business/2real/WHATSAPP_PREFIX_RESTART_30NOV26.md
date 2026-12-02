# WhatsApp Gateway Restart Instructions

## ROOT CAUSE FOUND (29 Nov 2026) — it was never actually removed

The prefix was **hardcoded in the bridge source**, not in config:

```js
// scripts/whatsapp-bridge/bridge.js line 130 (before)
const DEFAULT_REPLY_PREFIX = '☤ *Hermes Agent*\n────────────\n';
const REPLY_PREFIX = process.env.WHATSAPP_REPLY_PREFIX === undefined
  ? DEFAULT_REPLY_PREFIX           // <-- env var not passed => prefix always applied
  : process.env.WHATSAPP_REPLY_PREFIX.replace(/\\n/g, '\n');
```

`config.yaml` already had `whatsapp.reply_prefix: ""` and `cron.wrap_response: false`, but
the bridge falls back to the hardcoded default whenever `WHATSAPP_REPLY_PREFIX` is not
explicitly set. That is why earlier config edits never took effect.

**Fixed 29 Nov 2026** in BOTH copies:
- `AppData/Local/hermes/scripts/whatsapp-bridge/bridge.js`
- `AppData/Local/hermes/hermes-agent/scripts/whatsapp-bridge/bridge.js`

`DEFAULT_REPLY_PREFIX` is now `''`. The env var still overrides if ever wanted again.

**Still required:** the running bridge must restart to load the new file. At the time of
fixing, PID 16096 (node.exe) was listening on 127.0.0.1:3000 with the old code in memory.

## ✅ RESOLVED — confirmed by H 30/11/26

The bridge restarted itself at 05:28:31 (crash on a Baileys `UND_ERR_RES_CONTENT_LENGTH_MISMATCH`,
not the prefix). Evidence it picked up the patched file:

| | Before | After |
|---|---|---|
| PID | 16096 | 4072 |
| `/health` scriptHash | `a955403f3f69907c` | `210cd01464025cd6` |

Test message sent, `messageId=3EB0C477A27E90DB6A3014` — **H confirmed the header is gone.**

`☤` occurrences in both bridge files: 0. The adapter also treats `reply_prefix: ""` as an
empty string (not unset), so both the env path and the default path yield no header.

**To restore a header later:** set `WHATSAPP_REPLY_PREFIX` in the profile `.env` — no code change needed.


**Problem:** "hermes agent is still appearing" in WhatsApp messages

**Root cause:** WhatsApp gateway needs restart to pick up config changes (cron.wrap_response: false + code patches)

---

## HOW TO RESTART WHATSAPP GATEWAY

### Option 1: Restart Hermes Desktop App (EASIEST)

1. Close Hermes Desktop app completely
2. Reopen Hermes Desktop
3. WhatsApp gateway will restart automatically with new config

**Result:** Prefix removed (no more "☤ *Hermes Agent*" or "Message from 🤖...")

---

### Option 2: Kill WhatsApp Gateway Process

**Find the process:**
```bash
tasklist | findstr /I "node.*whatsapp"
```

**Kill it:**
```bash
taskkill /F /IM node.exe /FI "WINDOWTITLE eq *whatsapp*"
```

**Or kill all Node.js processes (more aggressive):**
```bash
taskkill /F /IM node.exe
```

**Then restart Hermes Desktop** (gateway will auto-restart)

---

### Option 3: Set Environment Variable Directly

**Before restarting, set:**
```bash
set WHATSAPP_REPLY_PREFIX=
```

**Then restart Hermes Desktop**

---

## VERIFICATION AFTER RESTART

**Test:** Send a WhatsApp message to yourself

**BEFORE restart:**
> ☤ *Hermes Agent*  
> ────────────  
> Your message here

**AFTER restart:**
> Your message here

(No prefix, clean message)

---

## FILES ALREADY PATCHED (27 Nov 26)

✅ `bot_mode_dm.py` — removed prefix from line 237  
✅ `bot_mode_probe.py` — updated system prompt  
✅ `methods_bot_relay.py` — removed relay comment  
✅ `config.yaml` — set `cron.wrap_response: false`  

**All code changes are saved.** Just need gateway restart to take effect.

---

**Last Updated:** 30 Nov 2026
