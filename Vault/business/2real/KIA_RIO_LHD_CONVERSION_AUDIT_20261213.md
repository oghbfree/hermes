# Kia Rio — LHD Conversion Audit (post-mortem of Dan's fit)
**Created:** 13/12/26 · **Vehicle:** 2017 Kia Rio YB First Edition 1.0 T-GDi 118bhp ISG 5dr
**VIN:** KNADC511LH6066069 · **Reg:** LN67VYR (UK RHD → converted LHD in Ghana)
**Counterparty:** **Dan, +233 24 989 2219, Abossey Okai — sold the dashboard AND did the conversion**
(same man; our own June research flagged him as "dashboard dealer + RHD→LHD fitter" and warned that no
single supplier had been confirmed for both jobs)

## 🛑 DRIVING STATUS: DO NOT DRIVE

Reasons, in order of seriousness:

1. **Fabricated cross-car beam** carrying the steering column and pedals. RHD and LHD cars have **different
   part numbers** for this beam because the column, pedal bracket and airbag mounts sit in different places.
   A fabricated beam means the column and pedal geometry are approximations.
2. **Pedals sitting too high** = wrong pedal geometry. Brake pedal ratio, travel and effort are changed.
   A pedal that is too high can hit the floor before full braking, or bind against the carpet/footwell.
3. **Blower motor protruding into the footwell** — a physical obstruction a pedal can catch on. The HVAC case
   is the wrong one for the car's new handedness; the blower belongs behind the glovebox.
4. **Airbag mounting onto a fabricated beam** is unverified. SRS warnings are on. An airbag that cannot
   deploy, or deploys from a home-made bracket, is a hazard, not a feature.

Do not let anyone drive this until items 1–3 are resolved. This is not a warning-light problem.

## What was actually done wrong

| Defect | Why it happened | Correct part / fix |
|---|---|---|
| **Low-spec dashboard fitted** | Bought on price at 5,000 (Dan/Emmanuel, 06/06/26). Our February note had already warned the dash must be the high-spec First Edition/EX/S type with wide centre vents | High-spec LHD dash, or accept a lower trim but re-home every switch |
| **Original cross-car beam not supplied with the dash** | The seller sold plastic only. The beam, HVAC case and pedal box are separate parts and were not in the deal | **LHD cross-car beam** matching this body |
| **Beam fabricated, RHD positions not mirrored** | No LHD reference part to copy | LHD beam + LHD pedal box + LHD column bracket |
| **HVAC case/blower in RHD position** | Case is handed. LHD puts the blower behind the glovebox; here it juts into the footwell | **LHD HVAC case + blower** |
| **Switches have no home, connectors taped behind the dash** | Low-spec dash has no apertures for ISG, LDWS, etc. | High-spec dash, or relocate switches with a proper sub-loom |
| **Passenger window switch dead** | Master switch is in the driver's door; after conversion the driver's door changed sides. Donor door card / switch module pinout doesn't match | Correct LHD driver's door switch module + door loom check |
| **Head unit dead since conversion** | Likely power/CAN, not a dead unit: AVN needs permanent 12V + ignition 12V + ground + CAN wake. Low-spec dash loom may not even carry the AVN connector | **Test the unit on the bench first** — do not buy a replacement yet |
| **Many warning lights** | Low-spec/other-market cluster, SRS not connected, steering angle sensor not recalibrated after the rack swap, LDWS camera with no cluster to talk to | Full module scan + SAS/EPS calibration after the mechanical work is right |

**The LDWS icon is a symptom of the cluster/dash mismatch, not a fault in its own right** — and it is the
least important light on that dash.

## The single structural problem

A conversion needs **one complete LHD donor**: dash shell **+ cross-car beam + HVAC case + pedals + column
bracket + loom + cluster + head unit + front door cards**, all from the same handedness. Buying the plastic
shell alone and fabricating the metal is what has happened here, and no amount of patching fixes geometry.

## Three ways forward

### Option A — Do it properly (correct, most expensive)
Buy a **complete LHD front cut / half-cut** of a 2018+ Kia Rio YB (US or European breaker, or a local LHD
scrap car) and swap the whole assembly: dash, beam, HVAC, pedal box, column, dash/floor loom, cluster, head
unit, front door cards. Then SAS/EPS calibration and a full scan.
*Needs: a quote for the donor assembly + shipping/clearing, and fitter labour.*

### Option B — Patch what's visible (cheapest today, worst value)
Re-home the harness, fix the window switch, chase the head unit's power/CAN, lower the pedals as far as the
fabricated beam allows. Leaves the wrong beam, wrong HVAC and low-spec dash. **Does not make the car safe**
and will be paid for twice.

### Option C — Exit (probably the cheapest route to what you actually want)
Sell as-is / for spares — a 2017 1.0 T-GDi has real value in Ghana even with a botched conversion, and the
water-damage history is already in the file. Put the money into a **locally available LHD car**, which is the
standing gap in the vehicle strategy ("no working car in Ghana currently — critical gap").
*Needs: a realistic local price for the car as it stands, and the price of a comparable LHD car.*

## Leverage with Dan

He sold a dash **to a spec we had already written down** and then fitted it with a fabricated beam. That is
one counterparty for the whole failure — useful, because it is his parts and his labour.

Ask for, in writing, one of:
- the **LHD cross-car beam + LHD HVAC case + LHD pedal box** from a matching donor, fitted, at his cost; or
- refund of the 5,000 dash plus the conversion labour.

Take photographs of every defect first: pedal height against a tape measure, blower in the footwell, taped-up
connectors behind the dash, the fabricated beam, the warning lights.

## Spend cap until the decision is made

**Nothing more on parts.** No head unit, no cluster, no sensors. The next money spent should be either a
donor quote (Option A) or a sale valuation (Option C).
