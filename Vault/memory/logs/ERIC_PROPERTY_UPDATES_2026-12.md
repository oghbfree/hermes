# ERIC_PROPERTY_UPDATES — 2026-12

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
