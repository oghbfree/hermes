# BA — status check + final chase (16/12/26)

## What the Gmail thread actually contains (checked in paapablankson@gmail.com, 16/12/26)

| Date | Direction | What |
|---|---|---|
| 28 Feb 2026 | H → BA | earlier escalation with attachments |
| 1 May 2026 | H → BA | formal written complaint to globalcustomerrelations@ba.com |
| **24 May 2026** | **BA → H** | **"Ajay", Customer Relations:** *"We at Customer Relations are unable to help you with your request as we deal with post travel issues. I'd suggest you contact our Customer Support team… 0344 493 0787."* Case ref 05550725. **No decision on the tickets.** |
| 30 Nov 2026 | H → BA | follow-up: "Replacement Tickets Still Outstanding, booking SQ2RK2, case 05550725 (prior 24788741)" |
| 1 Dec 2026 | H → BA | "Your Response from BA Customer Relations" — reply to the portal status |
| since 1 Dec | — | **NOTHING from BA. 15 days of silence.** |

**So: the emails WERE sent** (both appear in the thread, from paapablankson@gmail.com). What has not
happened is a reply — BA's only written answer in the whole file is the 24 May deflection.

## Why the watcher has been silent: the Google token is dead
`ba_case_watch.py` failed on run:
```
WATCH FAILED: RefreshError: ('invalid_grant: Token has been expired or revoked.')
```
The OAuth client is in **testing** mode, where Google kills refresh tokens after **7 days**. The token was
last good on 1 Dec, so the weekly watcher has been blind since about **8 Dec**. It exits 0 while failing, so the
cron reported `ok` — that is why nothing looked wrong.

**Fix:** `cd C:/Users/User/AppData/Local/hermes/profiles/sat-nav && python scripts/reauth_google.py`
— opens a browser, sign in as paapablankson@gmail.com, click Allow. Permanent fix: publish the OAuth app in
Google Cloud console so tokens stop expiring weekly.

## Final chase email — ✅ SENT 16/12/26 04:57

**Sent to `globalcustomerrelations@ba.com` from paapablankson@gmail.com.** Verified two ways: the Gmail
"Message sent" confirmation at send time, and the message appears in the mailbox (search `subject:"FINAL CHASE"`,
dated 04:57 16 Dec). Sent through the signed-in browser session, so it did not depend on the dead API token.
**14-day deadline: 30 Dec 2026.** If BA is silent, submit CEDR on 31 Dec.

<details><summary>Exact text sent</summary>

**To:** `globalcustomerrelations@ba.com`
**Subject:** FINAL CHASE — Case 05550725 / Booking SQ2RK2 — substantive response required within 14 days

> Dear British Airways Customer Relations,
>
> I write again about **case 05550725** and **booking SQ2RK2**, following my messages of 30 November and
> 1 December 2026, to which I have received no reply.
>
> On 24 May 2026 your colleague Ajay advised that Customer Relations "deal with post travel issues" and referred
> me to Customer Support on 0344 493 0787. I followed that route. It has produced no decision on my case. Being
> referred from one department to another is not a resolution, and eighteen months after the case was opened I
> still do not have one.
>
> What remains outstanding:
> 1. Reinstatement of booking SQ2RK2, or a refund or travel credit of **£1,330.52** for two tickets paid for and
>    never used;
> 2. An explanation of why a case concerning a passenger who was then 89 and medically unfit to fly — with the
>    medical position notified in advance — was closed without notice or resolution;
> 3. Confirmation that the case has actually been reviewed by a human being.
>
> I require a **substantive written response within 14 days** of this email. If none arrives, or if the response
> merely repeats the referral to a telephone line, I will treat the matter as deadlocked and refer it to **CEDR**,
> the approved aviation ADR body, and copy the **Civil Aviation Authority**. Please treat this email as my request
> for your final viewpoint.
>
> The file: complaint of 1 May 2026; your reply of 24 May 2026; case references 05550725 and 24788741; SQ2RK2 at
> £665.26 per ticket; replacement XDLUSU at £539.30 per ticket — **£2,409.12 paid to British Airways for one
> journey**. Medical evidence and the full contact history are available on request.
>
> Yours sincerely,
> Oman Herbert-Blankson
> paapablankson@gmail.com · booking SQ2RK2 · case 05550725

## After sending
- CEDR escalation is already drafted and fact-checked: `business/procurement/BA_CEDR_ESCALATION_DRAFT.md`
  (submit at cedr.com/aviation, copy the CAA).
- The 14-day clock from this email lands on **30 Dec 2026**. If BA is silent again, submit CEDR on 31 Dec.


---

## 9. What BA actually sent back — and the fix (16/12/26)

**The "reply from BA" was an automated rejection, not a caseworker response.** Received 04:57, 9 minutes after
the chase went out:

> "Dear Customer, Thanks for getting in touch. **We can't find an existing case for you. This inbox can only
> accept emails linked to existing cases. It can't be used to raise a new case with us.**
> If you have an existing case — you can provide more information to support your case by **replying to any
> previous email we've sent you. Please keep the original message in your reply as it links directly to your
> case** so your response can be reviewed… **We don't monitor this email address.**"

**Why it happened:** the chase was sent as a *new* email to globalcustomerrelations@ba.com. That address only
accepts mail that is threaded to an open case; a standalone message gets bounced by the robot. H's successful
1 Dec message worked because it was sent as a **reply inside the case thread**.

**Fix applied — 05:09:** the same chase text was re-sent as a **reply to BA's own email in the case thread**
(thread id `FMfcgzQgMCSmQJmLnwkXcrxjZfXkjHxB`), opened with one extra line:
*"I am resending this as a reply to your case email, as your automated response instructs, so that it links to
case 05550725."* Verified: the message now sits in the thread directly under BA's 24 May email, and **no bounce
came back** (a bounce arrives within a minute when it fails).

**14-day clock runs from 16 Dec → deadline 30 Dec 2026.** If BA is silent again, submit CEDR on 31 Dec.

### Rule for any future BA email
- ✅ Reply to a BA email already in the case thread (keep the quoted original).
- ❌ Never send a fresh message to globalcustomerrelations@ba.com.
