---
title: "Microsoft IIS and ASP.NET face widespread cyberattacks: the NemesIIS worm spreads through compromised servers"
slug: "microsoft-iis-asp-net-nemesiis-worm-mass-cyberattacks"
date: "2026-12-23T00:00:00Z"
category: "hack"
translationKey: "microsoft-iis-nemesiis-security-alert"
editorial_source: "Microsoft Security Blog (https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/); NCSC-NL – 17 December update (https://www.ncsc.nl/en/alerts/case-microsoft-net-framework-nemesiis); CERT-EU (https://cert.europa.eu/publications/security-advisories/2026-024); SentinelOne, 18.12.2026 (https://www.sentinelone.com/blog/nemesiis-from-one-http-request-to-stolen-machine-keys/); Schneider Electric, SEVD-2026-352-01, 18.12.2026 (https://www.se.com/ph/en/download/document/SEVD-2026-352-01/); Hexastrike Cybersecurity, 20.12.2026 (https://hexastrike.com/resources/blog/threat-intelligence/nemesiis-in-the-wild-a-crowded-server-and-a-self-installed-patch/); Field Effect, 22.12.2026 (https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); CISA KEV (https://www.cisa.gov/known-exploited-vulnerabilities-catalog); CISA KEV official data (https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json); Microsoft MSRC (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748); Microsoft MSRC (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519); Microsoft MSRC (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705)"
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

*Content updated on 23 December 2026 with additional research and security guidance. The original publication date is retained.*

**Microsoft web servers exposed to the internet have become targets of widespread cyberattacks following the discovery of several serious vulnerabilities. On 15 December, Microsoft confirmed the emergence of the self-propagating NemesIIS computer worm, while on 17 December the Dutch National Cyber Security Centre (NCSC) announced that a vulnerability in the HTTP.sys component was also being actively exploited. Organisations running Microsoft IIS and ASP.NET on .NET Framework should check that their systems have been updated and establish whether they may have been compromised before the patches were installed.**

## Three vulnerabilities under particular scrutiny

| Vulnerability | Status according to available advisories |
|---|---|
| CVE-2026-142748 | Widespread active exploitation |
| CVE-2026-105519 | Confirmed active exploitation |
| CVE-2026-145705 | Active exploitation confirmed on 17 December |

The most critical vulnerability enables an attacker to execute unauthorised code on a vulnerable server without first logging in. The other vulnerabilities further increase the risk of unauthorised access to data and systems. Microsoft has released security updates, including an additional out-of-band patch following the initial advisory.

The NCSC states that ASP.NET Core and .NET 5 or later versions are not affected by the specific vulnerability CVE-2026-142748. This does not confirm that they are automatically protected from all the other vulnerabilities listed; the actual components and configuration of each system must be checked.

### How the three vulnerabilities differ

- **CVE-2026-142748 (NemesIIS)** affects classic ASP.NET runtime compilation in .NET Framework. It permits remote code execution without authentication on an affected IIS server. Microsoft issued the applicable .NET Framework fix on 8 December.
- **CVE-2026-105519** affects IIS applications using ASP.NET Forms authentication and configuration-based access restrictions. Under the relevant conditions, an attacker can bypass those restrictions, potentially execute code or obtain sensitive application data. Microsoft issued a separate emergency Windows/IIS update on 10 December; the Dutch NCSC reports the additional update on 11 December.
- **CVE-2026-145705 (IIS2Bleed)** is an information-disclosure flaw in the Windows HTTP.sys component involving HTTP/2 and HTTP/3. Under certain configurations, it can expose sensitive memory or configuration information, including application secrets, which can increase subsequent compromise risk. The applicable Windows security update was released on 8 December.

CISA's Known Exploited Vulnerabilities catalogue documented active exploitation by adding these vulnerabilities on 9, 10 and 16 December respectively. It also identifies known ransomware use for CVE-2026-142748. The dates concern catalogue entries; NCSC's 17 December announcement describes the later confirmation of HTTP.sys exploitation. CERT-EU recommends installing the applicable Windows and .NET Framework updates and checking for compromise. The exact packages depend on the operating system and framework version.

## Why does a computer worm increase the danger?

NemesIIS differs from an isolated attack on a server because it can use compromised systems to spread further to other vulnerable systems. Microsoft and the NCSC also warn of subsequent activity such as theft of credentials, installation of persistence mechanisms, deployment of cryptocurrency miners and ransomware, and possible propagation into an internal network.

## SentinelOne: stolen keys can outlast the initial attack

On 18 December, SentinelOne described evidence of ASP.NET machine-key theft, including a case involving an Exchange server. These secrets protect the integrity and confidentiality of application data. When stolen, they may allow an intruder to regain unauthorised access even after the initial vulnerability has been closed. Researchers also documented attempts to establish lasting access through web shells, increase privileges and reach other systems in the organisation's network.

An update addresses the vulnerability that enabled entry. It cannot revoke stolen secrets or remove existing malicious access. Security teams must therefore distinguish patch management from incident response, and assess both the affected host and the connected environment.

## Schneider Electric: implications for industrial systems

Schneider Electric issued security notification SEVD-2026-352-01 on 18 December and continues to investigate the effects of the Microsoft vulnerability on its product portfolio. The notice identifies different levels of exposure. EcoStruxure Power Operations, Power Monitoring Expert, Site Server and Geo SCADA Expert are described as unaffected at the product level, while their Microsoft hosting environment needs the applicable security updates. The SCADA functionality of Plant iT / brewmaxx is also described as unaffected directly, but its Windows web portal requires Microsoft remediation. Plant Integrate iT and LINEoptimize customers are directed to Microsoft's guidance.

For Foxboro DCS Maintenance Advisor and Batch Management, the vendor recommends applying Microsoft updates in Off Mesh deployments. For Mesh deployments, Schneider Electric was still qualifying those patches and recommended restricting network access in the meantime. This distinction matters for industrial operators where a host update may require coordinated testing. The advisory establishes exposure and remediation guidance; it does not establish that these products or industrial facilities have been compromised.

## Hexastrike: when an attacker closes the vulnerability

In a 20 December report, Hexastrike described a compromised IIS server at a mid-sized German company. Nearly a hundred IP addresses sent exploitation requests within five days, and seventeen addresses were associated with code execution. Different intruders pursued different objectives, including secret theft and cryptocurrency mining. One persistent operator gained elevated privileges and reached other systems in the company's network.

Investigators found that an intruder had temporarily closed the exploitable path to prevent further use by competitors, while malicious access persisted. This was an unauthorised alteration and could cease to be effective after system changes. A previously vulnerable server that no longer responds to external checks may still be under an attacker's control. Confirm the installed vendor update and restart, examine evidence of prior access and investigate unexpected configuration changes.

## Field Effect: 14,341 requests observed by its sensors

In its 22 December update, Field Effect reported that its honeypot sensors recorded 14,341 exploitation requests originating from 63 IP addresses between 10 and 21 December, covering ten payload types. Six addresses sent requests intended to execute commands. The researchers also recorded attempts to deliver and run additional malicious software. These requests could not execute on the passive, non-vulnerable sensors.

The figures are specific to Field Effect's sensors and observation period. They measure attempted requests and source addresses, rather than compromised servers, individual attackers or the overall scale of the global campaign. A decrease in traffic in that sample cannot establish that the wider danger has diminished.

## What should website owners do?

Administrators should establish whether their infrastructure uses the affected components, apply the relevant Microsoft security patches and restart systems where necessary. Organisations that did not install updates in time should not regard installation itself as proof that the system is clean. The NCSC recommends reviewing available logs from 8 December onwards, analysing unknown changes and activity and, depending on the investigation findings, revoking potentially compromised credentials and restoring trust in the system.

Shared hosting customers should ask their service provider for confirmation of the affected technologies and the implementation of protective measures. Using a Windows computer or ASP.NET alone is not proof of infection.

### Response priorities for companies and hosting providers

- Identify the exposed IIS and ASP.NET services and the relevant Windows and .NET Framework versions, including managed and third-party applications. Apply all applicable security releases and verify that the server has restarted. A restart of IIS alone is insufficient for the required system updates.
- Isolate potentially compromised hosts. Preserve logs, endpoint and network evidence from 8 December onward and involve incident-response specialists. Investigate unauthorised accounts, persistence, unexplained outbound traffic and access to other systems, including backups. Where a clean state cannot be established, rebuild from a trusted source.
- After containment and patching, replace exposed application machine keys, service credentials, API tokens and cloud credentials using vendor guidance. Coordinate the change across shared application environments and revoke existing sessions where appropriate. Apply least privilege, segment networks and restrict unnecessary outbound access.
- For unsupported Windows Server 2012 and 2012 R2, NCSC recommends isolation and migration or decommissioning because no applicable NemesIIS fix is listed. Use Microsoft's recommended WAF measures as additional protection while maintaining the vendor's patch requirements.

For customers, request confirmation of the provider's patch and investigation status and follow any official account-security instructions if a breach is confirmed. An unexplained absence of alerts cannot establish the safety of a shared server.

## Our analysis

The incident shows why server security maintenance should also encompass checks for previous intrusions, not just the installation of updates. A server that has been compromised once may remain at risk even after the initial vulnerability is closed. For portals, online shops and other digital services, regular updates, monitoring, reliable backups and clearly assigned responsibility for every layer of infrastructure are essential.

The new reports reinforce the importance of independent evidence of recovery. The number of hostile requests reflects surveillance coverage, and a negative vulnerability scan only describes the current observable behaviour. A company should be able to demonstrate that its updates are effective, its credentials are trustworthy and its environment has been investigated. For hosting providers, this includes a clear account of remediation and appropriate communication with affected customers. For industrial operators, coordinated vendor guidance and testing are especially important because security and operational continuity must both be protected.
