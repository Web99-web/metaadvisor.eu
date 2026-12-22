---
title: "Aave and Morpho: hundreds of millions of dollars exposed to USDe, with large borrowing positions close to liquidation"
slug: "aave-morpho-usde-concentration-risk-near-liquidation"
date: "2026-12-21T22:30:00Z"
category: "crypto"
translationKey: "aave-morpho-usde-concentration-risk-2026-12"
editorial_source: "Primarni: LlamaRisk – Risk Stewards: Add and Draw Cap Increases on Aave V4, 21.12.2026.; Primarni: LlamaRisk – Risk Stewards: Cap Changes on Aave V4, 3.12.2026.; Primarni: Morpho – dokumentacija protokola i izoliranih tržišta; Primarni: Morpho – dokumentacija likvidacija; Podaci tržišta: MorphoWatch – stablecoin markets; Vremenski presjek pojedinačnih pozicija: MetaAdvisor DeFi Whale Watch, 21.12.2026. u 08:32 CET."
source_url: "https://governance.aave.com/t/risk-stewards-add-and-draw-cap-increases-on-aave-v4-2026-12-21/26819"
author: "Metaadvisor.eu"
image_url: "/images/defi/Aave-Morpho-USDe-Concentration-Risk.jpg"
featured_image: "/images/defi/Aave-Morpho-USDe-Concentration-Risk.jpg"
image: "/images/defi/Aave-Morpho-USDe-Concentration-Risk.jpg"
thumbnail: "/images/defi/Aave-Morpho-USDe-Concentration-Risk.jpg"
image_alt: "Illustration of concentration risk in USDe collateral on Aave and Morpho markets."
image_credit: "Metaadvisor.eu"
tags: ["Aave", "Aave V4", "Morpho", "Ethena", "USDe", "Avalanche", "DeFi", "Liquidation", "Health Factor", "Risk Management"]
description: "LlamaRisk highlights the dominance of one USDe borrowing position on Aave V4 on Avalanche, while monitored Morpho positions have very narrow safety margins."
summary: "LlamaRisk highlights the dominance of one USDe borrowing position on Aave V4 on Avalanche, while monitored Morpho positions have very narrow safety margins."
categories: ["crypto"]
localization_review_sha256: "74fd659f53576791b27b52b5b5635a5b87d2d1c7982dfa3435cc3a79b05d03db"
---

*The cover image is illustrative.*

**New data from Aave's official forum reveal an extreme concentration of Ethena USDe collateral on Avalanche. At the same time, MetaAdvisor's DeFi Whale Watch is monitoring large positions on Morpho markets where the safety margin before potential liquidation is very small. These indicators do not demonstrate a current collapse of USDe, but they warn how quickly changing market conditions can put pressure on a series of connected lending positions.**

On 21 December 2026, LlamaRisk published a proposal on Aave's governance forum to increase caps on several Aave V4 markets. Of particular interest is the Ethena Ecosystem Spoke on Avalanche, where one borrowing position holds almost all of the USDe collateral.

## USDe is not the same as dollars in a bank account

Ethena USDe is a synthetic dollar designed to maintain a value close to one US dollar. Its model includes collateral and hedging strategies against changes in market value, including the use of derivatives. This distinguishes it from the simple description of a stablecoin issued on a one-to-one basis against cash in a bank account.

Risks include the liquidity of collateral assets, the price and availability of hedging positions, derivatives funding rates, risks associated with custodians or other counterparties, and the cost and feasibility of redemption. On DeFi markets, access also takes place through additional smart contracts and price feeds (oracles).

If USDe trades close to one dollar, that does not necessarily mean a borrowing position using it as collateral has a wide safety margin. That margin is determined by the amount of debt, the loan-to-collateral ratio, the rules of the specific market and the prices used by the protocol.

## Aave V4: nearly all USDe collateral in one position

According to LlamaRisk's publication, 98.8 per cent of the permitted cap of 225 million USDe was used. This corresponds to approximately 222.3 million USDe across the entire market under consideration, or approximately the same amount in dollars assuming a price close to parity.

One position holds almost all that collateral and uses it to borrow USDt and USAT. Its health factor (HF) is approximately 1.06.

| Aave V4, Avalanche | Status/proposal |
|---|---:|
| Current USDe supply cap | 225 million |
| Utilisation | 98.8% |
| Total USDe cap used, calculated | 222.3 million |
| Proposed new USDe cap | 325 million |
| USDe cap increase | 44.4% |
| Current USDt borrowing cap | 185 million |
| Proposed USDt borrowing cap | 300 million |
| USDt borrowing cap increase | 62.2% |
| HF of the dominant position | 1.06 |

The precise amounts of collateral and debt belonging to the individual wallet have not been independently established. The 222.3 million figure refers to the entire market under consideration. A proposal to increase caps does not mean that another 100 million USDe has already been deposited or that another 115 million USDt has already been borrowed.

On 3 December, LlamaRisk had already reported approximately 120.88 million USDe on that market and a very tight health factor for the dominant position. Compared with today's aggregate, the market's exposure has increased by approximately 84 per cent. Without confirmed addresses and the complete transaction history, it cannot automatically be concluded that one and the same user was responsible for the entire change.

The publication also proposes a higher USDt supply cap on the main Spoke. The high utilisation of caps and the presence of one major liquidity supplier point to further concentration on the lender side as well, not just among borrowers.

{{< support1 >}}

## Morpho: narrow safety margins on separate markets

Morpho allows individual markets to be created with their own parameters, including the type of debt, collateral, price source and maximum loan-to-value ratio at which liquidation can be triggered, known as LLTV (liquidation loan-to-value).

According to a DeFi Whale Watch reading at 08:32 CET on 21 December:

| Market | Collateral | Debt | HF |
|---|---:|---:|---:|
| Base – USDe/USDC | $90.43 million | $82.19 million | 1.006 |
| Robinhood Chain – USDe/USDG | $105.08 million | $94.62 million | 1.016 |

MorphoWatch lists markets with USDe collateral and an LLTV of 91.5 per cent. Applying this parameter to the collateral and debt figures listed produces approximately the same health factors as the readings under observation: about 1.007 and 1.016.

This is a mathematical check of the internal consistency of the figures, not independent confirmation of the owner, position history or exact timing of every value listed. The original addresses and block numbers for the Morpho positions were not available for independent reconstruction. These amounts must therefore be presented as a time-specific finding from our monitoring, rather than individual debts officially confirmed by Morpho.

## How narrow is the margin before liquidation?

The health factor represents the ratio of the effective value of collateral, after applying the liquidation threshold, to the value of debt. When it reaches 1, the position is in principle exposed to liquidation, depending on the protocol's rules.

Assuming that only the collateral price changes proportionally, that debt and other conditions remain unchanged and that the oracle immediately reflects the change, the approximate margin of decline to the threshold is 1 − 1/HF.

| HF | Illustrative fall in effective collateral value to HF 1 |
|---:|---:|
| 1.06 | Around 5.66% |
| 1.006 | Around 0.60% |
| 1.016 | Around 1.57% |

For the two Morpho positions, this means the safety margin is very narrow. These are not, however, confirmed exchange liquidation prices. The outcome is influenced by oracle configuration, the exchange rate between collateral and debt, interest accrual, other assets in the position and changes in protocol rules.

There is no evidence that USDe lost parity on the date of publication by an amount sufficient to trigger the liquidations described. High indebtedness and a narrow margin indicate sensitivity to future stress, not that such stress has already occurred.

## What happens if several positions become risky at the same time?

In DeFi systems, liquidators can repay part of a problematic debt and acquire the corresponding collateral under the market's rules. If liquidity is sufficient, this helps maintain the protocol's solvency. If a large amount of collateral appears for sale on the market at the same time, the price may come under additional pressure.

The connection between several markets through the same asset can spread risk. Separate Morpho markets do not necessarily suffer identical losses, but they may be sensitive to the same decline in USDe's value or difficulties converting it.

Nor should it be assumed that the Aave and Morpho positions are owned by the same person or represent completely independent amounts of capital. Exposure can potentially be reused through multiple protocols, but that has not been demonstrated in this specific case.

{{< support2 >}}

## Our analysis (Metaadvisor)

The total collateral value alone is not enough to assess the safety of a lending market. It is necessary to monitor who controls large positions, the share accounted for by the largest borrower and liquidity supplier, how rapidly health factors change and how much collateral liquidators can actually sell under stressed conditions.

Increasing caps can allow markets to grow and attract new users. If a single exceptionally large user takes up most of the available capacity, it may also concentrate risk further. The cap increase itself does not prove that this will happen.

**The USDe case shows that even collateral designed to maintain a value close to one dollar can result in a highly sensitive borrowing position when the debt is sufficiently large.** That is why monitoring the stablecoin price alone is not enough; the lending structure surrounding it also needs to be monitored.

**Follow Metaadvisor.eu for independent news and analysis on technology, crypto assets and financial business.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** Amounts are time-specific snapshots. Proposed caps are not executed borrowing, and 222.3 million USDe refers to the entire Aave market under review. The Morpho positions were not independently reconstructed; a depeg and liquidations of the identified positions have not been confirmed.

<!-- Editorial sources (not displayed in the article):
https://governance.aave.com/t/risk-stewards-add-and-draw-cap-increases-on-aave-v4-2026-12-21/26819
https://governance.aave.com/t/risk-stewards-cap-changes-on-aave-v4-2026-12-03/26642
https://docs.morpho.org/learn/concepts/blue/
https://docs.morpho.org/learn/concepts/blue/liquidation/
https://morphowatch.com/stablecoins/
Vremenski presjek pojedinačnih pozicija: MetaAdvisor DeFi Whale Watch, 21.12.2026. u 08:32 CET.
-->
