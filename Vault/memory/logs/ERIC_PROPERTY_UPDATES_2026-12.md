# ERIC_PROPERTY_UPDATES — 2026-12

## 2026-12-16 — Check-in FAILED (automated, 3-day cadence)
- **WhatsApp NOT delivered to Eric** (E.164 447553403038). Bridge at localhost:3000 was DOWN (connection refused). Spawned fresh bridge (tracked bg proc_c36832b1c748) → it listened on 3000 but immediately exited: `❌ Logged out. Delete session and restart to re-authenticate.` Session logged out, requires human QR re-scan — cannot be done in cron.
- **Message intended:** "Hi Eric, checking in on UK property matters: any updates on letters, viewings, adverts, or ground coordination needed? Also please pick up the phone from Safi at the Peckham repair shop when you are able. Thanks."
- **Escalated to Telegram Topic 2** (chat -1003784520976 Topic 2; Topic 141 #urgent known-dead), hermes send returned success (message_id 15489). Message: "Eric property check-in BLOCKED: WhatsApp bridge logged out — needs QA re-scan. Not delivered to 447553403038. Standing item open."
- **NEXT ACTION (human, open):** delete or re-scan QR for the WA session dir (`C:\Users\User\AppData\Local\hermes\whatsapp\session`) via `node bridge.js --session .../whatsapp/session --mode self-chat`, re-authenticate, then agent resends the cached check-in. This is the 3rd consecutive blocked run (12-04, 12-13, 12-16) — needs a real fix, not another retry.
- **STANDING ITEM remains open:** pick up phone from Safi at Peckham repair shop.

## 2026-12-13 — Check-in FAILED (automated, 3-day cadence)
- **WhatsApp NOT delivered to Eric** (E.164 447553403038). Bridge process at localhost:3000 was DOWN (connection refused). Attempted to start `node bridge.js --port 3000 --session .../whatsapp/session` — it listened but logged itself out immediately: `❌ Logged out. Delete session and restart to re-authenticate.` and exited. WA session needs a fresh QR re-scan (creds.json dated 11 Dec but no longer valid).
- **Message intended:** "Hi Eric, checking in on UK property matters: any updates on letters, viewings, adverts, or ground coordination needed? Also please pick up the phone from Safi at the Peckham repair shop when you are able. Thanks."
- **Escalated to Telegram Topic 2** (chat -1003784520976 Topic 2; Topic 141 #urgent known-dead), hermes send returned "sent". Message: "📬 Eric property check-in BLOCKED: WhatsApp bridge down (WA session logged out, needs QR re-scan). Message NOT delivered to 447553403038."
- **NEXT ACTION (human, open):** delete the WA session dir (`C:\Users\User\AppData\Local\hermes\whatsapp\session`) or re-scan QR via `node bridge.js --session .../whatsapp/session`, re-authenticate for the WhatsApp account, then the agent resends the cached check-in.
- **GAP NOTE:** no log entries exist for the expected 12-07 and 12-10 runs of this 3-day cadence in this file — those check-ins were likely also missed/silent. Verify cron is firing every run.
- **STANDING ITEM remains open:** pick up phone from Safi at Peckham repair shop.

## 2026-12-04 — Check-in FAILED (automated, 3-day cadence)
- **WhatsApp NOT delivered to Eric** (E.164 447553403038). Bridge at localhost:3000 answered the POST but `/send` returned `{"error":"Not connected to WhatsApp"}` — service is up but the WA session is NOT linked/authenticated. Retried once, same result.
- **Message intended:** "Hi Eric, checking in on UK property matters: any updates on letters, viewings, adverts, or ground coordination needed? Also please pick up the phone from Safi at the Peckham repair shop when you are able. Thanks."
- **Escalated to Telegram Topic 2** (chat -1003784520976 Topic 2; Topic 141 #urgent known-dead), hermes send returned "sent" 06:0x UTC. First attempt timed out, retry delivered.
- **NEXT ACTION (human, open):** bridge process is up but WA session is disconnected — needs re-link. Relaunch `node bridge.js` (hermes-agent/scripts/whatsapp-bridge), scan QR to re-authenticate the 447553403038 session, then resend check-in. This follows the 11-28 success, so the session has dropped again since.
- **STANDING ITEM remains open:** pick up phone from Safi at Peckham repair shop.

## 2026-12-04 — Freegle collection (reported by H, manual entry)
- **Free sofa bed collected by Dread.** Eric was on site to meet the collector and let them take it.
- **Eric also checked the washing machine and the microwave while there.**
- Outcome: collection completed, no issue reported. Stock removed, space cleared.
- **NOTE:** this is a manual log entry by sat-nav from H's message — it is NOT an automated Eric
  check-in and does not close the open item below. The WhatsApp bridge to Eric (447553403038) is
  still disconnected, so nothing was delivered to him by the agent.
- **Follow-up worth one question to Eric:** what state are the washing machine and microwave in —
  working, faulted, or scrap? A functioning appliance is stock or a property fixture; a dead one is
  a disposal cost, and the two are logged very differently.
