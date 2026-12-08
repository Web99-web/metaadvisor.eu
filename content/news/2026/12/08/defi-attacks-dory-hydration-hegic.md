---
title: 'Three new DeFi attacks: Dory, Hydration and Hegic lose $6.42 million'
slug: defi-attacks-dory-hydration-hegic
date: '2026-12-08T11:18:34+01:00'
draft: false
category: crypto
translationKey: defi-hacks-dory-hydration-hegic-2026
editorial_source: SlowMist; DefiLlama; PublicAML; preliminary security analyses (verify original reports before publication)
source_url: ''
author: Metaadvisor.eu
image_url: /images/hack/Hack-Dory-Hydration-Hegic.jpg
featured_image: /images/hack/Hack-Dory-Hydration-Hegic.jpg
image: /images/hack/Hack-Dory-Hydration-Hegic.jpg
thumbnail: /images/hack/Hack-Dory-Hydration-Hegic.jpg
image_alt: 'Three new DeFi attacks: Dory, Hydration and Hegic lose $6.42 million'
image_credit: Metaadvisor.eu
tags:
- DeFi
- Cybersecurity
description: Three decentralized finance security incidents raise renewed questions about protecting user funds and administrative keys.
summary: Three decentralized finance security incidents raise renewed questions about protecting user funds and administrative keys.
categories:
- crypto
localization_review_sha256: "7afc22bc3c19b5c216cd2a898c8bd69baa46bf816a52b76e12eb4c00d0a4e6a0"
---

*The cover image is illustrative.*

**Three security incidents in decentralized finance were recorded within just a few days. Preliminary estimates put combined losses from attacks on Dory, Hydration and Hegic at approximately $6.42 million. The incidents raise renewed questions about smart contract security, administrative keys and the protection of user funds.**

As the global cryptocurrency market attempts to recover from the early December sell-off, decentralized finance protocols are facing fresh security incidents. Three projects suffered attacks between December 3 and 6, with preliminary analyses pointing to different elements of blockchain infrastructure: smart contracts, price data validation and administrative privileges.

| Protocol | Date | Estimated loss |
|---|---|---:|
| Hydration | Dec 3, 2026 | $2.23 million |
| Dory | Dec 6, 2026 | $2.31 million |
| Hegic | Dec 6, 2026 | $1.88 million |
| **Total** | | **$6.42 million** |

These are initial estimates before any recovery or compensation, not final net losses.

## Dory: thousands of user addresses affected

According to preliminary reports on the Arbitrum-based Dory project, the December 6 incident affected DORY tokens across approximately 2,250 user addresses. Security analyses also report the creation of one million additional tokens and their sale through a decentralized exchange, with estimated proceeds of approximately 2.31 million USDC for the attacker.

The incident has been linked to a rewards distribution contract, although the full technical cause still needs confirmation. It is particularly important to distinguish unauthorized transfers of tokens through a smart contract from compromise of users' private keys. An affected token does not automatically mean that all other assets at the same address are at risk.

## Hydration: a collateral valuation problem

Hydration, a decentralized finance protocol in the Polkadot ecosystem, reportedly lost approximately 1,421 ETH on December 3, valued at $2.23 million at the time. The incident has been linked to faulty validation of cross-chain data concerning the value of assets used as loan collateral.

Reliable collateral valuation is fundamental to decentralized lending markets. If a system accepts an incorrect asset valuation as loan security, the actual collateral value can be substantially lower than the resulting liability. According to available reports, the protocol halted affected operations, took security measures and offered a bounty for the return of funds.

Subsequent blockchain analysis links some of the funds to Tornado Cash. Use of that protocol alone does not establish a connection between the attack and the cryptographic warning concerning the BN254 curve.

{{< support1 >}}

## Hegic: suspected administrative key compromise

The latest incident concerns Hegic, a decentralized options trading protocol on Arbitrum. Preliminary analyses dated December 7 estimate that approximately $1.88 million was drained from several protocol funds.

| Asset | Estimated amount |
|---|---:|
| USDC.e | 1,580,000 |
| USDC | 300,000 |
| **Total** | **1,880,000** |

Preliminary findings indicate a possible compromise of an administrative address with elevated privileges. Reports mention the operating treasury, insurance fund, hedging fund and staking. A complete official technical explanation of the cause, scope and possible user compensation still needs confirmation.

## Why administrative privileges pose a security risk

Many decentralized protocols retain administrative privileges to upgrade contracts, manage funds or halt operations in an emergency. If extensive privileges are concentrated in a single address, compromise of one key can have serious consequences for the entire system. Multisignature controls, limited privileges, delays on sensitive transactions and independent security audits can reduce these risks.

## Are the incidents related to artificial intelligence?

The attacks occurred amid heightened concern about cryptographic security. However, there is no confirmed evidence that the Dory, Hydration or Hegic incidents involved quantum computers or new AI-enabled cryptanalytic methods. Smart contract flaws, access controls and administrative key protection present distinct security challenges.

{{< support2 >}}

## Our perspective (Metaadvisor)

The three incidents demonstrate why decentralized finance security depends on more than cryptographic algorithms. Reliable data validation, limited administrative privileges and smart contract security are equally important. Particular attention should be paid to distinguishing estimated gross losses from actual net losses after any recovery, and preliminary technical findings from officially confirmed causes.

**Follow Metaadvisor.eu for independent AI, technology, business and financial market news and analysis.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** This content is informational and does not constitute financial, investment or legal advice.
