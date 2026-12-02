# MULTI-ACCOUNT EMAIL ACCESS — COMPLETE ✅

**Set up:** 29 Nov 2026  
**Status:** All 3 accounts AUTHENTICATED and tested

---

## ACCOUNTS

| Account key | Email | Token file | Verified |
|-------------|-------|-----------|----------|
| `2real` | 2realenterprisesgh@gmail.com | `google_token.json` | ✅ (2,379 msgs) |
| `paapa` | paapablankson@gmail.com | `google_token_paapa.json` | ✅ (13,637 msgs) |
| `oghb` | oghbfree@gmail.com | `google_token_oghb.json` | ✅ (430 msgs) |

All three verified live against the Gmail API (`users.getProfile`) on 29 Nov 2026.

---

## HOW TO USE

```bash
cd C:/Users/User/AppData/Local/hermes/profiles/sat-nav

# Business email (default)
python skills/productivity/google-workspace/scripts/google_api.py --account 2real gmail search "is:unread" --max 10

# Personal / property email
python skills/productivity/google-workspace/scripts/google_api.py --account paapa gmail search "openrent newer_than:7d"

# AI accounts email
python skills/productivity/google-workspace/scripts/google_api.py --account oghb gmail search "is:unread" --max 10
```

`--account` goes BEFORE the service name (`gmail`, `calendar`, `drive`, ...).
Default is `2real`.

---

## WHAT CHANGED IN THE CODE

`skills/productivity/google-workspace/scripts/google_api.py`:

1. Added `get_token_path(account)` — maps account key → token file:
   - `2real` → `google_token.json` (legacy default, backwards compatible)
   - anything else → `google_token_<account>.json`
2. Added `--account` argument to the top-level argparse.
3. `main()` sets the global `_ACCOUNT` and overrides `TOKEN_PATH` before dispatching.

Token JSON files live in the profile home:
`C:\Users\User\AppData\Local\hermes\profiles\sat-nav\`

---

## TOKEN REFRESH

Tokens auto-refresh (`access_type=offline`, refresh_token stored). If a token ever fails with `invalid_grant`, re-run the OAuth flow for that account:

1. `python skills/productivity/google-workspace/scripts/setup.py --auth-url`
2. Open URL, log into the correct Google account
3. Copy the `http://localhost:1/?code=...` redirect
4. `python skills/productivity/google-workspace/scripts/setup.py --auth-code "<URL>"` — **quote the URL** (PowerShell needs quotes because of `&`)
5. Rename `google_token.json` → `google_token_<account>.json` if it is not the 2real account

**Pitfall:** each `--auth-url` run creates a NEW pending session. The `code` is only valid for the most recent `state`. Never reuse an older redirect URL — it fails with `invalid_grant` or `state mismatch`. Codes expire in ~10 minutes.

---

## FIRST RESULTS — OPENRENT ENQUIRIES FOUND (2real inbox had ZERO)

**The Dulwich listing was NOT dead.** Two viewing requests from OpenRent arrived in the **personal** inbox (paapablankson@gmail.com), not the business inbox — that is why they were missed.

### Enquiry (2) — Ella
- Received: Sat 28 Nov 2026 20:25
- Availability: **weekdays after 6:30pm or weekends**
- Reply: https://www.openrent.co.uk/messages/47972368

### Enquiry (3) — Mengistu
- Received: Sun 29 Nov 2026 04:40
- Availability: **wants to view Sunday** (today)
- Reply: https://www.openrent.co.uk/messages/47975955

Both are unanswered as of setup. Replying to the OpenRent email goes straight to the tenant.

---

## OPERATING RULE (new)

**Property/letting email lives on `paapa`, business on `2real`.** Every inbox check must cover BOTH accounts — a zero on one account is not a zero. Cron jobs and triage must use `--account paapa` for OpenRent/RightMove/Zoopla/Eric/property threads.

---

**Last Updated:** 29 Nov 2026
