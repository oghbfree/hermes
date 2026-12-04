# CHART OF ACCOUNTS

Fixed vocabulary. Categorise at entry, never re-categorise later.

## Streams — where income comes from

| Stream | Code | Currency | Description |
|---|---|---|---|
| 2Real trading | `2real` | GH₵ | Dome walk-ins, Jiji, WhatsApp, Facebook Marketplace |
| UK property | `uk-property` | £ | Rents from @14, @15, @19 |
| Farm | `farm` | GH₵ | Senya Beraku — currently paused |
| Other / one-off | `other` | either | Refunds, insurance, sale of assets |

## Accounts — where the money physically sits

| Account | Code | Currency |
|---|---|---|
| Cash at Dome (till + pocket) | `cash-dome` | GH₵ |
| MTN MoMo | `momo` | GH₵ |
| Ghana bank | `bank-gh` | GH₵ |
| UK current account | `bank-uk` | £ |
| UK savings | `savings-uk` | £ |

## Categories — income

`stock-sales` · `rent` · `refund` · `asset-sale` · `other-income`

## Categories — expense

| Category | Covers |
|---|---|
| `operating` | stock purchases, packaging, stall fees, warehouse rent, utilities |
| `payroll` | wages, salaries, NSSF, advances |
| `transport` | rider fees, Yango/Bolt, freight, container duty |
| `vehicle` | Kia Rio and other vehicle running costs |
| `property-uk` | mortgages, service charges, insurance, repairs, letting fees |
| `family` | Mum, kids, extended family, funerals |
| `personal` | H's own spend |
| `governance` | accounting, legal, registrations |
| `tax` | GRA / HMRC |

## Types

`income` · `expense` · `adjustment` (credits, write-offs, contra — **not cash**)

## Currency rule

One row, one currency. A GBP expense is never recorded in GH₵ — it carries `GBP` and any GH₵ figure is
a memo conversion at a rate stated in the report, never in the ledger.
