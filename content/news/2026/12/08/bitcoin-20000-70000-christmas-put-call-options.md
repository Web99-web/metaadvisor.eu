---
title: 'Bitcoin from $20,000 to $70,000: What Do Christmas PUT and CALL Options Reveal?'
slug: bitcoin-20000-70000-christmas-put-call-options
date: '2026-12-08T11:18:34+01:00'
draft: false
category: crypto
translationKey: bitcoin-christmas-put-call-options-2026
editorial_source: Deribit; Castle Labs; MarketRiver; OnchainBeat; Curvature Labs; MetaAdvisor calculations (market snapshots require verification)
source_url: ''
author: Metaadvisor.eu
image_url: /images/daily-charts/BTC-PUT-CALL-financial-options.jpg
featured_image: /images/daily-charts/BTC-PUT-CALL-financial-options.jpg
image: /images/daily-charts/BTC-PUT-CALL-financial-options.jpg
thumbnail: /images/daily-charts/BTC-PUT-CALL-financial-options.jpg
image_alt: 'Bitcoin from $20,000 to $70,000: What Do Christmas PUT and CALL Options Reveal?'
image_credit: Metaadvisor.eu
tags:
- Bitcoin
- Options
description: How Bitcoin PUT and CALL options work, what open positions reveal and why Christmas expiry is not a BTC unlock.
summary: How Bitcoin PUT and CALL options work, what open positions reveal and why Christmas expiry is not a BTC unlock.
categories:
- crypto
weight: 1
priority: 1
localization_review_sha256: "1c518c31bb7e23c25545c47ba3ac21d235e340a84eba7e1ee8c684e6023bcdef"
---

*The cover image is illustrative.*

**A major group of Bitcoin options expires on Deribit on Christmas Day, December 25, 2026. Market snapshots used for this analysis show notional value increasing from about $9.1 billion to $9.64 billion. Significant open PUT positions sit at strikes from $20,000 to $50,000, while selected CALL strikes extend beyond $70,000 to $120,000. These are contractual strike prices, not a forecast trading range for Bitcoin.**

## What are financial options?

An option gives its buyer the right, but not the obligation, to buy (CALL) or sell (PUT) an asset at a predetermined strike price. The buyer pays a premium, while the seller assumes an obligation if the option has value at exercise. Expiry determines when the contract ends. Open interest measures outstanding contracts; notional value measures financial exposure. Neither represents the premiums paid.

| Option type | Buyer’s right | Typical purpose |
|---|---|---|
| PUT | Sell at the strike price | Downside protection or speculation on a decline |
| CALL | Buy at the strike price | Exposure to rising prices |

## PUT options: protection against a decline

Assume Bitcoin is worth $47,500 today. An investor owns one BTC purchased at that price and pays an illustrative $1,000 premium for a PUT covering one BTC, with a $40,000 strike and expiry on December 25, 2026. The investor is not buying Bitcoin for $1,000, but paying for protection below $40,000. If BTC is worth $30,000 at expiry, the gross payout is $10,000 and the option result after premium is $9,000. Above the strike the option expires worthless; the standalone break-even price is $39,000.

| BTC price at Christmas | Gross payout | Option result after premium |
|---|---|---|
| 60,000 USD | 0 USD | −1,000 USD |
| 47,500 USD | 0 USD | −1,000 USD |
| 40,000 USD | 0 USD | −1,000 USD |
| 39,000 USD | 1,000 USD | 0 USD |
| 35,000 USD | 5,000 USD | +4,000 USD |
| 30,000 USD | 10,000 USD | +9,000 USD |
| 20,000 USD | 20,000 USD | +19,000 USD |
| 10,000 USD | 30,000 USD | +29,000 USD |

## How a PUT protects the overall investment

The investor spends $48,500 in total on Bitcoin and protection. Below $40,000, the PUT offsets each additional dollar of decline. At expiry, the combined loss in this simplified model is capped at $8,500, while the investor retains exposure to upside less the premium.

| BTC price at Christmas | BTC result | Option result after premium | Combined result |
|---|---|---|---|
| 60,000 USD | +12,500 USD | −1,000 USD | +11,500 USD |
| 47,500 USD | 0 USD | −1,000 USD | −1,000 USD |
| 40,000 USD | −7,500 USD | −1,000 USD | −8,500 USD |
| 35,000 USD | −12,500 USD | +4,000 USD | −8,500 USD |
| 30,000 USD | −17,500 USD | +9,000 USD | −8,500 USD |
| 20,000 USD | −27,500 USD | +19,000 USD | −8,500 USD |
| 10,000 USD | −37,500 USD | +29,000 USD | −8,500 USD |

![Total loss if BTC falls to $20,000](/images/daily-charts/bitcoin-options/put-protection-en.svg)


{{< support1 >}}

## CALL options: exposure to rising prices

Using the same initial BTC price of $47,500, another investor pays an illustrative $1,000 for a CALL covering one BTC, with a $60,000 strike and expiry on December 25, 2026. Buying an entire Bitcoin is unnecessary. If BTC reaches $70,000 at expiry, the gross payout is $10,000 and the result after premium is $9,000. Break-even is $61,000. At or below $60,000, the entire premium is lost. Uncovered option sellers can face considerably larger risks.

| BTC price at Christmas | Gross payout | Option result after premium |
|---|---|---|
| 30,000 USD | 0 USD | −1,000 USD |
| 47,500 USD | 0 USD | −1,000 USD |
| 60,000 USD | 0 USD | −1,000 USD |
| 61,000 USD | 1,000 USD | 0 USD |
| 65,000 USD | 5,000 USD | +4,000 USD |
| 70,000 USD | 10,000 USD | +9,000 USD |
| 80,000 USD | 20,000 USD | +19,000 USD |
| 100,000 USD | 40,000 USD | +39,000 USD |

## Try changing the outcome of PUT and CALL options

Move the slider to select a hypothetical Bitcoin price at Christmas and compare the results of two separately purchased options. The initial BTC price is $47,500, the PUT strike is $40,000, the CALL strike is $60,000 and the illustrative premium is $1,000 per option. The chart shows the result after the premium, not the value of the entire portfolio.

{{< btc-options-simulator >}}

## How is the premium determined?

The $1,000 premium in both examples is hypothetical, not a market quotation. Actual premiums depend on spot price, strike, time to expiry, expected volatility and supply and demand. The examples assume USD-denominated premiums and payouts and exclude fees; USD results can differ for BTC-denominated contracts.

## Where are open positions concentrated?

Selected snapshots show significant PUT concentration at $35,000, $40,000 and $45,000, and CALL positions at $60,000, $80,000, $100,000 and $120,000. Notional values in the tables use a common BTC reference price of $47,500, not the strike. Each outstanding contract has a buyer and a seller; open interest alone does not establish a directional view.

### Open PUT positions

| Strike price | Open positions (BTC) | Notional value (USD million) |
|---|---|---|
| 20,000 USD | 4,753.8 | 225.8 |
| 30,000 USD | 3,143.0 | 149.3 |
| 35,000 USD | 7,017.1 | 333.3 |
| 40,000 USD | 6,304.2 | 299.4 |
| 45,000 USD | 7,301.4 | 346.8 |
| 50,000 USD | 6,560.7 | 311.6 |

![Open PUT positions](/images/daily-charts/bitcoin-options/put-positions-en.svg)


### Open CALL positions

| Strike price | Open positions (BTC) | Notional value (USD million) |
|---|---|---|
| 60,000 USD | 7,000.3 | 332.5 |
| 65,000 USD | 3,314.7 | 157.4 |
| 70,000 USD | 3,679.2 | 174.8 |
| 80,000 USD | 8,248.9 | 391.8 |
| 90,000 USD | 5,555.0 | 263.9 |
| 100,000 USD | 6,344.1 | 301.3 |
| 120,000 USD | 5,682.5 | 269.9 |

![Open CALL positions](/images/daily-charts/bitcoin-options/call-positions-en.svg)


## Protection against an extreme decline

A fall from $47,500 to $20,000 would represent a 57.9% decline. Buying a $20,000 PUT may insure against an extreme event rather than predict that it will happen. Like home insurance, a relatively small premium can protect against a severe loss. Declines to $35,000 and $30,000 would amount to 26.3% and 36.8%, respectively.

| Strike price | Change from reference price of $47,500 |
|---:|---:|
| 20,000 USD | −57.9% |
| 30,000 USD | −36.8% |
| 35,000 USD | −26.3% |
| 40,000 USD | −15.8% |
| 45,000 USD | −5.3% |
| 60,000 USD | +26.3% |
| 70,000 USD | +47.4% |
| 80,000 USD | +68.4% |
| 100,000 USD | +110.5% |
| 120,000 USD | +152.6% |

## Implied volatility

The December 6 snapshot showed implied volatility of 105.6% for the observed PUTs versus 89.2% for comparable CALLs, a difference of 16.4 percentage points. Higher implied volatility can indicate more expensive downside protection. It is an annualized measure of expected fluctuations, not the probability of a decline.

## Growth in notional value

Notional value can increase with the BTC price even without new contracts. Open interest measured in BTC therefore matters as well. The snapshots were not collected at exactly the same time.

| Date | Open positions (BTC) | Value (USD billion) |
|---|---|---|
| 06.12.2026 | 198,059 | 9.10 |
| 07.12.2026 | 198,735 | 9.58 |
| 08.12.2026 | 203,412 | 9.64 |

![Christmas options notional value](/images/daily-charts/bitcoin-options/notional-en.svg)


## What does Max Pain mean?

Max Pain of approximately $65,000 is the price at which total gross payout to buyers of the observed options would be lowest at expiry. It is neither a price forecast nor an obligation for the market to approach that level.

## Expiry is not a Bitcoin unlock

Expiry on December 25 at 08:00 UTC (09:00 in Zagreb) does not unlock more than 200,000 BTC. Options are financially settled according to their contract specifications; the full notional BTC amount is not automatically delivered. Adjustments to hedges in spot and futures markets may amplify moves in either direction, especially if holiday liquidity is thin.

{{< support2 >}}

## Our perspective (Metaadvisor)

The key is to distinguish notional exposure from money actually spent and portfolio protection from speculation. The concentration of PUTs at $35,000 deserves attention but does not establish a future decline. MetaAdvisor is tracking open interest, premiums and liquidity through expiry.

**Follow Metaadvisor.eu for independent AI, technology, business and financial market news and analysis.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** This content is informational and does not constitute financial, investment or legal advice.
