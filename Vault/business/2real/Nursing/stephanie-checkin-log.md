[2026-11-24 10:38] | subject=Stephanie (nurse) | platform=whatsapp | status=SEND_FAILED | to=233548236698 | error=WhatsApp bridge DOWN: send refused (cannot connect to localhost:3000); no WA traffic since 2026-11-17. Telegram topic 2 status posted (msg_id 14379). Bridge-level delivery impossible this run; needs gateway re-pair/restart via Hermes desktop app. No response expected (not delivered).

## 30 Nov 2026 (H, 03:45)
- Stephanie OUT this morning — collecting her national service certificate. Back in the afternoon.
- Cron 501cde9025c2 has a one-off exception: no morning send; single daily check-in goes after 14:30.

[2026-12-04 09:00] | subject=Stephanie morning check-in | platform=whatsapp | status=SEND_FAILED | to=233548236698 | error=wa_send bridge HTTP 401 Unauthorized (bridge reachable at 127.0.0.1:3000 but rejects auth) — retried once, same result. Message NOT delivered. Pending topic prompt: confirm 1 Dec back-pain settled + right-arm BP before dose + dressmaking memoir prompt. Needs WA bridge re-auth/re-pair.

[2026-12-05 12:05] | subject=Stephanie daily check-in | platform=whatsapp | status=SEND_FAILED | to=233548236698 | error=wa_send bridge unreachable at http://127.0.0.1:3000 — timed out (attempt 1: "send failed (timed out)"; retry: "bridge unreachable (timed out)"). Message NOT delivered. NEW failure mode vs 4 Dec (timeout, not 401) — bridge not responding at all. Pending topic prompt: right-arm BP before Furosemide dose + confirm 1 Dec back-pain settled + seaside-walk-to-Winneba memoir prompt (Uncle Gyachie). Needs WA bridge restart/re-pair.

[2026-12-06 10:49] | subject=Stephanie daily check-in | platform=whatsapp | status=SENT | to=233548236698 | messageId=3EB0FE85D1EA6A5D83E539 | items=right-arm BP before Furosemide dose (Sat 118/62 in-range) + 5 Dec 3:12am "seeing things" episode — recurrence details (what/how long) for Dr Morris. Bridge auth resolved (health 200 connected); first WhatsApp delivery since 3 Dec failures. Escalation still stands: H / Dr Morris same-day on the perceptual recurrence.

[2026-12-14 09:07] | subject=Stephanie daily check-in | platform=whatsapp | status=SEND_FAILED | to=233548236698 | error=wa_send bridge unreachable at http://127.0.0.1:3000 (WinError 10061 refused) — retried once, same result; netstat confirms nothing listening on :3000, curl health exit 7. Message saved: stephanie_msg_2026-12-14.txt. Items: Furosemide refill confirmation + right-arm BP + day-by-day notes since Monday (silent gap now 7 days: 8–14 Dec). Bridge down 2nd consecutive day (13 Dec failure) — needs gateway re-pair/restart.
