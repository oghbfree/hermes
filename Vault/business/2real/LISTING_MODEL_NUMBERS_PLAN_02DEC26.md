# LISTING MODEL NUMBERS — AUDIT + PLAN (2 Dec 2026)

> ## ✅ APPROVED BY H — 2 Dec 2026 · "approve both and go"
> Title standard approved. Kyei photo session approved. Tier 0 executed.

**Goal (H):** every listing carries its model number so a buyer can check **spec compatibility**
before asking. Triggered by Remgee's LOTO padlock spec and Tete's welding list — both were
compatibility questions.

---

## 1. THE AUDIT — what the data actually holds

Scanned all **1,416 live Jiji listings** (title + description) with a model-number extractor:
`scripts/model_number_audit.py`

| Result | Count | % |
|---|---|---|
| **Model — HIGH confidence** (explicit "Model: X", or a known brand pattern: STHT, DT, PST, HGVC…) | **76** | 5% |
| **Model — machine-suggested, needs a human eye** (mixed quality, see below) | **218** | 15% |
| **No model identifiable from the data at all** | **1,122** | **79%** |

### ⚠️ Why the middle row is a review queue and not an answer

The generic heuristic produced genuine hits — `Bahco 317`, `BF-888S`, `MLP-813`, `HT50`, `Psj550g2` —
**and it also produced nonsense**: `Woven 100` (from "100% Cotton Rag Rugs"), `Headlamp 575` (from
"575 Lumens"), `Bed 180` (from "180 x 61 cm"), `Compressor 3523` from "Laser Tools Valve Spring
Compressor". Lumens, centimetres and wattages look exactly like model numbers to a regex.

**That is the proof of §5.** An automated title fill would have put "575" on a headlamp as its model.
The 218 go to a human before anything is written to a listing.

**Branded listings only: 431 — 76 carry a trustworthy model (18%), 355 do not (82%).**

### The 20 brands that matter

| Brand | Listings | Without model |
|---|---|---|
| Stanley | 147 | 125 |
| Halfords | 33 | 33 |
| Ingco | 26 | 21 |
| Bosch | 25 | 17 |
| Irwin | 25 | 21 |
| Parkside | 20 | 20 |
| Master Lock | 19 | 15 |
| Draper | 18 | 18 |
| **DeWalt** | **15** | **7** |
| Laser | 15 | 15 |
| Makita | 14 | 11 |
| Erbauer | 14 | 14 |
| Magnusson | 10 | 8 |
| Rolson | 10 | 10 |

### ⚠️ The honest constraint

**Model numbers cannot be inferred.** The extractor finds what is already written down; it cannot
know that a "DeWalt 18V XR Brushless Combi Drill" is a **DCD796** without reading the tool.
**Inventing one on a listing is a refund and a reputation problem** — the buyer checks the plate,
finds a different number, and the sale is dead.

So this is a **physical capture job**, not a text job. The data tells us exactly where to point the camera.

---

## 2. WHY IT PAYS — compatibility is the question buyers actually ask

Battery platform is the whole game for cordless tools. The listings mention platform only loosely:

| Platform mentions in titles | Count |
|---|---|
| 18V | 12 |
| 12V | 9 |
| 20V | 6 |
| MAX | 6 |
| XR | 3 |
| LXT | 3 |
| FlexVolt / CXT / 14.4V | 1 each |

**A buyer with DeWalt 18V XR batteries is not asking "is it a DeWalt" — he is asking "will my
batteries fit".** A model number answers that in one word. That is the difference between a chat
and a sale, and it is exactly what Remgee and Tete were doing.

---

## 3. THE TITLE STANDARD (proposed — approve or amend)

```
BRAND MODEL — key spec, condition
```

**Examples**
- `DeWalt DCD796 — 18V XR brushless combi drill, body only, UK used`
- `Makita DTD153Z — 18V LXT brushless impact driver, bare unit`
- `Master Lock A1107KAMKCLR — aluminium safety padlock, 38mm, 76mm shackle, keyed alike`
- `Stanley 1-15-122 — 12in enclosed-grip hacksaw, bi-metal`

**Description gets a fixed spec block** (same order every time, so it reads as one catalogue):

```
MODEL:        DCD796
PLATFORM:     18V XR (DeWalt) — takes all XR batteries
SPEC:         13mm chuck · 2-speed · brushless
CONDITION:    UK used — tested, works
COMPATIBLE:   DeWalt 18V XR / FlexVolt batteries
```

That block is what makes a listing **checkable** rather than descriptive.

---

## 4. THE PLAN — three tiers, cheapest first

### Tier 0 — normalise what we already have (no photos needed) ✅ can start now
**294 listings** already contain a model in the title or description. Rewrite them to the standard
format and add the spec block. **Zero risk, immediate lift** — these are the listings where a model
number is already being shown badly.

### Tier 1 — the 197 branded power tools, GH 91,845 of stock value
`MODEL_NUMBERS_TIER1.csv` — sorted by price, model missing.
This is where compatibility questions come from and where the money is: Makita 18V LXT, DeWalt 18V
XR, Parkside 20V, Ryobi ONE+, Bosch — every one is a battery-platform question.
**Method:** one photo session. Kyei photographs the **data plate** on each tool (usually the side of
the body or under the battery foot) plus the box label for boxed items. I read the photos, write the
model into the title and spec block.
**Cost:** one afternoon of Kyei's time. **Value unlocked:** GH 91,845 of stock becomes spec-checkable.

### Tier 2 — hand tools and locks: Stanley 147 · Halfords 33 · Irwin 25 · Master Lock 19 · Draper 18
Model is on the tool body or the blister card. Same photo method, lower urgency.

### Tier 3 — generic and unbranded
No model exists and none should be invented. These get **spec instead of model**: size, capacity,
voltage, thread. A buyer of a generic G-clamp needs "150mm / 6 inch", not a number.

---

## 5. THE ONE RULE

**A model number is only ever written from the object itself or the manufacturer's own label.**
Never from memory, never from a guess, never from what a similar item usually is. If the plate is
unreadable, the listing says `model not marked` — which is honest and still tells the buyer something.

---

## 6. FILES

| File | What |
|---|---|
| `2real-agent/MODEL_NUMBERS_AUDIT_02DEC26.csv` | all 1,416 listings: title · model · confidence · found via · in · price · url |
| `2real-agent/MODEL_NUMBERS_TIER1.csv` | the **197** branded power tools missing a model, highest value first |
| `scripts/model_number_audit.py` | rerun any time — reads the live scrape |

## 7. TIER 0 — EXECUTED 2 DEC 2026

Script: `scripts/model_tier0_build3.py` (strict gate) → `2real-agent/MODEL_TIER0_CONFIRMED.csv`

| Outcome | Count |
|---|---|
| Models confirmed against the shape gate | **229** |
| Model **already visible** in the listing title — nothing to do | **209** |
| Model **missing from the title** — append queued | **20** |

### ⚠️ TITLES ARE NOT RESTRUCTURED — EVER
An earlier version rebuilt titles in "BRAND MODEL — rest" form. It produced `Weber Weber 7183`,
`Black BDCDD12 — & Decker…` and `Top Craft TBS-205 — /1000`. **Rejected.** The only edit now
permitted is **appending `[Model X]`** to the end of an existing title. It cannot mangle a title that
is already earning, and it is reversible.

### The 20 appends (highest value first)
`DEWALT 18V XR Brushless Impact Driver Bare Unit [Model DCF787N]` · `DeWALT FlexVolt 250mm Mitre Saw
Blade 36T [Model DT99572-QZ]` · `Energizer Smart Voice-Activated Headlamp [Model HDED32]` · `Belkin
BoostCharge 4-Port Power Bank [Model BPB016btBK]` · `Luceco Solar Guardian Floodlight [Model
LEDSF4040]` · `Stanley Diamond Disc 2-Piece Set [Model STA38080]` · `DeWalt FlexTorq 10-Piece Bit Set
[Model DT70518T]` · `Stanley FatMax Connectable Bit Set TSTAK [Model STA88552]` · `Apple iPad 4
[Model A1460]` · `Master Lock Excell 54mm Padlock [Model M515EURDLH]` · `Master Padlock [Model
M15DLF]` · `Stanley FatMax Drill Bits 31pc [Model STA88540]` · `Magnusson Combination Pliers [Model
PL02]` ×2 · `Lenovo 120W USB Charger [Model PA-1121-72]` · plus 4 Stanley sanding packs.

## 8. TIER 1 — PHOTO CAPTURE STARTED 2 DEC 2026

**Kyei messaged** `3EB0A696C33DFFBCB7E1EE` with batch 1 of **12** items (of 197), instructions in
numbered one-action steps: whole tool · **close-up of the model plate** · label under the battery foot ·
send with the item number · **if there is no number, say "no number" — never guess.**

Batches of 12 follow on receipt, so the work is continuous rather than one 197-item mountain.