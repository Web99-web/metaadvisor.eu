---
title: "Lido moves $407 million in Ethereum following a cyber incident"
slug: "lido-moves-407-million-ethereum-cyber-incident"
date: "2026-12-26T22:00:00Z"
category: "crypto"
translationKey: "lido-407-million-eth-stake-migration"
editorial_source: "Lido Governance, 25. and 26.12.2026.; Lido Documentation; Ethereum.org."
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/defi/Lido-407-Million-ETH-Stake-Migration.jpg"
featured_image: "/images/defi/Lido-407-Million-ETH-Stake-Migration.jpg"
image: "/images/defi/Lido-407-Million-ETH-Stake-Migration.jpg"
thumbnail: "/images/defi/Lido-407-Million-ETH-Stake-Migration.jpg"
image_alt: "Lido moves $407 million in Ethereum following a cyber incident"
image_credit: "Metaadvisor.eu"
tags: ["Lido", "Ethereum", "ETH", "stETH", "DeFi", "Staking", "Launchnodes", "Cybersecurity"]
description: "Lido initiates 1,144 validator exits following a security incident at Launchnodes. Moving 259,596 ETH is not the same as theft of funds."
summary: "Lido initiates 1,144 validator exits following a security incident at Launchnodes. Moving 259,596 ETH is not the same as theft of funds."
categories: ["crypto"]
localization_review_sha256: "30a85b1f62c0cd799c60cd276017a2d9c841f9e3041e39e5c64f5b924a77ea6c"
---


*The cover image is illustrative.*

**Lido, one of the largest Ethereum staking protocols, initiated the precautionary shutdown of 1,144 validators following a security incident at external operator Launchnodes. The exit and migration process encompasses 259,596 ETH, or approximately $407.2 million. The preliminary estimate of the financial impact is around 421 ETH, and there is no confirmation that staked ether was stolen.**

In an update published on December 26, 2026, on Lido's governance forum, protocol contributors provided new figures on the incident at Launchnodes. Most of the assets involved in the exit are expected to be reallocated to other operators within the Lido Curated Module, while the remainder will pass through scheduled withdrawal cycles. According to the information released, the incident did not affect the protocol's smart contracts and there is no evidence that attackers accessed validator keys. It is important to distinguish between the value of assets involved in the precautionary migration and the estimated financial effect of the incident.

## What happened at Launchnodes?

Launchnodes is one of the operators maintaining Ethereum validators for Lido. After detecting a security incident on December 23, the operator, in coordination with Lido contributors, initiated a precautionary shutdown of part of its infrastructure within minutes of the start of the investigation. The aim was to prevent potential further compromise of validators while systems were being examined. The first public statement was released on December 25 after the infrastructure was isolated and the validator exit plan was prepared. More detailed technical and financial figures were published the following day.

| Date | Event |
|---|---|
| December 23, 2026 | Security incident and precautionary shutdown of operator infrastructure |
| December 25, 2026 | First public notice from Lido |
| December 26, 2026 | Additional financial and technical figures |
| January 2027 | The main part of the staked ETH migration is expected to continue |

The exact cause of the incident and the complete results of the investigation have not yet been made public. There is no confirmation that attackers gained control of validators or that the incident directly compromised users' assets.

## How much Ethereum is involved in the process?

According to the update on Lido's governance forum, the scope of the precautionary operation and the current estimate of financial impact differ considerably.

| Metric | Figure |
|---|---:|
| ETH involved in validator exits | 259,596 ETH |
| Approximate dollar value | $407.2 million |
| ETH associated with temporarily offline validators | 182,897 ETH |
| Approximate value of inactive stake | $286.9 million |
| Number of validators included in the exit | 1,144 |
| Operator's share of Lido stake | around 2.75% |
| Estimated financial impact | 421 ETH |

The dollar values are illustrative and based on a reference price of about $1,568.75 per ETH. They are not current quotations. Earlier analyses of blockchain activity mentioned 1,164 validators that stopped participating in network attestations on December 23, representing approximately 185,305 ETH. The forum reported 1,089 inactive validators on December 26 at 16:16 UTC, whereas the exit plan covered 1,144 validators. These figures represent different points in time and different scopes of observation and should not be added together.

{{< support1 >}}

## What is staking and why does Lido depend on operators?

Ethereum uses the Proof-of-Stake consensus mechanism, in which validators participate in verifying data and maintaining network security. They receive rewards for correctly carrying out their duties, while inactivity can have financial consequences. Lido enables users to participate in staking without maintaining validator infrastructure themselves. A user depositing ETH receives stETH, a liquid staking token representing a share of staked assets and associated rewards. stETH can be transferred, traded or used in other decentralized finance protocols. Different operators perform the technical maintenance of validators. Launchnodes is one of them. Even if users have never heard the name of a particular operator, the reliability of that operator's infrastructure can affect the returns of the entire protocol.

## Why is the financial impact estimated at 421 ETH?

Taking validators offline is not free. Inactive validators do not receive their usual rewards and may incur penalties for failing to perform their duties to the network. This is not necessarily the same as slashing, a substantially more serious punishment for a provable violation of consensus rules. According to Lido, no increased slashing risk was identified. Initial estimates ranged between 320 and 340 ETH. The updated estimate of approximately 421 ETH, or around $660,400 at the stated reference price, incorporates a broader model of financial consequences, including around 45 ETH in reduced rewards for other validators. This is an estimate based on the 70th percentile of the model, not a finalized loss. The final amount will depend on the actual duration of inactivity and the completion of the exits. The operator is expected to reimburse the established impact following the final calculation, but payment and its amount are not guaranteed.

## How could the incident affect stETH and users?

Before the incident, the annual stETH return was approximately 2.30%. According to the model, the incident could lower the return by about nine basis points to approximately 2.21%. The reported figure on December 26 was approximately 2.27%. These values are not fixed and may change with new calculations. Through regular daily stETH rebasing, Lido accounts for rewards and financial effects of inactivity since December 23. The discussion also mentions a security reserve exceeding 6,800 stETH, but its size alone does not confirm that all losses will be covered.

According to official information, users have not been asked to take any special action in response to the incident.

## Does the migration of $407 million actually mean Ethereum is being sold?

No. Validator exits from Ethereum staking do not in themselves constitute a market sale of ETH. The process is limited by network rules, including the validator exit queue. Approximately 17 days were estimated for the bulk of the migration, depending on the state of that queue. Following withdrawal, the assets remain under the control of the relevant protocol mechanisms, and most are planned to be reassigned to other operators. A validator operator cannot independently redirect staked funds to an arbitrary address without controlling the relevant withdrawal permissions.

{{< support2 >}}

## Our perspective (Metaadvisor)

* **Decentralized protocols are supported by real operators, servers and data centers that are exposed to conventional cybersecurity risks.**
* A stETH user may never have heard of Launchnodes, but the security of its operations can affect the return on the user's assets.
* Blockchain decentralization and decentralization of validator infrastructure are not the same. Operator diversity mitigates concentration risk but does not eliminate it.
* A precautionary infrastructure shutdown is a responsible security measure. At the same time, the roughly two-day interval between the incident and the first public notice raises questions about the speed of communication with users.
* There is no evidence that $407 million was stolen or that Lido's smart contracts or validator keys were compromised.
* Because stETH is also used as collateral in other DeFi protocols, timely and accurate information about security incidents is important beyond Lido itself.
* It is particularly important to follow the final assessment of financial consequences, reimbursement of costs, the cause of the incident and future security measures.
* No connection between the incident and artificial intelligence or quantum computing has been established.

This case demonstrates that the security of decentralized finance depends not only on the quality of smart contracts but also on the infrastructure, people and governance rules that enable the protocol to operate every day.

**Follow Metaadvisor.eu for more independent news and analysis on artificial intelligence, technology, business and financial markets.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Disclaimer:** This content is for informational purposes only and does not constitute financial, investment or legal advice.
