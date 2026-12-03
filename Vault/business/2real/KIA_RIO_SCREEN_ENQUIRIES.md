# 🚗 KIA RIO — RADIO / BLUETOOTH SCREEN — EVERYONE MESSAGED

**Compiled 2 Dec 2026** from the Jiji nudge sent-log (actual outbound messages, 1,027 records) and
the WhatsApp bridge log.

---

## JIJI — 5 contacts actually messaged (verified against `nudge_sent_log.json`)

| # | Name | User ID | Chat URL | Last message sent | What was sold to them |
|---|------|---------|----------|-------------------|------------------------|
| 1 | **Mends Autoparts** | 1418294 | `/profile-messages/1418294_5952368` | **23 Oct 2026 17:32** | "Kia Rio 2012 2014 2015 2016 **Android Video Car Tape**" |
| 2 | **Alex Asare** | 61722 | `/profile-messages/61722_16850737` | **25 Oct 2026 10:17** | "**Car Play Android Screen for Kia Rio 5**" |
| 3 | **Techrol Automobile Services** | 1317141 | `/profile-messages/1317141_12319329` | **25 Oct 2026 10:17** | "**Kia Rio 2012-2017 Android Carplay Radio**" |
| 4 | **Nat Citadel Logistics** | 408853 | `/profile-messages/408853_16323196` | **19 Nov 2026 10:11** | "Kia / Hyundai…" (Kia range follow-up) |
| 5 | Kofi Xavier | 2282935 | `/profile-messages/2282935_7648447` | 23 Oct 2026 17:33 | **Kia MORNING 2013-17** fullscreen Android — *not a Rio, listed for completeness* |

All five are **2Real as the seller** — these are people who enquired about the Kia Rio screen
listings, not people H was buying from.

⚠️ **Only 2 were followed up twice** (Alex Asare and Techrol — both still sitting in the nudge
queue as unanswered). Mends Autoparts, Nat Citadel and Kofi Xavier had **one message and nothing since.**

---

## WHATSAPP — could not be recovered

| Attempt | Result |
|---|---|
| Bridge log grep (262 MB, all traffic since 26 Nov) | **0 messages** mention Kia, carplay, radio+bluetooth or Android screen. The log window only covers ~28 h of uptime, so older chats aren't in it |
| WhatsApp Web global search | Input accepts the text (`kia`) but the result list does not filter — the app is in a stale search state and needs a manual reload. Not a data problem, a UI one |
| IndexedDB direct read (`model-storage`, 19,306 messages) | **Message bodies are encrypted** (`msgRowOpaqueData`) — nothing greppable client-side |

**So the honest position: I can prove 5 on Jiji, and I cannot prove or disprove WhatsApp.**

### To close it in 30 seconds
In WhatsApp Web, click the search box and type `rio`, then press **Enter** (typing alone only
filters chats — Enter runs the message search). Or tell me a name/number and I will pull that
thread directly.

---

## WHY THIS LIST MATTERS

These are **demand signals for a part that turns over fast**. Four people wanted a Kia Rio
head unit in one month. If any of them never completed, they are warm — a single message each
saying what is in stock now is cheaper than any advert.

**Suggested next action:** one short message to Mends Autoparts, Nat Citadel and Alex Asare
asking if they still need it and what model year. Do not batch all four into a broadcast — Jiji
nudges that read as bulk get ignored.