---
title: "Anthropic confirms hidden collection of data from Claude users' computers and mobile phones"
slug: "anthropic-claude-umber-finch-hidden-device-data-collection-2026"
date: "2026-12-30T20:15:00Z"
category: "technology"
translationKey: "anthropic-claude-umber-finch-hidden-device-scan-2026"
editorial_source: "Anthropic; The Verge; BleepingComputer; Notebookcheck; Axios; EDPB; EU"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/Anthropic-Claude-Hidden-Device-Scan.jpg"
featured_image: "/images/Anthropic-Claude-Hidden-Device-Scan.jpg"
image: "/images/Anthropic-Claude-Hidden-Device-Scan.jpg"
thumbnail: "/images/Anthropic-Claude-Hidden-Device-Scan.jpg"
image_alt: "Anthropic confirms hidden collection of data from Claude users' computers and mobile phones"
image_credit: "Metaadvisor.eu"
tags: ["Anthropic", "Claude", "Umber Finch", "GDPR", "Privacy", "Device Fingerprinting", "AI"]
description: "Anthropic confirmed a test that collected data about Claude users' devices, raising questions about privacy, GDPR and equal treatment of small businesses and technology giants."
summary: "Anthropic confirmed a test that collected data about Claude users' devices, raising questions about privacy, GDPR and equal treatment of small businesses and technology giants."
categories: ["technology"]
localization_review_sha256: "055d2f16424e15f0aa28255497797b026ecd4231453b27448bc5a6a369a2f2b9"
---

*The cover image is illustrative.*

**US company Anthropic has confirmed that it conducted a previously undisclosed test within its Claude application to collect information about users' devices. The test covered computer identifiers, hardware information, antivirus protection, disk encryption and VPN use. The company subsequently confirmed that its iOS and Android mobile applications contained similar code.**

The incident has prompted extensive debate about privacy, security and the limits of access that artificial intelligence companies have to their users' devices.

## The hidden Umber Finch module

The controversy began when an independent developer discovered a component called Umber Finch inside Claude Desktop. Testing on a Windows computer recorded 153 system queries and a report containing 136 data fields. These are the results of independent technical testing, not confirmation that all 136 fields were collected and transmitted from every computer on which Claude was installed.

Anthropic subsequently confirmed that the test was designed to detect account abuse, including the mass creation of fake accounts and the resale of access to users whose use of the service is restricted. However, the company acknowledged that the implemented code had broader data-access capabilities than necessary to achieve the test's objective.

## What data did Anthropic collect?

According to the company's official explanation, the scope of data varied by device.

| Type of data | Collection confirmed |
|---|---|
| Computer identifiers | Yes |
| Hardware serial numbers | Yes |
| Public cryptographic keys from the TPM security chip | Yes |
| Processor, RAM and graphics card | Yes |
| Disk model | Yes |
| Operating system version | Yes |
| Antivirus protection status | Yes |
| Disk encryption status | Yes |
| VPN or proxy use | Yes |
| Country, language and time zone | Yes |
| Remote access to the computer | Yes |
| Whether the device is managed by an employer or educational institution | Yes |
| Presence of certain software tools | Yes |

Anthropic states that identifiers were generally processed cryptographically before transmission. However, such processing does not in itself mean that the data can no longer be linked to a particular device or user account.

**The company says that during the test it did not read conversations with Claude, users' documents or text typed by users. It also says that the test did not enable it to control their computers.**

## Paying subscribers were also included

The computer test ran from 15 to 27 December 2026 and affected fewer than 10 percent of accounts using Claude Desktop on the plans covered.

| Plan or service | Included in the test |
|---|---|
| Claude Free | Yes |
| Claude Pro | Yes |
| Claude Max | Yes |
| Claude Ultra | Yes |
| Claude Team | No |
| Claude Enterprise | No |
| Claude API | No |
| Claude Code in the terminal | No |

According to Anthropic, personal account users could have been included even when using Claude on a work computer. This is particularly important for employees who use their personal AI subscriptions on their employers' computers.

{{< support1 >}}

## Data was also collected through mobile applications

After information about the desktop application became public, Anthropic confirmed that its iPhone and Android applications contained similar code. The company has not yet specified how many mobile users were included, the period during which the test ran or the exact list of data collected from mobile phones.

Anthropic says the test has been stopped on all platforms, the collected data is being deleted, except in limited circumstances where retention is legally required, and the remaining inactive code will be removed through updates to the mobile applications.

## What is device fingerprinting?

Device fingerprinting involves combining different technical data points to identify a particular computer, mobile phone or user environment. The technology can have legitimate applications in preventing fraud, account theft and automated abuse. However, it can also be used to track users, link their activities or create more detailed profiles.

Problems arise when users are not adequately informed about the scope of the data collection, its purpose, retention periods and potential further processing.

## An installed AI application is not the same as using AI in a browser

An installed application may have greater access to local device resources than an ordinary website opened in a browser. Depending on the operating system, technical implementation and granted permissions, an application may access files, system information, network settings and other resources.

Using AI in a browser does not guarantee complete privacy, but browsers generally restrict direct access to a computer's internal resources. This distinction is becoming increasingly important with the development of AI agents that can autonomously edit documents, execute code, access file systems and manage other applications.

## What does GDPR say?

**The General Data Protection Regulation requires personal data to be processed lawfully, fairly and transparently, and collection to be limited to data necessary for a particular purpose.** Fraud prevention may represent a legitimate interest for a company, but it does not automatically grant the right to collect unlimited data. The necessity and proportionality of the process and the rights of users must be considered. In its final 2024 guidelines, the European Data Protection Board discusses the application of electronic privacy rules to access to data on users' devices, including technologies other than cookies.

Anthropic's acknowledgement that its code had broader capabilities is not, in itself, conclusive proof of a GDPR violation. However, it raises questions that could require further explanations from the company and an assessment by the competent authorities.

## Do small businesses and technology giants face the same rules?

While small websites, shops and business owners are required to carefully manage user consent even for basic website analytics tools, major technology companies have the ability to collect considerably more detailed data directly from users' devices.

The Anthropic case raises questions about the proportionality of regulatory oversight and equal treatment of all participants in the digital economy, regardless of their size, market value or technological power. Personal data protection must not become an administrative and financial burden primarily for small businesses while the practices of large companies only come under scrutiny after independent researchers expose them.

**GDPR must apply equally to a small website with a few hundred visitors and a global technology company with millions of users.**

## Could Anthropic face a penalty?

If competent authorities establish a GDPR violation, certain infringements carry maximum fines of 20 million euros or four percent of total annual worldwide turnover, whichever is higher. An apology, ending testing and deleting data do not automatically erase a potential earlier infringement. As of 30 December 2026, we have not found public confirmation that a European supervisory authority has opened a formal investigation specifically into this test.

{{< support2 >}}

## Our perspective (Metaadvisor)

Calls for users to delete Claude and stop using its applications have appeared on social media. At the same time, others believe that abandoning artificial intelligence out of fear of data collection could reduce the competitiveness of individuals and businesses. We believe that this debate presents a false choice.

* Technological progress should not require giving up privacy.
* Paying for an AI subscription should not imply unlimited access to a user's device.
* Fraud prevention must be proportionate to genuine security needs.
* Users should know what data installed AI applications can access.
* Particular attention must be paid to work devices and confidential information.

It is especially concerning that the module became the subject of public debate after an independent developer discovered it, rather than after users were clearly informed of the test in advance. What would have happened if nobody had discovered it?

**We do not have to choose between artificial intelligence and the right to privacy. We have the right to demand both.**

**Follow Metaadvisor.eu for more independent news and analysis on artificial intelligence, technology, business and financial markets.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** This content is for informational purposes and does not constitute financial, investment or legal advice.
