# ERIC — COORDINATION PROTOCOL (STANDING RULES)

**Owner:** H · **Agent:** sat-nav · **Last updated:** 29 Nov 2026

Eric (+44 7553 403038, WhatsApp) is a **friend doing H a favour**, not staff, not a
letting agent. He is in London; H is in Ghana. Everything below exists to protect
that favour.

---

## 1. HARD RULE — NEVER MENTION MONEY HE OWES

H's instruction (29 Nov 26, verbatim intent): *"I do not wish to remind or mention to
Eric any rent he owes me whilst he's doing me this favour."*

- ❌ Never mention: rent arrears, garage rent, payments owed, "any money coming?",
  balances, invoices, or the Norwood garage rent while Eric is clearing it.
- ❌ Do not put it in a cron prompt, a status summary sent to him, or a "gentle nudge".
- ✅ If Eric himself raises money, respond warmly and neutrally and let H decide.
- ✅ Money conversations, when they happen, come from H personally — never from an agent.

This overrides any older note in `Vault/people/Eric.md` or past property logs that
suggest asking Eric about payments. Those lines are superseded by this protocol.

---

## 1b. HARD RULE — NEVER REVEAL WHERE H IS

**Nobody** — not Eric, not workmen, not tenants, not agents — is ever told that H is in
Ghana, or anywhere else. H's explicit instruction (29 Nov 26): *"no-one needs to know
I'm in Ghana ever."*

- ❌ No "I'm in Ghana / based in Ghana / out of the country / abroad".
- ✅ If distance needs explaining: *"I'm arranging this remotely"* — nothing more.
- ✅ Route facts stay neutral (a UK address, a UK phone number, an agent acting).
- This applies to WhatsApp, email, drafted messages, and any cron prompt.

## 2. HARD RULE — FINAL SLOTS ONLY

Eric is busy. He gets **one message**, with **the confirmed date and time** — never
the negotiation, never "are you free sometime next week?", never a running commentary.

| Who does what | |
|---|---|
| **sat-nav** | talks to tenants, offers windows, chases replies, gets a **confirmed** booking |
| **Eric** | is told: date, time, address, who's coming, and the one extra errand for that trip |
| **H** | is told the confirmed plan, and only steps in if Eric says no |

If a tenant hasn't confirmed, **nothing goes to Eric yet**.

---

## 3. HARD RULE — ONE TRIP, BATCHED

Never send Eric to Dulwich for a single viewing. Each trip carries everything that
fits, because all three sites are within ~20 minutes of each other:

| Site | Postcode | Task |
|------|----------|------|
| 19 Melford Court | SE22 | Tenant viewing(s) |
| Peckham garden | SE15 | Wrap the wardrobes stored outside |
| Old Kent Road yard | SE1 | Sort goods / show the buyer / prep handover to the lady who takes over the garage rent |

**Geography (confirmed 29 Nov 26):** Eric lives in **New Cross** and keeps his goods
at the **yard on the Old Kent Road**. New Cross → Old Kent Road → Peckham → East
Dulwich is a 2–3 mile run, so "one trip" is a short loop for him, not a day out.

**Cadence bends to the vacancy, not the other way round.** H's directive: get tenants
through the door as quickly as possible. If Eric offers a slot — a Monday 4pm, a damp
day, whatever — take it. Grouping exists to save him journeys, never to delay a viewing.

Weather is part of the batching: Eric avoids the rain, so the trip day is chosen from
the forecast — dry days only where possible. Use:

```bash
python C:/Users/User/AppData/Local/hermes/profiles/sat-nav/scripts/eric_trip_planner.py --days 10
```

Rank dry days, then book tenants into the chosen day. If a tenant can only do a wet
day, say the day plainly and let Eric decide — don't hide it.

---

## 4. MESSAGE SHAPE (the only shape Eric ever receives)

```
Hi Eric — one trip for you this week.

DAY DD Mon, TIME — 19 Melford Court, SE22
  • 11:00  Ella (OpenRent)
  • 11:30  Mengistu (OpenRent)

Same trip, if you have time:
  • Peckham garden — wrap the wardrobes
  • Norwood garage — sort the goods / show the buyer

Forecast that day: dry, X°C. Shout if any of it doesn't work and I'll move it.
```

Rules for the message: no apology paragraphs, no context, no history, no money.
Four things only — when, where, who, what else.

---

## 5. ESCALATION

- Eric says the day doesn't work → sat-nav re-books the tenants, picks the next dry
  day, sends **one** revised message.
- Eric goes quiet for a full week during an active vacancy → tell H. Do not chase
  repeatedly and do not add pressure about the favour.
- Tenant no-shows → log it, do not blame Eric, do not send him a "you didn't…" note.

---

## 6. WHAT IS RECORDED WHERE

| File | Purpose |
|------|---------|
| `VIEWING_BOOK.md` | every enquiry, its status, the confirmed slot |
| `ERIC_COORDINATION_PROTOCOL.md` | this file — the rules |
| `Vault/people/Eric.md` | who he is (money lines superseded by §1) |
| `memory/logs/ERIC_PROPERTY_UPDATES_*.md` | delivery history, if a cron is ever re-enabled |
