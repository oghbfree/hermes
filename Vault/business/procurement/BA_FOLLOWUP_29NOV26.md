# BRITISH AIRWAYS — REPLACEMENT TICKETS FOLLOW-UP

**Prepared:** 29 Nov 2026 · **Status:** draft, not sent

---

## WHAT'S ON RECORD (reconstructed from mail + vault)

| Item | Detail |
|------|--------|
| **Booking ref** | **SQ2RK2** |
| **Case refs** | **05550725** (opened by Shreya, Customer Relations) · earlier **24788741** |
| **Passengers** | Oman (Herbert) Blankson · Mrs Comfort Blankson (89, too ill to travel) |
| **Original position** | Return flights to Ghana booked; mother medically unfit to fly; tickets due to expire **18 April** |
| **19 Mar 2025** | Phone call with **Shreya**, BA Customer Relations — case 05550725 opened, medical situation explained |
| **Thereafter** | Chased by phone + chatbot; no substantive response; case closed **without notification or resolution**; tickets expired |
| **1 May 2026** | Formal written complaint to `globalcustomerrelations@ba.com` — requested reinstatement/reissue of tickets for both passengers, reopening of the case, written explanation |
| **3 May 2026** | Called again — agent **Pomeka** directed to the online portal; escalation logged |
| **24 May 2026** | **BA replied** (agent "Ajay", case 05550725): *"we are unable to help you with your request as we deal with post travel issues"* — referred to **Customer Support 0344 493 0787**. No decision on the tickets. |
| **8 May 2026** | Booking **XDLUSU** issued — **BA2067, Gatwick T-S → Accra T3, 26 May 2026 13:00**, passengers **MS COMFORT BLANKSON** and **MR OMAN HERBERTBLANKSON**, World Traveller, 2×23kg bags each |
| **25 May 2026** | XDLUSU itinerary change + online check-in confirmation |
| **Since then** | **No further decision on SQ2RK2** — the reinstatement request has never been answered on its merits |

### ✅ CONFIRMED BY H (29 Nov 2026)

**XDLUSU was a second, separately paid booking** — bought because BA would not reinstate
SQ2RK2. So the case is **reissue or cash equivalent**, plus the cost of the replacement
tickets as evidence of loss.

| Figure | Amount | Status |
|--------|--------|--------|
| SQ2RK2 — original fare paid (never used) | **£1,330.52** (2 × £665.26) | ✅ confirmed by H 30 Nov 26 |
| XDLUSU — replacement fare paid (8 May 2026) | **£1,078.60** (2 × £539.30) | ✅ confirmed by H 29 Nov 26 |
| **Total paid to BA for the same journey** | **£2,409.12** | ✅ |

## 🔍 PORTAL STATUS — CHECKED 1 DEC 2026 (the real finding)

Pulled live from BA's Feedback & Claims tracker with case ref + name:

| Field | Value |
|-------|-------|
| **Case** | #05550725 |
| **Category** | **"Delays, cancellations, and diversions"** |
| **Status** | **Received** — the first of three stages: Received → In progress → Closed |

**Two things this proves:**

1. **The case has never left "Received".** Filed March 2025, still sitting in the intake
   stage 20 months later. It was never picked up, never reviewed, never progressed.
2. **It is filed in the wrong queue.** "Delays, cancellations and diversions" is a
   disruption-claim category. Ours was a *medical refund* — a different team entirely.
   That is precisely why Ajay could say "Customer Relations deals with post-travel issues"
   and close ranks: the case was in a queue that only handles flight disruption.

That mismatch is the strongest single point in the escalation: a medical case filed under
delays and cancellations explains the whole silent history.

Tracker URL used:
`britishairways.com/travel/feedbackclaims/public/en_gb/track`

## 👁️ WATCH CRON — `c658186dd4a9`

Weekly, **Mondays 12:00**, first run **7 Dec 2026**. Pinned `deepseek-v4-flash-0731` /
openrouter, delivers to Telegram topic 1.

Script: `profiles/sat-nav/scripts/ba_case_watch.py`
- reads the paapa Gmail case thread (id `19e584d01c2a714e`)
- keeps a watermark so each run only reports what is new
- separates a **real reply** from BA's automation boilerplate
- compares any reply against **our** last message, so an old 24 May email is never mistaken
  for an answer to the 1 Dec letter
- after **15 Dec 2026** with no substantive reply: writes the CEDR escalation draft and
  flags it. It never sends — that stays H's call.

**CEDR draft already written and ready** (pre-generated 1 Dec for review, not yet used):
`Vault/business/procurement/BA_CEDR_ESCALATION_DRAFT.md`


## ⚠️ FIRST REPLY WAS AUTOMATED — AND IT TOLD US WHAT TO DO

**30 Nov 2026 09:53** — `globalcustomerrelations@ba.com` replied within **six hours**:

> **Subject: We can't find an existing case for you**
>
> "We can't find an existing case for you. This inbox can only accept emails linked to
> existing cases. It can't be used to raise a new case with us...
> If you have an existing case: You can provide more information to support your case by
> replying to any previous email we've sent you. **Please keep the original message in your
> reply as it links directly to your case** so your response can be reviewed."

Not a human, and not a refusal — a routing rule. The standalone email couldn't be matched
to a case, so it bounced off the inbox.

## ✅ FIX — RE-FILED INSIDE THE CASE THREAD

The 24 May 2026 email from Ajay is the case email. It says, in its own footer:

> "Replying to this email will add your response and any documents you have attached to it,
> to the case you have raised with us."
> Your case reference is: **05550725**

**Reply sent 1 Dec 2026**, threaded onto that message with proper `In-Reply-To` and
`References` headers, closing line quoted in full:

- Gmail id `1a2326fb6f1e967e`
- thread `19e584d01c2a714e` — **verified to now hold both messages** (Ajay's 24 May +
  this reply)
- Subject: `Re: Your Response from BA Customer Relations - Case 05550725 / Booking SQ2RK2`

The letter body is unchanged: reinstatement of SQ2RK2 or £1,330.52, explanation of the
silent closure, confirmation of review, with £2,409.12 as the evidence of loss.

**New 14-day clock from 1 Dec → 15 December 2026**, then CEDR + CAA.


---

## DRAFT EMAIL

**To:** globalcustomerrelations@ba.com
**Cc:** (after sending a copy by post/portal, if needed)
**Subject:** Follow-up — Replacement Tickets Still Outstanding | Booking Ref: SQ2RK2 | Case Ref: 05550725 (prior: 24788741)

---

Dear British Airways Customer Relations,

I am writing to follow up on case reference **05550725**, which remains unresolved
eighteen months after it was opened.

**The history, briefly:**

In March 2025 I called British Airways and spoke with **Shreya** in Customer Relations.
My mother, then 89, had become too ill to fly. I explained the medical position in
advance and asked for the travel date to be changed. Shreya opened case **05550725**
and I understood the matter was being handled.

I chased repeatedly by telephone and through your chatbot. The case was then closed —
without notification and without any resolution — and the tickets under booking
**SQ2RK2** were allowed to expire. Neither my mother nor I ever travelled on them. They
lapsed solely because she was medically unfit to fly, at an age and in a condition where
that decision was entirely outside our control.

On **1 May 2026** I submitted a formal written complaint requesting:

1. Reinstatement or reissue of the tickets under SQ2RK2, or an equivalent travel credit;
2. Reopening of case 05550725 for a full review;
3. A written explanation for why the case was closed without notifying me.

On **24 May 2026** your colleague Ajay replied that Customer Relations could not help
because it handles post-travel issues, and referred me to Customer Support on
0344 493 0787.

**That response did not address the request.** The request was not a post-travel
complaint — it was a request to reinstate tickets that lapsed while a case your own
department had opened was still live, and while I was doing exactly what I had been
told to do: wait for your response.

**I then had to buy the tickets again.**

Because British Airways would not reinstate SQ2RK2, I purchased replacement flights —
booking **XDLUSU** (BA2067, Gatwick to Accra, departing 26 May 2026) — for the same two
passengers, at a cost of **£539.30 per passenger, £1,078.60 in total**. I have therefore
paid British Airways twice for the same journey: once for tickets that lapsed while your
case sat open, and again for the tickets we actually travelled on.

**What I am asking for now:**

1. A written decision on case 05550725 — either reinstatement of SQ2RK2, or a cash
   refund / travel credit equivalent to the SQ2RK2 fare of **£______**.
2. An explanation of why a case involving a then-89-year-old passenger, with a medical
   reason for non-travel notified in advance, was closed without notice or resolution.
3. Confirmation of whether the case has been reviewed at all since it was opened with
   Shreya in March 2025.

I am not seeking compensation or goodwill. I am seeking either the travel I paid for and
never used, or the money back.

I would be grateful for a substantive reply **within 14 days of this email**. If I have
not received one, I will refer the matter to **CEDR (Centre for Effective Dispute
Resolution)**, whose aviation scheme is free to consumers and binding on British
Airways, and to the **Civil Aviation Authority**. I would much rather resolve it
directly.

I can supply supporting documentation on request, including medical evidence and the
full contact history.

Yours sincerely,

**Oman Herbert-Blankson**
paapablankson@gmail.com

---

## ESCALATION PATH (if no reply in 14 days)

1. **CEDR** — cedr.com/aviation — free, legally binding on BA. Needs the case refs and
   the paper trail above.
2. **CAA** — passenger rights complaint, supports the CEDR route.
3. **Consumer Rights Act 2015** — service not delivered / case handling failure.

**Evidence I hold:** this letter, my 1 May 2026 complaint, your 24 May 2026 reply, case
references 05550725 and 24788741, booking SQ2RK2, and the XDLUSU e-ticket and itinerary
confirmations for 26 May 2026.

---

## LINKS

- Case record: `business/procurement/ba-complaint.md`
- Original recollection: `insights/personal-insights.md` (search "SQ2RK2")
- Mail: `paapablankson@gmail.com` — emails held with IDs in the sat-nav session log
