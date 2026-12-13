---
title: 'THORChain between decentralisation and security: GitLab transaction screening proposal and post-quantum cryptography'
slug: thorchain-transaction-screening-post-quantum-security-2026
date: '2026-12-13T17:00:00Z'
category: crypto
translationKey: thorchain-address-screening-post-quantum-security-2026-12
editorial_source: THORNode GitLab MR !5476, 11.12.2026; THORChain blog, Soda Labs, 10.12.2026; Cointelegraph
source_url: ''
author: Metaadvisor.eu
image_url: /images/defi/thorchain-at-a-crossroads.jpg
featured_image: /images/defi/thorchain-at-a-crossroads.jpg
image: /images/defi/thorchain-at-a-crossroads.jpg
thumbnail: /images/defi/thorchain-at-a-crossroads.jpg
image_alt: 'THORChain between decentralisation and security: GitLab transaction screening proposal and post-quantum cryptography'
image_credit: Metaadvisor.eu
tags:
- THORChain
- RUNE
- GitLab
- Bifrost
- TSS
- Post-Quantum Cryptography
- DeFi
description: THORChain is discussing optional address screening, while Soda Labs warns of the challenges of replacing the cryptography protecting shared wallets.
summary: THORChain is discussing optional address screening, while Soda Labs warns of the challenges of replacing the cryptography protecting shared wallets.
categories:
- crypto
localization_review_sha256: "9b7c3eab65ae154212eca8e183583ac5c95bdbd99dba1f86d0892a7ad81dace5"
---

*The cover image is illustrative.*

**THORChain faces two distinct challenges. On December 11, optional address screening was proposed on GitLab, while a day earlier the official blog published a discussion with Soda Labs about the network’s long-term cryptographic security. Both issues raise the question of how to protect a decentralised protocol without undermining its availability.**

## What does GitLab MR !5476 actually propose?

Contributor D5 Sammy proposed allowing individual operators to enable address screening in Bifrost, the component that monitors transactions on connected blockchains. The feature would be disabled by default. Operators would choose their data sources; there would be no single mandatory list for all nodes.

The proposal does not change consensus rules. A node that declines to report a transaction may receive penalty points if other nodes reach consensus. This reduces its rewards but, in this case, does not affect its bonded RUNE. The proposal also allows operators to decline participation in signing certain outbound transactions, including refunds, subject to existing TSS penalties.

The proposal provides for limits and safeguards against delays when external sources are unavailable. However, the fact that code has been proposed and its author reports having tested it does not mean it has been integrated or activated in production. Activation had not been confirmed at the time this article was prepared.

{{< support1 >}}

## Why do some community members consider screening potentially dangerous?

According to reporting on the discussion, co-founder JP Thorbjornsen warned of the risk of network disruption and possible losses. Operators may apply different criteria, while THORChain must process transactions and refunds collectively. If too few nodes agree to participate, users may encounter delays or failed processing.

Supporters of screening, on the other hand, are trying to address legal and security risks associated with laundering stolen assets. The discussion intensified after major exchange thefts. There is no evidence that the network has adopted mandatory KYC or a single blacklist.

## The second challenge: what if the cryptography protecting the vaults weakens?

THORChain uses threshold signatures (TSS), allowing a group of nodes to authorise transfers without any individual operator controlling the entire private key. On December 10, Avishay Yanai of Soda Labs discussed risks affecting existing mathematical methods, including RSA and elliptic curves. He discussed uncertainties and rumours, not confirmed compromise of THORChain vaults.

According to the discussion, a move to 3,072-bit RSA in the existing TSS library is being considered, followed by open-sourcing the library. This is not a post-quantum solution. Post-quantum threshold signatures present a separate problem: the largest example Soda Labs says it has seen supports around six signers, while THORChain vaults have approximately 19 nodes. A potential migration therefore requires substantial engineering and verification, including compatibility with connected networks.

## From decentralised exchange to regulatory obligations

THORChain allows native assets to be exchanged across different blockchains without a conventional centralised exchange account. Independent operators, liquidity pools and RUNE as an element of economic security replace some of the functions of a traditional intermediary. Individual operators may nevertheless have legal obligations of their own. Supporters of screening seek to address sanctions and unlawfully obtained assets; opponents warn about network availability and risks to legitimate users.

| Mechanism | Status based on available information |
|---|---|
| Optional address screening | Proposed |
| Mandatory KYC for all users | Not confirmed |
| Single mandatory blacklist | Not confirmed |
| Changes to fundamental consensus rules | Not part of the described proposal |
| Production activation | Not confirmed |

Incorrect address classifications, unavailable external services or different legal interpretations may lead operators to make different decisions. If too few nodes participate, delays or failed refunds may occur. This is a question of system reliability, not merely regulatory policy.

## Why is post-quantum migration more than a simple key upgrade?

Increasing an RSA key to 3,072 bits may improve resistance to certain classical attacks, but it does not constitute a post-quantum algorithm. Threshold signing requires coordination between independent operators, reliability, compatibility and acceptable performance. The difference between an example with six participants and a THORChain vault with around 19 nodes illustrates the engineering challenge, not proof that a solution is impossible.

Open-sourcing the TSS library after the proposed RSA change could facilitate independent audits. Source code availability alone, however, does not prove security. Advanced AI models can assist mathematical research even without a quantum computer, but discussions of potential weaknesses do not prove that vaults have been compromised.

THORChain must maintain compatibility with the methods used to authorise transactions on Bitcoin, Ethereum and other connected networks. Its long-term security therefore also depends on developments in standards outside the protocol itself.

## Product development continues in parallel

According to the official discussion on December 10, the THORChain Swap aggregator was already connecting approximately ten decentralised exchanges. Development release v3.22 was announced for December 11, with software and security fixes and the possibility of gradually reducing block times. An announcement of a release must be distinguished from confirmation that the upgrade has been activated on the network. Discussions about screening and post-quantum security are taking place alongside regular product development.

{{< support2 >}}

## Our perspective (Metaadvisor)

* **Screening and cryptographic migration are not the same change.** The former concerns transaction processing policy; the latter concerns the mathematical security of assets.
* **Voluntary screening is not necessarily without consequences for other users.** Node coordination and reliable refunds are crucial.
* **Post-quantum security is not achieved simply by replacing a library.** Threshold signing, thresholds, performance and asset migration must be verified.
* **An open proposal is not an adopted decision.** We will monitor the code review, any release and actual activation.

THORChain's case demonstrates that decentralisation alone resolves neither regulatory nor cryptographic challenges. What matters is how decisions are made and how security is demonstrated before implementation.

**Follow Metaadvisor.eu for more independent news and analysis on technology, business and financial markets.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** This content is for informational purposes and does not constitute financial, investment or legal advice.
