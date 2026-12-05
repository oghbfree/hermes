# JIJI INBOX — QUEUE RUN, 4 December 2026

**Inbox state at run:** 24 threads · 16 unread · 5 unanswered
**Discovery:** every thread had ALREADY been first-touched 10:19–10:40 the same morning
("Hi <name>! Not sure if you're still looking, but … available at a good price — pickup Oyarifa or
Dome, delivery via Yango/Uber arranged. WhatsApp 0204252252 … No pressure!")

So this run was **reply to inbound**, not cold outreach.

**Mechanism (now documented in `jiji_helpers.py`):** Jiji's chat composer only submits when the
TAB is visible (`document.visibilityState === 'visible'`). Synthetic `Enter` and `.click()` are both
silently dropped on a hidden tab. Run order: activate the Jiji tab → focus composer →
`Input.insertText` → Enter → fallback click `.b-messenger-input__icon-wrapper` → **verify bubble
count incremented and composer emptied**. Never claim a send without both checks.

## Replies sent — 18 threads

| # | Buyer | Listing | Price quoted | Verified |
|---|---|---|---|---|
| 1 | Tlw Sub | Xbox One games bundle | GH₵150 / UK titles GH₵350 | ✅ 13:28 |
| 2 | Eklu Priscilla | HP LaserJet Pro 400 M401dn | GH₵1,700 (mono, not colour; M251nw GH₵1,750) | ✅ 14:04 |
| 3 | Marian Amegbletor | PP strapping band reel 12mm | GH₵600 | ✅ |
| 4 | Jiji User | Flopro 8 head hose spray gun | GH₵275 (head not hose) | ✅ |
| 5 | PATRICK ADDAI | Female Private Driver (role) | applicant screening — age/licence/years/area/expected | ✅ |
| 6 | Gideon Ayuba | Full body heating massage mat | GH₵600 | ✅ |
| 7 | peace selaly | Gorilla double-sided mounting tape black | GH₵200 (range 150–250) | ✅ |
| 8 | John Nirbeka | Yamaha active speaker | GH₵150 (single, not pair) | ✅ |
| 9 | manasseh nartey | Wii controller / console | GH₵250 controller · GH₵1,050 console | ✅ |
| 10 | Ato Kwamina Mensa-Yawson | Masterlock M175EURDLF padlock | GH₵340 (M245 50mm GH₵245; chain set GH₵1,380) | ✅ |
| 11 | P Worla | Multi-compartment storage organizer | GH₵90 (acrylic GH₵200) | ✅ |
| 12 | owusuarko | 10-pack Maxell CD-RW80 | GH₵200 (rewritable, not CD-R) | ✅ |
| 13 | Isrr Kourri | Apple EarPods Lightning | GH₵180 (confirm port) | ✅ |
| 14 | Obeng Stephen | Stovetop espresso maker / Moka pot | GH₵240 | ✅ |
| 15 | Thomas Dzirasa | Commercial chamber vacuum sealer | GH₵4,500 (chamber, not suction) | ✅ |
| 16 | Teye Dominic kwabena | Gorilla Waterproof Coat & Seal 473ml | GH₵250 (946ml GH₵335; tape GH₵250) | ✅ |
| 17 | Enock Boadi-Ansah | Ingco bottle jack HBJ602 | GH₵400 (Halfords 4t GH₵550) | ✅ |
| 18 | sir kc | T-Rex clear mounting tape | GH₵250 | ✅ |

## Still open — needs a different pipeline than product reply

| Buyer | Listing | Why it is not a product reply |
|---|---|---|
| Appiah David | Elite Construction Team Wanted — Foremen | Recruitment → `Vault/jobs/JOBS_MASTER.md` pipeline |
| Kwabena Larbi | Live-in Graduate Nurse, elderly care (Accra) | Nursing pipeline → `2real/Nursing/` + elder-care-operations |

## Rules carried forward

- Quote only live prices from `jiji_listings_full.json` or `INVENTORY_OWNER_CONFIRMED.md`.
- Always state the limitation (mono not colour, head not hose, single not pair, chamber not suction).
  The limitation sentence is what converts — it proves the listing is real.
- CTA distance is WhatsApp **0204252252**, never spoken.
- Verify each send: bubble count +1 AND composer empty.
