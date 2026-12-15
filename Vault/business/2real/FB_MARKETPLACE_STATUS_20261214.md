# Facebook Marketplace — live status check
**Checked:** 14/12/26 (read-only, from the logged-in persistent browser; nothing posted, the open draft was left untouched)

## H's own Seller Dashboard (authoritative — Facebook's numbers)

| Metric | Value |
|---|---|
| Chats to answer | **2** |
| Seller rating | 0 |
| Needs attention | 0 |
| **Active and pending** | **20+** (FB caps the display at "20+") |
| Sold and out of stock | 11 |
| Drafts | 0 |
| **To renew** | **20** |
| Clicks on listings (7 days) | 412 |
| Listing saves (7 days) | 0 |
| Listing shares (7 days) | 0 |
| Marketplace followers | 1 |

## Public Marketplace profile
`facebook.com/marketplace/profile/61595040986437` renders **32 unique active listing links** — consistent with
the "20+" badge. **Treat ~32 as the real live count.**

## Local ledgers are misleading — do not quote them

| File | Says | Reality |
|---|---|---|
| `channel_upload_package/fb_posted.json` | 891 entries (865 unique jiji ids) | A **posting ledger** — every item ever pushed, not what is live |
| `FB_LISTING_PERFORMANCE.json` | 980 rows | Only **618 unique** (362 duplicate rows) and **all views/chats = 0** — a stub that was never populated by a real scrape |

**ROUGH DELIVERY RATE: 865 items posted → ~32 live.** About 96% have expired, been removed, or need renewing.

## Three flags

1. **Posting is still running.** The dashboard shows listings created **14/12** (Adexa panini grill 4,300,
   KitchenAid mixer 4,500) — after the 02/11 decision to shelve FB automation following four security
   lockouts. `fb_daily_count_20261213.json` = 16 posted that day, 12/12 = 8, 11/12 = 5. Whoever owns that job
   is still posting; H must decide explicitly whether that continues.
2. **"This listing is being reviewed"** appears on the two newest items — Facebook is re-screening them,
   which is the same pattern that preceded the earlier lockouts.
3. **20 listings are in "To renew"** — that is the cheapest win on the platform: 20 items are one tap from
   going live again, versus posting new ones and risking the account.
4. **2 buyer chats are unanswered** — 412 clicks in 7 days with 0 saves means traffic is arriving and not
   converting. Answering the two chats is worth more than 50 new listings.

## Action list
- [ ] Answer the 2 open Marketplace chats (H's personal account — H to do, or instruct)
- [ ] Renew the 20 "To renew" listings
- [ ] Decide: FB auto-posting continues or stops (it is currently continuing)
- [ ] Rebuild `FB_LISTING_PERFORMANCE.json` from the dashboard — the current file is unusable for reporting
