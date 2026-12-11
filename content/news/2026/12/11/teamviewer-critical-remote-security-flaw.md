---
title: 'TeamViewer: critical 10/10 vulnerability enables remote attack without user interaction'
slug: teamviewer-critical-remote-security-flaw
date: '2026-12-11T23:00:00+01:00'
draft: false
category: business
translationKey: teamviewer-critical-remote-security-flaw-2026
editorial_source: TeamViewer TV-2026-1017, 7.12.2026.
source_url: ''
author: Metaadvisor.eu
image_url: /images/hack/TeamViewer-critical-remote-hack.jpg
featured_image: /images/hack/TeamViewer-critical-remote-hack.jpg
image: /images/hack/TeamViewer-critical-remote-hack.jpg
thumbnail: /images/hack/TeamViewer-critical-remote-hack.jpg
image_alt: 'TeamViewer: critical 10/10 vulnerability enables remote attack without user interaction'
image_credit: Metaadvisor.eu
tags:
- TeamViewer
- Cybersecurity
- Remote Access
description: TeamViewer issued a security advisory for a critical vulnerability rated 10 out of 10. An attack is possible without user interaction, and security patches are already available.
summary: TeamViewer issued a security advisory for a critical vulnerability rated 10 out of 10. An attack is possible without user interaction, and security patches are already available.
categories:
- business
localization_review_sha256: "e43b70e9bb4b9e66dab7219855fd053eae6a94bfecf61178a22954013ec07134"
---

*The cover image is illustrative.*

**TeamViewer issued a security advisory for a critical vulnerability rated 10 out of 10. An attack is possible without user interaction, and security patches are already available.**

On December 7, 2026, TeamViewer issued advisory TV-2026-1017 for the vulnerability chain CVE-2026-125690, discovered through its bug bounty programme. It concerns potential remote code execution over a network on vulnerable devices.

## Users do not need to click anything

Unlike fake CAPTCHA scams, the attack does not require users to open an attachment or approve a connection. An attacker must be able to reach the vulnerable client over a network, but prior authentication is not required. Potential consequences include unauthorised access to data or installation of additional software. The precise technical mechanism has not yet been published.

| Indicator | Details |
|---|---|
| CVSS 3.1 | 10.0/10 |
| User interaction | Not required |
| Prior authentication | Not required |
| Patch | Available |
| Exploitation in attacks | Vendor has not cited evidence |

## Which versions need updating?

The advisory covers TeamViewer Remote, Tensor and ONE. DEX, Frontline and Engage are not covered.

| Client | Platform | Patched version |
|---|---|---|
| Full Client, Host, QuickSupport | Windows, Linux, macOS | 15.84.7 |
| Portable | Windows | 15.84.7 |
| ARM Client | Windows ARM | 15.84.7 |
| QuickSupport | Android | 15.84.325 |
| QuickSupport | iOS | 15.84.419 |
| Host | Android | 15.84.326 |
| Assist AR | Android | 15.84.322 |
| Assist AR | iOS | 15.84.425 |
| Older 15.64 clients | Windows 7 and 8 | 15.64.12 |

Patches are also available for certain 13.2 and 14.7 clients. Users should check the exact product and platform in the official bulletin and install the latest available version.

{{< support1 >}}

## Temporary protection is no substitute for a patch

TeamViewer has restricted new connections to vulnerable devices; previously connected partners can still establish a connection. If updating is not immediately possible, the application and its system services should be stopped.

Simply closing the window may not stop background operation. Unused installations should be removed, and updates should be downloaded from official sources. The vendor is withholding technical details for now to allow users to update their devices.

{{< support2 >}}

## Our perspective (Metaadvisor)

Remote support software often remains installed for years after a one-off intervention. Regular inventories of such applications, updates and removal of unnecessary software are particularly important for business computers and servers. A critical vulnerability score denotes potential severity, not proof that every computer running TeamViewer has been compromised.

**Follow Metaadvisor.eu for more independent news and analysis on artificial intelligence, technology, business and financial markets.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Disclaimer:** This content is for informational purposes and does not constitute financial, investment or legal advice.
