---
title: "Zcash and quantum security: Anthropic explores new cryptographic systems as Zcash plans protection for older funds"
slug: "zcash-quantum-security-anthropic-claude-sapling-bitcoin"
date: "2026-12-23T20:00:00Z"
category: "crypto"
translationKey: "zcash-post-quantum-security-2026-12"
editorial_source: "Anthropic crypto-notes, 22 December 2026; Zcash Foundation NU8; CoinDesk technical reporting, 23 December; reports on proposed Sapling pause; MEXC screenshot, 22 December 2026"
source_url: "https://github.com/anthropics/crypto-notes/blob/main/notes/000012-pq-zcash/README.md"
author: "Metaadvisor.eu"
image_url: "/images/crypto/Zcash-quantum-security.jpg"
featured_image: "/images/crypto/Zcash-quantum-security.jpg"
image: "/images/crypto/Zcash-quantum-security.jpg"
thumbnail: "/images/crypto/Zcash-quantum-security.jpg"
image_alt: "Illustration of Zcash, quantum computing and cryptographic security."
image_credit: "Metaadvisor.eu"
tags: ["Zcash", "ZEC", "Bitcoin", "BTC", "Anthropic", "Claude", "Quantum Computing", "Post-Quantum Cryptography", "NU8", "Sapling", "Ironwood", "Blockchain Security"]
description: "Anthropic is researching post-quantum cryptographic constructions for Zcash and Bitcoin. Zcash’s NU8 upgrade introduces its first post-quantum signatures, and the community is considering protection for older funds."
summary: "Anthropic is researching post-quantum cryptographic constructions for Zcash and Bitcoin. Zcash’s NU8 upgrade introduces its first post-quantum signatures, and the community is considering protection for older funds."
categories: ["crypto"]
localization_review_sha256: "ed37e4f0cb047b7e161d78acb087c42c29f2867958164be1118760db78de0d07"
---

*The cover image is illustrative.*

**The discussion about quantum computers and cryptocurrency security is no longer merely theoretical. Anthropic's research into new cryptographic constructions for Zcash illustrates the complexity of protecting both ownership of digital money and transaction privacy. At the same time, the Zcash community is implementing its first post-quantum upgrades and discussing a temporary closure of one of its older shielded pools.**

Zcash (ZEC) attracted additional attention during the sharp market recovery on 22 December 2026. However, the long-term security of the protocol, rather than a short-lived price movement, is the central subject of this research. There is no confirmation that a quantum attack has already been carried out against Zcash or Bitcoin.

## Why do quantum computers pose a problem for cryptocurrencies?

Today's cryptocurrencies use digital signatures through which owners demonstrate their authority to spend funds. The private key is not disclosed, but cryptography verifies that the signature corresponds to the public key. Bitcoin and existing Zcash constructions use elliptic-curve cryptography in various parts of their systems.

A sufficiently powerful and reliable quantum computer could use Shor's algorithm to solve certain mathematical problems on which this security depends. This is different from an ordinary attack in which someone guesses a password, steals a seed phrase or compromises an exchange. It would weaken the mathematical protection underlying certain digital signatures.

Available quantum computers cannot automatically be assumed capable of such an attack. A sufficiently large number of reliable logical qubits, error correction and substantial computing resources would be required. This is precisely why preparing a network before such technology emerges makes sense: global decentralised networks, wallets and devices cannot be upgraded overnight.

## What is Anthropic researching?

In its public crypto-notes repository, Anthropic publishes research notes examining possible cryptographic upgrades for Bitcoin and Zcash. The Zcash notes cover different post-quantum constructions, twelve experimental blockchain ledger models built from scratch, models for transferring value and formal proofs of parts of their security properties.

Zero-knowledge proofs are particularly challenging. Such a proof allows a transaction to be verified as permissible without revealing all information about its amount, sender and recipient. For a post-quantum privacy network, merely replacing one type of digital signature with another is insufficient. Commitments, cryptographic proofs, key management, viewing keys and the way a wallet recognises its own transactions must also be considered.

The research examines constructions based on hash functions and lattice-based cryptography. One group of proposed approaches emphasises simpler security assumptions, while other approaches explore ways to obtain shorter proofs or more efficient verification. Selected mathematical theorems have been checked in Lean, but the authors explicitly distinguish proving properties of a model from testing experimental programs.

In other words, **a formally proved statement about a mathematical model does not establish that the entire production blockchain is secure.** Experimental code is not an adopted Zcash upgrade, nor does Anthropic independently decide which construction will be implemented on the network.

## What is the cost of post-quantum security?

A conventional Bitcoin Schnorr signature occupies 64 bytes. In its separate analysis of a Bitcoin proposal, Anthropic gives a figure of 5,777 bytes for a stateless SHRINCS signature, about 90 times larger. This is a comparison of specific Bitcoin constructions, not a measurement of every Zcash signature. In a worst-case test of a change to Bitcoin's rules, as reported by CoinDesk on the basis of the research notes, block verification on a single processor core rose from approximately three to 33 seconds. This is not a prediction of how long every Bitcoin block will take to verify, but an illustration of the consequences of changing verification rules without sufficient care. The issue concerns not only the size of an individual transaction, but also the total amount of data that every network node must process and the time needed to verify blocks.

Increasing the size of digital signatures or proofs could have the following consequences:

* more blockchain data and higher storage requirements;
* increased network traffic when distributing transactions and blocks;
* longer verification times for certain complex transactions;
* slower creation of cryptographic proofs on phones and less powerful computers;
* potentially higher fees or a need for different network-capacity rules.

The purpose of the research is to identify an acceptable trade-off, not simply replace an algorithm without considering the consequences for the entire network.

{{< support1 >}}

## What has Zcash already done?

The Zcash Foundation announced that the NU8 upgrade was activated on mainnet in December 2026. A new type of transparent address was introduced using the post-quantum Bonsai signature scheme. Unlike conventional elliptic-curve signatures, Bonsai relies on hash functions.

NU8 also introduces an extensible transaction format that enables future upgrades to shielded pools and closes Sapling to new deposits. This does not mean that all existing assets automatically have post-quantum protection.

| Part of the Zcash system | Status after NU8 |
|---|---|
| New transparent address | Post-quantum Bonsai signature scheme introduced |
| Sapling | New deposits disabled; existing funds can be withdrawn under the current rules |
| Orchard | Separate shielded pool |
| Ironwood | Shielded pool with a planned quantum recovery mechanism |
| Future post-quantum shielded pool | Subject to further development |

Privacy and quantum recovery capability are not the same as complete post-quantum security. The recovery mechanism should allow owners to prove their entitlement to funds in the future and migrate to a more secure construction.

## New proposal: temporarily suspending Sapling withdrawals

According to reports covering a joint proposal from the Zcash Foundation, Valargroup, Zcash Labs, Shielded Labs and other organisations, on 23 December it was proposed that withdrawals from the legacy Sapling pool be temporarily disabled from 12 January 2027, until an appropriate recovery mechanism is introduced. According to the published information, Sapling holds less than 1.5 per cent of the circulating ZEC supply.

The proposal concerns a change to network rules and is not the same as an activated suspension. A community consultation is planned until 5 January 2027, with agreement on implementation to follow. Orchard and Ironwood are not covered by the proposal. January 2027 is the target for developing the recovery mechanism, with no guaranteed date of availability.

According to reports on the proposal, the organisations say they have no confirmation of an ongoing attack on Sapling. This is a preventive measure. Owners who still use legacy wallets should check which address and pool types they use, retain backups, read official announcements and verify compatibility before transferring funds. Simply holding ZEC on an exchange does not mean someone personally uses Sapling.

## What about Bitcoin?

Anthropic's repository also contains an analysis of proposals for future Bitcoin cryptographic upgrades. Among other things, it considers a fallback security option involving a post-quantum key should the existing type of signature become unreliable in the future.

Bitcoin has a different architecture and does not have to address every requirement of Zcash's shielded pools. Nevertheless, both networks must answer a very difficult question: how can legacy funds be protected, including those whose owners have long been inactive or no longer have access to their keys?

When a public key is already recorded on a public blockchain, the data remains permanently available. A post-quantum migration cannot retroactively make an already published key secret. A new construction and timely transfer, or another means of proving legitimate ownership, are necessary.

## Is the ZEC price rise linked to quantum security?

On MEXC's market display at 22:12 CET on 22 December, ZEC was trading at around 758.05 USDT, with a displayed 24-hour increase of 24.01 per cent. The displayed low was 589 and the high was 760 USDT. This is a snapshot of trading on one platform, not the current price or proof that the same price was available on every exchange.

During a broader cryptocurrency recovery, a price rise can result from changing market sentiment, purchases, short-position closures or limited liquidity. Developing post-quantum protection may be important to the long-term perception of Zcash, but the timing of the technical news and the price rise does not establish a causal relationship.

{{< support2 >}}

## Our view (Metaadvisor)

* Quantum security is not a one-off upgrade. The protocol, wallets, existing keys and means of proving ownership must all be protected.
* Zcash's NU8 upgrade is a concrete step, but not proof that every ZEC is already protected against quantum attacks.
* The Sapling discussion demonstrates the importance of legacy wallet compatibility and the treatment of inactive funds.
* AI can accelerate research, formal proofs and prototyping. Implementation requires independent expert review, testing and community decisions.
* A token's market price and progress in cryptographic research are different things.

Zcash is particularly interesting because it attempts to preserve privacy and ownership of funds simultaneously. If successful, the experience gained could also be important to other networks developing post-quantum infrastructure.

**Follow Metaadvisor.eu for independent news and analysis on technology, artificial intelligence, crypto assets and business.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** The research work is not an adopted Zcash upgrade. The proposal to pause Sapling withdrawals is reported by the media; its activation has not been confirmed. The price is a historical snapshot from MEXC, not a current quotation. This article is not financial advice.

<!-- Editorial sources (not displayed in the article):
https://github.com/anthropics/crypto-notes/blob/main/notes/000012-pq-zcash/README.md
https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/README.md
https://forum.zcashcommunity.com/t/nu8-updates/60063
https://forum.zcashcommunity.com/t/nu8-is-live-post-quantum-signatures-arrive-on-zcash-mainnet/60258
https://www.coindesk.com/tech/2026/12/23/anthropic-s-claude-flags-gaps-in-bitcoin-s-plan-to-guard-against-quantum-computers
https://btccast.com/2026/12/23/zcash-groups-propose-january-12-pause-on-sapling-withdrawals/
-->
