---
title: "DarkSword: malicious code on Lavazza websites, warning also issued for Volvo – what does it mean for iPhone users?"
slug: "darksword-lavazza-volvo-websites-iphone-security-alert"
date: "2026-12-21T22:30:00Z"
category: "hack"
translationKey: "darksword-lavazza-volvo-iphone-2026-12"
editorial_source: "Primarni: Ask Haris – istraga Lavazza web stranica, AH-GL-2026-005; Primarni: Google Threat Intelligence – DarkSword iOS exploit chain; Primarni: Lookout – analiza DarkSworda; Primarni: Apple – sigurnosni sadržaj iOS-a 18.7.7; Dodatni: Security Affairs – Scott Helme, Lavazza i upozorenje povezano s Volvom"
source_url: "https://intel.askharis.com/global/ah-gl-2026-005/"
author: "Metaadvisor.eu"
image_url: "/images/companies/DarkSword-Lavazza-Volvo-iPhone-Alert.jpg"
featured_image: "/images/companies/DarkSword-Lavazza-Volvo-iPhone-Alert.jpg"
image: "/images/companies/DarkSword-Lavazza-Volvo-iPhone-Alert.jpg"
thumbnail: "/images/companies/DarkSword-Lavazza-Volvo-iPhone-Alert.jpg"
image_alt: "Illustration of the DarkSword website security warning involving Lavazza and Volvo and the risk to iPhones."
image_credit: "Metaadvisor.eu"
tags: ["DarkSword", "Lavazza", "Volvo", "Apple", "iPhone", "iOS", "Cybersecurity", "Website Security", "Watering Hole"]
description: "Researchers found DarkSword-related code on Lavazza's websites and warned of a possible similar compromise involving Volvo. Vulnerable iOS versions may be exposed by visiting a compromised website."
summary: "Researchers found DarkSword-related code on Lavazza's websites and warned of a possible similar compromise involving Volvo. Vulnerable iOS versions may be exposed by visiting a compromised website."
categories: ["hack"]
localization_review_sha256: "adeccf000a94eb7517189ee0bd844a8bb9386a67ec3281779696c1dddf3955ea"
---

*The cover image is illustrative.*

**Security researchers have found malicious code on the national websites of Italian company Lavazza, linked to DarkSword, a collection of tools for attacking vulnerable versions of iOS. A separate warning involving Volvo's websites subsequently emerged. The case is particularly serious because users do not have to deliberately download a malicious application or click a suspicious message to be exposed to an attack.**

Security researcher Scott Helme reported the finding on dozens of Lavazza's international websites on 19 December. An independent analysis by Ask Haris found related code on 30 of the national or language versions examined, with the list of destinations in a country selector not being the same as a list of unique domains. Helme cited 32 websites, so it is more accurate to refer to around thirty confirmed or reportedly affected web destinations than to claim the number is identical in every analysis.

According to Ask Haris's monitoring, the code was removed between the evening of 19 December and the early morning of 20 December. Researchers subsequently warned of a possible similar compromise of Volvo's websites, but the scope and remediation status in that case have not yet been independently established.

## What is DarkSword?

DarkSword is not an ordinary phishing website that asks a user to enter a password. It consists of interconnected cyber techniques and software components that exploit vulnerabilities in iOS. Google Threat Intelligence Group and Lookout previously published technical analyses of the system.

An attack can begin with a visit to a compromised website on a vulnerable device. Malicious code attempts to exploit flaws in browser and operating system software. If the sequence of attempts succeeds, the attacker may gain access to data and functions that are normally unavailable to a website.

Depending on the device, system version and specific components, potentially exposed data include messages, login information, photographs, documents and information associated with crypto wallets. This is not proof that the same data were stolen from every visitor to Lavazza's websites. The number of successful infections and victims in this specific case has not been published.

## Why do attackers use the websites of well-known companies?

This pattern is known as an attack through a compromised trusted website, or a watering-hole attack. Instead of persuading a user to visit a completely unfamiliar domain, malicious content appears on a website that the user might visit for ordinary business or personal reasons.

A user may see the correct domain name, a legitimate HTTPS certificate and normal website content. HTTPS protects communication with the web server, but it does not guarantee that all content and scripts on the server are safe.

Multiple national versions of the same brand may share templates, central scripts or other technical components. Researchers observed similar placement of the injected code on Lavazza's websites. This does not yet establish the initial vulnerability, the entry point, a compromised supplier or the attacker's identity. It would be premature to conclude that a particular CMS, WordPress or a specific external platform caused the incident.

{{< support1 >}}

## Which iPhone versions are at risk?

The original DarkSword analyses focused particularly on vulnerable versions in the iOS 18 branch, including versions 18.4 to 18.7. Apple issued security patches for older devices as well, including iOS 18.7.7. Subsequent research also warned of signs of attempts to adapt some components to newer versions of iOS, but this is not equivalent to proof that all iPhones with iOS 26 or later have been successfully compromised.

The most important step is to use the latest compatible security update offered by Apple through the device's official settings, rather than assuming a specific release mentioned in earlier research protects against every subsequent variant of an attack.

## What can users do?

First, check the system version in the device settings and install the official update. Before updating, it is advisable to have a current backup of important data and access to the Apple Account. Do not install profiles or so-called security tools offered by unfamiliar websites or fraudulent infection alerts.

A visit to one of the reported websites is not itself proof that a device is infected. If there are concrete signs of compromise or a user was exposed to a targeted threat, they should seek professional assessment, review active sessions and change relevant passwords from a trusted device, and contact financial service providers if funds may be at risk. Apple's Lockdown Mode is an additional option for people exposed to unusually high risks, with limitations on some ordinary functions.

## What does this mean for web publishers?

For website owners, controlling the entire publishing chain is essential: their own code, external scripts, CMS plugins, advertising management systems and accounts with publishing privileges. Monitoring unexpected changes to templates and associated resources is particularly important, not merely monitoring whether the site is available.

Content security policies, access restrictions, integrity checks for suitable external resources and change logging can enable earlier detection of some forms of compromise. None of these measures provides complete protection on its own.

{{< support2 >}}

## Our analysis (Metaadvisor)

This case matters to both users and owners of digital publications. The usual security advice not to open suspicious links remains valid, but it is insufficient when the compromised website belongs to a recognised brand.

**Trust in a company and the security of its website are not the same thing.** The Lavazza case demonstrates why security monitoring must cover the entire infrastructure and why regular device updates remain essential.

For Volvo, further technical confirmation is needed before making claims about the number of affected websites, the duration of the incident or data theft.

**Follow Metaadvisor.eu for independent news and analysis on technology, crypto assets and financial business.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** Finding malicious code on Lavazza's websites does not confirm theft of data from every visitor. The scope and status of the possible Volvo incident have not yet been independently established.

<!-- Editorial sources (not displayed in the article):
https://intel.askharis.com/global/ah-gl-2026-005/
https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain
https://security.lookout.com/news-release/lookout-uncovers-darksword-ios-exploit-chain
https://support.apple.com/hr-hr/126793
https://securityaffairs.com/206058/malware/darksword-iphone-exploit-kit-hid-on-lavazzas-websites-volvo-may-be-next.html
-->
