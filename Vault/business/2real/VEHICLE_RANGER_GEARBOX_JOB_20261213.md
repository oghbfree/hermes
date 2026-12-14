# Ford Ranger — Gearbox Replacement Job Sheet
**Created:** 13/12/26 · **Owner:** H · **Status:** PLANNING (not booked)
**Vehicle:** **2010 Ford Ranger XL, Regular Cab, 2.3L Duratec DOHC 4-cyl (143 hp), 2WD (4x2), American spec**
**VIN:** `1FTKR1AD0APA22613` — decoded: `1FT` Ford USA truck · `K` Ranger · `R` pickup · `1` 2.3L 4-cyl ·
`A` 4x2 · `A` = **2010** · `P` = **St Paul / Twin Cities plant** · serial `22613`. GVWR class 1C (1,814–2,268 kg).
**Transmission:** **5R44E 5-speed automatic, 2WD** — confirmed by H 13/12/26. The only auto offered on the
2.3L 2WD 2001–2011; 2002–2011 units are plug-and-play identical, shared with Mazda B2300.
Door-jamb **TRANS** box code **D**.
**Destination:** Abossey Okai, Accra
**Prior spend:** £600 already sent to fix the pickup (2026) — no record of what it bought.

> **CONFIRMED 13/12/26: AUTOMATIC — 5R44E.** Nothing further is unknown on the vehicle side.
> The remaining unknown is whether the box is actually failed or the fault is a valve body / solenoid pack.

---

## 1. Quoted today (H's figures — treated as real)

| Item | GH₵ | Note |
|---|---|---|
| Tow Accra → Abossey Okai | **1,500** | must be a **flatbed / low-loader** |
| Replacement gearbox | **15,000** | price assumes the box is **in stock today** |
| **Core subtotal** | **16,500** | |

## 2. Still to buy — the items not yet priced

### Both auto and manual
| Item | Estimate GH₵ | Why it can't be skipped |
|---|---|---|
| **ATF — MERCON V only** | 1,100–1,700 (~9–10 L total; ~4–5 L pan drain) | Filled by spec and temperature. **Never Dexron** — it will kill a 5R44E |
| Engine oil + filter | 350–500 | Usually changed when the box is out and the car has been sitting |
| Rear crank / main seal | 80–150 | 100-cedi part behind a 1,500-cedi labour bill — always replace |
| Gearbox mount | 150–350 | Worn mounts are why the second box fails |
| **ATF cooler + lines flush** | 150–400 | **Debris from the old box kills the new one. Number-one cause of repeat failure.** |
| Consumables: sealer, bellhousing/exhaust bolts, exhaust gasket, brake cleaner | 200–400 | Snapped bolts are the usual stall |
| Labour (R&R) | 800–1,500 | Auto/4x4 at the top of that range |

### Automatic only
| Item | Estimate GH₵ |
|---|---|
| Internal filter / screen + pan gasket | 250–600 |
| Torque converter bolts + confirm converter comes **with** the box | 0–400 |
| TCU adaptation / codes reset with a scanner | 100–250 |

### Manual only — **NOT APPLICABLE** (automatic confirmed)

### Realistic all-in
| | GH₵ |
|---|---|
| Quoted core | 16,500 |
| Parts + fluids + labour (est.) | 2,800–4,600 |
| Contingency (10%) | ~2,000 |
| **Budget to be safe** | **≈22,000** |

---

## 3. Before the truck moves — in this order

1. **Photograph the VIN plate and the gearbox tag** on the old unit. Buy the new box by **part number/code, not by "Ranger"** — US-spec parts are scarce in Ghana and "it fits a Ranger" is how people lose 15,000.
2. **Confirm the diagnosis.** Has anyone pulled fault codes? A 15,000 box on an undiagnosed auto can be a solenoid pack, a loom, or a sensor. If no scan was done, spend 150–250 on a diagnostic first.
3. **Confirm the tow is a flatbed.** A rope or wheel-lift tow on an automatic with the rear wheels turning will destroy the replacement before it is fitted. Ask the driver, don't assume.
4. **Confirm the fitter is at the same place as the seller.** Abossey Okai is a parts market; fitting happens in the yards behind the shops, and many have no lift. A pickup gearbox needs a lift or pit. If the workshop is elsewhere, that is a **second 1,500 tow**.
5. **Ask where the truck sleeps.** Overnight parking at the market is a risk — gearboxes and tools walk.
6. **Terms:** 50% on the box, balance after it drives. Written receipt with the box's serial/tag, and a warranty in writing — 7 days minimum, engine-and-gearbox shops there will do this if asked before payment.
7. **Keep the old gearbox.** Core value ~1,000–2,500 as scrap/rebuildable, and it is your only evidence if the new one fails.
8. **Drain and keep a sample of the old ATF** and look for metal/glitter — that single look tells you whether it was mechanical or electrical, and it is free.

## 4. Money reality — this is the actual constraint

- Collected cash this week: **~2,235 GH₵** (`CFO_DASHBOARD.md`, week to 12/12).
- Even if the unpaid 1,230 (Obuasi Stanley knives) and the 300 laptop balance land, that is **3,765 GH₵**.
- Job is **≈19,500–22,000**. **Gap ≈ 16,000–18,000.**

Options, in order of preference:
1. **Fund from stock, not from trading cash** — the four highest-value lines already loaded in the WhatsApp queue are KitchenAid mixer 5,400, Adexa panini grill 5,160, Anycubic 3D printer 4,800, cowhide rug 2,160 = **17,520 if all sell at asking**. Three of the four cover the job.
2. Chase the 1,230 invoice and the 300 laptop balance today — real money, already earned.
3. Delay the gearbox until the tow + diagnostic are done, so you are not paying market rent on a truck sitting in a yard.

## 4A. Reading the fault codes — what machine and what codes

**Machine: any OBD-II scan tool.** A 2010 Ranger is fully OBD-II; 16-pin port under the driver's side dash,
left of the steering column near the kick panel. On this truck the **PCM runs both the engine and the
transmission** — there is no separate TCM — so transmission codes come out of that same port.

| Route | Cost | What it gives you |
|---|---|---|
| **ELM327 dongle + FORScan** (Android app ~$5, Windows free) | GH₵120–300 for the dongle | **Best value for Ford.** Reads PCM/TCM transmission codes, ABS, SRS, live data, and can reset the trans adaptive learning. Get a **switchable** ELM327 (HS-CAN/MS-CAN) — the cheapest fixed ones sometimes refuse to talk |
| Shop with **Autel MaxiCOM / Launch X431** | GH₵100–250 as a service | Same codes, and they will already have it at Abossey Okai |
| Ford dealer **IDS / FDRS with VCM** | Dealer rates | Dealer-level only — overkill |

**Tell the shop: "read every module, not just the engine."** Then look for:

| Code | Meaning |
|---|---|
| **P0700** | Transmission control system fault — the flag that more trans codes follow |
| **P0731–P0735** | Gear ratio incorrect in 1st–5th — the classic symptom set |
| **P0740 / P0741 / P0743** | Torque converter clutch — slipping or circuit |
| **P0750 / P0755** | Shift solenoid A / B |
| **P0715 / P0720** | Turbine / output shaft speed sensor |
| **P0712 / P0713** | Fluid temperature sensor circuit |

**Read this before you spend 15,000:** the 5R44E's known failures are **valve body bore wear, the shift
solenoid pack, and 2-3 cut-loose** — all of which are a **GH₵2,000–5,000 fix with the box still in the
truck**, not a replacement. A code reader plus a **line pressure test** (a gauge, not a scanner) is what
tells the two apart. If nobody has done that, the 15,000 is a guess.

**Free check first:** the 5R44E has a dipstick. Pull it — level, colour, and smell (burnt = clutches,
milky = cooler/water) costs nothing and is 60 seconds.

### Is the Laser Tools 7728 good enough? — Yes to read codes, no to diagnose

The 7728 supports **CAN, VPW, PWM, ISO and KWP2000**, and a 2010 Ranger talks **CAN** — so it will connect.
Crucially the 5R44E has **no separate TCM**: every transmission DTC (P0705–P0794, P17xx) is stored in the
**PCM** and answered on the same OBD-II port, so the 7728 will display them.

What it **cannot** do, and why it doesn't finish the job:

| Limit | Consequence |
|---|---|
| No Mode 22 live data (8-char × 2-line display, read/clear only) | Cannot watch TFT, TR-sensor voltage, EPC pressure or slip — the exact numbers that separate a valve body from a worn box |
| No solenoid activation tests | Cannot prove a shift solenoid is dead |
| Powertrain only — no ABS/SRS/IC module access | Fine here, but no network faults (e.g. U-codes) beyond the PCM |
| No adaptive reset | Shop will need their own tool after fitting anyway |

**Rule: read the codes, write them down, do NOT press erase.** Clearing wipes the freeze-frame data the
shop needs and forces a full drive cycle to set them again.

## 4B. If it really is the box — what to buy

- **5R44E, 2WD tail housing**, from a **2001–2011 2.3L Ranger or Mazda B2300**. 2002–2011 are interchangeable.
- **Not** a 5R55E — that is the 4.0 V6 unit. Same main case, **different bellhousing** (Cologne V6 bolt
  pattern, extra reinforcement bolt hole) and a visibly larger torque converter. Look at the bellhousing
  before paying: it must match the 2.3 Duratec pattern.
- Get the **tag numbers** off the donor box — the 5R44E family runs tags `1L5P-CA, 2L5P-CB, 4L5P-CA,
  5L5P-CA, 6L5P-CA, 7L5P-CA, 8L5P-CA`.
- Sense check on the 15,000: a US **remanufactured** 5R44E lists at **$2,100–2,500 plus a core charge**
  before freight and duty. So 15,000 for a good used local box is not outrageous — but that is exactly why
  the tag numbers and a short warranty matter.

## 5. Open questions back to H

1. **Is the 15,000 box physically in Abossey Okai today**, or is it "we will find one"?
2. **Has a diagnostic been done**, or is the gearbox a guess?
3. What failed — no drive at all, slipping in one gear, or no reverse? (each points somewhere different)

---

## 6. WhatsApp message for the 5R44E seller (ready to send — 13/12/26)

### Short first ping (gets a reply)

> Good day. Do you have an automatic gearbox for a 2010 Ford Ranger 2.3 petrol, 4-cylinder, **2WD**?
> The box is the **5R44E** — same as Mazda B2300 2.3 (2001–2011). Not the 4.0 V6 one.
> If you have it, send me a photo of the tag on the box and your price. Thank you.

### Full message (send once they say they have one)

> Good day. I need a complete automatic gearbox for a **2010 Ford Ranger, 2.3 petrol 4-cylinder, 2WD
> (rear wheel drive only)**. VIN: 1FTKR1AD0APA22613
>
> The box must be the **5R44E 5-speed automatic** — the unit used in 2001–2011 Ranger / Mazda B2300 2.3.
> Important: I need the **2WD version**, not the 4x4 one. And it must be the **2.3 4-cylinder bellhousing**,
> not the 4.0 V6 (5R55E) — the bellhousing shape is different.
>
> Please send me:
> 1. Photo of the metal tag on the gearbox (numbers like 1L5P-CA, 2L5P-CB, 4L5P-CA … 8L5P-CA)
> 2. Photo of the bellhousing bolt pattern
> 3. Photo of the tail housing and output shaft
> 4. Photo of the torque converter, if it comes with the box
> 5. Which vehicle it came from, and the mileage on that vehicle
> 6. Your price — and tell me if the torque converter and dipstick tube are included
>
> Also please confirm:
> - Is it **tested and working**? How did you test it?
> - What **warranty** do you give, in writing, and for how many days?
> - Can you deliver to [address]? Cost?
> - Do you have a fitter who can install it, or do I arrange my own?
>
> Payment: **50% when I collect, balance after the box is fitted and the truck is driving.**
> I will need a written receipt with the box tag number on it.

### Before sending money — non-negotiables

1. Never pay on photos alone — see the box in person and read the **tag** yourself.
2. Compare the bellhousing shape against your old box **before** paying.
3. Warranty **in writing**, with the tag number on the receipt.
4. If they cannot tell you which vehicle it came from, walk away.
5. Still do the dipstick + codes first — if it is a valve body fault this message is unnecessary.
