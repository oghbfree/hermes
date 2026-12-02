# DYNAMIC WHATSAPP CHECK-IN CRONS — DEPLOYMENT PLAN
**Date:** 27/11/26  
**Status:** Ready to deploy  

---

## ✅ CONFIRMED NUMBERS & SCHEDULES

### **1. Dad (Robert Herbert-Blankson)**
**Number:** +44 7983 254695 (447983254695@s.whatsapp.net)  
**Schedule:** Existing schedule confirmed (no changes)  
**Type:** DYNAMIC (learns from past conversations)  
**Age:** 91, wheelchair-bound, UK  
**Topics:** Health, mobility, wheelchair, stump, carer needs  
**Existing cron:** CHECK IF EXISTS

---

### **2. Kwasi (Apiary/Hive Manager)**
**Number:** +233 24 758 2932 (233247582932@s.whatsapp.net)  
**Schedule:** Existing schedule confirmed (biweekly Thursdays 8:25 AM)  
**Type:** DYNAMIC (learns from past conversations)  
**Role:** Apiary/Hive Manager (currently inactive due to funding)  
**Topics:** Wellbeing, hive status, funding status  
**Existing cron:** CHECK IF EXISTS

---

### **3. Kanzoni (Farm Contact)**
**Number:** +233 24 895 7794 (233248957794@s.whatsapp.net)  
**Schedule:** Existing schedule confirmed (weekly Tuesdays 7 AM)  
**Type:** DYNAMIC (learns from past conversations)  
**Role:** Farm contact, apiary transport  
**Topics:** Wellbeing, farm visit, bee status  
**Existing cron:** CHECK IF EXISTS

---

### **4. Godfred Odoom** ⭐ NEW
**Number:** +233 24 048 4465 (233240484465@s.whatsapp.net)  
**Schedule:** Weekly Mondays 8:00 AM (per logs)  
**Type:** DYNAMIC (learns from past conversations)  
**Role:** Site contact — New Amanful (Takoradi)  
**Topics:** Site status, weeding/spraying, weed burning, coconut trees, encroachment, needs/observations  
**Existing cron:** May exist (check logs show "Godfred/Amanful site Mon")  
**Related:** Neighbour with clearing crew (mother: 0540267026)

---

### **5. Matthias** ⭐ NEW
**Number:** +233 54 489 8392 (233544898392@s.whatsapp.net)  
**Schedule:** Weekly Fridays 8:00 PM (20:00 UTC per logs)  
**Type:** DYNAMIC (learns from past conversations)  
**Role:** Site Supervisor/Mason — New Amanful + Borkro ONLY (NOT Senya farm)  
**Topics:** Ground operations, New Amanful plans, site visits, wall build status, encroachment monitoring (geolocation photos/videos)  
**Existing cron:** May exist (check logs show "project-logistics-checkin-matthias")  
**Note:** Lives in Agona, trusted 6+ years, has car problems affecting travel

---

## 📋 DEPLOYMENT STEPS

### **STEP 1: Check Existing Crons**
Search jobs.json for existing crons:
- Dad check-in
- Kwasi check-in
- Kanzoni check-in
- Godfred/Amanful site
- Matthias logistics

### **STEP 2: Create Missing Crons**
For any that don't exist, create with:
- `context_from: ["self"]` — learns from past runs
- Random offset (0-12 min)
- Reads vault state files
- Uses wa_send.py
- Never repeats wording
- Telegram delivery for confirmation

### **STEP 3: Update Existing Crons**
For any that exist but aren't dynamic:
- Add `context_from: ["self"]`
- Ensure they read state files
- Ensure random offset
- Confirm proper phone numbers

---

## 🔄 UNCLE PETER & BEN FEEDBACK ROUTING

**Uncle Peter:** +233 24 809 7935  
**Ben:** +233 24 412 0093

**Their replies go to H's WhatsApp → Hermes processes automatically**

**Setup needed:**
- [ ] Confirm WhatsApp gateway monitors H's number
- [ ] Tag Peter/Ben messages as "goat project" context
- [ ] Auto-update GOAT_FARMING_RESTART.md when quotes/photos arrive
- [ ] Notify H via Telegram when new quote received

---

## 📞 FULL CONTACT ROSTER (Dynamic Crons)

| Contact | Number | Schedule | Role | Topics | Status |
|---------|--------|----------|------|--------|--------|
| **Mum (Stephanie)** | 233548236698 | 2x/day 9AM+5PM | Carer check-in | Health, BP, meals, mobility | ✅ LIVE (cron #924) |
| **Dad** | 447983254695 | Existing | Health check | Wheelchair, stump, carers | ⏳ Check |
| **Kwasi** | 233247582932 | Thu 8:25 AM biweekly | Apiary | Wellbeing, hives, funding | ⏳ Check |
| **Kanzoni** | 233248957794 | Tue 7 AM weekly | Farm contact | Wellbeing, farm, bees | ⏳ Check |
| **Godfred Odoom** | 233240484465 | Mon 8 AM weekly | Amanful site | Site status, weeding, encroachment | ⏳ Check |
| **Matthias** | 233544898392 | Fri 8 PM weekly | Site supervisor | Ground ops, Amanful, Borkro | ⏳ Check |
| **Kyei** | 233503344556 | 4 PM daily | Staff coverage | "Are you around to work?" (dynamic pidgin) | ✅ LIVE (cron bfc4a2cf907a) |

## Google Business Profile — third channel (30/11/26)

2Real now uses GBP alongside Jiji and FB Marketplace (H approved 30/11).
- Profile email: 2realenterprisesgh@gmail.com (offer email received 18/11)
- Flow: Business Profile → Posts → Offer/Update → title, dates, terms
- First post: Christmas Stock-Up Sale, 1 Dec 2026 – 5 Jan 2027, contact 0204252252
- Blocker: needs Google login — not in vault, Bitwarden locked. H logs in once in the
  Hermes browser, then posting is automated.

---

## ✅ DEPLOYMENT COMPLETE

**Date:** 27/11/26  
**Status:** ALL DYNAMIC CRONS DEPLOYED

### **Deployed Crons:**

| Contact | Number | Schedule | Cron ID | Status |
|---------|--------|----------|---------|--------|
| **Dad** | 447983254695 | Tue/Fri 10 AM | a0f6dee3f0ab | ✅ LIVE |
| **Kwasi** | 233247582932 | Thu 8:25 AM biweekly | c277d4bb3383 | ✅ LIVE |
| **Kanzoni** | 233248957794 | Tue 7 AM weekly | 502f0f3b77a6 | ✅ LIVE |
| **Godfred Odoom** | 233240484465 | Mon 8 AM weekly | d39d75e5bec1 | ✅ LIVE |
| **Matthias** | 233544898392 | Fri 8 PM weekly | 94fd232fc7fe | ✅ LIVE |

**All crons have:**
- ✅ `continuity: on` — learns from previous runs
- ✅ Random offset (0-12 min) built into prompt
- ✅ Reads vault state files
- ✅ Uses wa_send.py for delivery
- ✅ Never repeats wording
- ✅ Telegram confirmation delivery
- ✅ H's greeting rule enforced (NEVER time-of-day greetings)

---

**Last Updated:** 29/11/26

---

## BATCH 2 — DEPLOYED 29/11/26

Four more dynamic reminder crons created (H's request), all `continuity: on`, all
delivering to **Telegram topic 1**, all sending via `wa_send.py` (never
`send_message` / `hermes send`).

| # | Who | Number(s) | Schedule | Job ID | Next run | Purpose |
|---|-----|-----------|----------|--------|----------|---------|
| 1 | **Agadas** | 233244699428 | every 3 days, 10:05 (`5 10 */3 * *`) | **38923af3e9bf** | 1 Dec 10:05 | Greet politely; H waiting to hear from him; when will he send the money |
| 2 | **Ben** | 233244120093 | every 2 days, 09:00 (`0 9 */2 * *`) | **70ecf90a9b03** | 1 Dec 09:00 | Ready to dismantle the wood frames? News on the goats? Then how many can H bring for him to look after |
| 3 | **Esikel** | 233272439910 | weekly Fridays, 10:00 (`0 10 * * 5`) | **84d921b59c03** | 4 Dec 10:00 | Weekly farm check-in (first run this Friday) |
| 4 | **Odoom** | 233593750363 · 2335448545343 · 233557677607 | weekly Mondays, 08:00 (`0 8 * * 1`) | **d32930b529a8** | 30 Nov 08:00 | Update on the weeding and the spraying at Amanful — sends the same message to all three numbers, reports each messageId |

**Verified:** bridge connected (`/health` → status connected) and a live test send returned
`messageId=3EB0A8358A42D32FE23884`.

**PROVIDER PIN (critical):** the sat-nav profile's `config.yaml` defaults to
`provider: anthropic`, which has **no credential** — the first Dad test run died with
`[blocked_config] provider credential missing`. All five WhatsApp agent crons are now pinned
`--model deepseek/deepseek-v4-flash-0731 --provider openrouter` (the only key present is
`OPENROUTER_API_KEY`). Any new agent cron in this profile must be pinned the same way.

**Dad cron FIXED 29/11/26:** root cause was BOTH the missing-provider credential and a
relative `cd scripts` path in the prompt. Prompt now uses the absolute path
`C:/Users/User/AppData/Local/hermes/profiles/sat-nav/scripts`. Live re-run succeeded —
`messageId=3EB0808DDEA46AC24BB1B9`, sent to Dad, message logged.

**Corrections applied after H's follow-up:**
- **Odoom is ONE person with several phones.** The new job now sends the identical message to
  all four of his numbers (233240484465, 233593750363, 2335448545343, 233557677607), and the
  older `Godfred Odoom` job (`d39d75e5bec1`) is **paused** so he is not messaged twice.
- **Esikel — meeting request only.** Farm-progress questions are on hold until H has met him.
  The Friday job asks when he is free to meet and where, nothing else.

**Standing rules baked into all four prompts:** never open with a time-of-day greeting;
never repeat previous wording; **never say, hint or imply where H is** (no "in Ghana",
no "abroad").

**Notes / open items**
- **Esikel topic** — H gave the cadence but no subject, so the job defaults to farm progress
  and what he needs. Correct the prompt if it should be about something else.
- **Two Odooms** — `d39d75e5bec1` is *Godfred* Odoom (233240484465), Amanful site contact,
  also Mondays 08:00. The new job is neighbour **Odoom** (weeding/spraying crew, three
  numbers). Different people; both run Monday morning.

**Ready to deploy:** all four are live and enabled.

---

## BATCH 3 — 30/11/26

| # | Who | Number | Schedule | Job ID | Purpose |
|---|-----|--------|----------|--------|---------|
| 5 | **Castro** (Lands Department) | 233248932850 | weekly Tue 10:00 (`0 10 * * 2`) | **a59e3e6ca64a** | Asks **only** whether there is any update on finding H's land paperwork. No details, copies, fees or timelines requested. |

**Matthias cron updated (94fd232fc7fe)** — the message he left in the sand at Borkro was
for **the person planting cassava and maize on H's two plots**. The job now names that farmer
specifically and asks whether he has replied, whether he is still working the plots, and what
he said. Tracking file: `business/construction/Borkro_docs/BORKRO_FIELD_LOG.md`.

**`hermes cron run` pitfall:** firing a job synchronously from the terminal kills the worker if
the tool call times out — the run goes to state `unknown` ("owner exited before a durable
terminal state") and there is no messageId to prove the send. For an immediate send, compose the
text and call `wa_send.py` directly instead; let the scheduler own the cron.

