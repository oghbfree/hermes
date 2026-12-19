# 2Real Customer Interactions — Learning Log

This is the feedback loop. Every inbound customer WhatsApp (walk-in shop + Jiji)
is handled here: log the enquiry, the reply I sent in H's voice, and the outcome.
Over time this makes replies sharper, prices tighter, and closings faster.

## SOP (how I respond)
1. Inbound message arrives (dm_policy: open -> reaches me).
2. Classify: greeting | availability | price-quote | delivery | after-hours | negotiation | close.
3. Pull real price from inventory_agent.json (Zobaze) if the item is a known SKU.
   - Known SKU -> quote real price, leave small mobile room ([Y]).
   - Unknown item (NOT in Zobaze) -> reply: "That one's not in our system yet — we may just not have had time to add it. Let me check manually and revert to you." It may simply not be entered yet, NOT necessarily unavailable. Flag H to input/price/stock it in Zobaze; log + update. NEVER invent a price.
4. Reply in first person, formal-but-direct, NO bot prefix, NO metadata.
5. Append the interaction below. Ask H for a quick :+1:/-1 so I can tune.
6. If H corrects wording or price, update the reply bank (2real-whatsapp-replies.md).

## Open questions to resolve with H
- Auto-send vs draft-for-approval on first price quotes (recommended: auto-ack +
  holding reply for unknown items, real quote only from inventory).
- How to capture outcome (sale closed / ghosted / negotiated down).

---

## Log (newest first)

### 07/11/2026 [whatsapp: +233 20 826 8686] — availability (META BUSINESS AGENT auto-reply, first live test)
- Enquiry: "Saw a Lumix digital camera and wanted to know if it's still available" (14:06)
- Meta agent draft (14:07): "Hi Ben, we checked our live list for the Lumix digital camera and it's not showing in our current catalog. Our search found camera-related items like the Bw9 Pro Smart Watch with Camera and car backup cameras, but no Lumix camera was listed. If you have a photo, link, or product code for the Lumix you saw, can you share it? We will check with the team and confirm price and stock for you."
- Follow-ups: "Oh you mean the Panasonic it's available" (14:07), "Do you want it today?" (14:10) — customer replied "Oh you mean the Panasonic it's available" (14:08); open.
- Judgment: ANSWERED ✅; no invented prices/stock ✅; flags: (1) "Do you want it today?" = same-day promise + follow-up on new customer (contradicts instruction "no follow-up to new customers"); (2) Panasonic "available" unverified unless stock checked; (3) no CTA 0204252252 in reply; (4) "Hi Ben" — name unverified (chat title is number; saved contact "Kwame Muller Asibu Unc Kobena"); (5) "live list" wording overstates (agent can't read Jiji live).
- Outcome: pending — watch thread; no action sent (read-only trial).

<!-- format:
### [DATE] [source: walk-in|jiji] — [classification]
- Enquiry: "..."
- Reply sent: "..."
- Outcome: pending | closed | ghosted | corrected
- Lesson: ...
-->

<!-- No real customer interactions logged yet. This file will populate as the WhatsApp
     gateway receives live inquiries. All test data from July 2026 has been cleared
     to ensure only real data is tracked. -->
## 2026-08-22 06:10
- **Channel:** whatsapp
- **Chat:** 277670071902307
- **Customer:** any LEGO?
- **Reply:** 2Real Enterprises. We have "Action Lego Figures for Toddlers and Kids 50ghc Each" at Oyarifa. Price: GH₵ 50. Message back to confirm availability and reserve.

## 2026-08-22 07:06
- **Channel:** whatsapp
- **Chat:** 226224668414029
- **Customer:** Hello good morning 
Please how far 
Any available offer
- **Reply:** 2Real Enterprises. Mon - Sat, 07:00 - 16:30 (Kantamanto); open most days 08:00 - 20:00 at the warehouse in Oyarifa. If it's after hours, message me and I'll attend to it first thing in the morning.

## 2026-08-22 07:08
- **Channel:** whatsapp
- **Chat:** 226224668414029
- **Customer:** Please are you an agency?
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 09:24
- **Channel:** whatsapp
- **Chat:** 98114753007710
- **Customer:** Hello
Yes
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 09:24
- **Channel:** whatsapp
- **Chat:** 98114753007710
- **Customer:** I'm ready
- **Reply:** Not quite sure which one you mean — do you mean: "Ingco Fibreglass 50 M Measuring Tape Hfmt8350"? Reply with the one you want.

## 2026-08-22 09:25
- **Channel:** whatsapp
- **Chat:** 98114753007710
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 09:35
- **Channel:** whatsapp
- **Chat:** 98114753007710
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-22 09:57
- **Channel:** whatsapp
- **Chat:** 110140292382899
- **Customer:** Yes , 

I will be coming to your shop , this month ending
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 10:00
- **Channel:** whatsapp
- **Chat:** 110140292382899
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-22 11:12
- **Channel:** whatsapp
- **Chat:** 50526028828828
- **Customer:** Someone has supplied me some
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 11:12
- **Channel:** whatsapp
- **Chat:** 98114753007710
- **Customer:** Hello??????
- **Reply:** 2Real Enterprises. Hello. We supply quality goods at competitive prices. What item are you looking for?

## 2026-08-22 11:13
- **Channel:** whatsapp
- **Chat:** 98114753007710
- **Customer:** Oh really
Ok
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 11:14
- **Channel:** whatsapp
- **Chat:** 98114753007710
- **Customer:** Whenever you find it please let me know
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 11:26
- **Channel:** whatsapp
- **Chat:** 268762024550498
- **Customer:** Hi
Hi
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 11:27
- **Channel:** whatsapp
- **Chat:** 268762024550498
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 11:27
- **Channel:** whatsapp
- **Chat:** 268762024550498
- **Customer:** Just spoke to you
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 14:13
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** Good day Mr kofi
[owner reply] Afternoon Ethel
Mr kofi please the electric has finish and i dont understand,i think it is ranning too fast,i went to check it right now n is left with £4
My husband says i should send u £50 so u can top it now for us pls,only electric £50 please
And also u promised us that u will give us the card to buy the gas please
[owner reply] I need to calculate and get back to you by Monday
[owner reply] I'll try to do now, but maybe Monday now
[owner reply] It's late
Plss which one are u going to calculate ?
[owner reply] Electric and gas
[owner reply] Can't talk right now
I dont understand what u saying
[owner reply] I'll let you know about electric top up in a minute
[owner reply] I'll explain Monday
Mr kofi i still dont get u
[owner reply] I'll keep you updated on you're asking me to do
Can u buy £50 electric for me now ?
[owner reply] Yes
[owner reply] Unfortunately the electricity company is closed on weekends I won't be able to top up until Monday
[owner reply] It should stay on till Monday, will let you know top is done Monday am
I have sent u 50 pound now
[owner reply] Ok
- **Reply:** 2Real Enterprises. Mon - Sat, 07:00 - 16:30 (Kantamanto); open most days 08:00 - 20:00 at the warehouse in Oyarifa. If it's after hours, message me and I'll attend to it first thing in the morning.

## 2026-08-22 14:13
- **Channel:** whatsapp
- **Chat:** 261039639797854
- **Customer:** Hello 
Please I called just now inquiring about the nurse position
You said you’ll be sending me a form to fill
[owner reply] https://forms.gle/EzxfW8aJ5SbDZ6SU7
Thank you
Please I’m done filling the form
I hope that I’ll be contacted soon
Thank you once again
- **Reply:** Thank you for your interest. Please complete the application form below and we'll be in touch:

https://forms.gle/n83KW2FoG5ffYSJL8

If you have questions, send them here.

## 2026-08-22 14:13
- **Channel:** whatsapp
- **Chat:** 247372953194551
- **Customer:** Hi
[owner reply] https://jiji.com.gh/sellerpage-rbPd2oROVhelYWPjYkQWbhpx
[owner reply] https://2-real.zobaze.shop
Hi
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 14:13
- **Channel:** whatsapp
- **Chat:** 123368657395923
- **Customer:** Xbox game codes & pass available at discounted prices. Fc26, COD, F1, assassin’s creed, NFS, Far cry, Batman, RDR2, Forza etc.. DM
[owner reply] https://jiji.com.gh/sellerpage-rbPd2oROVhelYWPjYkQWbhpx
- **Reply:** Not quite sure which one you mean — do you mean: "Ps3 Assassin's Creed Brotherhood", "Ps3 Assassin's Creed Ii", "Xbox One Assassin's Creed Origins From UK"? Reply with the one you want.

## 2026-08-22 14:14
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** Mr kofi?
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 14:15
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-22 14:50
- **Channel:** whatsapp
- **Chat:** 123368657395923
- **Customer:** I’m selling not buying
Wholesale
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-22 20:14
- **Channel:** whatsapp
- **Chat:** 14117708538079
- **Customer:** Hello
- **Reply:** 2Real Enterprises. Hello. We supply quality goods at competitive prices. What item are you looking for?

## 2026-08-23 06:37
- **Channel:** whatsapp
- **Chat:** 3711623528500
- **Customer:** Hi
- **Reply:** 2Real Enterprises. Hello. We supply quality goods at competitive prices. What item are you looking for?

## 2026-08-23 06:37
- **Channel:** whatsapp
- **Chat:** 3711623528500
- **Customer:** [video received]
- **Reply:** 2Real Enterprises. Uban Video Intercom And Outdoor Button is available at GHS 1,800. We have 1 in stock at Oyarifa. Payment: MoMo on delivery or cash. No credit. Want me to reserve it?

## 2026-08-23 06:43
- **Channel:** whatsapp
- **Chat:** 3711623528500
- **Customer:** How please kindly assist me
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-23 06:48
- **Channel:** whatsapp
- **Chat:** 3711623528500
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-23 12:03
- **Channel:** whatsapp
- **Chat:** 3711623528500
- **Customer:** Fixed please
- **Reply:** 2Real Enterprises. We have "Stanley Knife Folding Fixed Blade 10424" at Accra Metropolitan. Price: GH₵ 220. Message back to confirm availability and reserve.

## 2026-08-23 12:05
- **Channel:** whatsapp
- **Chat:** 3711623528500
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-23 12:06
- **Channel:** whatsapp
- **Chat:** 3711623528500
- **Customer:** Is wat
- **Reply:** 2Real Enterprises. We have "Brita Water Filter Cartridges From Uk 3pcs" at Oyarifa. Price: GH₵ 400. Message back to confirm availability and reserve.

## 2026-08-23 12:07
- **Channel:** whatsapp
- **Chat:** 3711623528500
- **Customer:** New
- **Reply:** 2Real Enterprises. We have "Honeywell Ear Defenders Almost New" at Dome. Price: GH₵ 300. Message back to confirm availability and reserve.

## 2026-08-23 17:55
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** https://www.facebook.com/share/r/1DAcC35dMt/
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-23 19:31
- **Channel:** whatsapp
- **Chat:** 27045610414110
- **Customer:** Hello is this available
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-23 19:31
- **Channel:** whatsapp
- **Chat:** 27045610414110
- **Customer:** Hello is this available
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-23 20:26
- **Channel:** whatsapp
- **Chat:** 27045610414110
- **Customer:** I need 2 any discount
- **Reply:** Not quite sure which one you mean — do you mean: "2 Pin AC Power Cables", "Draper 24 Volt Cordless Combi Hammer Drill With 2 Batteries", "Freud Circular Saw 2 in One Blade Pack"? Reply with the one you want.

## 2026-08-24 05:51
- **Channel:** whatsapp
- **Chat:** 215250993414351
- **Customer:** Good morning, yes i will be available. Kindly let me know the time and place.
Good morning, yes i will be available. Kindly let me know the time and place.
- **Reply:** 2Real Enterprises. Mon - Sat, 07:00 - 16:30 (Kantamanto); open most days 08:00 - 20:00 at the warehouse in Oyarifa. If it's after hours, message me and I'll attend to it first thing in the morning.

## 2026-08-24 09:11
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** Morning Okay thank u Mr Kofi
- **Reply:** 2Real Enterprises. Mon - Sat, 07:00 - 16:30 (Kantamanto); open most days 08:00 - 20:00 at the warehouse in Oyarifa. If it's after hours, message me and I'll attend to it first thing in the morning.

## 2026-08-24 12:14
- **Channel:** whatsapp
- **Chat:** 79255450968116
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 12:14
- **Channel:** whatsapp
- **Chat:** 79255450968116
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 12:14
- **Channel:** whatsapp
- **Chat:** 79255450968116
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 12:14
- **Channel:** whatsapp
- **Chat:** 79255450968116
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 12:14
- **Channel:** whatsapp
- **Chat:** 205183623663841
- **Customer:** Hello,my only son,
All is well.I hope all is well with you and the family.
Whenever convenient can you please ring my other niece, Dorothy on 20479 6605 to give her GHc 1,000 donation. Her brother was buried last week.
1. Jeff can come to advise.
2. ⁠Roy & Co. on holiday in Greece for 2 weeks. 
They are coming back on Monday.
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 12:14
- **Channel:** whatsapp
- **Chat:** 79255450968116
- **Customer:** hi
- **Reply:** 2Real Enterprises. Hello. We supply quality goods at competitive prices. What item are you looking for?

## 2026-08-24 12:14
- **Channel:** whatsapp
- **Chat:** 204514128883869
- **Customer:** Please send me the GPS location
I want to check the price on Uber
- **Reply:** We have a retail walk-in shop at Dome with a warehouse in Oyarifa. You're welcome to collect. To confirm which location has the item (Dome walk-in or Oyarifa warehouse) and that it's still available, message us and we'll arrange it before you come.

## 2026-08-24 12:14
- **Channel:** whatsapp
- **Chat:** 204514128883869
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 12:14
- **Channel:** whatsapp
- **Chat:** 204514128883869
- **Customer:** Bolt
- **Reply:** 2Real Enterprises. We have "8 Inch Handheld Bolt Cutters" at Oyarifa. Price: GH₵ 90. Message back to confirm availability and reserve.

## 2026-08-24 12:14
- **Channel:** whatsapp
- **Chat:** 125499514875965
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 12:14
- **Channel:** whatsapp
- **Chat:** 204514128883869
- **Customer:** The prices
[owner reply] Wow
[owner reply] Let's wait till tomorrow morning at 8:00 to 9:00 usually is cheaper and I'll be in dome
[owner reply] [Reaction: 👍🏿 to A5E1635D922C41C2272CF7C4A4360A28]
Okay please sure
- **Reply:** 2Real Enterprises. Mon - Sat, 07:00 - 16:30 (Kantamanto); open most days 08:00 - 20:00 at the warehouse in Oyarifa. If it's after hours, message me and I'll attend to it first thing in the morning.

## 2026-08-24 12:18
- **Channel:** whatsapp
- **Chat:** 234037398487218
- **Customer:** Hi Mr herbert
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 12:19
- **Channel:** whatsapp
- **Chat:** 234037398487218
- **Customer:** Pls waiting
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 12:39
- **Channel:** whatsapp
- **Chat:** 125499514875965
- **Customer:** Ok it’s still taking long I want to go right now to pick it up and I don’t know the location so please send your location on Google Maps cause it’s really taking long so we can do it in person.
- **Reply:** We have a retail walk-in shop at Dome with a warehouse in Oyarifa. You're welcome to collect. To confirm which location has the item (Dome walk-in or Oyarifa warehouse) and that it's still available, message us and we'll arrange it before you come.

## 2026-08-24 12:54
- **Channel:** whatsapp
- **Chat:** 7323321925731
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 12:58
- **Channel:** whatsapp
- **Chat:** 125499514875965
- **Customer:** They said the dome one but their not being specific and their leaving me on message read so can I get the precise location or a close location to your store near dome on Google Maps.
- **Reply:** We have a retail walk-in shop at Dome with a warehouse in Oyarifa. You're welcome to collect. To confirm which location has the item (Dome walk-in or Oyarifa warehouse) and that it's still available, message us and we'll arrange it before you come.

## 2026-08-24 13:01
- **Channel:** whatsapp
- **Chat:** 125499514875965
- **Customer:** Ah are you Ai?
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 13:08
- **Channel:** whatsapp
- **Chat:** 125499514875965
- **Customer:** [image could not be downloaded]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 13:08
- **Channel:** whatsapp
- **Chat:** 125499514875965
- **Customer:** Is this the domme location
- **Reply:** We have a retail walk-in shop at Dome with a warehouse in Oyarifa. You're welcome to collect. To confirm which location has the item (Dome walk-in or Oyarifa warehouse) and that it's still available, message us and we'll arrange it before you come.

## 2026-08-24 16:46
- **Channel:** whatsapp
- **Chat:** 204514128883869
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 16:53
- **Channel:** whatsapp
- **Chat:** 204514128883869
- **Customer:** I've removed them out and will seal it tomorrow morning
- **Reply:** 2Real Enterprises. Mon - Sat, 07:00 - 16:30 (Kantamanto); open most days 08:00 - 20:00 at the warehouse in Oyarifa. If it's after hours, message me and I'll attend to it first thing in the morning.

## 2026-08-24 17:16
- **Channel:** whatsapp
- **Chat:** 204514128883869
- **Customer:** Ohhhh okay please
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-24 17:25
- **Channel:** whatsapp
- **Chat:** 204514128883869
- **Customer:** Could you please forward me the new order? 

I don't know if the system from my side is acting up
- **Reply:** Thank you for your interest. Please complete the application form below and we'll be in touch:

https://forms.gle/4n1msAGrpEeDCErM7

If you have questions, send them here.

## 2026-08-24 17:25
- **Channel:** whatsapp
- **Chat:** 204514128883869
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-08-25 08:35
- **Channel:** whatsapp
- **Chat:** 130790964854882
- **Customer:** Hello
Good morning
- **Reply:** We will get back to you shortly.

## 2026-08-25 08:36
- **Channel:** whatsapp
- **Chat:** 130790964854882
- **Customer:** Please I just called you about the hammer
- **Reply:** We will get back to you shortly.

## 2026-08-25 08:36
- **Channel:** whatsapp
- **Chat:** 130790964854882
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-25 08:42
- **Channel:** whatsapp
- **Chat:** 130790964854882
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-25 08:48
- **Channel:** whatsapp
- **Chat:** 130790964854882
- **Customer:** Okay sir
- **Reply:** We will get back to you shortly.

## 2026-08-25 08:48
- **Channel:** whatsapp
- **Chat:** 130790964854882
- **Customer:** Please can you share a picture with me
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:06
- **Channel:** whatsapp
- **Chat:** 130790964854882
- **Customer:** Okay sir I'm also selling it but currently it's a quotation I'm doing
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:06
- **Channel:** whatsapp
- **Chat:** 130790964854882
- **Customer:** Please I see 300cedis
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:07
- **Channel:** whatsapp
- **Chat:** 130790964854882
- **Customer:** Please what's your wholesale price please I'm also going to sell
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:10
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** Hello
Hello
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:10
- **Channel:** whatsapp
- **Chat:** 130790964854882
- **Customer:** Yes please just the hammer
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:10
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** Please can you assist me with the below
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:10
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** Meauring tape (10 metres) Stanley

STANLEY CONTROL-LOCK Tape

Measure 10m (25mm wide)
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:11
- **Channel:** whatsapp
- **Chat:** 27045610414110
- **Customer:** Yeh
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:11
- **Channel:** whatsapp
- **Chat:** 27045610414110
- **Customer:** Let me chat a human instead of a bot.
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:13
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** Yes i want 10m
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:13
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** But lemme see what other ones have in
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:13
- **Channel:** whatsapp
- **Chat:** 147295987323107
- **Customer:** Which one has a high power
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:15
- **Channel:** whatsapp
- **Chat:** 110140292382899
- **Customer:** Yes
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:15
- **Channel:** whatsapp
- **Chat:** 110140292382899
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-25 09:17
- **Channel:** whatsapp
- **Chat:** 147295987323107
- **Customer:** 2600
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:18
- **Channel:** whatsapp
- **Chat:** 147295987323107
- **Customer:** Ok sir
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:20
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** its a request, then they need stanley
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:21
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:27
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** how much is one?
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:27
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** and can i have a look at it please
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:28
- **Channel:** whatsapp
- **Chat:** 27045610414110
- **Customer:** I want 2 . How much are you giving it to me
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:29
- **Channel:** whatsapp
- **Chat:** 27045610414110
- **Customer:** Am I chatting a human or bot. Let me know
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:31
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** For?
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:31
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** What about the price
[owner reply] Not at the warehouse at the moment
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:32
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** .
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:32
- **Channel:** whatsapp
- **Chat:** 27045610414110
- **Customer:** Give me a discount. Make 1 80 cedis
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:32
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-25 09:32
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** will wait for the picture in the evening
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:34
- **Channel:** whatsapp
- **Chat:** 130790964854882
- **Customer:** Okay but the hammer I'm looking has this description  Steel Engineering Hammer: FIBERGLASS HANDLE, 4 LB HEAD WT
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:34
- **Channel:** whatsapp
- **Chat:** 125499514875965
- **Customer:** No please sorry i got a different item because to much time had gone by
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:35
- **Channel:** whatsapp
- **Chat:** 8495478882438
- **Customer:** okay Boss
- **Reply:** We will get back to you shortly.

## 2026-08-25 09:36
- **Channel:** whatsapp
- **Chat:** 130790964854882
- **Customer:** Okay sir please how much is it and would be glad if I get a picture as well
- **Reply:** We will get back to you shortly.

## 2026-08-25 10:54
- **Channel:** whatsapp
- **Chat:** 234037398487218
- **Customer:** Seen
- **Reply:** We will get back to you shortly.

## 2026-08-25 10:58
- **Channel:** whatsapp
- **Chat:** 234037398487218
- **Customer:** Pls hw much is it
- **Reply:** We will get back to you shortly.

## 2026-08-25 11:36
- **Channel:** whatsapp
- **Chat:** 253656507093128
- **Customer:** Please I will confirm the day with you when am ready?
- **Reply:** We will get back to you shortly.

## 2026-08-25 11:42
- **Channel:** whatsapp
- **Chat:** 234037398487218
- **Customer:** Pls reserv give me
- **Reply:** We will get back to you shortly.

## 2026-08-25 11:53
- **Channel:** whatsapp
- **Chat:** 278335405969633
- **Customer:** Hello
Hello
- **Reply:** We will get back to you shortly.

## 2026-08-25 11:54
- **Channel:** whatsapp
- **Chat:** 278335405969633
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-25 11:54
- **Channel:** whatsapp
- **Chat:** 278335405969633
- **Customer:** I need 100m surveyor's tape
- **Reply:** We will get back to you shortly.

## 2026-08-25 11:56
- **Channel:** whatsapp
- **Chat:** 178752982114558
- **Customer:** Hello boss
Hello boss
Good morning
- **Reply:** We will get back to you shortly.

## 2026-08-25 11:57
- **Channel:** whatsapp
- **Chat:** 178752982114558
- **Customer:** I need some
- **Reply:** We will get back to you shortly.

## 2026-08-25 11:57
- **Channel:** whatsapp
- **Chat:** 178752982114558
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-25 11:58
- **Channel:** whatsapp
- **Chat:** 278335405969633
- **Customer:** Oh ok
- **Reply:** We will get back to you shortly.

## 2026-08-25 11:58
- **Channel:** whatsapp
- **Chat:** 178752982114558
- **Customer:** The price
- **Reply:** We will get back to you shortly.

## 2026-08-25 11:58
- **Channel:** whatsapp
- **Chat:** 278335405969633
- **Customer:** 1 need a longer one
- **Reply:** We will get back to you shortly.

## 2026-08-25 12:05
- **Channel:** whatsapp
- **Chat:** 7323321925731
- **Customer:** Please will you take 800GHC
- **Reply:** We will get back to you shortly.

## 2026-08-25 12:07
- **Channel:** whatsapp
- **Chat:** 7323321925731
- **Customer:** Please what is your last price
- **Reply:** We will get back to you shortly.

## 2026-08-25 12:15
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** Goodafternoon mr kofi
Please i dont understand wat u have send to me,so plss explain it to eric and let eric come and explain to me because i dont undertand
- **Reply:** We will get back to you shortly.

## 2026-08-25 12:18
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** Please how i dont understand
- **Reply:** We will get back to you shortly.

## 2026-08-25 12:20
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** So u mean how much are we going to pay every month?
- **Reply:** We will get back to you shortly.

## 2026-08-25 12:32
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** Pls can u call me and explain to me
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 98320827584751
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 159553941426416
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 261039673368821
- **Customer:** Alright
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** Mr kofi please call mr eric and explain to him for him to explain to me please
[owner reply] Do you remember you were saying the electric is running too fast
[owner reply] I am paying 71 pence towards the electric
[owner reply] The rest is normal charge and that's all
[owner reply] So just to calculate from when you moved in
Ok i will read through it and understand it well
[owner reply] [Reaction: 👍🏿 to AC2C4C3B4DD0576E4830001ABFECF35C]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 51046256787651
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 152823526351068
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 178752982114558
- **Customer:** Boss
[owner reply] 300gh
Last price
[owner reply] Yes
Please do you have new ones
[owner reply] They are all new
[owner reply] I will check on the quantity we have
[owner reply] I missed your call
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 47576023871627
- **Customer:** Where is ur location
[owner reply] Dome
[owner reply] And you
Am blue kiosk
East lagon hills
[owner reply] Ok
Can we meet tomorrow
[owner reply] Yes you can come tomorrow
[owner reply] Let us know when you're on your way
Ok
Where is it in Accra
I hv not been in Accra for long
[owner reply] Achimota
Ok
I will call u this evening
[owner reply] Ok
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 98114753007710
- **Customer:** [Location: 5.6073514,-0.18554]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 31821546934389
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 261039673368821
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 51046256787651
- **Customer:** Hi
i told we required WD-40 food grease
[owner reply] Did you see this all or our page
No please
This is what I need
[owner reply] I'm not sure we have Grease
Okay
[owner reply] I'll let you know
Okay please
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 98114753007710
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 205931568705719
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 205931568705719
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 152823526351068
- **Customer:** Hi
[owner reply] Afternoon
Please send me the pictures
Afternoon
Okay
Please do you have more
[owner reply] Yes how many do you want
Only one
[owner reply] Which make
[owner reply] Greetings have you made your selection
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 64909907869933
- **Customer:** But I have gotten one
[owner reply] Oh
Yea yea
[owner reply] If you need any more let me know
[owner reply] We will Try and do better
Ok thank you
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 254970750353663
- **Customer:** Cheers
[owner reply] [Reaction: 👍🏿 to 3A1B7E7C57592B5AA275]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 31821546934389
- **Customer:** Is it available at Oyarifa?
[owner reply] Checking
[owner reply] Yes I will not be there till this evening
Hi
[owner reply] Yes
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 159553941426416
- **Customer:** Hello good afternoon
[owner reply] Afternoon
Looking for PTFE lubricant
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 106868080918548
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 27045610414110
- **Customer:** Hello can you send me images of the other discs you showed me on your phone. 

And when will it be available for pickup at your shop
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 205931568705719
- **Customer:** Does it have a remote?
[owner reply] No
No problem will try my remote on it if it will work
[owner reply] Ok
So how do I get it now
Am waiting for your response ok
[owner reply] But the price
[owner reply] Rider will also take 50gh is that ok?
[owner reply] the rider is now saying 100
[owner reply] We havent agreed the price
[owner reply] if we agree the price for the machine the rider will bring the item for 50 Ghana. if you're ready to test straight away he can wait if you're not ready then let me know
I told you I give you 400.00gh cedis for the home theater
Am ready with the amount only if you agree
I just don't want to repair my home theater, I want another one and lucky have gotten the same brand Samsung
Help me am a pensioner trying to fix my room
Waiting for your response bro!
[owner reply] You said 400 was your last
Yes ooo
[owner reply] Yes so that's all
Meaning you have agreed my offer for 400gh cedis right
If yes let the delivery guy bring it now am waiting
[owner reply] No
Ok if you change your mind I'll be waiting
May the good Lord touch your heart to consider your father
Am an elderly man not a young man only trying to fix my room
I love listening to morning news and evening, that's why I need it. Please help me ok
[owner reply] Yes but the price
[owner reply] I have come down already
So what you saying now
[owner reply] I came down to 550 for you
Ok, let me give you 450gh cedis and pay 50gh to the dispatch rider making all 500gh.
[owner reply] The best I can do for is 500 and then 50 cedis for the rider
I have knee problem else I could have come for it myself, but did the rider change his mind huh!
[owner reply] No different rider
[owner reply] Ok come and pick up
[owner reply] Then it will be 500
Thanks for your time, I think this is how far I can go in this transaction, since you have rejected my offer of 450.
Bye for now
Pls I beg you for this offer so bringing different rider for this amount is too much for me
I think time is far gone so another rider or one of your guy's to bring it tomorrow.
Let me know when all is set so I can give you direction to my house or GP address
Am behind Hansonic Hotel- dansoman ( Former vice president Aliu Mahamah area )
Say something bro
[owner reply] Tomorrow
👍
Will be waiting 🙏
This is my Samsung remote
Your money is ready ok
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 47576023871627
- **Customer:** Hi
Good afternoon
I saw ur post about your used keyboard forsale
[owner reply] Yes they are available
How much pls
Hi
Hi
Good evening
I couldn't call u
Let me call u morrow
[owner reply] Ok
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 106868080918548
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** Goodmorning
Please where can we buy it around this area
[owner reply] In the post office shop section or where they usually do electric and gas top ups
Okay
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 231588965179579
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 100635546505295
- **Customer:** Thank you
Please send me the prices for the 8, 4 & 3 bits.
[owner reply] 3=200gh 4=260 8=400
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 128845344731266
- **Customer:** Not yet pls
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 118717375627288
- **Customer:** Hi
Good afternoon
I saw an apple keyboard posted on jiji
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 231588965179579
- **Customer:** Good afternoon
please am looking for below:
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 146810773459032
- **Customer:** Winneba detail
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 100635546505295
- **Customer:** Hi I'll take the pack of wicks 8
[owner reply] Ok
[owner reply] We are just closing up but where are you located
Tomorrow's OK.
I live in kdua.
Chat in the morning and arrange things.
[owner reply] Ok yes ok
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 205931568705719
- **Customer:** Hi
Good morning bro
What is the arrangement for the delivery today?
Or you will bring it yourself? since you said you know Hansonic Hotel- dansoman
Am waiting for your response ok
Say something bro
[owner reply] Okay the rider has said he's on his way to me so he will shortly be on his way to you
Ok, I will be waiting for him. Just give him my number for directions
Pls let me know if he takes off
[owner reply] Okay it only has 3 speaker outputs and I'm sure your own has 3 speaker outputs too
[owner reply] We thought it had more and it's okay
[owner reply] shall I call the rider
Yes
Let me know if he takes off
Is the rider coming?
Let me hear from you ok
[owner reply] The rider is on his way and he's tried to call you
Do you know his number if yes send me his number
I called him and he said he is coming so am waiting
Thanks, have received it and it matches my remote
Will give you more positive information tomorrow
It's a nice machine 👍
[owner reply] [Reaction: 👍🏿 to AC7FB5CEEAFD2E3B8A9F97056507F1A7]
[owner reply] Please leave us a review https://jiji.com.gh/opinions/rbPd2oROVhelYWPjYkQWbhpx
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 146810773459032
- **Customer:** Hi
Good evening
Pls am sending u the money
I will send u 400gh
[owner reply] What was the total and how much are you taking
I took 500gh from the Dansoman man
[owner reply] Ok, I thouyhou was going to come down a little
1. 450gh for the item and 50gh for delivery 
2. I deduct 50gh for Kaneshie
[owner reply] Yh on this
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 106868080918548
- **Customer:** Good morning 
Please your shop location
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 256224947884180
- **Customer:** Morning
Hope you’re well
Thanks for the payment
[owner reply] Greetings
[owner reply] Your welcome
[owner reply] Thanks too
My manager was there yesterday or a couple days checking someone in
[owner reply] Yes
And she mentioned the state of the room
Did she get in contact with you
Please speak to the carer
To keep place clean
As we will be doing spot checks
Bcos you’re not around she needs to be taking care of your mum and the place clean and tidy
Secondly the bins you might need to enrol with the estate to pick
As I was going to do short stay they advised me not to enrol as it’s not value for money
Since I might not have client all year round
[owner reply] Inside?
[owner reply] Ok
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 27045610414110
- **Customer:** No pls. I have travelled. I will let you know when am ready.
- **Reply:** We will get back to you shortly.

## 2026-08-29 08:59
- **Channel:** whatsapp
- **Chat:** 205931568705719
- **Customer:** Hi good afternoon
Your guy left a CD in the machine
Hope you might need it or I keep it for you anytime
Am even watching it ride 🙂‍↔️
Am watching it now
Eveready to give it back if you need it ok
[owner reply] Which CD was that
A detective film
- **Reply:** We will get back to you shortly.

## 2026-08-29 09:00
- **Channel:** whatsapp
- **Chat:** 146810773459032
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 09:00
- **Channel:** whatsapp
- **Chat:** 106868080918548
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 09:00
- **Channel:** whatsapp
- **Chat:** 152823526351068
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-08-29 09:00
- **Channel:** whatsapp
- **Chat:** 47576023871627
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-08-29 09:00
- **Channel:** whatsapp
- **Chat:** 159553941426416
- **Customer:** Hello good afternoon
- **Reply:** We will get back to you shortly.

## 2026-08-29 09:00
- **Channel:** whatsapp
- **Chat:** 205931568705719
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-08-29 09:12
- **Channel:** whatsapp
- **Chat:** 18326659006511
- **Customer:** I wanted that 1
- **Reply:** We will get back to you shortly.

## 2026-08-29 09:14
- **Channel:** whatsapp
- **Chat:** 18326659006511
- **Customer:** Yahama
- **Reply:** We will get back to you shortly.

## 2026-08-29 09:15
- **Channel:** whatsapp
- **Chat:** 18326659006511
- **Customer:** Kk
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-29 09:28
- **Channel:** whatsapp
- **Chat:** 18326659006511
- **Customer:** How much for this
- **Reply:** We will get back to you shortly.

## 2026-08-29 09:31
- **Channel:** whatsapp
- **Chat:** 77223679795424
- **Customer:** Abossey okai , yellow city hotel
- **Reply:** We will get back to you shortly.

## 2026-08-29 09:38
- **Channel:** whatsapp
- **Chat:** 159553941426416
- **Customer:** Good morning
- **Reply:** We will get back to you shortly.

## 2026-08-29 12:23
- **Channel:** whatsapp
- **Chat:** 86509331960016
- **Customer:** 233204252252
- **Reply:** We will get back to you shortly.

## 2026-08-29 12:23
- **Channel:** whatsapp
- **Chat:** 86509331960016
- **Customer:** [video received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 12:28
- **Channel:** whatsapp
- **Chat:** 86509331960016
- **Customer:** 233204252
- **Reply:** We will get back to you shortly.

## 2026-08-29 12:36
- **Channel:** whatsapp
- **Chat:** 243353031540910
- **Customer:** Yes pls
- **Reply:** We will get back to you shortly.

## 2026-08-29 12:36
- **Channel:** whatsapp
- **Chat:** 243353031540910
- **Customer:** Will send soon
- **Reply:** We will get back to you shortly.

## 2026-08-29 12:36
- **Channel:** whatsapp
- **Chat:** 243353031540910
- **Customer:** Dis same number
- **Reply:** We will get back to you shortly.

## 2026-08-29 12:37
- **Channel:** whatsapp
- **Chat:** 243353031540910
- **Customer:** Yes pls
Will send soon
Dis same number
- **Reply:** We will get back to you shortly.

## 2026-08-29 13:04
- **Channel:** whatsapp
- **Chat:** 243353031540910
- **Customer:** Ik
Ok
- **Reply:** We will get back to you shortly.

## 2026-08-29 15:04
- **Channel:** whatsapp
- **Chat:** 55933929525466
- **Customer:** and what is the computer used for.
- **Reply:** We will get back to you shortly.

## 2026-08-29 15:26
- **Channel:** whatsapp
- **Chat:** 159553941426416
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 16:28
- **Channel:** whatsapp
- **Chat:** 201631551479939
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-08-29 16:28
- **Channel:** whatsapp
- **Chat:** 201631551479939
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 16:28
- **Channel:** whatsapp
- **Chat:** 201631551479939
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 16:32
- **Channel:** whatsapp
- **Chat:** 201631551479939
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-29 17:03
- **Channel:** whatsapp
- **Chat:** 57260638224557
- **Customer:** Reduce to how much?
- **Reply:** We will get back to you shortly.

## 2026-08-29 17:18
- **Channel:** whatsapp
- **Chat:** 55933929525466
- **Customer:** Sure. I'm trying to picture how this mount looks like that's why
- **Reply:** We will get back to you shortly.

## 2026-08-29 17:33
- **Channel:** whatsapp
- **Chat:** 55933929525466
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-31 00:32
- **Channel:** whatsapp
- **Chat:** 55933929525466
- **Customer:** Wait. I just saw this. I think you have the wrong number
[owner reply] Ok
I gave you my number about a ipad wall mount and not not a treadmill
[owner reply] Ahh ok
[owner reply] Are you ready for it
[owner reply] Did you want to pick up or delivery
Where are you located
[owner reply] Oyarifa
Monday then
[owner reply] Delivery or pickup
Delivery
[owner reply] Can do delivery between now and Monday cash before delivery
- **Reply:** We will get back to you shortly.

## 2026-08-31 00:33
- **Channel:** whatsapp
- **Chat:** 55933929525466
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-31 00:33
- **Channel:** whatsapp
- **Chat:** 57260638224557
- **Customer:** I see.
When do you think you can get a new treadmill with the computer please? 

Or when can your supplier send you the computer part?
I prefer having the computer to see my speed, how many miles & calories burnt.
- **Reply:** We will get back to you shortly.

## 2026-08-31 00:33
- **Channel:** whatsapp
- **Chat:** 158978617176147
- **Customer:** Hi
[owner reply] Leaf blower
I'm the one who just talk to you
[owner reply] Yh
- **Reply:** We will get back to you shortly.

## 2026-08-31 00:33
- **Channel:** whatsapp
- **Chat:** 243353031540910
- **Customer:** Sent the money yesterday
[owner reply] Yes thank you
- **Reply:** We will get back to you shortly.

## 2026-08-31 00:33
- **Channel:** whatsapp
- **Chat:** 8474440261854
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 00:33
- **Channel:** whatsapp
- **Chat:** 8474440261854
- **Customer:** This one. How much
- **Reply:** We will get back to you shortly.

## 2026-08-31 00:33
- **Channel:** whatsapp
- **Chat:** 57260638224557
- **Customer:** I can offer you 600 ghc for it. Then I buy a tracker for myself.
- **Reply:** We will get back to you shortly.

## 2026-08-31 00:33
- **Channel:** whatsapp
- **Chat:** 278322772762741
- **Customer:** [video could not be downloaded]
- **Reply:** We will get back to you shortly.

## 2026-08-31 00:34
- **Channel:** whatsapp
- **Chat:** 158978617176147
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-08-31 00:34
- **Channel:** whatsapp
- **Chat:** 278322772762741
- **Customer:** That's good
[owner reply] The money is ready
- **Reply:** We will get back to you shortly.

## 2026-08-31 00:36
- **Channel:** whatsapp
- **Chat:** 8474440261854
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-08-31 00:36
- **Channel:** whatsapp
- **Chat:** 8474440261854
- **Customer:** Boss, please how much
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:09
- **Channel:** whatsapp
- **Chat:** 59326634979471
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 272387144704141
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 107211594449040
- **Customer:** I’m still waiting for the video u said you’ll send
[owner reply] Ok
[owner reply] I opened it and the computer is missing
[owner reply] Therefore the price has been reduced
To what’s
[owner reply] 800
Is pick up allowed
[owner reply] Yes
Ok
So please what is the use of the computer that is missing
[owner reply] the computer to see  speed, how many miles & calories burnt.
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 107211594449040
- **Customer:** So without it you can still on and off it
[owner reply] Yes is not motorized
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 14882850214114
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 165502454333639
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 165502454333639
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 59326634979471
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 246758823182345
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 57260638224557
- **Customer:** 650
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 8474440261854
- **Customer:** Ok
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 278322772762741
- **Customer:** This one I don't have
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 125886028357798
- **Customer:** Yes
[owner reply] Do you have the number
[owner reply] Have you been to the chemist
[owner reply] Can you come around
Still my stomach
[owner reply] Have you been to the chemist
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 14882850214114
- **Customer:** Hi
Pls can I see the pictures of the Xbox one
How many games
[owner reply] We have this
I chat you on jiji
Yes
Send me good pictures to view
Just always boring at home so I want buy some game down and play myself
How many games on it
[owner reply] Just the sensor
[owner reply] We have one which needs repairing
[owner reply] And my colleague has one of games on it for 3,000 GH
How much
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 165502454333639
- **Customer:** Hello
Hello
Have you seen it
[owner reply] It's available
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 59326634979471
- **Customer:** Hi
We just talked 

Looking for blink mini camera
[owner reply] Ok it's available today
Boss she said she can't come so I will come to Accra next month. I will contact you soon
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:10
- **Channel:** whatsapp
- **Chat:** 249301896810516
- **Customer:** I not forget u boss
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:11
- **Channel:** whatsapp
- **Chat:** 249301896810516
- **Customer:** What’s ur liter
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:14
- **Channel:** whatsapp
- **Chat:** 165502454333639
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-31 11:18
- **Channel:** whatsapp
- **Chat:** 246758823182345
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-31 11:26
- **Channel:** whatsapp
- **Chat:** 8474440261854
- **Customer:** But Jiji it as been written 1200
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:29
- **Channel:** whatsapp
- **Chat:** 86509331960016
- **Customer:** I got  toothache
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:39
- **Channel:** whatsapp
- **Chat:** 86509331960016
- **Customer:** No
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-31 11:41
- **Channel:** whatsapp
- **Chat:** 158978617176147
- **Customer:** Oh okay am waiting
- **Reply:** We will get back to you shortly.

## 2026-08-31 11:47
- **Channel:** whatsapp
- **Chat:** 278322772762741
- **Customer:** Ok
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:40
- **Channel:** whatsapp
- **Chat:** 50388556370043
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:40
- **Channel:** whatsapp
- **Chat:** 50388556370043
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:40
- **Channel:** whatsapp
- **Chat:** 195563416994045
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:40
- **Channel:** whatsapp
- **Chat:** 49190830907554
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:40
- **Channel:** whatsapp
- **Chat:** 49190830907554
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:40
- **Channel:** whatsapp
- **Chat:** 50388556370043
- **Customer:** Hello
Good afternoon
Please I want the tapo camera indoor and outdoor the solar one
[owner reply] Okay available
[owner reply] How many pieces
Indoor 8 pieces and outdoor the solar one 4
[owner reply] Ok
Do you have sd card 128 or 64gig
[owner reply] No sold out of SD cards
Ok
Please how much be one
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:40
- **Channel:** whatsapp
- **Chat:** 249301896810516
- **Customer:** Oh ok
25k
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:40
- **Channel:** whatsapp
- **Chat:** 195563416994045
- **Customer:** Good morning how are you doing please
I'm suzzy Benson 
Please I'm interested in the teaching vacancy please
Good morning how are you doing please
[owner reply] Which teaching vacancy
[owner reply] Afternoon
[owner reply] Ok
[owner reply] Please complete the following form https://forms.gle/GJoGjx4mJSbh2Ca7A
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:40
- **Channel:** whatsapp
- **Chat:** 49190830907554
- **Customer:** Hello sir
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:40
- **Channel:** whatsapp
- **Chat:** 186878842114258
- **Customer:** Hi
Please the price and the quantities
[owner reply] Silicone
Yeah the transparent one
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:40
- **Channel:** whatsapp
- **Chat:** 243353031540910
- **Customer:** Hi boss can I get two more laptops
One blue and one pink
Let me test pls
Him
[owner reply] Greetings okay tomorrow
Greetings
Goodaafter
Goodafternoon pls did you open the shop today
Pls
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:41
- **Channel:** whatsapp
- **Chat:** 249301896810516
- **Customer:** Ok is urs 16pin
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:41
- **Channel:** whatsapp
- **Chat:** 249301896810516
- **Customer:** Find out for me
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:41
- **Channel:** whatsapp
- **Chat:** 50388556370043
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-31 14:42
- **Channel:** whatsapp
- **Chat:** 144891342516301
- **Customer:** Okay
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:42
- **Channel:** whatsapp
- **Chat:** 249301896810516
- **Customer:** U remove urs
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:43
- **Channel:** whatsapp
- **Chat:** 249301896810516
- **Customer:** I mean have ur transaction been remove
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:43
- **Channel:** whatsapp
- **Chat:** 249301896810516
- **Customer:** So u send a pic so I check
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:46
- **Channel:** whatsapp
- **Chat:** 195563416994045
- **Customer:** Well noted
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:46
- **Channel:** whatsapp
- **Chat:** 49190830907554
- **Customer:** Okey please
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:48
- **Channel:** whatsapp
- **Chat:** 243353031540910
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-31 14:49
- **Channel:** whatsapp
- **Chat:** 50388556370043
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-31 14:49
- **Channel:** whatsapp
- **Chat:** 50388556370043
- **Customer:** Please your location
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:55
- **Channel:** whatsapp
- **Chat:** 33221756612716
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:55
- **Channel:** whatsapp
- **Chat:** 33221756612716
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:56
- **Channel:** whatsapp
- **Chat:** 33221756612716
- **Customer:** [Reaction: 👍 to 3EB004F19FE2D54D09D31A]
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:56
- **Channel:** whatsapp
- **Chat:** 50388556370043
- **Customer:** Sure but not today let say by Friday
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:57
- **Channel:** whatsapp
- **Chat:** 50388556370043
- **Customer:** Am at Kasoa so if I do delivering it will cost I will come for it my self
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:58
- **Channel:** whatsapp
- **Chat:** 186878842114258
- **Customer:** The transparent one ☝️
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:58
- **Channel:** whatsapp
- **Chat:** 50388556370043
- **Customer:** Ok thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-08-31 14:59
- **Channel:** whatsapp
- **Chat:** 50388556370043
- **Customer:** I will need 11 pieces 7 indoor and 4 outdoor
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:59
- **Channel:** whatsapp
- **Chat:** 33221756612716
- **Customer:** Okk
- **Reply:** We will get back to you shortly.

## 2026-08-31 14:59
- **Channel:** whatsapp
- **Chat:** 33221756612716
- **Customer:** What’s the brand name pls
- **Reply:** We will get back to you shortly.

## 2026-08-31 15:07
- **Channel:** whatsapp
- **Chat:** 249301896810516
- **Customer:** Transmission sorry
- **Reply:** We will get back to you shortly.

## 2026-08-31 15:10
- **Channel:** whatsapp
- **Chat:** 50388556370043
- **Customer:** Friday
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 26023777288261
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 26023777288261
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 26023777288261
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 71640205537353
- **Customer:** Good afternoon. Please, is your geo mouse available?
Good afternoon. Please, is your geo mouse available?
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 26023777288261
- **Customer:** Hello
Hello
[owner reply] Afternoon
Afternoon
How are you doing pls
I saw this online I want to check it up
[owner reply] They are available
Okay send me pictures with the prices
[owner reply] All the prices are on jiji
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 186878842114258
- **Customer:** This type some ?
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 158978617176147
- **Customer:** Do you have something like this
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 26023777288261
- **Customer:** I want to come it like tomorrow so I want to see the pictures of it well so  we can talk about the price well
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 33221756612716
- **Customer:** Okk
Can I get 10 pieces when we’re ready pls
[owner reply] Only have one left
Ohok
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 144891342516301
- **Customer:** Okay
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 71640205537353
- **Customer:** hi
[owner reply] What your estimated time of arrival
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 186878842114258
- **Customer:** He needed 72 pieces so let him inform him first
Please the 20 piece is it all transparent
Make i see the picture of your own pls
[owner reply] It's different
But do you have some of this too
[owner reply] No
Okay 👍
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 50388556370043
- **Customer:** Please what of the solar one
[owner reply] Which 1
The tapo one
[owner reply] Only have the two which you've seen
Ok
- **Reply:** We will get back to you shortly.

## 2026-08-31 20:54
- **Channel:** whatsapp
- **Chat:** 8474440261854
- **Customer:** Ok
- **Reply:** We will get back to you shortly.

## 2026-09-01 06:29
- **Channel:** whatsapp
- **Chat:** 153391149879495
- **Customer:** Yes sir
- **Reply:** We will get back to you shortly.

## 2026-09-01 06:37
- **Channel:** whatsapp
- **Chat:** 184576219562185
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-01 06:37
- **Channel:** whatsapp
- **Chat:** 184576219562185
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-01 06:38
- **Channel:** whatsapp
- **Chat:** 184576219562185
- **Customer:** Oh ok
- **Reply:** We will get back to you shortly.

## 2026-09-01 06:42
- **Channel:** whatsapp
- **Chat:** 184576219562185
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-01 06:43
- **Channel:** whatsapp
- **Chat:** 195563416994045
- **Customer:** Good morning
Well noted
- **Reply:** We will get back to you shortly.

## 2026-09-01 08:31
- **Channel:** whatsapp
- **Chat:** 132582016569364
- **Customer:** Hi
Hi
- **Reply:** We will get back to you shortly.

## 2026-09-01 08:52
- **Channel:** whatsapp
- **Chat:** 132582016569364
- **Customer:** Xbox 360 CD for GTA V
- **Reply:** We will get back to you shortly.

## 2026-09-01 08:59
- **Channel:** whatsapp
- **Chat:** 78971597271125
- **Customer:** 86714 is your Facebook confirmation code
- **Reply:** We will get back to you shortly.

## 2026-09-01 09:07
- **Channel:** whatsapp
- **Chat:** 101920278614030
- **Customer:** Fine
- **Reply:** We will get back to you shortly.

## 2026-09-01 09:29
- **Channel:** whatsapp
- **Chat:** 153391149879495
- **Customer:** Yes 
I was a bit tight
- **Reply:** We will get back to you shortly.

## 2026-09-01 09:42
- **Channel:** whatsapp
- **Chat:** 102147358212326
- **Customer:** Yes sir
- **Reply:** We will get back to you shortly.

## 2026-09-01 09:42
- **Channel:** whatsapp
- **Chat:** 102147358212326
- **Customer:** Cool
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-01 09:49
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** Hi Kofi
- **Reply:** We will get back to you shortly.

## 2026-09-01 09:50
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** This is Krystal, I just spoke with you please about the treadmill.
[Reaction: 👍 to 3EB0EA6B43C30B43CC7061]
- **Reply:** We will get back to you shortly.

## 2026-09-01 09:50
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** Sure
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-01 09:58
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** El medad guest house
Sector 5 Millennium city
Kasoa.
- **Reply:** We will get back to you shortly.

## 2026-09-01 10:10
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-01 10:46
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** Ok I’m waiting
- **Reply:** We will get back to you shortly.

## 2026-09-01 10:50
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** [audio could not be downloaded]
- **Reply:** We will get back to you shortly.

## 2026-09-01 11:03
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** Yes he’s on his way to your place
- **Reply:** We will get back to you shortly.

## 2026-09-01 11:05
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-01 11:06
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** Should I give him this number to call you?
- **Reply:** We will get back to you shortly.

## 2026-09-01 11:07
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-01 11:07
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** He’ll call you shortly
- **Reply:** We will get back to you shortly.

## 2026-09-01 11:21
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** Yes I’m sending the money now
- **Reply:** We will get back to you shortly.

## 2026-09-01 11:25
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-01 11:25
- **Channel:** whatsapp
- **Chat:** 150242553004256
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** I checked i didnt see it,so am waiting for my husband to come and check it the evening please
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 132582016569364
- **Customer:** Ok
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 168350487449635
- **Customer:** Oh
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 186878842114258
- **Customer:** Yeah do you have some
This type?
[owner reply] No
okay but let me see the one you have
[owner reply] Ok soon
price
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 243353031540910
- **Customer:** I will pay and it willl be given to my husband
He willl pick up
[owner reply] Ok when
Plz I want two working ones
[owner reply] Ok
Neat
I beg
[owner reply] Okay
Blue and pink
[owner reply] Ok
With cover
[owner reply] Of course
Am sending momo now
[owner reply] When
[owner reply] When is your husband coming
In some minutes
Time
[owner reply] Oh
[owner reply] Ok
[owner reply] 👍🏿
Pls do a video for me and let me seee with the keys working
And sending the momo
Momo  sent
[owner reply] Received
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 168638267060461
- **Customer:** Helloo
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 243353031540910
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 59326634979471
- **Customer:** There's a little bit difference in the packaging... Is your blink camera original
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 107211594449040
- **Customer:** Can we do the delivery today
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 122634989772982
- **Customer:** Hello boss
How are you doing
[owner reply] Fine how may I help
My name is Bernard from Africamtech
We are wholesalers and main distributors for Dahua cctv and cudy networking products
We wanted to see how we can be in business with you by supplying you some cables at a very massive discounted prices please
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 180642046341188
- **Customer:** Will you be available on Saturday?
[owner reply] Yes or you can get yours today
I am not in Accra at the moment that's why
But on Saturday ,I will come around
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 122634989772982
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 243353031540910
- **Customer:** Pls the video
Pls
[owner reply] I thought your husband was coming
Yes but I want to see it first
[owner reply] Ok
Because he didn't know thing abt toys
[owner reply] Ahh ok
[owner reply] I've told my boys to do so and send it to you
Pls did he test the keyboard
He said he won't pick
So am ordering a ride
Which number should I use
[owner reply] Wait I'll send you pictures shortening and video
[owner reply] They will
Ok
[owner reply] How far
Will pick it
Up
[owner reply] Ok
Plz how muc
[owner reply] Same
Ooooo
Pls reduce
Am ordering atide
Ride
Pls the location
Pls
Bank of Ghana
Or
[owner reply] Opposite needs microfinance
[owner reply] Under the mango tree
[owner reply] Can do 130 if you want to take it
[owner reply] Last one
Ok
Pls am paying
Thanks
. Paid
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 238504466452494
- **Customer:** Happy new month
Are you interested in scaling up your business with awesome marketing plans?
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:38
- **Channel:** whatsapp
- **Chat:** 57260638224557
- **Customer:** What time does your shop close? I'll leave Dansoman in about 30 minutes.
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:39
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:39
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:39
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:39
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:39
- **Channel:** whatsapp
- **Chat:** 89258094256190
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:39
- **Channel:** whatsapp
- **Chat:** 107211594449040
- **Customer:** Ok sure
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-03 08:39
- **Channel:** whatsapp
- **Chat:** 122634989772982
- **Customer:** Okay boss
We will be waiting patiently for you
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:39
- **Channel:** whatsapp
- **Chat:** 52600581967873
- **Customer:** Is available
Is available
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:39
- **Channel:** whatsapp
- **Chat:** 89258094256190
- **Customer:** Hi
[owner reply] I would have to check may have similar?
Ok
Please send price and location
- **Reply:** We will get back to you shortly.

## 2026-09-03 08:39
- **Channel:** whatsapp
- **Chat:** 168638267060461
- **Customer:** Sup?
How far
[owner reply] Your number
[owner reply] WhatsApp
Same number u are chatting me
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:31
- **Channel:** whatsapp
- **Chat:** 253321533247643
- **Customer:** This what I want to make enquiries about
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:31
- **Channel:** whatsapp
- **Chat:** 134286816632999
- **Customer:** pls do u have this same size ?
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:31
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:31
- **Channel:** whatsapp
- **Chat:** 33638737543314
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:31
- **Channel:** whatsapp
- **Chat:** 33638737543314
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:31
- **Channel:** whatsapp
- **Chat:** 33638737543314
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:31
- **Channel:** whatsapp
- **Chat:** 33638737543314
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:31
- **Channel:** whatsapp
- **Chat:** 202564247245043
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:31
- **Channel:** whatsapp
- **Chat:** 104076268327008
- **Customer:** Hi
[owner reply] Greetings
Please I am the one who just called you
[owner reply] Ok
[owner reply] CONSTRUCTION TEAM FORM: https://forms.gle/dFUQiMPwhQRrh1cP9
Julius Antwi is my name, and  I am a painter 🎨
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:31
- **Channel:** whatsapp
- **Chat:** 134286816632999
- **Customer:** hi how are u
and what are the available colors pls
[owner reply] I have only white and it's the same as what you see in the picture
[owner reply] Comes with hooks and inserts
can u pls send pic showing the board dimension
what is the hook size and how many pcs come with it?
[owner reply] I don't have the dimensions here
[owner reply] roughly 70 to 80 cm
[owner reply] Hook is about 15 cm long over 100 pieces
[owner reply] Selling all together
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:31
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** School bill for both kids is
11900 in total i have paid 5000gh to the school
Left with 6900
Bank transfer
To the school
[owner reply] I've paid 6,000 in the bank
[owner reply] Is only 900 left
Okay
[owner reply] They have a earlier booking for Kobena on Monday and Nenyi on Wednesday
[owner reply] This is in the new small shelf Gray box please charge and see if it's working
[owner reply] Circle
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** At work cant talk
[owner reply] Evening Ethel please call
[owner reply] Ok
U told me yesterday that if i text u again u will block me ? Isnt it
And also the arguement i had with u yesterday shoot my blood pressure to 185 and  i felt very sick yesterday so i dont want to stresss myself at all,so please watever u want to tell me,u can text me thank u
[owner reply] I was not arguing with you I kept telling you to calm down and be patient
Please i didnt like the way u talked to me yesteday,i only came to rent a room,i make sure i pay u every month,my only sin is to send u money to buy electric n gas since we dont have the access to do it ourselves and what i recieved from u was so much stress,please i dont want to do die my family needs me so i dont want to stress myself,watever u want to say just say it here when i get chance will respond thank you
[owner reply] I didn't talk to you only messages. Everything is on the chat here I told you and I also told you to be patient but you don't want to listen so I have to keep repeating myself and you're saying it here again now
[owner reply] Basically I'm saying I've put 30£ on the electric already and I sent you the money back. So if you send me the 70 pounds ill also put the 40£ gas on. Simple as that.
[owner reply] I'm not going to respond to what you've put here because I also don't want to stress and I've told you many many many many many many many times.
[owner reply] Look I tried to call to make peace and now you're sending all this.
[owner reply] If you can't accept or understand let me just speak to your husband. I'm still waiting for his number
There wasnt any £30 please
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 27750152798262
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 135618608787548
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 49413733019896
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** No please
[owner reply] Lol ok
[owner reply] When I spoke to EDF the first time it was minus 2£
[owner reply] After put the first £30 on
[owner reply] Then they gave me £30 credit
U topped up 50 pound electric on the 24th of August and is not even 2weeks and you mean the £50 pound got finish? Wat do we use in the house that we have to buy electric £50 every 11 days for it to finish ??
[owner reply] 1 thing at a time
Check the date u bought 50 pounds electric and  today is 11 days u bought the electric and u want to tell me it was only £2 left ,wat do we do with electric in this house??
I cant type again am sick thank u
[owner reply] This is not only affecting you.
[owner reply] Are you sure you want to continue as I've said many times let me speak to your husband
[owner reply] I'll send you a full breakdown from June 1st
[owner reply] There was okay it was actually put on twice
[owner reply] Unfortunately I didn't record telephone conversations with edf
We dont need any breakdown Mr kofi
And also i have been the one dealing with u ever since i met u so please leave my husband out of this and deal with me,is not my husband who pay u at the end of every month so deal with me
What i know is in this letter is that u are suppose to pay £5 every week and they will take it anytime u buy the electric,so meaning every month u will have to pay £20,and ever since we started buying the electric they take that money from what we buy which u will even have to give us our money,
[owner reply] A breakdown is needed as money is owed and money has been paid
[owner reply] Please look at the messages from this day
Every month u have to buy £20 to settle ur week debt,before we will also do our top up,we are not the one going to pay the debt for u please
[owner reply] Wait for the breakdown... But you need to understand this first
We dont have any thing to do with that breakdown okay
[owner reply] ?
[owner reply] I don't understand
[owner reply] Sorry for shouting at you. It is obvious there is no understanding between us. This is affecting me too much I think someone has to come in and be intermediary between us.
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 136932197662886
- **Customer:** Good evening
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 261001639403561
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 135618608787548
- **Customer:** Please i will like to apply for the robotic job
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 27750152798262
- **Customer:** https://jiji.com.gh/accra-metropolitan/stationery/stanley-tr250-sharpshooter-plus-heavy-duty-staple-nail-gun-xrqvaka8fDq0OIXasZx2vyv0.html
Is this available?
[owner reply] Yes
I need one.
But I have 400 cedis please.
Can you deliver it today to me?
[owner reply] Bring 430 where are you located
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 261001639403561
- **Customer:** Good morning
I text you on WhatsApp
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** The breakdown is in this letter and they stated in the letter that when you buy the pay as you go is when they will take your debt,meaning All these while is me and my husband who has bern paying that your debt and it will not happen again  period
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 253321533247643
- **Customer:** Good to hear
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 187282216726540
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** This is the issue now
1.After you sent my £70 to me i called the Edf and i bought the electric and gas from them using the address and your name
[owner reply] Don't worry I'll speak to EDF and get them to write me and all the money which was spend so you can see
[owner reply] And as you don't believe me I will want my money back
[owner reply] I do not wish to speak about this matter anymore
Secondly,u said you pay  71 p everhday to the Edf which is £20 every month,so what you need to do is provide your £20 every month so that the Edf can take it from your debt thank you
Which money ?
[owner reply] Don't worry I'll speak to EDF and get them to write to me and all the money which was spent so you can see. .71pence per day included
[owner reply] It's okay you don't believe me so EDF will send a letter or email
[owner reply] You can hold the money till they send proof
For each of us to get our peace of mind ,every month i will take that 71pence u pay everyday to the Edf from ur monthly rent making it £20 then i will add it to wat we will buy so that they can take the debt,thank u
[owner reply] Don't worry I'll speak to EDF and get them to write to me and all the money which was spent so you can see. .71pence per day included
Am no more going to talk about this electic and gas issue again thank u
[owner reply] Don't worry I'll speak to EDF and get them to write to me and all the money which was spent so you can see. .71pence per day included
[owner reply] Look you don't trust me and you're stressing me EDF are the company let's wait for them simple
Mr kofi i swear to God that ever since we started buying the the electric from the Edf,we are the one paying that your 71 pence,because they always take it from what we buy
[owner reply] There's nothing else to talk about it
[owner reply] Look I've been telling you for over a week to read your messages and now you're telling me this please read the messages
[owner reply] Don't worry I'll speak to EDF and get them to write to me and all the money which was spent so you can see. .71pence per day included
[owner reply] What don't you understand
[owner reply] Edf are the company which is provide gas in electric
[owner reply] Because of what you've been doing I'm going to get them to write a breakdown of everything so it's clear for you and you can see finished
I put it to you that we are the the one paying the 71 pence everyday is not you who pay
[owner reply] What is the issue again please
[owner reply] I've told you before I will pay and now I'm going to get a breakdown because you don't understand
[owner reply] I'm going to get a breakdown so you know everything and it's clear
[owner reply] I was doing it and it's a problem no patience no calmness
[owner reply] So let ref do it then you can't say anything again
[owner reply] Look you're stressing me I'm doing my best and who let you know thank you
And am telking you that i and my husband are the ons paying that break down the Edf gave you,is not you who pays
[owner reply] It's clear you haven't been reading any of the messages I've sent you don't worry edf will do it now
[owner reply] Then when everything's clear and clean you will see simple as that please
Bye plss u insulted and shouted me as if i am ur child or slave ,i came to rent ur house and i pay u so you have no right to shout at me as if i am kid bye
No more text thsnks
[owner reply] I'm said I'm sorry but you don't listen and still you want to continue
[owner reply] I should be saying to you no more text I told you how many times EDF will send the breakdown and then you will see
[owner reply] Like I've been doing our ignore your insults, but everyone has a limit
Show me where i insulted you i will apologise to u? U are the one who has been insulting me and talking to me anyhow like i am you kid,
[owner reply] I'm not going to go into this you know what you've done let's just wait for the EDF
Can u even shout at your own kids like u did to me yesterday? But like i said i have bought the gas and electric,everymonth i will use £20  of ur rent to buy the electric simple ,
[owner reply] Is like you want to continue to argue
[owner reply] Look I think it's best you leave. Because whatever happens you not going to be happy
[owner reply] And I've repeated myself many times and you don't understand so I think it's best because it's too much and you're still not getting it
[owner reply] I tried to speak to your husband before it gets to this point but you're blocking it too
[owner reply] And now you're bringing my children into it
[owner reply] So let's just leave it like this because you've taken it too far
[owner reply] Thank you
Leave where? Am not leaving from this house untill the 1 year agreement is over,then i will give your keys to you and leave  and thats on period
I promise you that after the 1year agreement i will not even stay in this house again okay,is a promise to u
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 187282216726540
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 27750152798262
- **Customer:** At Burma Camp Accra.
Try for me, 400.
[owner reply] 430 let me know and it can be delivered today
Sure 430.
Please let me also know the delivery fee.
[owner reply] 40
Ok, please he should bring it.
Does it come with the pins?
[owner reply] No I don't think so
[owner reply] Should have told me because now I've left the warehouse.
[owner reply] If you need pins I'll have to get a delivery rider to send it to me
Oh ok.
Then bring it.
We shall arrange for the pins later.
[owner reply] Ok
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 93575056490607
- **Customer:** I have this screenshot from my bank account which shows i bought gas and electric from Edf 2 days ago,so screenshot your proof and date from your bank account and let me see,if you give me that proof i will give you back your £30 period
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 170501662109860
- **Customer:** Digital Spirit level
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 179860915937470
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 49413733019896
- **Customer:** Okay, 
thank you
[owner reply] So I'll be at dome born again
[owner reply] Let me know when coming
Okay sir
Alright
[owner reply] Extender 550
Ring 1200
On my way
[owner reply] Ok
Can you send me your live location
[owner reply] Opposite needs finance
Okay thank you
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 33638737543314
- **Customer:** Okay will call u
[owner reply] People are calling so let me know
[owner reply] As you was the first person
Okay
Will call u
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 134286816632999
- **Customer:** i need the dimension 
and what is the color
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 134286816632999
- **Customer:** Why there is holes ?
[owner reply] They are just marks
[owner reply] However there may be one or two holes
[owner reply] Maybe you should come to inspect
what is the hanging hook size pls?
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:32
- **Channel:** whatsapp
- **Chat:** 202564247245043
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:33
- **Channel:** whatsapp
- **Chat:** 104076268327008
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:33
- **Channel:** whatsapp
- **Chat:** 134286816632999
- **Customer:** pls
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:33
- **Channel:** whatsapp
- **Chat:** 41945271427224
- **Customer:** Good morning sir
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:33
- **Channel:** whatsapp
- **Chat:** 27750152798262
- **Customer:** https://jiji.com.gh/accra-metropolitan/stationery/stanley-tr250-sharpshooter-plus-heavy-duty-staple-nail-gun-xrqvaka8fDq0OIXasZx2vyv0.html
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:33
- **Channel:** whatsapp
- **Chat:** 253321533247643
- **Customer:** Alright thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-05 11:33
- **Channel:** whatsapp
- **Chat:** 170501662109860
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:33
- **Channel:** whatsapp
- **Chat:** 253321533247643
- **Customer:** Alright I will wait for him
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:36
- **Channel:** whatsapp
- **Chat:** 253321533247643
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-05 11:36
- **Channel:** whatsapp
- **Chat:** 261001639403561
- **Customer:** Yes I'm female
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:37
- **Channel:** whatsapp
- **Chat:** 49413733019896
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:37
- **Channel:** whatsapp
- **Chat:** 49413733019896
- **Customer:** The payment number
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:42
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack Hbj602" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:42
- **Channel:** whatsapp
- **Customer:** bottle jack
- **Reply:** 2Real Enterprises. Yes, we have "Halfords 4 Tonne Bottle Jack" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:42
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack [SUPPRESSED — cooldown]

## 2026-09-05 11:42
- **Channel:** whatsapp
- **Chat:** 49413733019896
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:44
- **Channel:** whatsapp
- **Customer:** Do you have samsung s25?
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-05 11:44
- **Channel:** whatsapp
- **Customer:** Do you have samsung s25?
- **Reply:** [silenced — already replied recently] [SUPPRESSED — cooldown]

## 2026-09-05 11:44
- **Channel:** whatsapp
- **Customer:** Do you have samsung s25?
- **Reply:** [silenced — already replied recently] [SUPPRESSED — cooldown]

## 2026-09-05 11:44
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack [SUPPRESSED — cooldown]

## 2026-09-05 11:44
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack [SUPPRESSED — cooldown]

## 2026-09-05 11:44
- **Channel:** whatsapp
- **Customer:** bottle jack
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Halfords 4 Tonne Bottle Jac [SUPPRESSED — cooldown]

## 2026-09-05 11:44
- **Channel:** whatsapp
- **Customer:** makita drill
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Makita 6280d 14,4v Drill Dr [SUPPRESSED — cooldown]

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** Do you have samsung s25?
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** samsung s25 ultra
- **Reply:** [silenced — already replied recently] [SUPPRESSED — cooldown]

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** s25
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Draper Venom Vts250 Double- [SUPPRESSED — cooldown]

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack [SUPPRESSED — cooldown]

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack [SUPPRESSED — cooldown]

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** bottle jack
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Halfords 4 Tonne Bottle Jac [SUPPRESSED — cooldown]

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** makita drill
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Makita 6280d 14,4v Drill Dr [SUPPRESSED — cooldown]

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** makita drill
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Makita 6280d 14,4v Drill Dr [SUPPRESSED — cooldown]

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Chat:** 49413733019896
- **Customer:** Save my number
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Chat:** 49413733019896
- **Customer:** I'll call you when i get to Kumasi
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** Do you have samsung s25?
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** samsung s25 ultra
- **Reply:** [silenced — already replied recently] [SUPPRESSED — cooldown]

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack Hbj602" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack [SUPPRESSED — cooldown]

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** makita drill
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Makita 6280d 14,4v Drill Dr [SUPPRESSED — cooldown]

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** makita drill
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Makita 6280d 14,4v Drill Dr [SUPPRESSED — cooldown]

## 2026-09-05 11:45
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack Hbj602" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:46
- **Channel:** whatsapp
- **Chat:** 49413733019896
- **Customer:** The name is 
Bency Mills
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:46
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack Hbj602" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:46
- **Channel:** whatsapp
- **Chat:** 49413733019896
- **Customer:** Do you sell starlink
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:46
- **Channel:** whatsapp
- **Customer:** Do you have samsung s25?
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-05 11:46
- **Channel:** whatsapp
- **Customer:** samsung s25 ultra
- **Reply:** [silenced — already replied recently] [SUPPRESSED — cooldown]

## 2026-09-05 11:46
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack Hbj602" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:46
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack [SUPPRESSED — cooldown]

## 2026-09-05 11:46
- **Channel:** whatsapp
- **Customer:** makita drill
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Makita 6280d 14,4v Drill Dr [SUPPRESSED — cooldown]

## 2026-09-05 11:46
- **Channel:** whatsapp
- **Customer:** makita drill
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Makita 6280d 14,4v Drill Dr [SUPPRESSED — cooldown]

## 2026-09-05 11:46
- **Channel:** whatsapp
- **Customer:** gorilla expanding foam
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Gorilla Heavy Duty Expandin [SUPPRESSED — cooldown]

## 2026-09-05 11:46
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack Hbj602" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:47
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack Hbj602" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:48
- **Channel:** whatsapp
- **Customer:** Do you have samsung s25?
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-05 11:48
- **Channel:** whatsapp
- **Customer:** samsung s25 ultra
- **Reply:** [silenced — already replied recently] [SUPPRESSED — cooldown]

## 2026-09-05 11:48
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack Hbj602" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:48
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack [SUPPRESSED — cooldown]

## 2026-09-05 11:48
- **Channel:** whatsapp
- **Customer:** makita drill
- **Reply:** 2Real Enterprises. Yes, we have "Makita 6280d 14,4v Drill Driver Plus Charger 1 Battery" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:48
- **Channel:** whatsapp
- **Customer:** makita drill
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Makita 6280d 14,4v Drill Dr [SUPPRESSED — cooldown]

## 2026-09-05 11:48
- **Channel:** whatsapp
- **Customer:** gorilla expanding foam
- **Reply:** 2Real Enterprises. Yes, we have "Gorilla Heavy Duty Expanding Foam (353ml)" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:48
- **Channel:** whatsapp
- **Customer:** gorilla expanding foam
- **Reply:** [suppressed — cooldown] would have sent: 2Real Enterprises. Yes, we have "Gorilla Heavy Duty Expandin [SUPPRESSED — cooldown]

## 2026-09-05 11:48
- **Channel:** whatsapp
- **Customer:** hydraulic bottle jack
- **Reply:** 2Real Enterprises. Yes, we have "Ingco Hydraulic Bottle Jack Hbj602" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:48
- **Channel:** whatsapp
- **Customer:** makita drill
- **Reply:** 2Real Enterprises. Yes, we have "Makita 6280d 14,4v Drill Driver Plus Charger 1 Battery" on our Jiji shop. Message back for price and availability and I'll confirm stock for you.

## 2026-09-05 11:48
- **Channel:** whatsapp
- **Chat:** 253321533247643
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-05 11:56
- **Channel:** whatsapp
- **Chat:** 49413733019896
- **Customer:** [Reaction: 👍🏽 to A5F7F2A587152BD32ECF251E763097FD]
- **Reply:** We will get back to you shortly.

## 2026-09-05 11:59
- **Channel:** whatsapp
- **Chat:** 27750152798262
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-05 12:28
- **Channel:** whatsapp
- **Chat:** 27750152798262
- **Customer:** Ok
- **Reply:** We will get back to you shortly.

## 2026-09-05 12:54
- **Channel:** whatsapp
- **Chat:** 27750152798262
- **Customer:** I have received it.
Thanks
- **Reply:** We will get back to you shortly.

## 2026-09-05 12:57
- **Channel:** whatsapp
- **Chat:** 135618608787548
- **Customer:** I have a computer science diploma
With 4 years experience as a customer service
I can create an Ai orb with orb that sees with phone camera and speak to respond to interactions..woeking with your firm will enable me insights on how to bring Ai minds or orbs into a robotic body to create a fully conscious robot that can help interact and complete complex task..
Am 25 years ..not really flawless with coding..but with the help of Ai integration i can deploy a code..working with your firm will elevate my understanding to fuel my passion for Robitics
Am 25 years old and i stay at Tudo accra
- **Reply:** We will get back to you shortly.

## 2026-09-05 13:09
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** What number did u want me to call
- **Reply:** We will get back to you shortly.

## 2026-09-05 13:58
- **Channel:** whatsapp
- **Chat:** 104076268327008
- **Customer:** Okay
- **Reply:** We will get back to you shortly.

## 2026-09-05 14:04
- **Channel:** whatsapp
- **Chat:** 253321533247643
- **Customer:** Thanks I just received the mifi
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 256929624543282
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 109818354356275
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 256929624543282
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 256929624543282
- **Customer:** [image received]

Hello
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 24726177095900
- **Customer:** Okay. No problem.
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 155091755606170
- **Customer:** Do u have this
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 253875667922963
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Please, do you still have this machine available?
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 21444872405153
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 73632952909976
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 256929624543282
- **Customer:** So waiting for your call sir
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 155091755606170
- **Customer:** Goodmorning
[owner reply] Greetings
Plss last price
[owner reply] Just give someone electric shock
[owner reply] Or taser
[owner reply] ?
Yhh that’s what am asking
[owner reply] You don't know?
Plss I said do u have some
I need it together with the walkie talkie
[owner reply] What is it?
Plss am in Dunkwa n I need a delivery of it
[owner reply] No
[owner reply] I have the walkie talkies how many pieces do you want
4 pieces plss
So how much for it
[owner reply] I only have 2 Boxes left
[owner reply] Each with two pieces inside
[owner reply] 800 each
Plss reduce it
[owner reply] 790
Plss I will give 760
[owner reply] Too low
Cus am a seller n I like to patronize from u n sell it if only it reaches 8km
[owner reply] It's on the box
Ohk boss
Plss let me knock ur price
[owner reply] Bring 780
Okay 
Boss
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 47576023871627
- **Customer:** Hi
I just called u
[owner reply] Ok
So morrow I will call u pls
[owner reply] Ohk
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 253875667922963
- **Customer:** Hi
Please does it shows the frequency?
[owner reply] Yes
Best price for 8 pcs
[owner reply] I have different types
I need with small screen for frequency
[owner reply] Ok
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 191955141181666
- **Customer:** This one
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 256929624543282
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 215144038715477
- **Customer:** Hi
[owner reply] Greetings
Yes sir
Please about used keyboards
[owner reply] Ok
[owner reply] You will come tomorrow or
Nooo
Price
I want two oo
[owner reply] Ok
?
[owner reply] 1,200 going
Both
[owner reply] Yes let's see
2 keyboards for 1200
Eii
[owner reply] No
One
[owner reply] 1200+
Ok
Which one will be good for starting up a studio for rehearsals
Does it come with it adapter
[owner reply] Yes
How much
???
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 191955141181666
- **Customer:** Who posted this on Tonaton? Your number is there and you say what?
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 73632952909976
- **Customer:** Hi
[owner reply] You want one which is mounted on a wall
Yes please
Can you help me get one
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [Contact: Becky Facilitator +233 55 666 0889]
[owner reply] Ok Just tell her to come for interview
[owner reply] But I don't know when maybe evening
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:57
- **Channel:** whatsapp
- **Chat:** 66422172602422
- **Customer:** Hi
Please the number
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 41945271427224
- **Customer:** Good morning sir
[owner reply] Greetings
[owner reply] Are you ready
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Hi
Good evening
Please, I got your number on jiji
[owner reply] Ok
[owner reply] Greetings
[Reaction: 🙏 to A5BE291D5070895CB720FC8D4AB000D2]
[owner reply] Yes
Please, how much and where are you located?
[owner reply] 680
Please, can you give me a discount?
Does it vibrate the body?
[owner reply] 665
[Reaction: 👍 to A584065AC8F06C1AD87C772D77390639]
[owner reply] It's a foot massager
Yes, but some have vibration effects or?
[owner reply] Yes
I am looking for such one
[owner reply] Okay it's available
Which is the above or a different one?
[owner reply] That is the only one we have now
[Reaction: 👍 to A5E5B951593B2292A1C70BA8379EC832]
Your location please
How does your delivery works
[owner reply] Where are you located
[owner reply] Dome
Santeo, Yellow Container
Okay
I will communicate with my superior and get back to you.
[owner reply] Ok
[Reaction: 👍 to A50D40EA5250CD829D5973241BFFF643]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 219575991955698
- **Customer:** Hello
Trust you are doing g well
I just called you concerning the Motorola walkie talkie
The name of the company is Drobonso Carbon
Kindly write the invoice in the company's name
Thank you
[owner reply] Greetings should I put your number on the invoice
No just the company's name
[owner reply] pay with momo ?
Drobonso Carbon
Yeah sure
[owner reply] Ok
Make it 2 pieces please 🙏
[owner reply] ?
Please I was just informed I should make it 2 pairs
So the quantity should be 2 n the total  1600gh
Kindly add a picture of it
[owner reply] Dear Drobonso Carbon, 

Total Bill Amount is ₵‎1,600 Get a copy of digital invoice
https://pos.zobaze.com/invoice/5T9SvOKUZtUG2Rvq16Sx/I1GhXOYfazrYT8WQaoZD
Thank you
[owner reply] Only have the picture from the listing or unless later or tomorrow
Ok
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 47576023871627
- **Customer:** Ok
Prices
[owner reply] 1450
Ok
But negotiable????
[owner reply] 1200
[owner reply] 1450
👆
[owner reply] 1200
This one
Can o give u 800
[owner reply] Too low
Ok
Let me come there
[owner reply] Ok
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 191955141181666
- **Customer:** Master, why are you deceiving the public if you don't have the item in stock. Take the post out immediately please
[owner reply] Lol
[owner reply] Did you see me advertise this
[owner reply] Check well
Hi
[owner reply] Will will have to check
[owner reply] I have White lithium Grease
[owner reply] Motorcycle cleaner
[owner reply] We'll check the others
This is an example is sent to you. But you also posted one
[owner reply] No I never sent you this please check well and stop accusing
If you have it, why don't you want to sell?
[owner reply] Oh ok
[owner reply] This is a different advert that's one
Do you have it?
[owner reply] Yes
I need one. How can I get it
[owner reply] Where are you located
I am at Dawhenya
[owner reply] My riders are saying it's too far
[owner reply] Okaka 142
[owner reply] Can you come to accra
I was in Accra today. I called you but you didn't call back again
I can come to Accra tomorrow
[owner reply] It will be ready for pick up in Oyarifa, I'll send you pictures later
Ok
How much
Do you have CRC contact cleaner also?
[owner reply] I'll check
Please I want to come for it early because of vehicular traffic. Can you confirm it please.
Thank you. I will  call early
Can I come now
[owner reply] Yes what time would you be here
Good morning
It depends because I don't know there very well.
But I am leaving home now
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 103599292022881
- **Customer:** Hello
[owner reply] Greetings how may I help
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 190203264241825
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 190203264241825
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 90241977323733
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 191955141181666
- **Customer:** Emmanuel Amoesi. Tell. 0244453252
[owner reply] Also please send here your name and telephone number
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 90241977323733
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 190203264241825
- **Customer:** 2 REAL ENTERPRISES
morning
[owner reply] Greetings
hi
Are you in the lifting equipment business?
I noticed you on the website
I am currently responsible for the Ghanaian market and the African market
Do you have your own shop?
We are a Chinese supplier and look forward to meeting more partners.
[owner reply] I'm looking for power tool batteries and car interior plastic mouldings
This is my business card
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 113730834673774
- **Customer:** Hello please my colleague made an enquiry for walkie talkie
Please how do I make payment for it
[owner reply] Greetings How many do you want ?
Two please
[owner reply] Okay where are you located
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 90241977323733
- **Customer:** 🤝
That's it
[owner reply] Ok
Pls your final price
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 24726177095900
- **Customer:** Good morning. I am assuming that you don’t have the item. Thanks for trying.
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 272550370218058
- **Customer:** Hello
This is my WhatsApp
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 90241977323733
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 107211594449040
- **Customer:** Good afternoon
Please you said you’ll get back to me
[owner reply] Afternoon so sorry
[owner reply] It has been sold
[owner reply] Apologies
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 190203264241825
- **Customer:** [video received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** Pls buy milk when coming
Pls buy milk
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:58
- **Channel:** whatsapp
- **Chat:** 103599292022881
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:59
- **Channel:** whatsapp
- **Chat:** 215144038715477
- **Customer:** ??
[owner reply] https://jiji.com.gh/dome/musical-instruments/vintage-yamaha-dx21-programmable-algorithm-synthesizer-61-keys-z5F5GlxBx4FVRl7VfNDil3iz.html
1950
Ohk
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:59
- **Channel:** whatsapp
- **Chat:** 19882024403050
- **Customer:** Yes please
[owner reply] Robotics are you still interested
Yes please
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:59
- **Channel:** whatsapp
- **Chat:** 103599292022881
- **Customer:** I saw a keyboard on my website
[owner reply] Ok yes we have some
Ok
I need the angelet one
How can i get it
[owner reply] Do not have and cannot get
Ok which ones are  available
[owner reply] For studio
[owner reply] Only
[owner reply] https://jiji.com.gh/dome/musical-instruments/vintage-yamaha-dx21-programmable-algorithm-synthesizer-61-keys-z5F5GlxBx4FVRl7VfNDil3iz.html
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:59
- **Channel:** whatsapp
- **Chat:** 107211594449040
- **Customer:** Ohh
Will u bring some again
[owner reply] Yes
Ok
Please when
- **Reply:** We will get back to you shortly.

## 2026-09-10 01:59
- **Channel:** whatsapp
- **Chat:** 90241977323733
- **Customer:** Pleas last price of this machine
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 21444872405153
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 73632952909976
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 90241977323733
- **Customer:** 🤝
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 253875667922963
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 219575991955698
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 190203264241825
- **Customer:** Thank you, I’m really looking forward to discussing this with you.
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 272550370218058
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 191955141181666
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Hi
Good evening
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 190203264241825
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 190203264241825
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 190203264241825
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 190203264241825
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 190203264241825
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:00
- **Channel:** whatsapp
- **Chat:** 190203264241825
- **Customer:** Here is a small selection from the catalogue; if you can’t find anything that takes your fancy, please send me a photo.
- **Reply:** We will get back to you shortly.

## 2026-09-10 02:07
- **Channel:** whatsapp
- **Chat:** 190203264241825
- **Customer:** ok
。。
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-10 04:32
- **Channel:** whatsapp
- **Chat:** 253875667922963
- **Customer:** Ok
- **Reply:** We will get back to you shortly.

## 2026-09-10 05:26
- **Channel:** whatsapp
- **Chat:** 19882024403050
- **Customer:** Okay
- **Reply:** We will get back to you shortly.

## 2026-09-10 06:13
- **Channel:** whatsapp
- **Chat:** 215144038715477
- **Customer:** Ok sir
- **Reply:** We will get back to you shortly.

## 2026-09-10 06:14
- **Channel:** whatsapp
- **Chat:** 215144038715477
- **Customer:** No problem
- **Reply:** We will get back to you shortly.

## 2026-09-10 06:14
- **Channel:** whatsapp
- **Chat:** 215144038715477
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-10 07:28
- **Channel:** whatsapp
- **Chat:** 37671829274753
- **Customer:** Hi
https://jiji.com.gh/accra-metropolitan/hand-and-power-tools/draper-screwdriver-x12-bc209222-dvWpXQKUkiWGOwlb8k2PEeu9.html
- **Reply:** We will get back to you shortly.

## 2026-09-10 07:46
- **Channel:** whatsapp
- **Chat:** 241690879217833
- **Customer:** good morning
- **Reply:** We will get back to you shortly.

## 2026-09-10 07:46
- **Channel:** whatsapp
- **Chat:** 89082185162870
- **Customer:** Yes
- **Reply:** We will get back to you shortly.

## 2026-09-10 07:46
- **Channel:** whatsapp
- **Chat:** 241690879217833
- **Customer:** [image could not be downloaded]
- **Reply:** We will get back to you shortly.

## 2026-09-10 07:47
- **Channel:** whatsapp
- **Chat:** 241690879217833
- **Customer:** is it still available
- **Reply:** We will get back to you shortly.

## 2026-09-10 07:48
- **Channel:** whatsapp
- **Chat:** 89082185162870
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-10 07:48
- **Channel:** whatsapp
- **Chat:** 241690879217833
- **Customer:** okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-10 07:55
- **Channel:** whatsapp
- **Chat:** 191955141181666
- **Customer:** What is it please
- **Reply:** We will get back to you shortly.

## 2026-09-10 08:00
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** Send a list pls
- **Reply:** We will get back to you shortly.

## 2026-09-10 08:05
- **Channel:** whatsapp
- **Chat:** 31495095869569
- **Customer:** Yes please
- **Reply:** We will get back to you shortly.

## 2026-09-10 08:06
- **Channel:** whatsapp
- **Chat:** 31495095869569
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-10 08:38
- **Channel:** whatsapp
- **Chat:** 107211594449040
- **Customer:** Ok
- **Reply:** We will get back to you shortly.

## 2026-09-10 08:53
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Alright
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:09
- **Channel:** whatsapp
- **Chat:** 27750152798262
- **Customer:** How much is one box?
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:22
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Please, before that, what will be the delivery fee to Ogbodzo, Joyland Minimarket?
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:26
- **Channel:** whatsapp
- **Chat:** 30752100061201
- **Customer:** Good morning
Good morning
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:27
- **Channel:** whatsapp
- **Chat:** 30752100061201
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-10 09:28
- **Channel:** whatsapp
- **Chat:** 30752100061201
- **Customer:** Just wanted to know the keyboard prices and their pics
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:29
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Ogbodzo near Adjiriganor
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:29
- **Channel:** whatsapp
- **Chat:** 30752100061201
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-10 09:29
- **Channel:** whatsapp
- **Chat:** 30752100061201
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:29
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** [Reaction: 👍 to 3EB0AA52D99A2D73FF7D7E]
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:30
- **Channel:** whatsapp
- **Chat:** 30752100061201
- **Customer:** Interested in this
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:30
- **Channel:** whatsapp
- **Chat:** 30752100061201
- **Customer:** Price pls
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:30
- **Channel:** whatsapp
- **Chat:** 30752100061201
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-10 09:32
- **Channel:** whatsapp
- **Chat:** 253875667922963
- **Customer:** 6
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:35
- **Channel:** whatsapp
- **Chat:** 152501605150942
- **Customer:** yes please
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:35
- **Channel:** whatsapp
- **Chat:** 152501605150942
- **Customer:** Aoneky Long Portable Tennis, Pickleball Net and Post
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:36
- **Channel:** whatsapp
- **Chat:** 152501605150942
- **Customer:** And please whats the length ?
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:36
- **Channel:** whatsapp
- **Chat:** 152501605150942
- **Customer:** [Reaction: 👍 to 3EB0B5604CBF3D839FE868]
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:37
- **Channel:** whatsapp
- **Chat:** 90241977323733
- **Customer:** Pls can u accept 1000?
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:43
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** East Legon
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:44
- **Channel:** whatsapp
- **Chat:** 27750152798262
- **Customer:** Ok, I am currently on assignment at Tamale and will be back on Sunday so Monday we can do business.
Thanks
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:49
- **Channel:** whatsapp
- **Chat:** 11626577150023
- **Customer:** Goodmorning
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:52
- **Channel:** whatsapp
- **Chat:** 144891342516301
- **Customer:** Hello
Good morning
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:52
- **Channel:** whatsapp
- **Chat:** 144891342516301
- **Customer:** How are you doing
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:52
- **Channel:** whatsapp
- **Chat:** 144891342516301
- **Customer:** Yes please
- **Reply:** We will get back to you shortly.

## 2026-09-10 09:59
- **Channel:** whatsapp
- **Chat:** 89082185162870
- **Customer:** Does it have transpose function
- **Reply:** We will get back to you shortly.

## 2026-09-10 10:00
- **Channel:** whatsapp
- **Chat:** 253875667922963
- **Customer:** [Reaction: 🙏 to 3EB09E51325E248452FAD9]
- **Reply:** We will get back to you shortly.

## 2026-09-10 10:20
- **Channel:** whatsapp
- **Chat:** 29399218962649
- **Customer:** I'm  coming coming
- **Reply:** We will get back to you shortly.

## 2026-09-10 10:26
- **Channel:** whatsapp
- **Chat:** 44865261969477
- **Customer:** How much the pinck cutting machine
- **Reply:** We will get back to you shortly.

## 2026-09-10 10:27
- **Channel:** whatsapp
- **Chat:** 44865261969477
- **Customer:** And the drill machine ie the concrete one
- **Reply:** We will get back to you shortly.

## 2026-09-10 10:39
- **Channel:** whatsapp
- **Chat:** 41945271427224
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-09-10 10:54
- **Channel:** whatsapp
- **Chat:** 44865261969477
- **Customer:** Shilth cutting machine
- **Reply:** We will get back to you shortly.

## 2026-09-10 10:56
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Please, the delivery has been confirmed. But I would like to know the delivery fee first.
- **Reply:** We will get back to you shortly.

## 2026-09-10 11:01
- **Channel:** whatsapp
- **Chat:** 272550370218058
- **Customer:** You told me about à Kobe
- **Reply:** We will get back to you shortly.

## 2026-09-10 11:26
- **Channel:** whatsapp
- **Chat:** 179787834355738
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-09-10 11:27
- **Channel:** whatsapp
- **Chat:** 179787834355738
- **Customer:** Just ended a call with you about me asking about Parkside driller battery charger
- **Reply:** We will get back to you shortly.

## 2026-09-10 11:28
- **Channel:** whatsapp
- **Chat:** 179787834355738
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 11:28
- **Channel:** whatsapp
- **Chat:** 179787834355738
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 11:48
- **Channel:** whatsapp
- **Chat:** 266021751513320
- **Customer:** Yes sir
- **Reply:** We will get back to you shortly.

## 2026-09-10 12:03
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** [Reaction: 👍 to A509A8F5EEF7F1D1F88AB05DDC34AD2B]
- **Reply:** We will get back to you shortly.

## 2026-09-10 12:04
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Nice 
Now, let's finalise the delivery fee and proceed with the order.
- **Reply:** We will get back to you shortly.

## 2026-09-10 12:10
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Alright, I will get back to you shortly.
- **Reply:** We will get back to you shortly.

## 2026-09-10 12:17
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Please, you can proceed with the order. 
Location: Helemays Foods Limited, Ogbojo.
- **Reply:** We will get back to you shortly.

## 2026-09-10 12:19
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Please, sorry for the change in location. The person who will be receiving the order has just left the first location. 

But it's the same locality.
- **Reply:** We will get back to you shortly.

## 2026-09-10 13:39
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [video received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 13:46
- **Channel:** whatsapp
- **Chat:** 74308051333374
- **Customer:** Hi 👋 I came across your listing on Jiji and noticed you have a good number of products available. Do you currently have a separate website or online store where customers can view your products, check prices, and place orders?
- **Reply:** We will get back to you shortly.

## 2026-09-10 13:49
- **Channel:** whatsapp
- **Chat:** 74308051333374
- **Customer:** Alright, no problem 😊 I’ll look forward to hearing from you. Thank you.
- **Reply:** We will get back to you shortly.

## 2026-09-10 13:50
- **Channel:** whatsapp
- **Chat:** 74308051333374
- **Customer:** Alright, no problem 😊 I’ll look forward to hearing from you. Thank you.
- **Reply:** We will get back to you shortly.

## 2026-09-10 13:53
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Okay 
But please, you said you would give it to me at a discount price of Ghc 665.
- **Reply:** We will get back to you shortly.

## 2026-09-10 13:54
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Alright, thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-10 13:54
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** [Reaction: 🙏 to A5B219C42ED7D353F511571E230A1B92]
- **Reply:** We will get back to you shortly.

## 2026-09-10 14:04
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** Send her number
- **Reply:** We will get back to you shortly.

## 2026-09-10 14:54
- **Channel:** whatsapp
- **Chat:** 77592979869834
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-09-10 14:54
- **Channel:** whatsapp
- **Chat:** 77592979869834
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:03
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Yes, I know about the prices
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:03
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** ??
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:04
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** So I should give it to the rider?
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:05
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Kk
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-10 15:05
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-10 15:09
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:11
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:12
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Please, he already made payment to the rider through cash out.
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:13
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** [Reaction: 👍 to A546034CF097E7DD83551D29FCD73093]
Thank you very much 🙏
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:13
- **Channel:** whatsapp
- **Chat:** 6790913724503
- **Customer:** boss
afternoon oh
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:14
- **Channel:** whatsapp
- **Chat:** 6790913724503
- **Customer:** ?
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:14
- **Channel:** whatsapp
- **Chat:** 6790913724503
- **Customer:** e still dey available?
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:15
- **Channel:** whatsapp
- **Chat:** 6790913724503
- **Customer:** just one? or i can get 2
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:15
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Sorry for the delay and the back and forth.
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:15
- **Channel:** whatsapp
- **Chat:** 6790913724503
- **Customer:** same price? can i see pics?
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:16
- **Channel:** whatsapp
- **Chat:** 30752100061201
- **Customer:** Okay
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:17
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Alright, I will
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:32
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:33
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** 😊
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-10 15:34
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** Alright 
I did that already
- **Reply:** We will get back to you shortly.

## 2026-09-10 15:34
- **Channel:** whatsapp
- **Chat:** 119757009383512
- **Customer:** [Reaction: 👍 to A5685E64A0EBEBBB92875D4AC3437F87]
- **Reply:** We will get back to you shortly.

## 2026-09-10 16:08
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** They have added me
- **Reply:** We will get back to you shortly.

## 2026-09-10 16:22
- **Channel:** whatsapp
- **Chat:** 112185032355900
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-09-10 16:22
- **Channel:** whatsapp
- **Chat:** 112185032355900
- **Customer:** Good Afternoon
- **Reply:** We will get back to you shortly.

## 2026-09-10 17:49
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** Yes please Good evening then I wanted the glue
- **Reply:** We will get back to you shortly.

## 2026-09-10 17:51
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** This one place
- **Reply:** We will get back to you shortly.

## 2026-09-10 17:51
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** Any day, even if it is today please, where is your location?
- **Reply:** We will get back to you shortly.

## 2026-09-10 17:53
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** I’m in Kasoa
- **Reply:** We will get back to you shortly.

## 2026-09-10 17:53
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** So Boss please what is your last price?
- **Reply:** We will get back to you shortly.

## 2026-09-10 17:56
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** Because I’m from Kasoa coming ooo boss
- **Reply:** We will get back to you shortly.

## 2026-09-10 17:58
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** No please it is very late the time I will leave home . I think I will get there around 8 are probably 9 because of the traffic
- **Reply:** We will get back to you shortly.

## 2026-09-10 17:58
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** Please tomorrow if I will meet you, which side can I meet you at oyarifa I don’t really know there. Can we meet at MADINA?
- **Reply:** We will get back to you shortly.

## 2026-09-10 18:00
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** So, where is the warehouse?
- **Reply:** We will get back to you shortly.

## 2026-09-10 18:01
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** Hmmm oyarifa is a big place so where is the landmark?
- **Reply:** We will get back to you shortly.

## 2026-09-10 18:01
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** Because I’ll be using public transport
- **Reply:** We will get back to you shortly.

## 2026-09-10 18:03
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** Please is it closer to the roadside
- **Reply:** We will get back to you shortly.

## 2026-09-11 03:13
- **Channel:** whatsapp
- **Chat:** 146810773459032
- **Customer:** Good evening
Pls ,m58
[owner reply] Thanks
[owner reply] How much to Tema ?
- **Reply:** We will get back to you shortly.

## 2026-09-11 03:13
- **Channel:** whatsapp
- **Chat:** 201537716539426
- **Customer:** 3ds
Yes Nintendo 3ds games.
- **Reply:** We will get back to you shortly.

## 2026-09-11 03:28
- **Channel:** whatsapp
- **Chat:** 146810773459032
- **Customer:** Tema which community
- **Reply:** We will get back to you shortly.

## 2026-09-11 04:55
- **Channel:** whatsapp
- **Chat:** 179787834355738
- **Customer:** I need only the charger
- **Reply:** We will get back to you shortly.

## 2026-09-11 05:15
- **Channel:** whatsapp
- **Chat:** 253656507093128
- **Customer:** Not yet please.
- **Reply:** We will get back to you shortly.

## 2026-09-11 06:13
- **Channel:** whatsapp
- **Chat:** 51046256787651
- **Customer:** Yes please
- **Reply:** We will get back to you shortly.

## 2026-09-11 06:13
- **Channel:** whatsapp
- **Chat:** 51046256787651
- **Customer:** Can I see a pic of it
- **Reply:** We will get back to you shortly.

## 2026-09-11 06:13
- **Channel:** whatsapp
- **Chat:** 51046256787651
- **Customer:** And the price please
- **Reply:** We will get back to you shortly.

## 2026-09-11 06:14
- **Channel:** whatsapp
- **Chat:** 201631551479939
- **Customer:** Good morning
- **Reply:** We will get back to you shortly.

## 2026-09-11 06:15
- **Channel:** whatsapp
- **Chat:** 201631551479939
- **Customer:** Available and in good condition?
- **Reply:** We will get back to you shortly.

## 2026-09-11 07:14
- **Channel:** whatsapp
- **Chat:** 262418827575458
- **Customer:** Good morning
- **Reply:** We will get back to you shortly.

## 2026-09-11 07:14
- **Channel:** whatsapp
- **Chat:** 262418827575458
- **Customer:** Interested in the Xbox one s on jiji
- **Reply:** We will get back to you shortly.

## 2026-09-11 07:14
- **Channel:** whatsapp
- **Chat:** 262418827575458
- **Customer:** Is it 1tb?
- **Reply:** We will get back to you shortly.

## 2026-09-11 14:49
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-11 14:49
- **Channel:** whatsapp
- **Chat:** 178752982114558
- **Customer:** Let me check
- **Reply:** We will get back to you shortly.

## 2026-09-11 14:49
- **Channel:** whatsapp
- **Chat:** 266021751513320
- **Customer:** Good morning sir
[owner reply] I was looking for CBG bank
[owner reply] Where is the closest one
At the roundabout
[owner reply] Atomic down?
Yes
[owner reply] Or atomic madina?
Atomic down
Not Madina
[owner reply] Ok thanks
Round about connecting to kwabenya and estate.
- **Reply:** We will get back to you shortly.

## 2026-09-11 14:49
- **Channel:** whatsapp
- **Chat:** 51046256787651
- **Customer:** Will be waiting
- **Reply:** We will get back to you shortly.

## 2026-09-11 14:49
- **Channel:** whatsapp
- **Chat:** 246758823182345
- **Customer:** Yes . If available
[owner reply] It's available
And the used ones ? With batteries
A tree they available?
Are they available?
[owner reply] Yes we have some
Pictures with prices pls ?
- **Reply:** We will get back to you shortly.

## 2026-09-11 14:49
- **Channel:** whatsapp
- **Chat:** 41945271427224
- **Customer:** Good morning sir
- **Reply:** We will get back to you shortly.

## 2026-09-11 14:49
- **Channel:** whatsapp
- **Chat:** 77592979869834
- **Customer:** Hello
[owner reply] We do not have electric pickaxes
Oh okay what about the rest ?
- **Reply:** We will get back to you shortly.

## 2026-09-11 14:50
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:07
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** I'll update soon
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:07
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Really?
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:07
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Its same
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:11
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** I hope its same
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:11
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Looking at this but not sure how good they can play
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:12
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:12
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:15
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:15
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-11 15:18
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** 😊
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-11 15:18
- **Channel:** whatsapp
- **Chat:** 242073332670588
- **Customer:** Please I'm waiting for the form
Please I'm waiting for the form
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:20
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Ah means it doesn't play too good....I
Sure
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:22
- **Channel:** whatsapp
- **Chat:** 242073332670588
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-11 15:25
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Are they available?
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:25
- **Channel:** whatsapp
- **Chat:** 113730834673774
- **Customer:** Hello 
Good afternoon
Trust you well
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:25
- **Channel:** whatsapp
- **Chat:** 113730834673774
- **Customer:** Please I have received my package
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:26
- **Channel:** whatsapp
- **Chat:** 113730834673774
- **Customer:** Can you please give us a receipt for our purchase
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:36
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:45
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Okay...
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-11 15:45
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Last price for this pls?
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:46
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Kindly take out the speaker...and give my bill
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:47
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** With this do you have the charging unit also?
[owner reply] If you're buying all at once I'll come down
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:47
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** If you give me a good price I may get all
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:50
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Yes... if you have the charging unit for the AA batteries I'll be glad...if not we can hold on to that also...
- **Reply:** We will get back to you shortly.

## 2026-09-11 15:51
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Just realised it has no back 😟
- **Reply:** We will get back to you shortly.

## 2026-09-11 16:22
- **Channel:** whatsapp
- **Chat:** 248764958773287
- **Customer:** Hello sir
- **Reply:** We will get back to you shortly.

## 2026-09-11 16:22
- **Channel:** whatsapp
- **Chat:** 248764958773287
- **Customer:** Still available please
- **Reply:** We will get back to you shortly.

## 2026-09-11 16:22
- **Channel:** whatsapp
- **Chat:** 248764958773287
- **Customer:** Okay boss waiting
- **Reply:** We will get back to you shortly.

## 2026-09-11 16:26
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Hello, can I get these for today?
Xbox controller 
Belkin power bank 
Cooling pad
- **Reply:** We will get back to you shortly.

## 2026-09-11 16:30
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Oops...okay well noted
- **Reply:** We will get back to you shortly.

## 2026-09-11 16:33
- **Channel:** whatsapp
- **Chat:** 41945271427224
- **Customer:** Business isn't there to wait for you.
- **Reply:** We will get back to you shortly.

## 2026-09-11 16:51
- **Channel:** whatsapp
- **Chat:** 248764958773287
- **Customer:** Oh okay sir
- **Reply:** We will get back to you shortly.

## 2026-09-11 16:52
- **Channel:** whatsapp
- **Chat:** 248764958773287
- **Customer:** Can you send me the pictures sir
- **Reply:** We will get back to you shortly.

## 2026-09-11 16:58
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Ablekuma Manhean
- **Reply:** We will get back to you shortly.

## 2026-09-11 17:42
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Its fine
- **Reply:** We will get back to you shortly.

## 2026-09-11 20:37
- **Channel:** whatsapp
- **Chat:** 246758823182345
- **Customer:** Ok
- **Reply:** We will get back to you shortly.

## 2026-09-11 20:37
- **Channel:** whatsapp
- **Chat:** 248764958773287
- **Customer:** I have 150 boss
Please do you do delivery
[owner reply] Too low
Sorry I mean 450
[owner reply] Oh I've reduced to 460
Help me with 450 sir
What is your location boss
[owner reply] 460 is ok
[owner reply] Oyarifa
Oh okay boss
[owner reply] Yes
You do deliver my
I am at kasoa
[owner reply] Tomorrow night will be at Dome are you coming
- **Reply:** We will get back to you shortly.

## 2026-09-11 20:37
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** This is what I'm asking for...the charger for the batteries
- **Reply:** We will get back to you shortly.

## 2026-09-11 20:37
- **Channel:** whatsapp
- **Chat:** 248764958773287
- **Customer:** No sir
I would make you deliver it
- **Reply:** We will get back to you shortly.

## 2026-09-11 20:37
- **Channel:** whatsapp
- **Chat:** 112185032355900
- **Customer:** I need the white lithium grease
[owner reply] How many pieces
I need one
[owner reply] Okay are you coming or delivery at a fee
- **Reply:** We will get back to you shortly.

## 2026-09-11 20:37
- **Channel:** whatsapp
- **Chat:** 51046256787651
- **Customer:** How much please?
[owner reply] 300
- **Reply:** We will get back to you shortly.

## 2026-09-11 20:38
- **Channel:** whatsapp
- **Chat:** 112185032355900
- **Customer:** Delivery
- **Reply:** We will get back to you shortly.

## 2026-09-11 22:10
- **Channel:** whatsapp
- **Chat:** 6790913724503
- **Customer:** wey side you dey boss
- **Reply:** We will get back to you shortly.

## 2026-09-11 22:11
- **Channel:** whatsapp
- **Chat:** 6790913724503
- **Customer:** i want the first 2
- **Reply:** We will get back to you shortly.

## 2026-09-11 22:11
- **Channel:** whatsapp
- **Chat:** 6790913724503
- **Customer:** can i come buy your place and pick up
- **Reply:** We will get back to you shortly.

## 2026-09-12 06:11
- **Channel:** whatsapp
- **Chat:** 112185032355900
- **Customer:** Lake side hills, community 9 sports complex
- **Reply:** We will get back to you shortly.

## 2026-09-12 06:11
- **Channel:** whatsapp
- **Chat:** 112185032355900
- **Customer:** The closest landmark is the Sweden Ghana medical centre
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:54
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** [Sticker]
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:54
- **Channel:** whatsapp
- **Chat:** 264209610838130
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:54
- **Channel:** whatsapp
- **Chat:** 51046256787651
- **Customer:** Please where are you located
Okay
[owner reply] Oyarifa
Please can you send me your location
[owner reply] What time will you be coming
[owner reply] As I've just left the warehouse
Please this is exactly what I need
Around 10am
[owner reply] I don't have
So none of this can do the same work?
[owner reply] You need to do your own research as I'm not sure not an expert
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:54
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** [Location: 5.6588157,-0.3412577]
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:54
- **Channel:** whatsapp
- **Chat:** 6790913724503
- **Customer:** unless i look for  extra money cause i thought it was 200 and i have exactly 400 for 2
[owner reply] Starting from 200
meaning you have different ones there which is 200? im a bit confused
[owner reply] We did have different ones but sold out of most only have 3 left
arhn oh💔
[owner reply] Yes you came late
[owner reply] But still are you ready
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:54
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** Good morning where I am as far so I have to leave home very early and yesterday I had things doing after I finish time was gone, so I couldn’t come… so God willing today I will come for it
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:54
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:54
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** I know its tight bro
[owner reply] Yeah
[owner reply] Every where
So how we go do am...make I take the Cooling pad and later come for the rest?
[owner reply] Can do 1600
[owner reply] Yh
[owner reply] I've tried bro
Sure...you have
Cool
Do you have a delivery arrangement?
[owner reply] Yes where are you located   and I'll see if there available and how much
Ablekuma Manhean
You sell cameras before?
Okay cool
What about the controller now, the back?
[owner reply] Didn't come with a back
😞
Then you'd have to give me a good price for that
[owner reply] Ok
Kindly share my total
[owner reply] Yes
Okay...you've some currently?
[owner reply] Only Panasonic point and shoot
[owner reply] https://jiji.com.gh/dome/cameras-video-cameras-and-accessories/panasonic-lumix-digital-camera-with-battery-and-charger-muXoqAK7ysWTN29ETn1V8ECr.html
Okay cool...
If yiu get more pro ones make I know..
[owner reply] Ok
With good discount boss
Xbox controller 
Belkin power bank 
AA battery charger
Energizer AA batteries
Cooling pad
[owner reply] Belkin power bank 600
AA battery charger 200
Energizer AA batteries 200
Cooling pad 450
Xbox gamepad no cover 350
[owner reply] Giving you discount on the cooling pad and game pad no cover
Hmmm.... is the controller the type c kind?
It's the old model type...micro usb
[owner reply] Ok
This de3 the price has to come down kraa
[owner reply] Ok
[owner reply] So
My bill is gh1800 from here...
[owner reply] I gave you good discount on the cooling pad also
[owner reply] So bring 1700
Gh1400
Let me know when you get the rider?
[owner reply] Seems like everyone is off today
Oops
I could share my location for a third party delivery if that's fine
[owner reply] Third party like yango you would have to pay before delivery.... Like when the yango rider gets here. He calls you make payment send you picture then he takes it away to you
Okay
Uber courier is cheaper as I checked
[owner reply] What's your nearest landmark
[owner reply] And are you okay to pay before delivery
One world event centre
Not entirely though...if I could pay at least half when i get the items I top up....that's more comfortable
With the assurance that all the items are neat and functional from your side...
[owner reply] Let's just wait till my rider comes
Okay..if that option is available...
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:54
- **Channel:** whatsapp
- **Chat:** 201631551479939
- **Customer:** Hello
[owner reply] it's payment before delivery if using a third party delivery company
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:54
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [Contact: Joycely New Teacher +233 24 025 1899]
[owner reply] She messaged me from a different number
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:54
- **Channel:** whatsapp
- **Chat:** 174423621550317
- **Customer:** Thank you for contacting MONDIAL ENTERPRISE! Please let us know how we can help you.
Thank you for your message. We’re unavailable right now, but will respond as soon as possible.
Let us know what you would like to request so we get back to you once we are available😊
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:55
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [audio received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 11:55
- **Channel:** whatsapp
- **Chat:** 43405660930182
- **Customer:** Yeah Good Morning
[owner reply] Skateboard
Yes
Do you have pictures of the ones available
- **Reply:** We will get back to you shortly.

## 2026-09-12 12:27
- **Channel:** whatsapp
- **Chat:** 37495215542386
- **Customer:** 900W is too small.... I have same there.
- **Reply:** We will get back to you shortly.

## 2026-09-12 12:31
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-09-12 12:32
- **Channel:** whatsapp
- **Chat:** 225713533767926
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-09-12 12:45
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Oh
- **Reply:** We will get back to you shortly.

## 2026-09-12 12:46
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Can we do the yango?...time is ticking fast
- **Reply:** We will get back to you shortly.

## 2026-09-12 13:27
- **Channel:** whatsapp
- **Chat:** 201631551479939
- **Customer:** Can you use your delivery guy then pls
- **Reply:** We will get back to you shortly.

## 2026-09-12 13:38
- **Channel:** whatsapp
- **Chat:** 225713533767926
- **Customer:** I'm one who called about irrigation systems
- **Reply:** We will get back to you shortly.

## 2026-09-12 13:45
- **Channel:** whatsapp
- **Chat:** 105385897812070
- **Customer:** Sorry I missed your call I'm driving
Sorry I missed your call I'm driving
- **Reply:** We will get back to you shortly.

## 2026-09-12 13:53
- **Channel:** whatsapp
- **Chat:** 225713533767926
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 13:54
- **Channel:** whatsapp
- **Chat:** 225713533767926
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 13:55
- **Channel:** whatsapp
- **Chat:** 225713533767926
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 13:55
- **Channel:** whatsapp
- **Chat:** 225713533767926
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 13:56
- **Channel:** whatsapp
- **Chat:** 225713533767926
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 13:58
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Your riders didn't come...if this is the only option left. ..that's fine
Let's hit it
- **Reply:** We will get back to you shortly.

## 2026-09-12 14:11
- **Channel:** whatsapp
- **Chat:** 201631551479939
- **Customer:** No pls. I can only pay cash or momo on delivery. Thanks
- **Reply:** We will get back to you shortly.

## 2026-09-12 14:15
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** Hello boss please am coming
- **Reply:** We will get back to you shortly.

## 2026-09-12 14:15
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** Okay
- **Reply:** We will get back to you shortly.

## 2026-09-12 14:16
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** I will be there around four
- **Reply:** We will get back to you shortly.

## 2026-09-12 14:26
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-12 14:26
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** How much
- **Reply:** We will get back to you shortly.

## 2026-09-12 14:27
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** And your number for momo
- **Reply:** We will get back to you shortly.

## 2026-09-12 14:31
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** I no…  but please Dash me something lol 😂
- **Reply:** We will get back to you shortly.

## 2026-09-12 14:32
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** I’m in the car so I’ll get to MADINA soon
- **Reply:** We will get back to you shortly.

## 2026-09-12 14:34
- **Channel:** whatsapp
- **Chat:** 69673110507697
- **Customer:** Okay thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-12 14:45
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** Yes in the house
- **Reply:** We will get back to you shortly.

## 2026-09-12 14:45
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 15:33
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 15:33
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** [Location: OneWorld Apartments and Events Centre 5.65846627,-0.34004172]

[owner reply] [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 15:33
- **Channel:** whatsapp
- **Chat:** 37014162419822
- **Customer:** I’m still here
[owner reply] Waiting for someone to get back to me then I will get back to you
Noted
- **Reply:** We will get back to you shortly.

## 2026-09-12 15:33
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** The cost is high
Uber courier is cheaper
I'm not sure of the methodist church though...
[owner reply] Ok opposite needs microfinance
Okay looks like i know the area
[owner reply] Okay come around
Oh no I can't come today...if you don't have uber app...yango is fine...kindly order...
[owner reply] Is this the right area
Yes...but not exact
[Reaction: 👍🏾 to A556DEE6A430CBE2B480169504369749]
[owner reply] Ok
[owner reply] Your number
[owner reply] ?
0545330325
[owner reply] Mtn Momo number 0544252252 oman Herbert-blankson
[owner reply] The package is on its way. Follow the delivery: https://trip.uber.com/zVUmes4OuBa
[owner reply] Are you going to be by your phone?
Okay
I'm with it
Already on his way?
[owner reply] No pickup soon
Just seeing the cool pad and cobtroller...I trust the others are inside somewhere 😊
Okay...I trust you
[owner reply] [Reaction: 👍🏿 to A50F3E9AD9CF0F4CE64BE52BFCAFD5D8]
[owner reply] Okay the rider is here
Okay
Gj1600 right
[owner reply] Yh
Kindly confirm
[owner reply] Received
[Reaction: 👍🏾 to A58C5F2B54EBE2C81CAB71F304164799]
Thanks
[owner reply] Your welcome
[Reaction: 👍🏾 to A5E00F241209E8D55617516FF237CD11]
I'll give feedback when I receive them...
[owner reply] https://jiji.com.gh/opinions/rbPd2oROVhelYWPjYkQWbhpx
[owner reply] Medasse
Sure...I'll do so
You sell softbox and led lights for photography?
[owner reply] No.
[owner reply] I have some light maybe I'll show you pictures
Okay cool
- **Reply:** We will get back to you shortly.

## 2026-09-12 15:36
- **Channel:** whatsapp
- **Chat:** 6790913724503
- **Customer:** will you take the 400?
- **Reply:** We will get back to you shortly.

## 2026-09-12 15:41
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 15:41
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** Do we sale this
- **Reply:** We will get back to you shortly.

## 2026-09-12 15:47
- **Channel:** whatsapp
- **Chat:** 105385897812070
- **Customer:** When do they want it to be delivered?
- **Reply:** We will get back to you shortly.

## 2026-09-12 16:01
- **Channel:** whatsapp
- **Chat:** 105385897812070
- **Customer:** This one will cost 180
- **Reply:** We will get back to you shortly.

## 2026-09-12 16:02
- **Channel:** whatsapp
- **Chat:** 105385897812070
- **Customer:** 130
- **Reply:** We will get back to you shortly.

## 2026-09-12 16:18
- **Channel:** whatsapp
- **Chat:** 264209610838130
- **Customer:** Please is it in?
- **Reply:** We will get back to you shortly.

## 2026-09-12 16:33
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Chale Chale chale
- **Reply:** We will get back to you shortly.

## 2026-09-12 16:33
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Chale your goods be solid I tell you...
- **Reply:** We will get back to you shortly.

## 2026-09-12 16:34
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** [video received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 16:34
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** I see
- **Reply:** We will get back to you shortly.

## 2026-09-12 16:34
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** The power bank to be nice
- **Reply:** We will get back to you shortly.

## 2026-09-12 16:34
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** Aside the controller which be odd small..everything be sharp
- **Reply:** We will get back to you shortly.

## 2026-09-12 21:42
- **Channel:** whatsapp
- **Chat:** 264209610838130
- **Customer:** 👆, I responded
- **Reply:** We will get back to you shortly.

## 2026-09-12 21:42
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** But seem this one doesn't have the phone holder 😞😞
Waiting for these
[owner reply] Oh ok
[owner reply] Will not be till Tuesday
- **Reply:** We will get back to you shortly.

## 2026-09-12 21:43
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** [video received]
- **Reply:** We will get back to you shortly.

## 2026-09-12 21:43
- **Channel:** whatsapp
- **Chat:** 43349121712368
- **Customer:** The controller isn't pairing boss...
- **Reply:** We will get back to you shortly.

## 2026-09-12 21:44
- **Channel:** whatsapp
- **Chat:** 174423621550317
- **Customer:** So how much is the Stanley
[owner reply] This is the only one I can find right now 950gh
[owner reply] Erbauer 450gh
Ohk so how do I get it?
[owner reply] Delivery Monday with my rider. If yango cash before delivery and can get it now
Please reframe your statement I’m kinda not getting the understanding
[owner reply] When do you need it
Monday payment after delivery
Or upon delivery ?
[owner reply] On Monday my rider will bring it and you pay him when he brings it
[owner reply] Where are you located
Mind you I still don’t have the price for the Stanley
[owner reply] You said you only want Stanley 950gh
Is it the box?
[owner reply] No on its backing card
[owner reply] How it originally is packaged
??
950 is too expensive for a tape measure boss
[owner reply] I have other Stanley I'll let you know
- **Reply:** We will get back to you shortly.

## 2026-09-12 22:32
- **Channel:** whatsapp
- **Chat:** 248764958773287
- **Customer:** Monday sir
- **Reply:** We will get back to you shortly.

## 2026-09-12 22:32
- **Channel:** whatsapp
- **Chat:** 174423621550317
- **Customer:** Ok
- **Reply:** We will get back to you shortly.

## 2026-09-13 04:13
- **Channel:** whatsapp
- **Chat:** 197392485896444
- **Customer:** Yes
- **Reply:** We will get back to you shortly.

## 2026-09-13 04:13
- **Channel:** whatsapp
- **Chat:** 197392485896444
- **Customer:** What time are you open?
- **Reply:** We will get back to you shortly.

## 2026-09-13 05:22
- **Channel:** whatsapp
- **Chat:** 237004935676153
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 05:22
- **Channel:** whatsapp
- **Chat:** 237004935676153
- **Customer:** [document received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 05:23
- **Channel:** whatsapp
- **Chat:** 237004935676153
- **Customer:** Please kindly ignore the transport and installation
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:09
- **Channel:** whatsapp
- **Chat:** 197392485896444
- **Customer:** I’ll come around at 9am
You said opposite the kuottam police station right?
[owner reply] Yes
Sure
[owner reply] Ok
[owner reply] Did you call earlier
Nope
[owner reply] Ok
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:13
- **Channel:** whatsapp
- **Chat:** 252828182425774
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:13
- **Channel:** whatsapp
- **Chat:** 252828182425774
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:13
- **Channel:** whatsapp
- **Chat:** 252828182425774
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:13
- **Channel:** whatsapp
- **Chat:** 252828182425774
- **Customer:** Okayyy
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:15
- **Channel:** whatsapp
- **Chat:** 252828182425774
- **Customer:** Maybe Tuesday
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:15
- **Channel:** whatsapp
- **Chat:** 123888549814489
- **Customer:** Good morning,  we just received a mail you viewed our advert on jiji
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:15
- **Channel:** whatsapp
- **Chat:** 252828182425774
- **Customer:** Hope it can play GTA5
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:17
- **Channel:** whatsapp
- **Chat:** 123888549814489
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:17
- **Channel:** whatsapp
- **Chat:** 123888549814489
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:17
- **Channel:** whatsapp
- **Chat:** 123888549814489
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:17
- **Channel:** whatsapp
- **Chat:** 123888549814489
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:18
- **Channel:** whatsapp
- **Chat:** 123888549814489
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:18
- **Channel:** whatsapp
- **Chat:** 123888549814489
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:18
- **Channel:** whatsapp
- **Chat:** 123888549814489
- **Customer:** 5 litres
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:19
- **Channel:** whatsapp
- **Chat:** 123888549814489
- **Customer:** Alright 👍
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-13 09:34
- **Channel:** whatsapp
- **Chat:** 197392485896444
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:34
- **Channel:** whatsapp
- **Chat:** 197392485896444
- **Customer:** I’m infront of the police station
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:37
- **Channel:** whatsapp
- **Chat:** 197392485896444
- **Customer:** It’s locked
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:53
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Do you still have the gorilla glue available
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:53
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Ok
[owner reply] Yes send me a screenshot of which one you need
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:53
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:54
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Delivery
- **Reply:** We will get back to you shortly.

## 2026-09-13 09:55
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** At the moment I am at church at Ashley Botwe school junction
- **Reply:** We will get back to you shortly.

## 2026-09-13 10:02
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Do you have it available?
- **Reply:** We will get back to you shortly.

## 2026-09-13 10:03
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Okay please deliver it to my location
- **Reply:** We will get back to you shortly.

## 2026-09-13 10:04
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** How much?
- **Reply:** We will get back to you shortly.

## 2026-09-13 10:15
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Okay please send
- **Reply:** We will get back to you shortly.

## 2026-09-13 10:15
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Bells international school Adjei Kojo
- **Reply:** We will get back to you shortly.

## 2026-09-13 10:19
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Okay then tomorrow
- **Reply:** We will get back to you shortly.

## 2026-09-13 10:21
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** If you don’t trust me to pay on arrival then let use your rider tomorrow because I’m also doubtful paying before delivery
- **Reply:** We will get back to you shortly.

## 2026-09-13 10:21
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Tomorrow is okay with me
- **Reply:** We will get back to you shortly.

## 2026-09-13 10:29
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** I can’t tomorrow so that we are both safe.
- **Reply:** We will get back to you shortly.

## 2026-09-13 11:08
- **Channel:** whatsapp
- **Chat:** 146810773459032
- **Customer:** No pls
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:09
- **Channel:** whatsapp
- **Chat:** 152454477946911
- **Customer:** No please
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:09
- **Channel:** whatsapp
- **Chat:** 87424461975788
- **Customer:** Hi
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:09
- **Channel:** whatsapp
- **Chat:** 241969968214064
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 87424461975788
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 87424461975788
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** [Location: 5.6794328689575195,-0.12299218773841858]
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 241969968214064
- **Customer:** [image received]
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 197392485896444
- **Customer:** Nice meeting you too.I’ll definitely get back to you 🙏
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 87424461975788
- **Customer:** Hi
This only need the battery pack
I'm in Kumasi
[owner reply] Unavailable at the moment
Ok👍
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Yeah
Please I’m leaving the church so let’s make it tomorrow. Thanks
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 241969968214064
- **Customer:** Hello
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 248764958773287
- **Customer:** Hello boss
Please tomorrow i will order for you mini combo
[owner reply] Greetings will not be at the shop tomorrow so Tuesday
Oh okay sir
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** That’s fine with me
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [Contact: Prince Security  +233 59 807 9421]
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 191955141181666
- **Customer:** Good afternoon. I said I need an original MAF sensor for my Toyota corolla 2014 but you did not answer my request
[owner reply] 👆🏿
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:10
- **Channel:** whatsapp
- **Chat:** 37014162419822
- **Customer:** Okay, so how can it now?
[owner reply] I am an oyarifa now
Send me the location, I’m on my way.
[owner reply] How long before you get here
I’ll get there before 6pm
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:11
- **Channel:** whatsapp
- **Chat:** 37014162419822
- **Customer:** I’m 10mins away
I’m here
- **Reply:** We will get back to you shortly.

## 2026-09-13 22:12
- **Channel:** whatsapp
- **Chat:** 37014162419822
- **Customer:** Thank you
- **Reply:** We will get back to you shortly.

## 2026-09-14 05:56
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** [Location: 5.676486015319824,-0.0679398849606514]
- **Reply:** We will get back to you shortly.

## 2026-09-14 10:05
- **Channel:** whatsapp
- **Chat:** 155091755606170
- **Customer:** Good morning
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 10:15
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Please did you get my location?
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 10:20
- **Channel:** whatsapp
- **Chat:** 115968697180169
- **Customer:** Hey
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 10:20
- **Channel:** whatsapp
- **Chat:** 115968697180169
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-14 10:23
- **Channel:** whatsapp
- **Chat:** 83472840405132
- **Customer:** Hi
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 10:27
- **Channel:** whatsapp
- **Chat:** 205183623663841
- **Customer:** I am all right. I have had my breakfast and waiting for the carer.
Please send the report to me via email. I am glad this is a positive first step. Congratulations! You are doing a jolly good job for my boys.
Please, always treat both those above you and below you with respect. Don't look down on anybody.
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 10:50
- **Channel:** whatsapp
- **Chat:** 115968697180169
- **Customer:** The skateboard
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 10:51
- **Channel:** whatsapp
- **Chat:** 146810773459032
- **Customer:** 70gh
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 10:53
- **Channel:** whatsapp
- **Chat:** 115968697180169
- **Customer:** Yeah
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-14 10:54
- **Channel:** whatsapp
- **Chat:** 83472840405132
- **Customer:** Depends on your location so I know when to set off
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 10:58
- **Channel:** whatsapp
- **Chat:** 159553941426416
- **Customer:** Good morning
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 10:58
- **Channel:** whatsapp
- **Chat:** 62079625109518
- **Customer:** Hello
Hello
Kindly send me your location
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 10:59
- **Channel:** whatsapp
- **Chat:** 115968697180169
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-14 11:04
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Okay no problem
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 11:29
- **Channel:** whatsapp
- **Chat:** 62079625109518
- **Customer:** Where in Oyarifa
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 11:55
- **Channel:** whatsapp
- **Chat:** 146810773459032
- **Customer:** I didn't hear from u again oooooo
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 12:01
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** GOOD MORNING 🙏
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 12:30
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Okay
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 12:45
- **Channel:** whatsapp
- **Chat:** 115968697180169
- **Customer:** Ok
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 12:50
- **Channel:** whatsapp
- **Chat:** 191955141181666
- **Customer:** Hi
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 12:59
- **Channel:** whatsapp
- **Chat:** 165691432910911
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-14 13:07
- **Channel:** whatsapp
- **Chat:** 89907036983423
- **Customer:** Hello
Hello
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 14:13
- **Channel:** whatsapp
- **Chat:** 227294031397060
- **Customer:** Hello Sir
Please
The line is bad
Please kindly take a video for me please
[owner reply] There's a water leak in the bathroom
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 14:13
- **Channel:** whatsapp
- **Chat:** 83472840405132
- **Customer:** Hello
[owner reply] Its available Ill send you a picture
450
[owner reply] Red 320. Other 450
[owner reply] I was going to say if you can leave us a review please https://jiji.com.gh/opinions/rbPd2oROVhelYWPjYkQWbhpx
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 14:38
- **Channel:** whatsapp
- **Chat:** 89907036983423
- **Customer:** Construction firm
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 17:01
- **Channel:** whatsapp
- **Chat:** 188776714363107
- **Customer:** Good afternoon Sir
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 17:01
- **Channel:** whatsapp
- **Chat:** 182454556033206
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 17:01
- **Channel:** whatsapp
- **Chat:** 207868481552390
- **Customer:** [image received]
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 17:26
- **Channel:** whatsapp
- **Chat:** 188776714363107
- **Customer:** OK
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-14 17:40
- **Channel:** whatsapp
- **Chat:** 155091755606170
- **Customer:** Ohk
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 20:51
- **Channel:** whatsapp
- **Chat:** 89907036983423
- **Customer:** Hello
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 21:56
- **Channel:** whatsapp
- **Chat:** 120645715267634
- **Customer:** Ok
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-14 21:56
- **Channel:** whatsapp
- **Chat:** 120645715267634
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-09-19 15:21
- **Channel:** whatsapp
- **Chat:** 233551112233
- **Customer:** do you have hydraulic bottle jack
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-09-19 15:21
- **Channel:** whatsapp
- **Chat:** 233551112233
- **Customer:** Item received, thank you
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-09-19 15:21
- **Channel:** whatsapp
- **Chat:** 233551112233
- **Customer:** yes I got it
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-09-19 15:21
- **Channel:** whatsapp
- **Chat:** 233551112233
- **Customer:** ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-01 06:29
- **Channel:** whatsapp
- **Chat:** 131971560788176
- **Customer:** Hi
[owner reply] Thank you for contacting 2 Real Enterprises! Please let us know how we can help you.
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-10-01 06:29
- **Channel:** whatsapp
- **Chat:** 236558695301353
- **Customer:** How much is the last please
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-10-01 06:29
- **Channel:** whatsapp
- **Chat:** 1812560126024
- **Customer:** I have stated why, please
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-10-01 06:31
- **Channel:** whatsapp
- **Chat:** 131971560788176
- **Customer:** [video received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-01 06:31
- **Channel:** whatsapp
- **Chat:** 64214794285105
- **Customer:** Hello
[owner reply] ?
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-10-01 06:31
- **Channel:** whatsapp
- **Chat:** 271407707619403
- **Customer:** Hello
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-10-01 06:31
- **Channel:** whatsapp
- **Chat:** 131971560788176
- **Customer:** Good morning
Do you have this available?
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-01 06:36
- **Channel:** whatsapp
- **Chat:** 188742522380444
- **Customer:** Hi Gm
[owner reply] Thank you for contacting 2 Real Enterprises! Please let us know how we can help you.
- **Reply:** Thanks for your message. I've noted it — I'll confirm and get back to you shortly with the details.

## 2026-10-01 08:00
- **Channel:** whatsapp
- **Chat:** 64214794285105
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-01 08:16
- **Channel:** whatsapp
- **Chat:** 64214794285105
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-01 09:08
- **Channel:** whatsapp
- **Chat:** 1812560126024
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-01 12:31
- **Channel:** whatsapp
- **Chat:** 236558695301353
- **Customer:** He’s picked up?
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-01 12:31
- **Channel:** whatsapp
- **Chat:** 236558695301353
- **Customer:** You didn’t use my number as the pick up location
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-01 12:44
- **Channel:** whatsapp
- **Chat:** 236558695301353
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-01 12:45
- **Channel:** whatsapp
- **Chat:** 236558695301353
- **Customer:** Cause I’ve not received a notification
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-01 12:45
- **Channel:** whatsapp
- **Chat:** 236558695301353
- **Customer:** Ok
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-10 10:22
- **Channel:** whatsapp
- **Chat:** 27063293624493
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-10 10:22
- **Channel:** whatsapp
- **Chat:** 236463836917913
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-10 10:22
- **Channel:** whatsapp
- **Chat:** 27063293624493
- **Customer:** I said glue
[owner reply] Okay which glue do you want
Not this one bro
[owner reply] 👆🏿
This
[owner reply] Ok
Yes
How much is it?
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-10 10:22
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-10 10:22
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** Bin has been collected 100 
Water bill  200 
Kuottam dues are 150gh 
Electric put 100gh on meter 
My  job has not paid me for 2months no one is buying land or renting 
So sorry i have not got money to pay for all this because i have been doing this this month  i 
 cant  i will get a payout in December for the the things me and my group are selling
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-10 10:22
- **Channel:** whatsapp
- **Chat:** 81819294801990
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:26
- **Channel:** whatsapp
- **Chat:** 80590967681187
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:26
- **Channel:** whatsapp
- **Chat:** 80590967681187
- **Customer:** Good day
[owner reply] Thank you for contacting 2 Real Enterprises! Please let us know how we can help you.
I am looking for bee removers. Is this the correct account?
[owner reply] Greetings yes
[owner reply] Depending on where you're located
[owner reply] Where are the bees
In Ahewrase
[owner reply] Whereabouts is that
Aburi mountains
[owner reply] Ok
Are you also called  Buzz Off / 2 Real Enterprises via Jiji.?
What kind of experience do you have? Is there a website please? 
It says you are located at Oyerinfa
[owner reply] We have been doing it but my colleague will be leading
[owner reply] Whereabouts is the bees located like are they high up
[owner reply] Just from jiji no website
[owner reply] Tell me more about the situation
We have a 1 floor house. They are in the roof. They were smoked out a few yrs ago but have returned
[owner reply] Let me know about the type of roof you have and the access
[owner reply] Also where you think they mainly are
Ok. Let me see if I can get more info.
What are your service fees like approximately please?
[owner reply] Just need to ask these questions to be able to give you a quotation
[owner reply] Okay in that gap in the roof
[owner reply] Or on top
[owner reply] Ok
[owner reply] Yes they will be preserved
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:26
- **Channel:** whatsapp
- **Chat:** 81819294801990
- **Customer:** Gentle reminder please
Company Name: AB Solar International
[owner reply] Ok yes thank you how many pieces do you want
3 sets
[owner reply] Ok
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:27
- **Channel:** whatsapp
- **Chat:** 237718252585015
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:27
- **Channel:** whatsapp
- **Chat:** 237718252585015
- **Customer:** Hi good evening
[owner reply] Thank you for contacting 2 Real Enterprises! Please let us know how we can help you.
[owner reply] Check tomorrow

[image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:27
- **Channel:** whatsapp
- **Chat:** 237718252585015
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:27
- **Channel:** whatsapp
- **Chat:** 237718252585015
- **Customer:** Sorry. The first one. DX21
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:27
- **Channel:** whatsapp
- **Chat:** 90241977323733
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:27
- **Channel:** whatsapp
- **Chat:** 90241977323733
- **Customer:** Last one
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:27
- **Channel:** whatsapp
- **Chat:** 237718252585015
- **Customer:** [image received]

[owner reply] [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:27
- **Channel:** whatsapp
- **Chat:** 229471797956807
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:27
- **Channel:** whatsapp
- **Chat:** 229471797956807
- **Customer:** Hi
[owner reply] Thank you for contacting 2 Real Enterprises! Please let us know how we can help you.
[owner reply] Its available

[image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:27
- **Channel:** whatsapp
- **Chat:** 237718252585015
- **Customer:** Chairman this info is crucial. Have you plucked the synth directly to a power socket before?
Do you know the Voltage on it?
[owner reply] Yes we have plugged it in before it's  240v
It must be written on it somewhere so I will check
Where are you located?
[owner reply] It's 240
[owner reply] The rider is on his way to you
Ok
No problem
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:27
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:27
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [video received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [video received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 26148381716618
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 26148381716618
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 229471797956807
- **Customer:** Yes
[owner reply] +233 24 757 5993
Please He is here
[owner reply] Ok
[owner reply] Ok I just received payment
[owner reply] Thank you for your purchase! 🙏 Enjoy the chain. If you have a moment, a review on Jiji helps us a lot — it's how other customers find us: [jiji.com.gh/shop/2real-online]. It takes 30 seconds and helps a small business like ours grow.
[owner reply] https://jiji.com.gh/opinions/rbPd2oROVhelYWPjYkQWbhpx
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 41021350125808
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 229471797956807
- **Customer:** Sure
[owner reply] Thank you for the review! 🙏 I've saved your number so you'll be the first to know when new stock lands — quality UK tools and gadgets, usually at better prices than Jiji median. Save this number as 2Real Stock Updates so you don't miss anything.
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 146810773459032
- **Customer:** Received
[owner reply] [Reaction: 👍🏿 to ACE2543FCB15FD9817B342B2E16E10B1]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 50870230192310
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 50870230192310
- **Customer:** How can I get the fifa 17 plate for Xbox 360 tomorrow or do you have the latest one?
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 17776903192724
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 17776903192724
- **Customer:** Good morning
[owner reply] Greetings
Please can I see how the sockets in the Stanley box look?
[owner reply] I'll take a closer shot as it's sealed
Oh ok
Am on standby
Hope I will get it today
[owner reply] Yes
Okay
[owner reply] Did you say community 25
[owner reply] As my rider is saying 150
[owner reply] From Dome
Yes
It's cool
Pls do you have this?
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 218141607104755
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** Sorry i am out
When i get home
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:28
- **Channel:** whatsapp
- **Chat:** 218141607104755
- **Customer:** Ok
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:29
- **Channel:** whatsapp
- **Chat:** 146810773459032
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:29
- **Channel:** whatsapp
- **Chat:** 146810773459032
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:29
- **Channel:** whatsapp
- **Chat:** 50870230192310
- **Customer:** Yeah 👍
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-11 10:29
- **Channel:** whatsapp
- **Chat:** 74556471570572
- **Customer:** [document received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:29
- **Channel:** whatsapp
- **Chat:** 74556471570572
- **Customer:** Go ahead please
Sorry my phone wasn't by me
0553311070. Telecel is Messing up here so use this
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:29
- **Channel:** whatsapp
- **Chat:** 74556471570572
- **Customer:** Sure
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-11 10:29
- **Channel:** whatsapp
- **Chat:** 166155239092224
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:29
- **Channel:** whatsapp
- **Chat:** 166155239092224
- **Customer:** Sent
[owner reply] Received I'll send it to him now
[owner reply] https://jiji.com.gh/opinions/rbPd2oROVhelYWPjYkQWbhpx
[owner reply] Thank you for your purchase! 🙏 Enjoy the items. If you have a moment, a review on Jiji helps us a lot — it's how other customers find us: [jiji.com.gh/shop/2real-online]. It takes 30 seconds and helps a small business like ours grow.
Please have you sent him his money, we have it now
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:29
- **Channel:** whatsapp
- **Chat:** 25151345279177
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:29
- **Channel:** whatsapp
- **Chat:** 25151345279177
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:30
- **Channel:** whatsapp
- **Chat:** 105162475597939
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:30
- **Channel:** whatsapp
- **Chat:** 105162475597939
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:30
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:30
- **Channel:** whatsapp
- **Chat:** 41021350125808
- **Customer:** [Reaction: 👍 to A54B90DE65ADB40FAC9C68B57AE0DBC1]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:30
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** Sorry 700
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:30
- **Channel:** whatsapp
- **Chat:** 276076219601079
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:31
- **Channel:** whatsapp
- **Chat:** 71996570341538
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:31
- **Channel:** whatsapp
- **Chat:** 71996570341538
- **Customer:** Do you have cordless?
Where are you located?
Share location.
I'm coming
Hellooooo
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-11 10:32
- **Channel:** whatsapp
- **Chat:** 166898184486946
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-11 10:32
- **Channel:** whatsapp
- **Chat:** 166898184486946
- **Customer:** Ok
I’m in Kumasi
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-12 08:29
- **Channel:** whatsapp
- **Chat:** 69286563422377
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-12 08:50
- **Channel:** whatsapp
- **Chat:** 59476874899552
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-12 08:52
- **Channel:** whatsapp
- **Chat:** 59476874899552
- **Customer:** Okay
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-12 10:25
- **Channel:** whatsapp
- **Chat:** 166898184486946
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-12 10:30
- **Channel:** whatsapp
- **Chat:** 251041073340581
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-12 10:30
- **Channel:** whatsapp
- **Chat:** 251041073340581
- **Customer:** Two weeks ago have you forgotten?
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-12 13:26
- **Channel:** whatsapp
- **Chat:** 14092257505477
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-12 13:27
- **Channel:** whatsapp
- **Chat:** 14092257505477
- **Customer:** Hello please do you have these
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-12 14:04
- **Channel:** whatsapp
- **Chat:** 99171231076372
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-12 16:25
- **Channel:** whatsapp
- **Chat:** 88777074728981
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-12 16:25
- **Channel:** whatsapp
- **Chat:** 88777074728981
- **Customer:** Please this one
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-12 16:46
- **Channel:** whatsapp
- **Chat:** 204565098029169
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-12 16:46
- **Channel:** whatsapp
- **Chat:** 204565098029169
- **Customer:** Like this but size want big one 229 MMX 229 mm
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-12 16:49
- **Channel:** whatsapp
- **Chat:** 16394041172200
- **Customer:** [video received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-12 16:49
- **Channel:** whatsapp
- **Chat:** 16394041172200
- **Customer:** [video received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-13 12:17
- **Channel:** whatsapp
- **Chat:** 274565045448729
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-13 12:17
- **Channel:** whatsapp
- **Chat:** 274565045448729
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-13 12:18
- **Channel:** whatsapp
- **Chat:** 274565045448729
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-13 14:09
- **Channel:** whatsapp
- **Chat:** 269401924350157
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-14 07:43
- **Channel:** whatsapp
- **Chat:** 188403136077878
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-14 08:28
- **Channel:** whatsapp
- **Chat:** 188403136077878
- **Customer:** For today I just want to make enquiries
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-14 16:38
- **Channel:** whatsapp
- **Chat:** 193200648097934
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-14 16:38
- **Channel:** whatsapp
- **Chat:** 193200648097934
- **Customer:** Hello
[owner reply] Thank you for contacting 2 Real Enterprises! Please let us know how we can help you.
To be delivered to my snr brother at circle
How much will it cost together with the rider
[owner reply] I'm waiting for my colleague to pick the item then I can order yango
Okay
I'll be waiting
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-14 16:39
- **Channel:** whatsapp
- **Chat:** 228746367877201
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-14 16:40
- **Channel:** whatsapp
- **Chat:** 228746367877201
- **Customer:** [video received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-14 16:50
- **Channel:** whatsapp
- **Chat:** 193200648097934
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-14 16:50
- **Channel:** whatsapp
- **Chat:** 98965106253846
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-14 16:52
- **Channel:** whatsapp
- **Chat:** 98965106253846
- **Customer:** Multi tool,is not a grounding machine
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-14 16:56
- **Channel:** whatsapp
- **Chat:** 228746367877201
- **Customer:** [video received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-14 16:56
- **Channel:** whatsapp
- **Chat:** 228746367877201
- **Customer:** Alright
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-15 03:51
- **Channel:** whatsapp
- **Chat:** 233234004766957
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-15 03:51
- **Channel:** whatsapp
- **Chat:** 233234004766957
- **Customer:** This color
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-15 06:08
- **Channel:** whatsapp
- **Chat:** 166206996771056
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-15 06:08
- **Channel:** whatsapp
- **Chat:** 166206996771056
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-15 13:02
- **Channel:** whatsapp
- **Chat:** 204565098029169
- **Customer:** ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-15 13:02
- **Channel:** whatsapp
- **Chat:** 204565098029169
- **Customer:** yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-15 13:03
- **Channel:** whatsapp
- **Chat:** 204565098029169
- **Customer:** ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-15 21:15
- **Channel:** whatsapp
- **Chat:** 159068744323319
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-15 21:15
- **Channel:** whatsapp
- **Chat:** 159068744323319
- **Customer:** I want this
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-16 00:50
- **Channel:** whatsapp
- **Chat:** 233234004766957
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-16 02:09
- **Channel:** whatsapp
- **Chat:** 233234004766957
- **Customer:** Halfords Blue Metallic
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-16 10:57
- **Channel:** whatsapp
- **Chat:** 216453617869005
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-16 11:26
- **Channel:** whatsapp
- **Chat:** 193200648097934
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-16 11:26
- **Channel:** whatsapp
- **Chat:** 193200648097934
- **Customer:** Trust me, I just finished watching that
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-16 11:52
- **Channel:** whatsapp
- **Chat:** 257810243801187
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-16 11:52
- **Channel:** whatsapp
- **Chat:** 257810243801187
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-16 12:28
- **Channel:** whatsapp
- **Chat:** 193200648097934
- **Customer:** Okay 👍
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-16 12:55
- **Channel:** whatsapp
- **Chat:** 48524590903450
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-16 13:22
- **Channel:** whatsapp
- **Chat:** 48524590903450
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-16 13:24
- **Channel:** whatsapp
- **Chat:** 48524590903450
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-16 13:54
- **Channel:** whatsapp
- **Chat:** 48524590903450
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-16 14:52
- **Channel:** whatsapp
- **Chat:** 257810243801187
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-16 15:01
- **Channel:** whatsapp
- **Chat:** 234037398487218
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-16 15:04
- **Channel:** whatsapp
- **Chat:** 234037398487218
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-16 15:15
- **Channel:** whatsapp
- **Chat:** 186092930224218
- **Customer:** My name is Anita  from Fakra App. We would like to help you reach a wider audience and increase your sales through our app, no fees paid, you just sign up as a seller on the app and you are good to go. I can give you more information if this strikes your interest. Can I give you a breakdown of who we are and what you stand to gain?
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-16 17:00
- **Channel:** whatsapp
- **Chat:** 1812560126024
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-16 17:00
- **Channel:** whatsapp
- **Chat:** 1812560126024
- **Customer:** I want one of them, please
[owner reply] Ok
Thanks
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-16 17:00
- **Channel:** whatsapp
- **Chat:** 173976978464909
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-16 17:39
- **Channel:** whatsapp
- **Chat:** 107211594449040
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-17 04:29
- **Channel:** whatsapp
- **Chat:** 173976978464909
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 07:15
- **Channel:** whatsapp
- **Chat:** 50534736257241
- **Customer:** Yes 🙌
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-17 07:22
- **Channel:** whatsapp
- **Chat:** 241909771579607
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 07:22
- **Channel:** whatsapp
- **Chat:** 241909771579607
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 07:22
- **Channel:** whatsapp
- **Chat:** 241909771579607
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 07:23
- **Channel:** whatsapp
- **Chat:** 241909771579607
- **Customer:** [video received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [video received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [video received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 08:26
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [video received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 08:27
- **Channel:** whatsapp
- **Chat:** 19666722381920
- **Customer:** [video received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 11:07
- **Channel:** whatsapp
- **Chat:** 186092930224218
- **Customer:** Good morning
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 12:09
- **Channel:** whatsapp
- **Chat:** 66838515986585
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 12:28
- **Channel:** whatsapp
- **Chat:** 66838515986585
- **Customer:** Please last price
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 15:19
- **Channel:** whatsapp
- **Chat:** 206171852017700
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 15:19
- **Channel:** whatsapp
- **Chat:** 206171852017700
- **Customer:** Is this available?
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 15:34
- **Channel:** whatsapp
- **Chat:** 79255450968116
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 15:54
- **Channel:** whatsapp
- **Chat:** 252617544491106
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-17 16:27
- **Channel:** whatsapp
- **Chat:** 23301002907805
- **Customer:** [audio received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-17 16:27
- **Channel:** whatsapp
- **Chat:** 23301002907805
- **Customer:** [audio received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-17 17:26
- **Channel:** whatsapp
- **Chat:** 50534736257241
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-18 09:09
- **Channel:** whatsapp
- **Chat:** 89760622215318
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-18 10:11
- **Channel:** whatsapp
- **Chat:** 215839387177190
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-18 10:11
- **Channel:** whatsapp
- **Chat:** 215839387177190
- **Customer:** Hi
[owner reply] Thank you for contacting 2 Real Enterprises! Please let us know how we can help you.
Hi
Yes
[owner reply] Ok
Yes
How much please
[owner reply] 450
Okay
Do you do delivery?
[owner reply] Yes with yango today
Any reduction please
Okay
❓❓❓
[owner reply] Fix price
Okay
Where are u located please
[owner reply] Oyarifa
[owner reply] And you
Ofankor barrier
[owner reply] Do you want delivery now
Kindly check the delivery fee for me
Yes
[owner reply] Send me your exact location
https://maps.app.goo.gl/zgmxbxrW78ERxnkA9
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-18 10:11
- **Channel:** whatsapp
- **Chat:** 273512191230162
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-18 10:11
- **Channel:** whatsapp
- **Chat:** 273512191230162
- **Customer:** Does it come with a stand and a catch tray?
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-18 10:12
- **Channel:** whatsapp
- **Chat:** 61001554722979
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-18 10:12
- **Channel:** whatsapp
- **Chat:** 61001554722979
- **Customer:** Good morning. Please I need A Torque WRENCH TO BUY. RANGE 1000- 3000NM
[owner reply] Thank you for contacting 2 Real Enterprises! Please let us know how we can help you.
[owner reply] Send a screenshot of the one you saw
[owner reply] Okay it's available
Please WHAT IS THE MAX  TORQUE...??
I need Torque range 1000-3000Nm
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-18 10:52
- **Channel:** whatsapp
- **Chat:** 215839387177190
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-18 13:36
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** Pls assist  the kids just received from the class Teacher
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-18 15:59
- **Channel:** whatsapp
- **Chat:** 215839387177190
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-18 16:04
- **Channel:** whatsapp
- **Chat:** 229338452639914
- **Customer:** Okay.
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-19 07:35
- **Channel:** whatsapp
- **Chat:** 143439056371917
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-19 08:26
- **Channel:** whatsapp
- **Chat:** 111974578925584
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-19 08:26
- **Channel:** whatsapp
- **Chat:** 111974578925584
- **Customer:** Please do you have this item ?
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-19 08:33
- **Channel:** whatsapp
- **Chat:** 65618560733201
- **Customer:** Please what time will item be delivered
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-19 08:33
- **Channel:** whatsapp
- **Chat:** 65618560733201
- **Customer:** Please confirm if delivery will be at a charge before dispatching item
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-19 13:42
- **Channel:** whatsapp
- **Chat:** 239904021815433
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-19 13:42
- **Channel:** whatsapp
- **Chat:** 152454477946911
- **Customer:** Item delivered
[owner reply] They paid you
[owner reply] I have received the Momo
Yes
[owner reply] Ok thanks 👍🏼
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-19 13:43
- **Channel:** whatsapp
- **Chat:** 239904021815433
- **Customer:** Ok
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-19 14:13
- **Channel:** whatsapp
- **Chat:** 239904021815433
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-19 14:14
- **Channel:** whatsapp
- **Chat:** 240793667276957
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-19 14:37
- **Channel:** whatsapp
- **Chat:** 240793667276957
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-19 14:46
- **Channel:** whatsapp
- **Chat:** 234552744226991
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-19 14:46
- **Channel:** whatsapp
- **Chat:** 234552744226991
- **Customer:** For this machine
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-19 14:51
- **Channel:** whatsapp
- **Chat:** 240793667276957
- **Customer:** Yes yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-19 14:52
- **Channel:** whatsapp
- **Chat:** 240793667276957
- **Customer:** Thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-19 14:52
- **Channel:** whatsapp
- **Chat:** 239904021815433
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-19 14:55
- **Channel:** whatsapp
- **Chat:** 240793667276957
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-19 14:57
- **Channel:** whatsapp
- **Chat:** 152454477946911
- **Customer:** No
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-19 15:04
- **Channel:** whatsapp
- **Chat:** 240793667276957
- **Customer:** https://delivery.yango.com/route/#b3a147cd-68f9-4e4e-8e5c-030f8c2bf77e
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-19 15:09
- **Channel:** whatsapp
- **Chat:** 256968094679127
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-20 08:56
- **Channel:** whatsapp
- **Chat:** 256968094679127
- **Customer:** Thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-20 08:56
- **Channel:** whatsapp
- **Chat:** 1812560126024
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-20 08:56
- **Channel:** whatsapp
- **Chat:** 89438482890941
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-20 08:56
- **Channel:** whatsapp
- **Chat:** 89438482890941
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-20 08:56
- **Channel:** whatsapp
- **Chat:** 89438482890941
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-20 11:10
- **Channel:** whatsapp
- **Chat:** 147927884415066
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-20 11:39
- **Channel:** whatsapp
- **Chat:** 252522602201335
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-20 11:41
- **Channel:** whatsapp
- **Chat:** 252522602201335
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-20 11:50
- **Channel:** whatsapp
- **Chat:** 43878073823323
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-20 11:50
- **Channel:** whatsapp
- **Chat:** 43878073823323
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-20 11:51
- **Channel:** whatsapp
- **Chat:** 34669512904816
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-20 11:54
- **Channel:** whatsapp
- **Chat:** 43878073823323
- **Customer:** No
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-20 15:25
- **Channel:** whatsapp
- **Chat:** 68655220011048
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-20 15:37
- **Channel:** whatsapp
- **Chat:** 3788261851362
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-20 15:54
- **Channel:** whatsapp
- **Chat:** 65618560733201
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-20 16:22
- **Channel:** whatsapp
- **Chat:** 233234004766957
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-20 16:22
- **Channel:** whatsapp
- **Chat:** 233234004766957
- **Customer:** my car
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-20 18:13
- **Channel:** whatsapp
- **Chat:** 64807399108834
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-20 18:13
- **Channel:** whatsapp
- **Chat:** 64807399108834
- **Customer:** This is high
[owner reply] Yes that's what I have
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-20 19:32
- **Channel:** whatsapp
- **Chat:** 129235800866988
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-20 19:37
- **Channel:** whatsapp
- **Chat:** 129235800866988
- **Customer:** Ok pls what's ur location?
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-20 19:38
- **Channel:** whatsapp
- **Chat:** 129235800866988
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-21 08:29
- **Channel:** whatsapp
- **Chat:** 34669512904816
- **Customer:** Oh
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-21 10:24
- **Channel:** whatsapp
- **Chat:** 147927884415066
- **Customer:** Yes
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-21 11:14
- **Channel:** whatsapp
- **Chat:** 129235800866988
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-21 12:46
- **Channel:** whatsapp
- **Chat:** 192191263723667
- **Customer:** Ok.
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-21 13:25
- **Channel:** whatsapp
- **Chat:** 165953442713654
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-21 13:25
- **Channel:** whatsapp
- **Chat:** 165953442713654
- **Customer:** Am looking for this
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-21 13:34
- **Channel:** whatsapp
- **Chat:** 165953442713654
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-21 13:35
- **Channel:** whatsapp
- **Chat:** 165953442713654
- **Customer:** Do you have this one too
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-21 16:16
- **Channel:** whatsapp
- **Chat:** 50844628197444
- **Customer:** No
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-21 16:17
- **Channel:** whatsapp
- **Chat:** 50844628197444
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-21 16:17
- **Channel:** whatsapp
- **Chat:** 50844628197444
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-21 16:59
- **Channel:** whatsapp
- **Chat:** 250143928520853
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-22 18:20
- **Channel:** whatsapp
- **Chat:** 29743135097036
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-23 07:55
- **Channel:** whatsapp
- **Chat:** 35009083797667
- **Customer:** Sure
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-23 08:05
- **Channel:** whatsapp
- **Chat:** 35009083797667
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-23 08:34
- **Channel:** whatsapp
- **Chat:** 35009083797667
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-23 08:37
- **Channel:** whatsapp
- **Chat:** 65618560733201
- **Customer:** As discussed on phone, please ensure that the item is thoroughly tested and confirmed to be in good working condition before supplying it to us.
If the item is delivered to our end user and found to be faulty or not working as expected, we will have to return it for repair or replacement.
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-23 08:38
- **Channel:** whatsapp
- **Chat:** 35009083797667
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-23 08:54
- **Channel:** whatsapp
- **Chat:** 65618560733201
- **Customer:** Agreed but since it will not be tested with our team present, we are buying it based on just your assurance that it works so its only fair we reach an agreement once we notice item is faulty and not working as it should
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-23 15:42
- **Channel:** whatsapp
- **Chat:** 254610392518824
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-24 06:50
- **Channel:** whatsapp
- **Chat:** 252402359865393
- **Customer:** Perfect
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-24 07:12
- **Channel:** whatsapp
- **Chat:** 252402359865393
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-24 07:14
- **Channel:** whatsapp
- **Chat:** 252402359865393
- **Customer:** I hope I will receive it soon
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-24 07:55
- **Channel:** whatsapp
- **Chat:** 252402359865393
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-24 08:08
- **Channel:** whatsapp
- **Chat:** 252402359865393
- **Customer:** I have Still  not received any notification from Yango
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-24 08:18
- **Channel:** whatsapp
- **Chat:** 252402359865393
- **Customer:** Will send
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-24 08:18
- **Channel:** whatsapp
- **Chat:** 252402359865393
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-24 09:28
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** No
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-24 09:30
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-24 09:30
- **Channel:** whatsapp
- **Chat:** 177451053379703
- **Customer:** Find

[owner reply] Ok I can't remember but it is there
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-24 10:48
- **Channel:** whatsapp
- **Chat:** 270411275174028
- **Customer:** Should I add the 49 ghc to the 680 once the goods are delivered?
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-24 10:52
- **Channel:** whatsapp
- **Chat:** 270411275174028
- **Customer:** Ok
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-24 11:29
- **Channel:** whatsapp
- **Chat:** 193200648097934
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-24 11:38
- **Channel:** whatsapp
- **Chat:** 270411275174028
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-24 15:11
- **Channel:** whatsapp
- **Chat:** 90778495934479
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-24 15:11
- **Channel:** whatsapp
- **Chat:** 1134357921887
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-24 15:11
- **Channel:** whatsapp
- **Chat:** 1134357921887
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-24 15:11
- **Channel:** whatsapp
- **Chat:** 1134357921887
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-24 15:11
- **Channel:** whatsapp
- **Chat:** 1134357921887
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-24 15:11
- **Channel:** whatsapp
- **Chat:** 270411275174028
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-24 15:11
- **Channel:** whatsapp
- **Chat:** 202400518418604
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-24 15:11
- **Channel:** whatsapp
- **Chat:** 202400518418604
- **Customer:** [image received]

Hi
[owner reply] Thank you for contacting 2 Real Enterprises! Please let us know how we can help you.
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-24 15:17
- **Channel:** whatsapp
- **Chat:** 225580540797145
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-24 15:23
- **Channel:** whatsapp
- **Chat:** 202400518418604
- **Customer:** 🙏
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-24 15:49
- **Channel:** whatsapp
- **Chat:** 202400518418604
- **Customer:** Good
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-24 15:59
- **Channel:** whatsapp
- **Chat:** 225580540797145
- **Customer:** yes
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-24 16:23
- **Channel:** whatsapp
- **Chat:** 193200648097934
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-24 17:05
- **Channel:** whatsapp
- **Chat:** 28725395599476
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-24 17:06
- **Channel:** whatsapp
- **Chat:** 28725395599476
- **Customer:** so please that is the picture please
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-24 17:08
- **Channel:** whatsapp
- **Chat:** 28725395599476
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-24 17:09
- **Channel:** whatsapp
- **Chat:** 28725395599476
- **Customer:** so please that is actually price
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-25 10:16
- **Channel:** whatsapp
- **Chat:** 28725395599476
- **Customer:** okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-25 10:20
- **Channel:** whatsapp
- **Chat:** 28725395599476
- **Customer:** okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-25 15:51
- **Channel:** whatsapp
- **Chat:** 28725395599476
- **Customer:** okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-25 15:51
- **Channel:** whatsapp
- **Chat:** 158651914449118
- **Customer:** Received?
[owner reply] Thank you for your purchase! 🙏 Enjoy the tape. If you have a moment, a review on Jiji helps us a lot — it's how other customers find us: [jiji.com.gh/shop/2real-online]. It takes 30 seconds and helps a small business like ours grow.
[owner reply] https://jiji.com.gh/opinions/rbPd2oROVhelYWPjYkQWbhpx
Could you send me his number? It says order already complete again
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-25 17:47
- **Channel:** whatsapp
- **Chat:** 184220358025300
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-25 17:48
- **Channel:** whatsapp
- **Chat:** 184220358025300
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-26 08:37
- **Channel:** whatsapp
- **Chat:** 145041465073680
- **Customer:** ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-26 13:57
- **Channel:** whatsapp
- **Chat:** 4887706341575
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-26 14:38
- **Channel:** whatsapp
- **Chat:** 193200648097934
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-27 09:45
- **Channel:** whatsapp
- **Chat:** 45015820673152
- **Customer:** Recei
Received
Name on momo pls
[owner reply] Wait until we confirm the the item
Sorry , it wasn't meant for you
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-27 10:10
- **Channel:** whatsapp
- **Chat:** 59206728184000
- **Customer:** Money sent please check
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-27 11:10
- **Channel:** whatsapp
- **Chat:** 79302611746967
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-27 11:11
- **Channel:** whatsapp
- **Chat:** 79302611746967
- **Customer:** [document received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-27 11:11
- **Channel:** whatsapp
- **Chat:** 79302611746967
- **Customer:** Momo sent
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-27 11:36
- **Channel:** whatsapp
- **Chat:** 239341615980677
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-27 12:16
- **Channel:** whatsapp
- **Chat:** 270621695017153
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-27 15:15
- **Channel:** whatsapp
- **Chat:** 159356372947027
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-27 18:58
- **Channel:** whatsapp
- **Chat:** 239341615980677
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-28 20:53
- **Channel:** whatsapp
- **Chat:** 252531192135712
- **Customer:** K
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-28 20:53
- **Channel:** whatsapp
- **Chat:** 142812226044088
- **Customer:** [document received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-28 20:53
- **Channel:** whatsapp
- **Chat:** 142812226044088
- **Customer:** Please good morning
Please am done filing the form please
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-28 20:53
- **Channel:** whatsapp
- **Chat:** 261310138867793
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-28 20:53
- **Channel:** whatsapp
- **Chat:** 261310138867793
- **Customer:** This is what I want
[owner reply] Ok, how many pieces
I need one for now
I want to try and see first
[owner reply] Ok
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-29 02:14
- **Channel:** whatsapp
- **Chat:** 130025923809457
- **Customer:** Thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-29 12:53
- **Channel:** whatsapp
- **Chat:** 110415539384428
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-29 12:54
- **Channel:** whatsapp
- **Chat:** 233234004766957
- **Customer:** delivered
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-29 12:55
- **Channel:** whatsapp
- **Chat:** 233234004766957
- **Customer:** will send the money shortly
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-29 13:15
- **Channel:** whatsapp
- **Chat:** 233234004766957
- **Customer:** have you received it?
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-29 13:38
- **Channel:** whatsapp
- **Chat:** 225069741637673
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-29 17:36
- **Channel:** whatsapp
- **Chat:** 110415539384428
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-29 17:36
- **Channel:** whatsapp
- **Chat:** 110415539384428
- **Customer:** Thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-29 19:15
- **Channel:** whatsapp
- **Chat:** 110415539384428
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-30 15:38
- **Channel:** whatsapp
- **Chat:** 188403136077878
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-30 15:38
- **Channel:** whatsapp
- **Chat:** 188403136077878
- **Customer:** I remember I bought these types of CDs from your site
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-30 15:40
- **Channel:** whatsapp
- **Chat:** 188403136077878
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-30 15:40
- **Channel:** whatsapp
- **Chat:** 188403136077878
- **Customer:** I remember I bought these types of CDs from your site
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-30 18:12
- **Channel:** whatsapp
- **Chat:** 206335077523585
- **Customer:** No
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-30 18:26
- **Channel:** whatsapp
- **Chat:** 206335077523585
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-30 19:03
- **Channel:** whatsapp
- **Chat:** 206335077523585
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-30 19:11
- **Channel:** whatsapp
- **Chat:** 188403136077878
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-31 10:36
- **Channel:** whatsapp
- **Chat:** 23893221859387
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-31 10:36
- **Channel:** whatsapp
- **Chat:** 23893221859387
- **Customer:** Available please
[owner reply] How much? And do you have a picture?
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-31 11:26
- **Channel:** whatsapp
- **Chat:** 24941579776231
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-31 12:09
- **Channel:** whatsapp
- **Chat:** 99389972439238
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-31 12:09
- **Channel:** whatsapp
- **Chat:** 99389972439238
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-31 13:51
- **Channel:** whatsapp
- **Chat:** 271970314780724
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-31 13:52
- **Channel:** whatsapp
- **Chat:** 271970314780724
- **Customer:** Can I get it in a Dome branch
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-10-31 14:00
- **Channel:** whatsapp
- **Chat:** 186672213925906
- **Customer:** Yeah
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-31 14:32
- **Channel:** whatsapp
- **Chat:** 271970314780724
- **Customer:** Okay thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-31 14:34
- **Channel:** whatsapp
- **Chat:** 115169883639822
- **Customer:** Kk
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-31 14:46
- **Channel:** whatsapp
- **Chat:** 192092932427949
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-31 14:47
- **Channel:** whatsapp
- **Chat:** 115169883639822
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-10-31 15:37
- **Channel:** whatsapp
- **Chat:** 98608389030014
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-10-31 15:37
- **Channel:** whatsapp
- **Chat:** 98608389030014
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-01 11:10
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-01 11:10
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-01 11:55
- **Channel:** whatsapp
- **Chat:** 110415539384428
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-01 12:35
- **Channel:** whatsapp
- **Chat:** 276583680090147
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-01 12:36
- **Channel:** whatsapp
- **Chat:** 276583680090147
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-01 17:37
- **Channel:** whatsapp
- **Chat:** 192092932427949
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-02 09:06
- **Channel:** whatsapp
- **Chat:** 251332980113513
- **Customer:** [document received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-02 09:24
- **Channel:** whatsapp
- **Chat:** 182519601324279
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-02 09:24
- **Channel:** whatsapp
- **Chat:** 182519601324279
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-02 09:24
- **Channel:** whatsapp
- **Chat:** 182519601324279
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-02 09:24
- **Channel:** whatsapp
- **Chat:** 182519601324279
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-02 09:24
- **Channel:** whatsapp
- **Chat:** 182519601324279
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-02 12:15
- **Channel:** whatsapp
- **Chat:** 54314894659610
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-02 12:16
- **Channel:** whatsapp
- **Chat:** 54314894659610
- **Customer:** This
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-02 12:20
- **Channel:** whatsapp
- **Chat:** 54314894659610
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-02 12:27
- **Channel:** whatsapp
- **Chat:** 184220358025300
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-02 12:32
- **Channel:** whatsapp
- **Chat:** 192092932427949
- **Customer:** I have not received new photos
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-02 12:34
- **Channel:** whatsapp
- **Chat:** 192092932427949
- **Customer:** Ok
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-02 12:35
- **Channel:** whatsapp
- **Chat:** 70399010308349
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-02 12:39
- **Channel:** whatsapp
- **Chat:** 192092932427949
- **Customer:** Ok ...
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-02 13:07
- **Channel:** whatsapp
- **Chat:** 192092932427949
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-02 13:12
- **Channel:** whatsapp
- **Chat:** 192092932427949
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-02 13:57
- **Channel:** whatsapp
- **Chat:** 54314894659610
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-02 13:58
- **Channel:** whatsapp
- **Chat:** 54314894659610
- **Customer:** Check those blue lines
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-02 21:20
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** OKAY
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-02 21:20
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-02 21:20
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]

[owner reply] [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-03 03:42
- **Channel:** whatsapp
- **Chat:** 233555777888
- **Customer:** ok thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 03:43
- **Channel:** whatsapp
- **Chat:** 233555777888
- **Customer:** ok thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 10:12
- **Channel:** whatsapp
- **Chat:** 7138269224997
- **Customer:** Okay ✅
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 10:38
- **Channel:** whatsapp
- **Chat:** 140535641702402
- **Customer:** Yeah
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 10:52
- **Channel:** whatsapp
- **Chat:** 140535641702402
- **Customer:** okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 11:02
- **Channel:** whatsapp
- **Chat:** 169179449700606
- **Customer:** Sure
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 11:06
- **Channel:** whatsapp
- **Chat:** 140535641702402
- **Customer:** okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 11:09
- **Channel:** whatsapp
- **Chat:** 30082068394169
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 11:14
- **Channel:** whatsapp
- **Chat:** 30082068394169
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 11:16
- **Channel:** whatsapp
- **Chat:** 30082068394169
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 11:37
- **Channel:** whatsapp
- **Chat:** 30082068394169
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 11:38
- **Channel:** whatsapp
- **Chat:** 7138269224997
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 12:16
- **Channel:** whatsapp
- **Chat:** 30082068394169
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 13:07
- **Channel:** whatsapp
- **Chat:** 229338452639914
- **Customer:** Okay.
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-03 13:07
- **Channel:** whatsapp
- **Chat:** 1812560126024
- **Customer:** Alright
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-04 09:13
- **Channel:** whatsapp
- **Chat:** 167014685536446
- **Customer:** Thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-04 15:38
- **Channel:** whatsapp
- **Chat:** 229969963823293
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-05 12:24
- **Channel:** whatsapp
- **Chat:** 9110095433954
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-05 13:15
- **Channel:** whatsapp
- **Chat:** 55105101541487
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-05 15:45
- **Channel:** whatsapp
- **Chat:** 55105101541487
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-05 17:53
- **Channel:** whatsapp
- **Chat:** 55105101541487
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-06 10:02
- **Channel:** whatsapp
- **Chat:** 140535641702402
- **Customer:** okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-06 10:09
- **Channel:** whatsapp
- **Chat:** 7138269224997
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-07 17:00
- **Channel:** whatsapp (meta-agent handover trial)
- **Chat:** +233 20 826 8686 (Ben)
- **Customer:** 14:06 "Saw a Lumix digital camera and wanted to know if it's still available"; 14:08 echo "Oh you mean the Panasonic it's available"; missed call ~16:5x
- **Agent auto-replied 14:07 (AI-marked):** checked live list, Lumix not in catalog, found Bw9 Pro Smart Watch w/ Camera + car backup cams, asked for photo/link/product code, will confirm price+stock. No CTA included. No price/stock invented.
- **Follow-up:** 14:07 biz "Oh you mean the Panasonic it's available", 14:10 "Do you want it today?", 16:54 "I missed your call" (after customer's missed call) — no customer reply since 16:54
- **Reply sent by bot:** NONE (guarded, read-only)

## 2026-11-08 18:45
- **Channel:** whatsapp (meta-agent handover trial — monitor ping NEW:@Benjaminaddo670,@mal33lam,@reneeollinaperry)
- **Chat:** @Benjaminaddo670 — cust 17:58 "Ok please" (05/11 18:42 asked: "do you sell Self Drilling Screws M8 x 12mm C/M washer"; biz 05/11 18:43 "Only what we have available")
- **Agent draft (NOT sent):** "What can we help you find today? Let us know the item you need and we will check our live list for you." — generic opener, ignores stated item; no CTA; no price/stock invented. Status "Drafting a reply"/"Suggested Response · Edit response" awaiting human send.
- **Chat:** @reneeollinaperry — cust 17:22 "I want only imperial spanners / Smaller sizes"
- **Agent draft (NOT sent):** "We have imperial spanners listed — for the smaller sizes please let us know the exact sizes you need and we will check our live list to confirm the price and stock before you order." — good: context-aware, no invented prices/stock; no CTA (minor).
- **Chat:** @mal33lam — no pending customer question (declined 17:39 "got another alternative"); agent correctly idle.
- **Reply sent by bot:** NONE today — agent drafted only, both drafts still pending approval (differs from 07/11 auto-send)

## 2026-11-14 11:38
- **Channel:** whatsapp
- **Chat:** 32989945852018
- **Customer:** No
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-14 16:32
- **Channel:** whatsapp
- **Chat:** 188403136077878
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-14 16:38
- **Channel:** whatsapp
- **Chat:** 188403136077878
- **Customer:** Okay
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-14 17:12
- **Channel:** whatsapp
- **Chat:** 1696612802643
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-14 20:58
- **Channel:** whatsapp
- **Chat:** 7138269224997
- **Customer:** yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-14 21:05
- **Channel:** whatsapp
- **Chat:** 1696612802643
- **Customer:** Sure
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-14 21:43
- **Channel:** whatsapp
- **Chat:** 7138269224997
- **Customer:** yes,
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-15 09:55
- **Channel:** whatsapp
- **Chat:** 47369345327124
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-15 11:23
- **Channel:** whatsapp
- **Chat:** 130382490034209
- **Customer:** No..
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-16 07:17
- **Channel:** whatsapp
- **Chat:** 271244784083135
- **Customer:** NO
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-16 08:07
- **Channel:** whatsapp
- **Chat:** 68230068572349
- **Customer:** Sure
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-16 08:33
- **Channel:** whatsapp
- **Chat:** 84194260689040
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-16 21:30
- **Channel:** whatsapp
- **Chat:** 178812373442629
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-17 14:10
- **Channel:** whatsapp
- **Chat:** 103483009138731
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-17 16:53
- **Channel:** whatsapp
- **Chat:** 199870715531440
- **Customer:** Ok sure
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-17 18:14
- **Channel:** whatsapp
- **Chat:** 7138269224997
- **Customer:** yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-17 18:16
- **Channel:** whatsapp
- **Chat:** 7138269224997
- **Customer:** yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-24 13:53
- **Channel:** whatsapp
- **Chat:** 182519601324279
- **Customer:** [image received]

shirt
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-24 13:53
- **Channel:** whatsapp
- **Chat:** 182519601324279
- **Customer:** [Reaction: 🆗 to A5D2220EEB46101E9B75C484C3E6864D]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-24 13:53
- **Channel:** whatsapp
- **Chat:** 7138269224997
- **Customer:** Sure
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-24 13:53
- **Channel:** whatsapp
- **Chat:** 182519601324279
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-24 13:53
- **Channel:** whatsapp
- **Chat:** 182519601324279
- **Customer:** this is your fabrics
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-24 13:53
- **Channel:** whatsapp
- **Chat:** 182519601324279
- **Customer:** okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-24 13:55
- **Channel:** whatsapp
- **Chat:** 89829710794941
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-24 13:55
- **Channel:** whatsapp
- **Chat:** 89829710794941
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-24 14:00
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-24 14:02
- **Channel:** whatsapp
- **Chat:** 65618560733201
- **Customer:** Good morning
Please can we have your response?
[owner reply] I've connected you with our team again. You can add anything else here.
we haven't received any response from anybody, and really, this is not the best for business
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-24 14:03
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-24 14:03
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-24 14:03
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-11-24 14:03
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-11-24 15:13
- **Channel:** whatsapp
- **Chat:** 11626577150023
- **Customer:** Yeah
- **Reply:** [acknowledgment - no reply sent]

## 2026-11-30 10:19
- **Channel:** whatsapp
- **Chat:** 250800991391965
- **Customer:** okay
- **Reply:** [acknowledgment - no reply sent]

## 2026-12-02 11:20
- **Channel:** whatsapp
- **Chat:** 250800991391965
- **Customer:** Thanks
- **Reply:** [acknowledgment - no reply sent]

## 2026-12-03 10:39
- **Channel:** whatsapp
- **Chat:** 101859612176561
- **Customer:** Okay 👍🏽
- **Reply:** [acknowledgment - no reply sent]

## 2026-12-05 20:41
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-12-05 20:41
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-12-05 22:21
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-12-05 22:21
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-12-05 22:21
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-12-05 22:21
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-12-06 17:33
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-12-06 17:33
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [video received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-12-10 22:21
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [audio received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-12-10 22:21
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** PLEASE WILL CALL YOU LET
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-12-10 23:04
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you for your purchase! 🙏 Enjoy the item. If you have a moment, a review on Jiji helps other customers find us — it takes 30 seconds and helps a small business grow: https://jiji.com.gh/shop/2real-online

## 2026-12-10 23:54
- **Channel:** whatsapp
- **Chat:** 210806172070044
- **Customer:** [image received]
- **Reply:** Thank you! 🙏 I've saved your number so you'll be first to know when new stock lands — quality UK tools and gadgets at good prices. Save this number as *2Real Stock Updates* so you don't miss a restock.

## 2026-12-11 13:43
- **Channel:** whatsapp
- **Chat:** 235081058799839
- **Customer:** Ok
- **Reply:** [acknowledgment - no reply sent]

## 2026-12-18 09:34
- **Channel:** whatsapp
- **Chat:** 158411580792930
- **Customer:** K
- **Reply:** [acknowledgment - no reply sent]

## 2026-12-18 13:12
- **Channel:** whatsapp
- **Chat:** 154971295191213
- **Customer:** Yeah
- **Reply:** [acknowledgment - no reply sent]

## 2026-12-18 13:36
- **Channel:** whatsapp
- **Chat:** 258325807640590
- **Customer:** Yes
- **Reply:** [acknowledgment - no reply sent]

## 2026-12-18 14:16
- **Channel:** whatsapp
- **Chat:** 21436634804360
- **Customer:** Okay great
- **Reply:** [acknowledgment - no reply sent]

## 2026-12-18 16:43
- **Channel:** whatsapp
- **Chat:** 96288905396476
- **Customer:** Okay
- **Reply:** [acknowledgment - no reply sent]
