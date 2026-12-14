# Kia Rio — LDWS / Wiring Fault After LHD Conversion
**Created:** 13/12/26 · **Vehicle:** 2017 Kia Rio YB First Edition 1.0 T-GDi 118bhp ISG 5dr
**VIN:** KNADC511LH6066069 · **Reg:** LN67VYR · UK RHD → converted to LHD in Ghana
**Reported by:** electrician ("Paul's electrician") — LDWS icon lit, dash lacks full controls, wiring partly
unconnected, claims original Kia touch-screen head unit is needed from the UK

---

## 1. What our own records already said

| Record | Detail |
|---|---|
| `insights/vehicles-insights.md` | Water damage (ECU area), won't start, **ground connection problem**, ECU had WD40 applied, **clutch switch water damage**, immobilizer suspected, "wire powers not going through", starter cable corrosion. Abubakar on starter. Dig test booked £150 |
| `shopping-list.md` (LHD conversion list) | Dashboard **5,000** (Dan/Emmanuel, Abossey Okai 06/06/26) · Steering rack **1,700** + ends 300 (Ebo) · **Pedals + manual pedal box** · **Loom (wiring harness), LHD spec** |
| Same file, Feb warning | "Dashboard must be from high-spec US import (EX/S). **If Ghana dash has skinny vents, 7" screen won't fit without cutting plastic**" |
| `business/procurement/parts-sourcing/kia-rio-dashboard.md` | 2017 Rio 1.0 T-GDi UK spec RHD → LHD goal; dashboard + rack + pedals + **loom** listed as needed |
| `archive/personal-insights.md` / `vehicles-insights.md` | Push-start issue 3/10 times, battery strong, suspected starter relay (Feb 14) |

**Two of the three things the electrician is complaining about were logged as risks in February and were
never ticked off: the loom was never confirmed bought, and the dashboard was flagged as trim-sensitive.**

---

## 2. How the LDWS system actually works on this car (Rio YB)

Kia's own service data lists three components:

1. **LDWS ON/OFF switch** — on the driver's door-side panel / airbag area (left of steering wheel)
2. **Instrument cluster** — shows the LDWS lamp and the on/off + warning status
3. **LDWS Unit = MFC (multi-function camera)** — on the windscreen behind the mirror; handles LDWS, HBA, AEB

Switch on → LDWS lamp in cluster lights and the status shows in the cluster centre. Settings normally live
in **cluster User Settings**; Kia's own docs add "**some models access settings through Vehicle Settings in
the audio head unit**".

**What that means for the electrician's theory:**

| Claim | Verdict |
|---|---|
| "A lot of wires are not connected, causing the car to malfunction" | **Plausible and consistent with the records** — the LHD loom was never confirmed purchased, and this car already had ground/water-damage wiring faults |
| "The dash I have doesn't have the full controls" | **Almost certainly true** — the February note warned the cheap Abossey Okai dash may be a low-spec unit with skinny vents; a low-spec cluster has no LDWS menu |
| "No original Kia touch-screen controller is causing issues" | **Unproven and overstated.** The head unit is at most where *some* variants put the settings menu. It is **not** in the camera→cluster signal path. A missing head unit costs you a menu, not a working LDWS — and it cannot make the car malfunction |

**Conclusion: buying a head unit from the UK will not clear the LDWS icon.** Fix the harness/cluster match
first, then decide about the screen.

---

## 3. The likely root causes, in order

1. **Cluster mismatch.** If the LHD dashboard came with a different-market/trim cluster, it may not support
   LDWS at all — the camera then has nothing to configure it. Cluster is behind the wheel; a **UK-spec First
   Edition cluster** is the correct part, LHD or RHD.
2. **Harness mismatch.** The correct method is to reuse the car's **original UK loom** and fit the LHD plastic
   dash around it. If the converter used the *donor dash's* loom (different trim/year), pins don't match —
   exactly the "wires not connected" symptom.
3. **Camera not on the CAN / not calibrated.** MFC needs power, CAN and calibration after a windscreen or
   cluster disturbance.
4. **Pre-existing water damage** at the ECU/ground points — this car has form for it.

## 4. Do this, in this order — do not buy parts yet

| # | Action | Why |
|---|---|---|
| 1 | **Full multi-module scan** (Kia GDS at **Rana Motors**, the official Kia distributor — Accra/Graphic Road 054 431 0052, Spintex 055 656 5062, Tema 054 011 2200; enquiries 024 991 1444) or a Launch X431 with Kia software | Proves it in one hour. Look for **U-codes** (CAN loss between MFC and cluster), **C-codes** (camera), and LDWS live status |
| 2 | **Photograph the cluster part number** and the MFC part number | Tells you instantly whether the cluster is a low-spec/other-market unit |
| 3 | Get the **wiring diagram for this VIN** (Kia KGIS/ETM) and have the harness pin-outs compared | The only way to know *which* wires are unconnected and what they should feed |
| 4 | Decide: correct cluster, or re-pin the loom to the original harness | Both cheaper than a head unit |
| 5 | Only then, if a screen is still wanted | Buy the correct UK head unit — and expect **VIN/anti-theft coding with GDS**, not plug-and-play |

## 5. Costs to expect (get quotes, these are ranges not prices)

- Kia GDS diagnostic at a dealer: a diagnostic fee, ask before booking.
- Used UK-spec Rio cluster: modest second-hand money; must match First Edition/1.0 T-GDi.
- Loom repair / re-pinning by a competent auto-electrician: labour, not parts — the real cost here.
- Used UK head unit: the most expensive of the three and the least likely to fix anything.

## 6. The honest read

This is a UK car with **documented water damage, immobilizer history and a botched conversion** being fixed
by buying parts. Cap the diagnostic spend, get the scan + part numbers before spending another cedi on parts,
and if the harness has been cut about, price the job honestly before committing — a car with three unrelated
electrical histories can absorb money indefinitely.

**One question that changes the answer:** is the LDWS icon **amber** (fault) or **white/green** (system on)?
Amber = real fault. White = the system is simply switched on and the cluster is telling you so.
