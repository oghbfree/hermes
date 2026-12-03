# 🎬 PRODUCING A REEL — the one page you follow

**Use this for tomorrow's reel.** Every step has a real path on disk. Nothing here is aspirational.

---

## WHERE THE RULES LIVE (read in this order)

| # | File | What it is |
|---|------|-----------|
| 1 | `content-queue/QUEUE_README.md` | **THE DOCTRINE.** 7-day formula · 3 audience rules · video anatomy · script template · kill list · QC gate. If anything disagrees with it, it wins |
| 2 | `content-queue/queue.json` | **THE STATE.** Which slot is which, what exists, captions |
| 3 | `content-queue/WEEKLY_DASHBOARD.canvas` | **THE VIEW.** Same week, for looking at |
| 4 | `CONTENT_FLOW_STATUS_30NOV26.md` | **THE TOOLCHAIN** — what is actually installed and working |
| 5 | `TAIWAH/SCRIPTS/batch-week-2026-11-30/WEEK_2026-11-30_7VIDEO_BATCH_V2_FULL.md` | **THE DEPTH REFERENCE.** Copy its detail level every week |
| 6 | `TAIWAH_CHARACTER_ANCHOR_MASTER.md` §1 | **CANON.** Who Taiwah is. Read before scripting |

---

## THE 9 STEPS

### 1. Pick the slot — `QUEUE_README.md §1`
Which day is it? The series is not a choice, it's fixed by the formula:
Mon UK-vs-Ghana · Tue Red Flag · Wed Akoma (decision-maker) · Thu Product · Fri/Sat/Sun 2Real general
(Sat/Sun rotate: Motivational → Weekend Prep → **Book Quote** → Lighter)

### 2. Write or fetch the script — `§4`
Kofi (`@content-buddy`) writes it, or take one from `TAIWAH/SCRIPTS/`. Every field filled:
series · title · hook · 5-shot VO verbatim · 3 pills with timings · caption.

### 3. Pass the stock gate — `§2b` and `§2c`
- **Product-led video?** The hero item must be **repeat-stocked**, never a single unit.
- **Prices** come from `2real-agent/jiji_listings_full.json` — the live scrape, `price_title` field.
  Never invent a price, never write "TBC".
- **2Real must be timeless** — no dates, no "this week only", no scarcity.

### 4. Render the clips
- Stills/frames: `scripts/content_engine.py` (refuses to save on overlap or text-fit failure)
- Reel assembly: `Content/reel-template-2real/2RealReel/` → `npx hyperframes check`, then `render`
- Taiwah's face is **locked to `MASTER_LOCK.png`**. Logos only from `content-assets/`.
- **Never describe a logo, brand name or on-screen text inside a generation prompt** — real logos get composited; pill text is drawn on the frame.

### 5. QC GATE — nothing ships without these (`§7`)
| Check | Command |
|---|---|
| Seed object correct | `scripts/seed_check.py <seed.png> "<expected tool>"` |
| Clip fits slot, no baked signage | `scripts/reel_clip_qc.py <clip.mp4> <slot_s> --expected-tool "<tool>"` |
| Voice matches Taiwah | `scripts/voice_match_gate.py <wav>` |
| Caption slop | SlopMonster `content_tool.py slopcheck` → 5/5 CLEAN |
| **Frames** | Look at **frame 0 AND the last frame** yourself. The drill bug and the "$500 sign" both hid there |

### 6. Save it in the right place — this is where discipline is lost
```
content-output/batch-YYYY-MM-DD/<day>-<brand>-<slug>.mp4
content-output/batch-YYYY-MM-DD/<day>-<brand>-<slug>.caption.txt
```
Example: `batch-2026-12-02/wed-2real-watched-closer.mp4` + `.caption.txt`

### 7. Update the queue — say **`ingest batch YYYY-MM-DD`**
I write it into `queue.json` and redraw the canvas. **If this step is skipped the dashboard lies.**

### 8. Post to the 5 platforms
FB · Instagram · TikTok · YouTube Shorts · WhatsApp Status — same caption, CTA `0204252252` on all.

### 9. Say **`posted`**
Then I log to `content-output/sent-log.md` and `TAIWAH/PUBLISH_LOG.md`, and mark the slot posted.
**Nothing gets marked posted until you say so** — a relayed "H said publish" is intent, not confirmation.

---

## THE FOUR THINGS THAT KILL A REEL (check before you render, not after)

1. **Over 28 seconds**, or a hook that arrives after 2 seconds
2. **No voiceover** — a caption-only reel is a silent reel
3. **Wrong pill count** — must be exactly 3: series ID (0–5s) · payoff (11–23s) · phone CTA (25–28s)
4. **A COGS/margin figure, an exit story, or invented scarcity** anywhere in VO, pills or caption

---

## KNOWN WEAK POINTS FROM 2 DEC 2026

- **Series-ID pill keeps getting dropped.** "Watched Closer" went out with the handle and the CTA but no `2 REAL` pill. It is the cheapest pill to add and the one that builds the series.
- **480×854 keeps being the export size.** That is the *floor*, not the target. 1080×1920 is primary — it is the difference between soft and sharp on TikTok.
- **No 7-day batch has been built since 26 Oct.** Single reels on the day are what fill the queue now; the Sunday batch is the thing that would stop the six empty slots.