# EBAY — THREE ACCOUNTS, ONE DAILY BRIEF

**Started:** 30/11/26 · **Route chosen by H: B (eBay API)**

## Accounts

| # | Username | Email on account | Registered country | Status |
|---|----------|------------------|--------------------|--------|
| 1 | `ogtraderh` | paapapaapa@proton.me | **UK** | ⬜ access pending |
| 2 | `tradingpaapa` | tradingpaapa@proton.me | **UK** | ⬜ access pending |
| 3 | `comblan0` | brakoma83@proton.me | **UK** | ⬜ access pending |

All three are **UK-registered** (UK address, UK details) — confirmed by H 30/11/26.
All three use **Proton Mail**.

⚠️ Proton has no IMAP without Proton Bridge, so email-scraping the notifications is closed
until Bridge is installed. That kills the cheap "read eBay emails" digest route and leaves
API (numbers) + browser (messages) as the real ones.

## Phone numbers — THE ANSWER (30/11/26)

H asked: can a Ghana mobile number be used?

**Yes, +233 works in principle** — Ghana is on eBay's own supported selling-country list,
and eBay verifies by SMS to a normal MTN/Telecel/AT SIM. Landlines, VoIP and virtual
numbers are refused.

**But not the way it's being planned.** Two problems:

1. **One shared number across three accounts is a linked-accounts flag.** eBay limits how
   many accounts can verify on the same number; a shared SIM is exactly the pattern its
   risk engine reads as one person running multiple accounts. This is how selling limits
   and suspensions start.
2. **The accounts are UK-registered.** eBay expects number, address and payment method to
   agree. A +233 number on a UK account is a mismatch and invites the security review H
   is already sitting in right now.

### Recommendation

**Use an authenticator app, not SMS, for all three.** eBay supports TOTP under
Sign in and security. No SIM needed, no country mismatch, and one authenticator app can
hold all three accounts without linking them the way a shared phone number does.
If a number must be added: **one GH number on the account that genuinely trades from
Ghana — not all three.**


## What was fixed to get here

Browser automation had been dead for weeks — the local Chromium profile dir was
permission-denied. Bypassed with:

```
browser.user_data_dir   = .../profiles/sat-nav/cache/br2
browser.executable_path = C:/Program Files/Google/Chrome/Application/chrome.exe
browser.cdp_url         = http://127.0.0.1:9222      # H's real Chrome, all actions in one place
browser.headed          = true
```

**CDP driver built:** `scripts/cdp_eval.py` — opens a tab in the existing Chrome on :9222 and
evaluates JS. Chrome rejects websockets without `suppress_origin=True`, and `/json/new`
needs a **PUT** with the target URL **fully encoded** (`safe=""`) or you get about:blank.

**Verified:** `ebay.co.uk/mys/overview` in the 9222 browser returns eBay's **sign-in page**
cleanly — no captcha. So the real-profile route works; the three accounts simply aren't
logged in.

## Route B — eBay API (in progress)

⚠️ **The developer account is NOT your eBay account.** eBay runs three independent account
types that do not interoperate: eBay user account · **eBay Developers Program account** ·
Sandbox user. Trying your seller username/password on developer.ebay.com fails with
*"username and/or password for Developer account is incorrect"* — that message means no
developer account exists yet, not that the password is wrong. There is no "sign in" path;
it is a **register** path at developer.ebay.com/signin?tab=register (free, business email,
~1 business day approval).

1. H registers a developer account → approval (~1 day)
2. Create Production keyset → App ID / Dev ID / Cert ID (keyset stays disabled until the
   marketplace account-deletion notification compliance step is completed)
3. Per-account OAuth consent (3 times) → refresh tokens stored per account
4. Daily brief pulls: orders, unshipped, live listings, fees, payouts, feedback

**Known limitation:** eBay's Messaging API is restricted (partner-level). Buyer messages will
likely need the browser on :9222 rather than the API. Hybrid approach: API for orders /
listings / fees, browser for messages.

## Proton Mail

H also has proton.me accounts — addresses not yet recorded. Proton has **no IMAP without
Proton Bridge**, so options are (a) install Bridge → IMAP on localhost, or (b) read via the
9222 browser.
