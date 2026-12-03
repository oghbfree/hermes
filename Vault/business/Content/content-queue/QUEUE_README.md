# 📹 CONTENT QUEUE SYSTEM — Weekly Video Posting Assistant

**Purpose:** Manage 7-video/week posting (Sun-Sat) with voice commands + Obsidian Canvas dashboard  
**Built:** 24/11/26 | **For:** Taiwah Builds + Akoma weekly content  
**Maintained by:** Sat-Nav  
**SINGLE SOURCE OF TRUTH** — merged 30/11/26: the 7-day formula, the script template, the audience rules and the QC gate all live in this file. If another doc disagrees, this wins.

---

## 0. FOLDER CONTRACT — one file, one job (aligned 2/12/26)

This folder holds **exactly four things and nothing else.** If a file does not fit one of these
roles, it does not belong here.

| File / dir | Role | Never |
|---|---|---|
| `QUEUE_README.md` | **DOCTRINE** — the rules, the formula, the QC gate | never holds live state |
| `queue.json` | **STATE** — the current week, machine-readable: 7 slots, statuses, captions, paths | never holds rules |
| `WEEKLY_DASHBOARD.canvas` | **VIEW** — the same week rendered for a human, one node per slot | never disagrees with `queue.json` |
| `FLOW_PRODUCE_A_REEL.md` | **THE RUNBOOK** — the 9 steps to make one reel, with real paths | never restates the rules, only points at them |
| `_archive/` | **HISTORY** — superseded templates and old `.bak` copies only | never opened for working |

**Why this exists:** on 2/12/26 this folder held a doctrine file, a 406-line stale `.bak` that
contradicted it, and a dashboard that was still a `[DATE]`/`[TITLE HERE]` template — three files
with three different ideas of the system. The `.bak` now sits in `_archive/`; the dashboard is real.

**Uniform field order — every slot, every file:**
`Series → Title → Hook → Runtime → Resolution → Status → File → Platforms`

**Uniform status vocabulary:** ✅ READY · 🔵 PRODUCED · 🟡 DRAFTED · ⬜ EMPTY · ⚠️ BLOCKED.
Do not invent new emoji or synonyms. A status that isn't on this list is a bug.

---

---

---

# ⭐ THE DOCTRINE — ONE SOURCE OF TRUTH FOR TAIWAH CONTENT

_Merged 30/11/26. Everything below outranks any script, brief, cron or agent's opinion. If a file disagrees with this section, this section wins._

## 1. THE 7-DAY FORMULA (Sun–Sat week)

| Day | Series | Objective | Hook archetype | Audience (SVA) |
|-----|--------|-----------|----------------|----------------|
| **Mon** | UK vs Ghana | Lifestyle contrast, builds the "two worlds" USP | Direct challenge | Tradesperson who buys tools abroad |
| **Tue** | Red Flag + fix | Teach the buying trap, then the cure | Curiosity gap | Online buyer about to send mobile money |
| **Wed** | **Akoma — decision-maker** | Make the person who PAYS want it for a child | Story entry | **Parents / guardians / aunties / uncles who decide and pay** |
| **Thu** | Product showcase | One hero tool, in her hands, tested | Teardown / behind-the-build | Contractor whose gear fails mid-job |
| **Fri** | 2Real general | Timeless craft advice (care, prep, quoting) | How-to / tip | Tradesperson who buys once and wants it to last |
| **Sat** | 2Real general | The 4-week rotation (below) | Varies by rotation | Repeat buyer / price-conscious volume buyer |
| **Sun** | 2Real general | The 4-week rotation (below) | Varies by rotation | Mixed — see rotation |

**Sat/Sun 4-week rotation:** Motivational → Weekend Prep → **Book Quote** → Lighter. The book-quote day comes round **once every four weeks**, never every week.

---

## 2. THE THREE AUDIENCE RULES (owner-mandated 30/11/26)

### 2a. AKOMA = DECISION-MAKER CONTENT — **we have no schools**
Do **not** build Akoma content around schools, classrooms, teachers, headteachers, PTAs or "4 schools said yes." There is no school pipeline. The buyer is a **single decision-maker who pays for one child**:

- parents · guardians · aunties · uncles · grandparents · church/community members who sponsor a child
- The pitch is **to the person paying**, about *their* child — not to an institution.
- Lead with the child's outcome ("a child who builds something that works"), never with "we supply schools."
- Ages stay **7–14**. No price pill on Akoma, ever. CTA = 0204252252 + akomarobotics.com.
- Classroom settings may appear as a *visual* only if it costs nothing — but the words address the decision-maker, never an institution.

### 2b. 2REAL ADVERTS MUST BE TIMELESS
- No dated references, no "this week only", no seasonal countdowns, no expiring claims, no invented scarcity.
- A 2Real video shot in December must still be postable and true in June. Write the lesson, not the moment.
- Trend-chasing is allowed only in the *format* (a hook style), never in the *content* (a date, an event, a fad).
- The stock on our shelves turns over constantly. **The video must not depend on one specific unit.** Evergreen subject matter only: craft, buying discipline, tool care, honesty, pricing, sourcing.

### 2c. NEVER ADVERTISE THIN STOCK
Before any product-led video is scripted, the hero item must pass a stock gate:

- ⛔ **Do not build a video around a single unit, a one-off, or anything that could sell out mid-week.**
- ⛔ **Do not build a video around an item with minimal stock** — a sold-out hero makes the video a lie by Wednesday.
- ✅ Hero items = repeat-stocked lines only (Gorilla adhesive range, Bosch, Stanley, Makita, Ryobi, Master Lock, consumables).
- ✅ The script names the **category and the buying situation**; sat-nav fills the exact SKU and live price at render time.
- If the only stock is thin → **change the subject to the timeless lesson**, and let the pill carry a line item that genuinely exists.

---

## 3. VIDEO ANATOMY — EVERY VIDEO, EVERY TIME

- **28 seconds maximum.** Hook inside **2 seconds**. Silent reels are rejected.
- **Voiceover is mandatory** — full verbatim VO written shot by shot (40–90 words). A reel that only has 2–3 spoken lines is a silent reel with captions.
- **5 shots:** `0–5s HOOK` · `5–11s SETUP` · `11–17s STORY` · `17–23s PAYOFF` · `23–28s CTA`
- **Exactly 3 text pills — never more:**
  1. Series ID (0–5s) — `TWO SHOPS` / `RED FLAG` / `AKOMA ROBOTICS` / `PRODUCT SHOWCASE` / `2 REAL` / `BOOK QUOTE`
  2. ONE payoff line (11–23s) — the most memorable line, built to be screenshotted
  3. Phone CTA (25–28s) — `0204252252`, held to the end
- **Numbers and the phone are NEVER spoken** — they live on the pills.
- **Resolution:** 1080×1920 primary · 720×1280 acceptable · 480×854 minimum.
- **Loopable close:** the last line lands back on the opening idea so replays count.

### Why this shape goes viral
Hook inside 2s stops the scroll · payoff pill is the screenshot people share · numbers on screen get saved · one named audience beats "everyone" · the payoff lands at 17–23s where retention is won, and the CTA is the only thing after it.

---

## 4. THE SCRIPT TEMPLATE (Kofi must fill every field)

```
SERIES:      [UK-vs-Ghana / Red Flag / Akoma / Product / 2Real / Book Quote]
TITLE:       [...]
DURATION:    28s
HOOK (0-3s): [spoken line — the claim, never the setup]
CTA:         0204252252 (pill only, never spoken)
RESOLUTION:  1080×1920 primary
DESIRE:      Status / Freedom-from-fear / Affiliation
SVA:         [ONE named segment — never "everyone"]
CONCEPT:     [rotating reel concept number]
PRODUCT:     [category + live Jiji price, or NONE]

TEXT PILLS (max 3)   — with exact timings
PROPS                — Taiwah-held props + stock props (optional)
OVERLAYS             — split-screen / stat math / circle / arrow (strategic, not mandatory)

5-SHOT BREAKDOWN + VO — verbatim line for every shot, plus lens / movement / lighting / action
GENERATION PROMPTS    — one per shot, identity rule + relight block verbatim
CAPTION               — one platform caption + hashtags
```

**Identity rule, verbatim in every prompt:** `@image1 = face/hair/outfit ONLY, never its lighting, pose, or background.` + a relight block naming key light, one colour bounce and true contact shadows.

**Never describe a logo, brand name or on-screen text inside a generation prompt** — real logos are composited afterwards. Pill text is drawn on the frame, not generated.

---

## 5. CONTENT RULES THAT KILL A VIDEO IF BROKEN

1. **No COGS, no cost price, no margin figure** — anywhere, ever. Express the price *discipline*, never the arithmetic.
2. **No exit narrative** — never say the business is closing, exiting, clearing down, or that importing stopped. No invented scarcity.
3. **Taiwah is the actor** — no PiP, no video-in-video, no talking-head avatar, no stock/AI strangers. If a tool is used, it is in **her** hands.
4. **Real people only from real source photos** — no AI-generated faces. Child faces are never shown; hands and a shoulder only.
5. **Canon only** — read `TAIWAH_CHARACTER_ANCHOR_MASTER.md §1` before scripting. Anything not in §1 gets flagged or canonised with H first.
6. **One named SVA per video**, and the hook archetype + reel concept must not repeat inside the week.
7. **Akoma is never a school pitch** (§2a). **2Real is never dated or thin-stock** (§2b, §2c).
8. **Brand crossing:** the Akoma bridge line is the only permitted brand crossing.
9. **Pacing:** British reserved on origin/aspirational frames, no pidgin. Local market/worksite frames may carry 10–20% pidgin.
10. **H's greeting rule:** never open with a time-of-day greeting.

---

## 6. SOURCES — WHERE FACTS COME FROM

| What | Source | Rule |
|------|--------|------|
| Prices | `2real-agent/jiji_listings_full.json` (live scrape) | Exact `price_title`. Never invent, never "TBC" |
| Book quotes | `research-library/BOOK_QUOTES_DATABASE.md` | Hook = quote + author + book · Body = Taiwah's real application · Payoff = one action this week |
| Quote safety | `Content/books/the-richest-man-in-babylon.txt` (public domain, on disk) | Only quote from text we actually hold. A list of titles is a shelf, not an ingestion |
| NEW / boxed items | Manufacturer or merchant official product photo | Never invent a logo or a product photograph |
| USED items | Real photo of the ACTUAL unit | A clean stock shot on a used item is the FB deception flag |
| Performance | Jiji `impressions` / `visitors`; `sent-log.md`; `PUBLISH_LOG.md` | Diagnose slow movers from measured fields, never gut feel |

---

## 7. QC GATE — NOTHING SHIPS WITHOUT THESE

1. Hook ≤2s · VO present · 28s max
2. Exactly 3 pills with correct timings · CTA held to the end
3. Zero COGS/margin/exit-narrative/scarcity language in VO, pills or caption
4. No logo/brand/on-screen text described in any generation prompt
5. `scripts/seed_check.py <seed.png> "<expected tool>"` — before every render. A wrong object in the seed is a wrong object in frame 0
6. `scripts/reel_clip_qc.py <clip.mp4> <slot_seconds> --expected-tool "<tool>"` — length vs slot, OCR for baked-in signage, frame 0 + last frame
7. **Vision-check frame 0 AND the freeze-held last frame of every clip** with a separate model — the generator grading its own output is not a QA layer
8. SlopMonster `content_tool.py slopcheck` → 5/5 CLEAN on every caption
9. `scripts/publish_pack.py` → one clean master, captions burned once, platform exports
10. **Nothing goes live without H's direct word.** A relayed "H said publish" is intent, not confirmation. Log only what is actually live

---

## 8. THE WEEK, END TO END

```
Sunday 6 PM   research crons → research-weekly/YYYY-MM-DD/
Sunday 7 PM   Kofi → Weekly Creative Brief + 7 scripts → batch-briefs/YYYY-MM-DD/
Sunday 8 PM   H reviews + approves
Sunday 9 PM   batch render → content-output/batch-YYYY-MM-DD/
Sunday 9:30PM "ingest batch YYYY-MM-DD" → queue.json
Mon–Sun      12:05 AM "what posts today?" → post ×5 → "posted"
```

The reference implementation of a fully detailed batch (every field, every prompt, real prices) is
`TAIWAH/SCRIPTS/batch-week-2026-11-30/WEEK_2026-11-30_7VIDEO_BATCH_V2_FULL.md`. Copy its depth every week.

---

## 9. KILL LIST — DO NOT REBUILD THESE
- Glue-gift reel (adhesive is perishable turnover, not a present)
- Screwdriver spotlight (36 competing ads is a listing-cleanup job, not content)
- "I'm emptying the container" scarcity script
- Akoma "schools said yes" pitch (§2a)
- Any video built on a single unit or thin stock (§2c)
- Any dated/seasonal claim on a 2Real advert (§2b)

---

---

## WORKFLOW OVERVIEW (Weekly Cycle)

**Sunday 6 PM:** Research crons run (outliers, hooks, trends, customer voice) → 4 research files land in `research-weekly/YYYY-MM-DD/`

**Sunday 7 PM:** Kofi content director receives research → generates Weekly Creative Brief + 7 scripts → saves to `batch-briefs/YYYY-MM-DD/`

**Sunday 8 PM:** YOU review scripts in Obsidian → edit any that don't match vision → approve

**Sunday 9 PM:** YOU batch-render in Claude.ai web + Higgsfield + Taiwah project → download 7 videos to `content-output/batch-YYYY-MM-DD/`

**Sunday 9:30 PM:** YOU say **"ingest batch YYYY-MM-DD"** → Hermes scans folder, matches videos to scripts, builds `queue.json`

**Mon-Sun (daily at 12:05 AM):** Hermes messages **"what posts today?"** → YOU reply → Hermes shows video + caption + platform checklist → YOU post to 5 platforms → say **"posted"** → Hermes logs to sent-log, archives video, queues tomorrow

---

## VOICE COMMANDS (Primary Interface)

### 1. `ingest batch YYYY-MM-DD`
**When:** After Sunday render session (9:30 PM)  
**What it does:**
- Scans `content-output/batch-YYYY-MM-DD/` for 6-7 video files
- Matches each video to corresponding script in `batch-briefs/YYYY-MM-DD/` (by filename pattern: `mon-*.mp4` → `mon-uk-vs-ghana-SCRIPT.md`)
- Builds `queue.json` with 7 entries (id, file path, title, hook, caption, platforms, post_date, status=queued)
- Replies: "✓ 7 videos queued Mon 25/11 - Sun 01/12. Tomorrow (Mon): 'UK vs Ghana: Cockerel Mornings'"

**Example:**
```
You: ingest batch 2026-11-24

Hermes: 
Scanning C:/Users/User/.hermes/workspace/Vault/business/Content/content-output/batch-2026-11-24/...

Found 7 videos:
✓ mon-uk-ghana-cockerel.mp4 → Mon 25/11 UK-vs-Ghana
✓ tue-red-flag-written-quote.mp4 → Tue 26/11 Red Flag
✓ wed-akoma-decision-maker.mp4 → Wed 27/11 Akoma (decision-maker)
✓ thu-product-gorilla-tape.mp4 → Thu 28/11 Product Showcase
✓ fri-2real-cost-per-job.mp4 → Fri 29/11 2Real General
✓ sat-2real-weekend-prep.mp4 → Sat 30/11 2Real General
✓ sun-2real-book-quote.mp4 → Sun 01/12 2Real General

Building queue...

✓ 7 videos queued for Mon 25/11 - Sun 01/12.
Tomorrow (Mon 25/11): "UK vs Ghana: Cockerel Mornings"

Say "what posts today?" at 12:05 AM to see video + caption.
```

---

### 2. `what posts today?`
**When:** Daily at 12:05 AM (cron reminder) OR anytime you want to check  
**What it does:**
- Shows today's queued video details:
  - Title + hook
  - Runtime
  - Video file path (MEDIA: attachment for preview)
  - Full caption (copy-paste ready)
  - Platform checklist (FB/IG/TikTok/YT/WA Status)
- Waits for you to post, then say "posted"

**Example:**
```
You: what posts today?

Hermes:
📅 Monday 25 November — 1 video queued

🎬 "UK vs Ghana: Cockerel Mornings"
Hook: Ghana morning? Cockerel wakes you at 5 AM. UK morning? Alarm at 7 AM. I'll take the cockerel.
Runtime: 28s
Video: MEDIA:/path/to/mon-uk-ghana-cockerel.mp4

Caption (copy-paste ready):
---
Ghana morning? Cockerel cock-a-doodle-doo at 5 AM sharp.

UK morning? Alarm at 7 AM. Snooze button. Still tired.

I lived both. Ghana cockerel wins. Free alarm. Never fails. 
Plus, you're up before traffic. Win-win.

Sepha (event supplier) laughed when I said this. He said: 
"You can't snooze a cockerel." True.

What wakes YOU up? 📱 0204252252

#2Real #UKvsGhana #GhanaMorning #CockerelAlarm #Ghana
---

Platforms to post:
☐ Facebook
☐ Instagram
☐ TikTok
☐ YouTube Shorts
☐ WhatsApp Status

Say "posted" when done, or "skip today" to reschedule.
```

---

### 3. `posted`
**When:** After you post to all 5 platforms  
**What it does:**
- Marks video status = "posted" in `queue.json`
- Logs to `sent-log.md` with date, title, platforms, link (if you provide)
- Archives video to `content-archive/YYYY-MM-DD/` (keeps queue folder clean)
- Replies: "✓ Logged Mon 25/11 'UK vs Ghana: Cockerel Mornings' to sent-log. Tue video queued for tomorrow."

**Example:**
```
You: posted

Hermes:
✓ Mon 25/11 "UK vs Ghana: Cockerel Mornings" marked posted.
✓ Logged to sent-log: FB, IG, TikTok, YouTube, WA Status
✓ Video archived to content-archive/2026-11-25/

📅 Tomorrow (Tue 26/11): "Red Flag: Written Quote"

Say "what posts today?" at 12:05 AM to preview.
```

---

### 4. `queue status`
**When:** Anytime you want to see full week ahead  
**What it does:**
- Shows all 7 queued videos (Mon-Sun) with title, status, post date

**Example:**
```
You: queue status

Hermes:
📅 CONTENT QUEUE — Week of 25 Nov - 01 Dec

Mon 25/11 [QUEUED]  — UK vs Ghana: Cockerel Mornings
Tue 26/11 [QUEUED]  — Red Flag: Written Quote
Wed 27/11 [QUEUED]  — Akoma: For The Parent Who Decides
Thu 28/11 [QUEUED]  — Product: Gorilla Mounting Tape
Fri 29/11 [QUEUED]  — 2Real: Cost Per Job Math
Sat 30/11 [QUEUED]  — 2Real: Weekend Prep (Motivational)
Sun 01/12 [QUEUED]  — 2Real: Book Quote (Atomic Habits)

7 videos ready. 0 posted.

Say "what posts today?" to see today's video.
```

---

### 5. `skip today` or `skip [day]`
**When:** Need to reschedule a video (supplier issue, content not right, etc.)  
**What it does:**
- Marks video "skipped" in queue
- Reschedules to next available slot (or you specify date)
- Swaps videos if needed

**Example:**
```
You: skip wed

Hermes:
Wed 27/11 "Akoma: For The Parent Who Decides" marked skipped.

Options:
1. Reschedule to Thu 28/11 (swaps with Product video)
2. Reschedule to next Wed 03/12
3. Remove from queue (won't post)

Which option?
```

---

## OBSIDIAN CANVAS DASHBOARD (Visual Interface)

**File location:** `C:/Users/User/.hermes/workspace/Vault/business/Content/content-queue/WEEKLY_DASHBOARD.canvas`

**How to open:** Open Obsidian Desktop → navigate to Content/content-queue/ → open `WEEKLY_DASHBOARD.canvas`

**What you see:** Visual week-at-a-glance with 7 video cards (Mon-Sun)

**Each card shows:**
- Day + Date
- Series (UK-Ghana / Red Flag / Akoma / Product / 2Real General)
- Title
- Status (QUEUED 🟦 / POSTED ✅ / SKIPPED ⚠️)
- Runtime
- [View Video] button (opens file)
- [View Script] button (opens script.md)
- [Show Caption] button (opens caption text)

**Actions:**
- Click card → see full details
- Click [View Video] → video plays in default player
- Click [Show Caption] → caption appears in note (copy-paste ready)
- Click [Mark Posted] → updates queue.json, logs to sent-log (same as voice "posted")

**Visual layout:**
```
┌────────────────────────────────────────────────────────────┐
│  WEEK 25/11 - 01/12 · 2Real + Akoma Content Queue         │
├────────────────────────────────────────────────────────────┤
│  MON 25/11      TUE 26/11       WED 27/11      THU 28/11  │
│  UK-Ghana       Red Flag        Akoma DM       Product     │
│  Cockerel       Written Quote   For Parents    Gorilla     │
│  [QUEUED 🟦]    [QUEUED 🟦]     [QUEUED 🟦]    [QUEUED 🟦]│
│  28s            29s             27s            26s         │
│  [View][Post]   [View][Post]    [View][Post]   [View][Post]│
│                                                            │
│  FRI 29/11      SAT 30/11       SUN 01/12                 │
│  2Real          2Real           2Real                      │
│  Cost/Job       Weekend Prep    Book Quote                 │
│  [QUEUED 🟦]    [QUEUED 🟦]     [QUEUED 🟦]               │
│  28s            30s             25s                        │
│  [View][Post]   [View][Post]    [View][Post]              │
└────────────────────────────────────────────────────────────┘
```

**When to use:**
- **Daily posting:** Voice commands faster ("what posts today?" → post → "posted")
- **Weekly planning:** Canvas dashboard better (see full week, check sequence, spot gaps)
- **Mid-week adjustments:** Canvas easier for drag-drop rearrange (swap Thu/Fri videos)

**How Canvas syncs with voice commands:**
- Canvas reads/writes same `queue.json` file
- Clicking [Mark Posted] in Canvas = saying "posted" in voice
- Both interfaces keep each other in sync

---

## FILE STRUCTURE

```
Vault/business/Content/
├── content-queue/
│   ├── queue.json                  ← queue database (voice + Canvas read/write)
│   ├── WEEKLY_DASHBOARD.canvas     ← Obsidian Canvas visual interface
│   └── QUEUE_README.md             ← this file (usage instructions)
│
├── content-output/
│   └── batch-YYYY-MM-DD/           ← rendered videos land here (Sunday 9 PM)
│       ├── mon-*.mp4
│       ├── tue-*.mp4
│       ├── wed-*.mp4
│       ├── thu-*.mp4
│       ├── fri-*.mp4
│       ├── sat-*.mp4
│       └── sun-*.mp4
│
├── batch-briefs/
│   └── YYYY-MM-DD/                 ← Kofi's scripts (Sunday 7 PM)
│       ├── creative-brief.md
│       ├── mon-uk-vs-ghana-SCRIPT.md
│       ├── tue-red-flag-SCRIPT.md
│       ├── wed-akoma-SCRIPT.md
│       ├── thu-product-SCRIPT.md
│       ├── fri-2real-SCRIPT.md
│       ├── sat-2real-SCRIPT.md
│       └── sun-2real-SCRIPT.md
│
├── content-archive/
│   └── YYYY-MM-DD/                 ← posted videos archived here (after "posted")
│
└── research-weekly/
    └── YYYY-MM-DD/                 ← research cron outputs (Sunday 6 PM)
        ├── outliers-external.md
        ├── hooks-trending.md
        ├── trend-digest.md
        └── customer-voice.md
```

---

## queue.json STRUCTURE

```json
{
  "week_start": "2026-11-25",
  "week_end": "2026-12-01",
  "videos": [
    {
      "id": "reel-2026-11-25-mon",
      "day": "Monday",
      "date": "2026-11-25",
      "series": "UK-vs-Ghana",
      "title": "Cockerel Mornings",
      "hook": "Ghana morning? Cockerel wakes you at 5 AM. UK morning? Alarm at 7 AM. I'll take the cockerel.",
      "file": "content-output/batch-2026-11-24/mon-uk-ghana-cockerel.mp4",
      "script": "batch-briefs/2026-11-24/mon-uk-vs-ghana-SCRIPT.md",
      "caption": "[full caption text here, 150-200 chars]",
      "hashtags": "#2Real #UKvsGhana #GhanaMorning #CockerelAlarm #Ghana",
      "platforms": ["facebook", "instagram", "tiktok", "youtube", "wa-status"],
      "runtime": "28s",
      "status": "queued",
      "posted_at": null,
      "archived_at": null
    },
    {
      "id": "reel-2026-11-26-tue",
      "day": "Tuesday",
      "date": "2026-11-26",
      "series": "Red-Flag",
      "title": "Written Quote Red Flag",
      "hook": "If your contractor won't put the quote in writing, walk away.",
      ...
    }
  ]
}
```

---

## TROUBLESHOOTING

**Q: "What posts today?" shows nothing**  
A: Queue might be empty. Check:
1. Did you run "ingest batch" after Sunday render?
2. Is `queue.json` present in `content-queue/`?
3. Run "queue status" to see full week — if empty, re-ingest

**Q: Video file path broken (can't preview)**  
A: Video might have been moved/renamed after ingest. Fix:
1. Find video in `content-output/batch-*/`
2. Update file path in `queue.json` manually
3. Or re-run "ingest batch" to rebuild queue

**Q: Caption doesn't match video**  
A: Script-to-video mismatch during ingest. Fix:
1. Open script in `batch-briefs/YYYY-MM-DD/[day]-SCRIPT.md`
2. Copy correct caption
3. Update `queue.json` caption field manually
4. Or edit script, re-ingest batch

**Q: Obsidian Canvas not syncing with voice commands**  
A: Both read same `queue.json` file. If out of sync:
1. Close Obsidian Canvas
2. Use voice commands to update queue ("posted", "skip", etc.)
3. Reopen Canvas — should refresh

**Q: Forgot to say "posted" yesterday, now two videos showing**  
A: Queue shows overdue + today's video. Mark yesterday posted:
1. Say "mark mon posted" (or specific day)
2. Hermes logs retroactively
3. Today's video now shows alone

---

## TIMING BREAKDOWN (Weekly)

**Sunday research + scripting + rendering + ingest:** ~3 hours  
  - Research crons: 30 min automated (you're offline)
  - Kofi scripting: 30 min automated (you're offline)
  - Your script review: 30 min (read, edit if needed)
  - Batch render (Claude.ai): 1-1.5 hours (7 videos, face-locked workflow)
  - Ingest batch: 5 min (voice command, automated matching)

**Daily posting (Mon-Sun):** ~5 min/day × 7 = 35 min/week  
  - 12:05 AM: Hermes reminder arrives
  - You: "what posts today?" → 1 min review video + caption
  - Post to 5 platforms: 3 min (copy caption ×5, upload video ×5)
  - Say "posted": 1 min (Hermes logs, archives, queues tomorrow)

**Total weekly time:** 3h 35min (Sunday 3h, daily 5min × 7)

**Before queue system (old way):**
  - Daily posting: 20 min × 7 = 140 min/week (find file, remember caption, post ×5, manually log)
  - Total: 180 min + 3h scripting/rendering = **5h+ weekly**

**Time saved with queue:** **~2 hours/week** (140min old posting - 35min new posting = 105min saved)

---

## CHANGELOG

**24/11/26 — Initial build**
- Voice commands: ingest, what posts today, posted, queue status, skip
- Obsidian Canvas dashboard (week-at-a-glance)
- queue.json structure (7 videos Mon-Sun)
- 12:05 AM daily reminder cron (voice trigger)
- File structure: content-output → batch-briefs → queue → archive

**30/11/26 — MERGED INTO ONE SOURCE OF TRUTH**
- Added THE DOCTRINE (§1–§9): 7-day formula, 3 audience rules, video anatomy, script template, kill list, QC gate, sources
- Akoma re-cut as **decision-maker content** — no school/classroom pitch anywhere (we have no schools)
- 2Real adverts re-cut as **timeless + stock-independent**; thin-stock items now blocked at scripting
- Book-quote day confirmed as the 4-week Sat/Sun rotation (Motivational -> Weekend Prep -> Book Quote -> Lighter)
- Script template upgraded: 5 shots, 3 pills, verbatim VO per shot, desire + named SVA required
- Full reference batch linked: `TAIWAH/SCRIPTS/batch-week-2026-11-30/WEEK_2026-11-30_7VIDEO_BATCH_V2_FULL.md`

**Future enhancements (if needed):**
- Platform-specific captions (FB long, TikTok short, YT title+description)
- Analytics feedback loop (Hermes checks sent-log for 2× avg views, flags outliers)
- Auto-hashtag generator (pulls from trending hooks research)
- Thumbnail extractor (pulls first frame from video for Canvas preview)

---

**Built:** 24/11/26 | **Maintained by:** Sat-Nav  
**Questions?** Ask sat-nav in chat: "how do I skip a video?" or "queue not showing today's video"
