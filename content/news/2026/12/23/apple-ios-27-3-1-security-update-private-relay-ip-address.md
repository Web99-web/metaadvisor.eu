---
title: "Apple releases iOS 27.3.1: three vulnerabilities, possible targeted attacks and IP exposure despite Private Relay"
slug: "apple-ios-27-3-1-security-update-private-relay-ip-address"
date: "2026-12-23T20:00:00Z"
category: "hack"
translationKey: "apple-ios-27-3-1-security-private-relay-2026-12"
editorial_source: "Apple Security Releases, iOS 27.3.1 and iPadOS 27.3.1, 21 December 2026; Mysk research, August 2026; 120Hertz reporting on December recurrence"
source_url: "https://support.apple.com/en-us/150281"
author: "Metaadvisor.eu"
image_url: "/images/hack/Apple-iOS-27.3.1-security-update.jpg"
featured_image: "/images/hack/Apple-iOS-27.3.1-security-update.jpg"
image: "/images/hack/Apple-iOS-27.3.1-security-update.jpg"
thumbnail: "/images/hack/Apple-iOS-27.3.1-security-update.jpg"
image_alt: "Illustration of the iOS 27.3.1 security update for Apple devices."
image_credit: "Metaadvisor.eu"
tags: ["Apple", "iPhone", "iOS 27.3.1", "iPadOS", "MobileBackup", "BoringSSL", "WebKit", "Private Relay", "CVE-2026-145459", "CVE-2026-114015", "CVE-2026-145443", "Cybersecurity", "Privacy"]
description: "Apple’s iOS 27.3.1 fixes three vulnerabilities, including possible previous targeted exploitation of MobileBackup and an IP address exposure issue involving Private Relay."
summary: "Apple’s iOS 27.3.1 fixes three vulnerabilities, including possible previous targeted exploitation of MobileBackup and an IP address exposure issue involving Private Relay."
categories: ["hack"]
localization_review_sha256: "1b709343a4aecf50e9af3aa679dd554cafea7d6824e07639e72df0172159c9ce"
---

*The cover image is illustrative.*

**On 21 December 2026, Apple released the iOS 27.3.1 and iPadOS 27.3.1 security updates, fixing three vulnerabilities. The company says one of them may already have been exploited in an exceptionally sophisticated attack targeting specific individuals. The second concerns security certificate validation, while the third could expose a user's real IP address even when iCloud Private Relay is enabled.**

This warning does not mean that Apple's central database was hacked or that every iPhone was compromised. It concerns different flaws in device software and the standard recommendation that users install the official update intended for their model as soon as possible.

## What are the three vulnerabilities?

| Identifier | Component | Potential impact according to Apple |
|---|---|---|
| CVE-2026-145459 | MobileBackup | Arbitrary code execution when processing a maliciously crafted database; possible previous targeted exploitation |
| CVE-2026-114015 | BoringSSL | Potential interception of network traffic due to incorrect certificate validation under certain network conditions |
| CVE-2026-145443 | WebKit | Exposure of the real IP address despite the use of Private Relay |

CVE identifiers uniquely identify vulnerabilities. The assignment of a CVE identifier alone does not establish how many users are affected, whether the vulnerability has already been exploited or whether mitigation options exist.

## MobileBackup: why can backups pose a security risk?

MobileBackup is a component involved in processing data associated with device backups. Apple describes an issue in the processing of a specially crafted SQLite database that could permit code execution. SQLite is a format and local database system used by numerous applications.

Of particular importance is the warning that the issue may have been exploited in a highly sophisticated attack against specific individuals on versions preceding iOS 27.3. Apple does not disclose the identities of potential victims or the number of attacks. The security advisory credits researchers Maddie Stone of OpenAI and Bill Marczak of Citizen Lab among those responsible for discovering the issue.

This is not a recommendation for users to stop making backups. Following the official backup procedure is important for preserving data. The vulnerability is a reason to update the component and exercise caution with unverified files or restoration procedures.

## BoringSSL: can someone intercept encrypted traffic?

BoringSSL is a cryptographic library that, among other functions, enables secure network communications. When opening a website via HTTPS, a device validates the security certificate to establish whether it is communicating with the correct server.

Apple describes a certificate validation flaw that could potentially allow an attacker with the appropriate level of network access to intercept traffic.

It is important to distinguish this possibility from the conclusion that anyone on the same Wi-Fi network can read all data. The appropriate conditions and the ability to exploit the particular vulnerability are required. Additional protections and the end-to-end encryption of certain applications may also limit the consequences.

The researchers credited for reporting the issue include individuals associated with Substrate, OpenAI Codex Security and Anthropic Research. Apple's update addresses the specific flaw. Users are not advised to disable certificate validation to bypass warnings.

{{< support1 >}}

## WebKit and iCloud Private Relay: when a hidden IP address becomes visible

The third vulnerability, CVE-2026-145443, is particularly relevant to iCloud+ subscribers who use Private Relay. WebKit is a browser engine, a technology for rendering and processing websites used in Safari and other applications.

Private Relay is designed to reduce the ability to associate a user's identity, real IP address and internet traffic destination. Under supported conditions, traffic is relayed through two separate intermediary systems, so that one party does not need visibility into both the real IP address and the destination website.

It is not a full VPN covering all applications and all device traffic. Protection depends on the type of traffic, application, network settings and service availability.

The vulnerability described by Apple may allow a website to learn the real IP address even when Private Relay is enabled. The WebKit security advisory credits researchers Talal Haj Bakry and Tommy Mysk of Mysk.

An IP address alone generally does not disclose a user's precise home address. It may make it possible to estimate geographical location, identify the network or provider and, together with other information, associate activity with a device or user profile.

## Private Relay issues were known before the December update

On 4 August 2026, Mysk published a technical analysis of WebKit issues affecting proxy browsers on Apple devices and iCloud Private Relay. The investigation began after a Psylo browser user reported a DNS leak, and also identified possible exposure of the original IP address.

During a public discussion in August, the researchers further explained their approach to disclosing security findings. According to a media report on Mysk's repeated findings, iOS 27.3, released on 14 December 2026, again introduced the possibility of disclosing the original IP address through WebTransport, a technology for browser-to-server communication. The 21 December security release contains CVE-2026-145443.

| Date | Development |
|---|---|
| 4 August 2026 | Mysk publishes an analysis of DNS and IP leaks in WebKit |
| 25 August 2026 | Mysk provides further details on its vulnerability disclosure approach |
| 14 December 2026 | iOS 27.3; researchers report a recurring Private Relay issue, according to media reporting |
| 21 December 2026 | Apple releases an update addressing CVE-2026-145443 |

It would not be justified to classify every issue in the August analysis as a single vulnerability or conclude that all were fully addressed by the same December patch. These are related findings that require distinguishing the specific components and security fixes.

## Why do notifications say Private Relay is not active?

Some users occasionally see a message saying iCloud Private Relay is unavailable, has been disabled for a particular network or has been reactivated. Such notifications can result from switching Wi-Fi or mobile networks, restrictions imposed by the network operator, temporary service unavailability or the Limit IP Address Tracking setting.

**A notification about a change in Private Relay availability is not in itself proof that anyone exploited CVE-2026-145443.** Equally, an indication that Private Relay is active does not prove that an IP address leak was impossible before the security fix.

Users who have repeatedly seen such messages in recent months have good reason to review their settings and update their devices. If the notifications continue after updating, they should check the network and Apple's official service status. The notifications alone should not be used to conclude that a targeted attack or surveillance has occurred.

## Which devices are covered?

Apple's iOS 27.3.1 advisory covers iPhone 11 and later models and the corresponding iPad generations: iPad Pro 12.9-inch from the fourth generation, iPad Pro 11-inch from the second generation, iPad Air from the fourth generation, iPad from the ninth generation and iPad mini from the sixth generation. Apple has published separate updates for some older devices and other operating systems. Not every device necessarily receives the same version or exactly the same set of security fixes.

The safest approach is to check for the available update within the device's own settings by selecting Settings, General, Software Update.

If a device contains a large quantity of photographs, videos and other data, it is sensible to make a verified backup before updating, check the available storage and connect the device to power and a reliable Wi-Fi network. During the update, users need to accept the displayed terms of use if Apple requests it. A normal update does not require users to hand over their password or code to a third party.

{{< support2 >}}

## Our perspective (Metaadvisor)

* Apple's security fix is not evidence of widespread compromise of Apple user accounts.
* The warning about possible previous targeted exploitation of MobileBackup is sufficiently serious to warrant prompt updating.
* The Private Relay vulnerability matters to users who paid for iCloud+ specifically to protect their real IP address.
* Changes in Private Relay status have several possible causes. Without technical evidence, we cannot link them to an attack.
* Updates should be installed through official settings rather than through links in unexpected messages.

Security tools can substantially improve privacy, but even a system specifically designed to hide an IP address cannot be immune to software flaws. This is why the manufacturer's transparency about discovered flaws and the speed at which it addresses them matter.

**Follow Metaadvisor.eu for independent news and analysis on technology, artificial intelligence, crypto assets and business.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** Apple’s advisory does not confirm that all devices were compromised. Intermittent unavailability of Private Relay is not in itself evidence that a vulnerability was exploited.

<!-- Editorial sources (not displayed in the article):
https://support.apple.com/en-us/150281
https://support.apple.com/100100
https://mysk.blog/2026/08/04/webkit-proxy-icloud-private-relay-ip-leak/
https://mysk.blog/2026/08/25/responsible-disclosure/
https://120hertz.com/icloud-private-relay-leaks-real-ip-again-ios-27-3-webtransport-mysk-what-to-do/
-->
