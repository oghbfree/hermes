# WhatsApp Gateway Restart Instructions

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
