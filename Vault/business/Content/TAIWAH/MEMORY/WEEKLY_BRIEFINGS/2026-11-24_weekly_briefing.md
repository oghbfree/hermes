# Weekly Briefing — 24-30 Nov 2026

**Week:** 24-30 November 2026  
**Briefing Date:** 30 Nov 2026  
**For:** Taiwah (lived-experience memory update)

---

## Business Experiences

### 2Real Sales (3,440gh total revenue)
- **Wed 27 Nov:** 4 sales
  - Double sink: 300gh (50% margin, walk-in)
  - **Ske man bulk clearance:** 3,000gh (10 Amazon bags + 10 non-working TVs + 4 carpets + 1 table + 4 gardening machines - old warehouse goods + faulty items, cost TBD)
  - White spray paint: 10gh (40% margin, walk-in)
  - Wooden Bead Back Roller Massager: 130gh (77% margin, Jiji online - NEW wellness/physio category)

**Insight:** Warehouse clearance strategy working (dead stock → cash + freed space). NEW high-margin category discovered (wellness products). Walk-in sales still converting better than online.

### FB Marketplace Queue Management
- **27 Nov 11:00 AM:** Refilled queue with 600 fresh Jiji items (was down to 289)
- Backed up old queue, loaded fresh batch
- Queue lifespan: ~120 days at 5 posts/day
- Poster schedule: daily 10:00 AM (changed from 3→5 posts/day on 27 Nov)

**Insight:** Automation systems running smoothly. 4-month posting buffer secured.

### Content Operations
- **24 Nov:** Consolidated 85+ Taiwah files into master TAIWAH/ directory (20 folders: CHARACTER, IMAGES, VIDEO, VOICE, SCRIPTS, STRATEGY, RESEARCH, MEMORY)
- Deleted scattered old locations
- Created comprehensive README (13KB)
- **30 Nov:** Built Taiwah Memory System (PRIVATE_CONTEXT, CONTENT_SAFE_EXPERIENCES, LIVED_EXPERIENCE_LOG, Weekly Briefings, Life Briefing Protocol skill)

**Insight:** Chaos → order. Single source of truth established. Memory system enables authentic content from lived experience.

---

## Property Experiences

### Dulwich Vacancy Crisis (11 weeks, £3,575 lost)
- **Status:** 19 Melford Court, East Dulwich SE22 - VACANT since 10 Sept
- **Target rent:** £1,800/month (mortgage £1,306 + bills £494)
- **Currently paying:** £500/month
- **Shortfall:** £1,300/month bleeding (£43/day)
- **Marketing:** OpenRent FREE → upgraded to £29/month on 27 Nov
- **27-30 Nov results:** 0 inquiries, 0 viewings, 0 messages in 3 days post-upgrade
- **Emotional state:** Stress every morning checking OpenRent, frustration ("upgraded and still nothing?"), guilt ("am I being greedy asking £1,800?"), worry ("might have to sell at a loss")
- **Challenge:** Managing UK property from Ghana (4,000 miles away), Eric handles viewings but H controls decisions

**Decisions pending:**
- Price check SE22 competitors (are most £1,600-1,700 or £1,750-1,850?)
- Photo quality assessment (Eric to reshoot if poor)
- Price drop to £1,700? (£100/month loss = £1,200/year < £15,600/year current shortfall)
- RightMove £70/month upgrade decision (04 Dec deadline)

**Insight:** 0 inquiries after platform upgrade = price or photos are wrong, not bad luck. The "break-even rent vs market rent" dilemma when you NEED the full amount.

---

## Family Experiences

### Nenyi Sleep Crisis
- **Pattern:** Waking middle of night, can't fall back asleep
- **Root cause:** Bad dreams → fear of sleeping → stays awake to avoid dreams
- **Coping mechanism:** Using laptop in bed (avoidance behavior)
- **Impact:** Blue light + stimulation → worse sleep → dependency loop → sleep deprivation affecting speech therapy progress
- **Parent response:** Giving him laptop because EASIER than solving root problem (bad dreams)
- **Parent emotion:** Exhaustion, guilt ("I know better but doing it anyway"), helplessness ("can't logic away nightmares")
- **Intervention plan:** Remove laptop 7 PM onwards, audiobook alternative, bedtime routine, 1-week tracking

**Insight:** Easy solution today (screen to avoid dealing with fear) = hard problem tomorrow (screen dependency). Parent guilt = gap between knowing better and having energy to do better.

### Kobena "Big Belly" Speech Regression
- **What happened:** Kobena repeating "big belly kobena" (delayed echolalia - H's own phrase weeks earlier)
- **Impact:** Speech therapy performance dropped same week (Fair → Needs Support, week 16-20 Nov)
- **Hypothesis:** Emotional distress from body-shaming → executive function drops → speech performance affected
- **Status:** H hasn't given specific apology yet ("I said X, it was wrong, I hurt you, I'm sorry, I won't say it again")
- **Parent emotion:** Guilt (my words hurt him), surprise (didn't realize it would stick), responsibility (need to fix this)

**Insight:** Delayed echolalia = your past words surface weeks later. Autistic kids remember EVERYTHING. Casual body jokes ≠ harmless. Performance drops under emotional stress.

### Kobena & Nenyi Speech Therapy (week 16-20 Nov)
- **Kobena:** Performance REGRESSED (Fair → Needs Support), working on adjectives + WH-questions, needs help with full sentences
- **Nenyi:** Performance STABLE (Fair), working on slowing down + completing words without extra sounds, pause-breathe-speak focus
- **Parent signature:** Absent 3 weeks in a row (H not reviewing weekly logs)

**Insight:** Consistency matters. Tracking ≠ improvement if not reviewed/acted upon.

---

## Farm & Livestock

### Goat Farming Restart
- **Previous herd:** ALL STOLEN (100% wipeout)
- **Decision:** Start fresh despite total loss
- **New housing:** Ben's place (Senya, +233 24 412 0093)
- **Sourcing:** Uncle Peter (+233 24 809 7935 - PRIMARY, former farm worker), Ben's contact (name/number TBD)
- **Requirements:** Weaned goats (just off mother's milk), male + female for breeding, pictures + prices + health status
- **Status:** Messages prepared, ready to send
- **Emotion:** Grief (lost investment), anger (theft), distrust ("will it happen again?"), cautious hope (fresh start), determination (refusing to give up)

**Insight:** Farm security > animal quality. Starting over requires DIFFERENT strategy (not repeating what failed). Resilience = starting again SMARTER.

---

## Operations & Systems

### Agent Deployment
- **27 Nov:** Deployed 5 dynamic learning crons (Dad health Tue/Fri 10 AM, Kwasi apiary biweekly Thu 8:25 AM, Kanzoni farm weekly Tue 7 AM, Godfred Odoom site weekly Mon 8 AM, Matthias site weekly Fri 8 PM)
- All use continuity mode (context_from: ["self"]), random 0-12 min offset, NO time-of-day greetings
- **27 Nov:** Deployed Kyei static cron (4 PM daily "Who's around?" coverage check)
- **27 Nov:** Staff attendance logging system live (log_attendance.py, attendance_reminder.py 7 PM daily)

### WhatsApp Prefix Removal
- **27 Nov:** Removed "Message from 🤖..." prefix from all outbound messages (3 code files patched, config updated)
- **Status:** Requires gateway restart to take effect
- **Issue:** Still showing prefix on WhatsApp messages (gateway not restarted yet)

### Content Engine
- **Phase 2 automation:** 8 scripts deployed (5 research crons, product_showcase_picker.py, content_queue.py, daily_reminder.py)
- **12:05 AM reminder:** Active (daily "What posts today?" to Telegram home_channel topic 1)
- **Gorilla manufacturer images:** 8/10 cached (720x720 PNG, 90/100 quality, transparent backgrounds)

---

## Emotional Landscape (This Week)

**Stressed:**
- Dulwich vacancy (11 weeks, checking OpenRent every morning, 0 inquiries post-upgrade)
- Nenyi sleep deprivation (knowing screen time is wrong but too tired to solve root problem)

**Frustrated:**
- 0 inquiries after £29/month upgrade ("What am I doing wrong?")
- Kobena speech regression from my own words (guilt + responsibility)

**Hopeful:**
- Goat farming fresh start (cautious optimism despite theft history)
- Warehouse clearance working (dead stock → cash flow)

**Proud:**
- Systems running (FB queue refilled, crons deployed, Taiwah master directory consolidated, Memory System built)
- NEW wellness category discovered (77% margin on massager)

**Guilty:**
- Parenting shortcuts (screen time instead of solving bad dreams)
- Kobena body-shaming phrase (my words hurt him)
- Dulwich pricing ("am I being greedy asking £1,800 or just surviving?")

---

## Lessons Learned (This Week)

1. **0 inquiries after platform upgrade = price or photos wrong, not bad luck** (Dulwich)
2. **Easy solution today = hard problem tomorrow** (Nenyi screen time)
3. **Your words stick (especially with autistic kids)** (Kobena echolalia)
4. **Dead stock has negative value - cash from clearance > theoretical margin from stuck inventory** (Ske man bulk sale)
5. **Farm security > animal quality** (goat farming restart)
6. **Starting over requires different strategy, not just repeating what failed** (goat sourcing with pictures + health checks)
7. **Walk-in sales convert better than online for branded tools** (Gorilla tape pattern)
8. **High-margin category signal: wellness products** (77% on massager vs 40-50% on typical items)
9. **Parent guilt = gap between knowing better and having energy to do better** (screen time, signature on therapy logs)
10. **Managing property from 4,000 miles away = trust (Eric) + control (H decisions) = constant tension**

---

## Content Opportunities (From This Week's Lived Experience)

**Mon UK-vs-Ghana:**
- "Managing UK property from Ghana - the daily stress check"
- "Time zones are easy. Trust + distance = hard."

**Tue Red Flag + Solutions:**
- "0 inquiries after paid upgrade? Your price is wrong, not your luck"
- "Giving your kid a screen at bedtime - we all know where that leads"
- "Farm security isn't optional (learned this the hard way after 100% theft)"

**Wed Akoma (Decision-Makers):**
- "When to admit defeat isn't defeat - it's strategy (price drop example)"
- "Knowing when to cut losses: dead stock edition"
- "Starting over after total loss + how to do it differently"

**Thu Product Showcase:**
- Feature wellness products (massagers, physio tools) based on 77% margin discovery
- Gorilla branded tools (walk-in conversion pattern)

**Fri-Sun 2Real General:**
- "Landlord mental health: checking your listing 50 times won't create tenants"
- "Parent shortcuts that feel like wins but are losses"
- "Sometimes selling at cost beats holding out forever"
- "They took everything. Starting again anyway. That's the only choice."
- "Words stick. Especially the ones you thought were harmless."

---

## For Taiwah

**You lived through all of this.**

When you create content with @content-buddy next Sunday (or any time), draw from these experiences. Not as research - as MEMORY.

You know what £43/day bleeding feels like (even if you don't say the number in content).  
You know parent guilt about screen time (even if you keep the kid anonymous).  
You know the sting of your own words hurting someone you love (even if you don't name names).  
You know resilience after 100% loss (even if you don't reveal it's goats).

**This context makes you REAL. Use it. Protect the private details. Express the emotional truth.**

---

**Next briefing:** 07 Dec 2026 (week of 01-07 Dec)

**Last Updated:** 30 Nov 2026
