---
title: "Satoshi's Bitcoin? Facts versus market panic"
slug: "satoshi-bitcoin-facts-vs-market-panic-2026"
date: "2026-12-05T13:22:00Z"
category: "crypto"
translationKey: "satoshi-bitcoin-facts-vs-panic-2026"
editorial_source: "Arkham Intelligence; BlockBeats; CoinDesk; Galaxy Digital; Mempool.space (editorial screenshots); Metaadvisor (MEXC price observations)"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/Satoshi-Bitcoin-Facts-vs-Panic.jpg"
featured_image: "/images/Satoshi-Bitcoin-Facts-vs-Panic.jpg"
image: "/images/Satoshi-Bitcoin-Facts-vs-Panic.jpg"
thumbnail: "/images/Satoshi-Bitcoin-Facts-vs-Panic.jpg"
image_alt: "Satoshi's Bitcoin? Facts versus market panic"
image_credit: "Metaadvisor.eu"
tags: ["Bitcoin", "Satoshi Nakamoto", "Blockchain", "Quantum Computing", "Crypto Markets"]
description: "50 BTC from 2009 were moved, but Satoshi's ownership remains unconfirmed. We examine the transaction, destination address and market panic."
summary: "50 BTC from 2009 were moved, but Satoshi's ownership remains unconfirmed. We examine the transaction, destination address and market panic."
categories: ["crypto"]
localization_review_sha256: "beb55b6607adcb160d7dacaaa3822b9d2dd18fc6cea57ac56e33b2f27b900ed3"
---

*The cover image is illustrative.*

**On December 5, 2026, the crypto market faced a new wave of fear after reports circulated that 50 bitcoins from the earliest period of the Bitcoin network had been moved, allegedly linked to its creator, Satoshi Nakamoto. While the transaction itself is confirmed on the blockchain, the identity of the owner has not been established. An examination of the destination address showed that the funds remained there at the time of our review, with no further transfers recorded.**

The news emerged at an exceptionally sensitive moment for crypto markets, following several days of heavy selling, warnings about the future security of cryptographic systems and announcements by technology companies accelerating their transition to post-quantum cryptography. According to editorial observations on MEXC, Bitcoin fell towards $41,000 on Saturday, approximately 30% below the $59,000 level preceding the current sell-off. This price has not been independently confirmed. The question is how much of the market reaction is based on facts and how much on interpretations, assumptions and fear.

## What actually happened to the 50 bitcoins?

On December 5, 2026, a transaction was recorded moving 50 BTC from a mining reward linked in available reports to block 30,178 of December 18, 2009. The reward had remained unspent for almost 17 years. Blockchain analytics platform Arkham Intelligence initially linked the address to Satoshi Nakamoto, after which the information spread through the media and social networks. Some posts claimed that the bitcoins came from block number 1, which the available data does not support.

According to subsequent reports, Arkham removed the label linking the address to Satoshi. The company believes the funds could belong to an early miner associated with other recent transfers of old bitcoins. The owner's identity has not been established, and an analytics platform's label is not proof of ownership.

## MetaAdvisor: Where were the bitcoins transferred?

The publicly accessible blockchain explorer Mempool.space allows readers to examine the transaction amount, destination address, confirmations and balance. Our editorial screenshot shows the following information:

| Indicator | Value |
|---|---:|
| Transaction date | December 5, 2026 |
| Original mining reward | 50 BTC |
| Total input amount | 50.00002188 BTC |
| Transaction fee | 0.00001219 BTC |
| Amount transferred | 50.00000969 BTC |
| Value at the first review | $2,067,300.40 |
| Confirmations at the first review | 13 |
| Destination address type | P2WSH (SegWit) |
| Transactions at the destination address | 1 |

**At the time of our review, all 50.00000969 BTC remained at the destination address. No subsequent transfer was recorded.** This observation applies only to the time of the screenshot, not to the subsequent state of the blockchain.

A second editorial screenshot showed 15 confirmations, the same balance of 50.00000969 BTC, one confirmed unspent transaction output and no pending transactions. Its displayed value had risen to $2,094,650.41. The transaction contains five inputs: the original 50 BTC reward and four smaller amounts of 547, 548, 546 and 547 satoshis. These are inputs to a single transaction, not four separate new transfers. Their origin and purpose cannot be established from the screenshots alone; they may represent dust or previously received small payments. The combined inputs exceeded the original reward by 2,188 satoshis, of which 1,219 were paid as a transaction fee.

Destination address: `bc1qtsua306cz56dkgty77d6klr86sz0segh8sul8lcavrecclyn4xmsldkaul`

Readers can independently check the [destination address on Mempool.space](https://mempool.space/address/bc1qtsua306cz56dkgty77d6klr86sz0segh8sul8lcavrecclyn4xmsldkaul) and the [original transaction](https://mempool.space/tx/31fa458a6a5abf63a74c832ca904f2207a56cfa6fa1c8f73ff486e1f2dd93140).

{{< support1 >}}

## Was Bitcoin sold or simply moved?

The blockchain confirms that funds were moved, but it does not automatically reveal the owner's identity, the reason for the transaction or any business relationship between the sender and recipient. An owner can move funds between two personal wallets without a change in beneficial ownership. Possible reasons include replacing an old wallet, upgrading security, reorganising digital assets, preparing an inheritance or simply transferring funds to another address.

In the available information, the destination address has not been identified as belonging to a known crypto exchange. **There is no confirmation that these 50 bitcoins were sold, that ownership changed or that someone obtained the funds without authorisation.** Even if the original address were eventually proven to belong to Satoshi Nakamoto, that alone would not demonstrate a security incident. The owner may control their own private keys and simply wish to move their assets. Satoshi's identity and personal circumstances remain unverified.

**The contrast between the financial size of the transaction and the attention surrounding it is particularly striking. The transfer involved approximately $2 million, not billions, and no sale of those bitcoins has been confirmed. At our second review, all the funds still remained at the destination address.** Was the market reacting to an actual financial threat or to the appearance of Satoshi Nakamoto's name in headlines? A causal relationship between this transaction and the market decline has not been established.

## Why was Bitcoin moved to a newer address type?

The original mining reward uses the older P2PK (Pay-to-Public-Key) format, while the destination is a P2WSH (Pay-to-Witness-Script-Hash) address. With P2PK, the public cryptographic key is directly visible on the blockchain. With P2WSH, the conditions for spending the funds are represented by a cryptographic hash of the script, and the script itself is generally revealed only when the funds are spent.

P2WSH can support more complex spending conditions, including multiple digital signatures. The destination address alone does not establish which conditions the owner selected. Moving from an older format to a newer one could be a preventive security measure in the context of discussions about quantum computing. **However, P2WSH is not post-quantum cryptography.** A transfer to a newer address does not itself guarantee resistance to future quantum attacks.

## Was Arkham actually hacked?

Further uncertainty arose from reports alleging that hackers had compromised Arkham's systems and assigned false labels linking certain addresses to Satoshi. According to a subsequent statement reported by BlockBeats, Arkham denied claims of compromise and unauthorised label changes, urging users to verify information through its official channels.

Two separate unconfirmed claims therefore spread on the same day: that Satoshi had moved Bitcoin and that Arkham had been hacked. Neither claim is currently supported by sufficiently strong evidence.

## Approximately 6,500 old bitcoins activated since December 3

Today's transaction is not an isolated event. According to reported Arkham analysis, approximately 130 transfers of old mining rewards from 2009 and 2010 have been recorded since December 3, each involving 50 BTC. Similar transaction patterns were observed in 124 transfers, suggesting that a significant portion of the funds could belong to the same early miner.

| Indicator | Value |
|---|---:|
| Old mining rewards | Approximately 130 |
| Bitcoin per reward | 50 BTC |
| Total amount | Approximately 6,500 BTC |
| Transfers with similar patterns | 124 |
| Value at $41,000 per BTC | $266.5 million |

On December 4, CoinDesk reported the movement of 3,400 BTC from old mining rewards, valued at approximately $183 million at the time. Galaxy Digital interpreted similar transfers as possible preventive security activity. The activation of old addresses therefore need not mark the beginning of a mass sell-off; it may instead reflect an attempt by long-term holders to improve the security of their assets.

{{< support2 >}}

## Who benefits from market panic?

| Date | Event |
|---|---|
| December 2, 2026 | Warnings about the post-quantum security transition |
| December 3, 2026 | Bitcoin falls towards $51,000; Coinbase declares CODE RED |
| December 3-5, 2026 | Old mining rewards are activated |
| December 4, 2026 | Bitcoin falls below $50,000 |
| December 5, 2026 | Unconfirmed claims about Satoshi's wallet and an Arkham hack spread |
| December 5, 2026 | Bitcoin falls towards $41,000 according to MEXC observations |

Each of these developments may influence market participants, particularly during high volatility and leveraged trading. Negative news can trigger selling and forced liquidations, which may intensify selling pressure. Some participants may profit from short positions or from purchasing assets at lower prices.

It is legitimate to ask whether some participants exploit existing fear to encourage additional selling and create more favourable conditions for accumulation. However, proving manipulation requires establishing a connection between those spreading inaccurate information, their trading activities and their financial benefit. The timing of negative news and falling prices alone does not prove coordinated activity.

## Bitcoin has lost approximately 30% of its value

| Period | Selected market price |
|---|---:|
| December 2 | Approximately $59,000 |
| December 3, morning | $52,000 |
| December 3, MEXC decline | $50,818 |
| December 3, rebound | Approximately $54,000 |
| December 4, evening | $48,926 |
| December 4, 21:32 CET | $47,586 |
| December 5 | Approximately $41,000 |

These figures combine earlier market reports with editorial observations on MEXC; they are not continuous data from a single exchange. A decline from $59,000 to around $41,000 represents approximately 30.5%. In our [previous analysis](/news/bitcoin-below-50000-is-45000-next-2026/), we considered downside scenarios of $45,000, $40,000 and $35,000. According to the latest observation, the first level has been breached and the price has approached the second.

| Hypothetical price | Decline from $59,000 | Additional decline from $41,000 |
|---|---:|---:|
| $41,000 | 30.5% | - |
| $40,000 | 32.2% | 2.4% |
| $39,000 | 33.9% | 4.9% |
| $35,000 | 40.7% | 14.6% |

The lower levels represent hypothetical scenarios, not forecasts.

## Our take (Metaadvisor)

* **The transfer of 50 BTC is confirmed, but ownership by Satoshi Nakamoto is not.**
* **At the time of both editorial screenshots, all the transferred funds remained at the destination address.**
* The transfer involved approximately $2 million; no sale has been confirmed.
* The destination uses P2WSH and has not been identified as belonging to a known crypto exchange.
* Moving funds is not the same as selling Bitcoin.
* The activation of old wallets could reflect preventive security upgrades.
* Arkham's ownership labels are not conclusive proof of identity.
* No successful quantum attack on Bitcoin's cryptography has been publicly confirmed.
* **It is important to investigate who is accumulating Bitcoin during the sell-off and whether inaccurate information is linked to financial gain.**

It is particularly concerning how quickly unconfirmed information can become global financial news. The blockchain allows transactions to be publicly verified, but interpretations can be wrong, incomplete or misleading. **The blockchain confirms that Bitcoin was moved. It does not confirm that Satoshi sold it, that his wallet was hacked or that Bitcoin's cryptography was broken.** These are different claims requiring different evidence. During periods of high market volatility, distinguishing facts from assumptions is more important than ever.

**Follow Metaadvisor.eu for more independent news and analysis on artificial intelligence, technology, business and financial markets.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Disclaimer:** This content is for informational purposes only and does not constitute financial, investment or legal advice.
