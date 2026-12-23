---
title: "Microsoft IIS and ASP.NET face widespread cyberattacks: the NemesIIS worm spreads through compromised servers"
slug: "microsoft-iis-asp-net-nemesiis-worm-mass-cyberattacks"
date: "2026-12-23T00:00:00Z"
category: "hack"
translationKey: "microsoft-iis-nemesiis-security-alert"
editorial_source: "Microsoft Security Blog (https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/); NCSC-NL – 17 December update (https://www.ncsc.nl/en/alerts/case-microsoft-net-framework-nemesiis); CERT-EU (https://cert.europa.eu/publications/security-advisories/2026-024)"
source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/"
author: "Metaadvisor.eu"
image_url: "/images/hack/Microsoft-IIS-NemesIIS-Security-Alert.jpg"
featured_image: "/images/hack/Microsoft-IIS-NemesIIS-Security-Alert.jpg"
image: "/images/hack/Microsoft-IIS-NemesIIS-Security-Alert.jpg"
thumbnail: "/images/hack/Microsoft-IIS-NemesIIS-Security-Alert.jpg"
image_alt: "Microsoft IIS and ASP.NET face widespread cyberattacks: the NemesIIS worm spreads through compromised servers"
image_credit: "Metaadvisor.eu"
tags: ["Microsoft", "IIS", "ASP.NET", ".NET Framework", "NemesIIS", "Cybersecurity"]
description: "Microsoft and the Dutch NCSC confirmed active exploitation of vulnerabilities and the spread of the NemesIIS worm. Patching alone is insufficient if a system has already been compromised."
summary: "Microsoft and the Dutch NCSC confirmed active exploitation of vulnerabilities and the spread of the NemesIIS worm. Patching alone is insufficient if a system has already been compromised."
categories: ["hack"]
localization_review_sha256: "5b757e120c16dbfeaab57f08af3438358447b0304f52374970036b376eaeca5b"
---

*The cover image is illustrative.*

**Microsoft web servers exposed to the internet have become targets of widespread cyberattacks following the discovery of several serious vulnerabilities. On 15 December, Microsoft confirmed the emergence of the self-propagating NemesIIS computer worm, while on 17 December the Dutch National Cyber Security Centre (NCSC) announced that a vulnerability in the HTTP.sys component was also being actively exploited. Organisations running Microsoft IIS and ASP.NET on .NET Framework should check that their systems have been updated and establish whether they may have been compromised before the patches were installed.**

## Three vulnerabilities under particular scrutiny

| Vulnerability | Status according to available advisories |
|---|---|
| CVE-2026-142748 | Widespread active exploitation |
| CVE-2026-105519 | Confirmed active exploitation |
| CVE-2026-145705 | Active exploitation confirmed on 17 December |

The most critical vulnerability enables an attacker to execute unauthorised code on a vulnerable server without first logging in. The other vulnerabilities further increase the risk of unauthorised access to data and systems. Microsoft has released security updates, including an additional out-of-band patch following the initial advisory.

The NCSC states that ASP.NET Core and .NET 5 or later versions are not affected by the specific vulnerability CVE-2026-142748. This does not confirm that they are automatically protected from all the other vulnerabilities listed; the actual components and configuration of each system must be checked.

## Why does a computer worm increase the danger?

NemesIIS differs from an isolated attack on a server because it can use compromised systems to spread further to other vulnerable systems. Microsoft and the NCSC also warn of subsequent activity such as theft of credentials, installation of persistence mechanisms, deployment of cryptocurrency miners and ransomware, and possible propagation into an internal network.

## What should website owners do?

Administrators should establish whether their infrastructure uses the affected components, apply the relevant Microsoft security patches and restart systems where necessary. Organisations that did not install updates in time should not regard installation itself as proof that the system is clean. The NCSC recommends reviewing available logs from 8 December onwards, analysing unknown changes and activity and, depending on the investigation findings, revoking potentially compromised credentials and restoring trust in the system.

Shared hosting customers should ask their service provider for confirmation of the affected technologies and the implementation of protective measures. Using a Windows computer or ASP.NET alone is not proof of infection.

## Our analysis

The incident shows why server security maintenance should also encompass checks for previous intrusions, not just the installation of updates. A server that has been compromised once may remain at risk even after the initial vulnerability is closed. For portals, online shops and other digital services, regular updates, monitoring, reliable backups and clearly assigned responsibility for every layer of infrastructure are essential.
