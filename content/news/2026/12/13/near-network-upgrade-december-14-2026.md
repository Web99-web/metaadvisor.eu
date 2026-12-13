---
title: 'NEAR prepares December 14 upgrade: HTX and MEXC announce temporary deposit and withdrawal suspensions'
slug: near-network-upgrade-december-14-2026
date: '2026-12-13T12:00:00Z'
category: crypto
translationKey: near-network-upgrade-december-14-2026
editorial_source: NEAR nearcore 2.15.0 release notes; MEXC announcement, 8 December 2026; HTX announcement, 9 December 2026 (syndicated copy)
source_url: ''
author: Metaadvisor.eu
image_url: /images/crypto/Near-upgrade-14-12-2026.jpg
featured_image: /images/crypto/Near-upgrade-14-12-2026.jpg
image: /images/crypto/Near-upgrade-14-12-2026.jpg
thumbnail: /images/crypto/Near-upgrade-14-12-2026.jpg
image_alt: 'NEAR prepares December 14 upgrade: HTX and MEXC announce temporary deposit and withdrawal suspensions'
image_credit: Metaadvisor.eu
tags:
- NEAR
- Blockchain
- Smart Contracts
- Passkeys
- Network Upgrade
description: NEAR is moving to protocol 89. HTX and MEXC announced temporary deposit and withdrawal suspensions while trading remains available.
summary: NEAR is moving to protocol 89. HTX and MEXC announced temporary deposit and withdrawal suspensions while trading remains available.
categories:
- crypto
localization_review_sha256: "b1469abf4eddf277a1eaaaa51b4076f4405b03e1b8967538bedb19ad21146fbd"
---

*The cover image is illustrative.*

**NEAR Protocol is preparing to move from protocol version 88 to 89. Validator voting begins on December 14 at 01:00 Zagreb time, and crypto exchanges HTX and MEXC have announced temporary suspensions of NEAR deposits and withdrawals for the upgrade. Token trading on these exchanges is expected to continue.**

## When will exchanges suspend transfers?

| Exchange | Suspension begins (Zagreb time) | Scope |
|---|---|---|
| HTX | December 13 at 23:00 | NEAR deposits and withdrawals |
| MEXC | December 14 at 00:30 | NEAR deposits and withdrawals |

Both platforms say transfers will resume once the upgraded network is stable. No exact end time has been announced. At the article's preparation time of 13:00 on Sunday, these suspensions have been announced but have not yet begun.

The distinction matters to users: NEAR can be bought or sold within an exchange, but transfers between the exchange and an external wallet will not be possible through the affected service during the suspension. Before transferring funds, check your platform's latest announcement.

{{< support1 >}}

## Voting begins before activation

The nearcore 2.15.0 release schedules voting for protocol 89 to begin on Monday at 00:00 UTC. If voting succeeds within one network epoch, activation is expected seven to fourteen hours after that epoch ends. Node operators must upgrade to a compatible version in time. The upgrade does not involve creating new tokens.

## A new way to authorize smart contract calls

NEP-667 enables external smart contract calls with custom authorization rules and execution costs covered by the contract's balance. This opens the door to simpler user accounts, including wallets with passkey authentication.

A passkey can use device security features such as biometric verification or a PIN instead of manually handling credentials for every action. This functionality is not automatically available in all existing wallets: development teams must implement it and verify its security.

{{< support2 >}}

## What does the upgrade mean for the network?

Alongside new authorization capabilities, the release changes the behavior of certain queries involving uninitialized accounts and improves the consistency of network query results. Development teams therefore need to check the compatibility of applications that rely on existing interface behavior.

## Our perspective (Metaadvisor)

* **A temporary suspension of exchange transfers is not the same as a trading halt or a security incident.**
* **Users should monitor when deposits and withdrawals actually resume, not just when validator voting begins.**
* **Simpler authentication could make blockchain applications easier to use, but requires secure implementation.**

The upgrade's success should be assessed by network stability and the actual availability of new functionality after activation.

**Follow Metaadvisor.eu for more independent news and analysis on technology, business and financial markets.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** The upgrade was scheduled at the time of writing; successful activation has not yet been confirmed. This content is for informational purposes and does not constitute financial, investment or legal advice.
