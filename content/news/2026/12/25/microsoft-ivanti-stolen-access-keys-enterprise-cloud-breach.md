---
title: "Microsoft and Ivanti: stolen access keys exposed enterprise cloud systems"
slug: "microsoft-ivanti-stolen-access-keys-enterprise-cloud-breach"
date: "2026-12-25T18:00:00Z"
category: "hack"
translationKey: "microsoft-ivanti-cloud-security-breach"
editorial_source: "Microsoft Security Blog, 22.12.2026 (https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/); Ivanti – security advisory (https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US); Ireland NCSC (https://www.ncsc.gov.ie/pdfs/Invanti_ITSM_Security_incident.pdf); Obsidian Security (https://www.obsidiansecurity.com/incident-watch/ivanti-integration-suspicious-client-secret-sign-ins-in-multiple-customer-tenants); TechTarget, 22.12.2026 (https://www.techtarget.com/news/ivanti-cloud-itsm-outage-continues-following-security-incident/886593/)"
source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/"
author: "Metaadvisor.eu"
image_url: "/images/hack/Microsoft-Ivanti-Cloud-Security-Breach-2028.jpg"
featured_image: "/images/hack/Microsoft-Ivanti-Cloud-Security-Breach-2028.jpg"
image: "/images/hack/Microsoft-Ivanti-Cloud-Security-Breach-2028.jpg"
thumbnail: "/images/hack/Microsoft-Ivanti-Cloud-Security-Breach-2028.jpg"
image_alt: "Microsoft and Ivanti: stolen access keys exposed enterprise cloud systems"
image_credit: "Metaadvisor.eu"
tags: ["Microsoft", "Ivanti", "Cloud", "Cybersecurity", "Microsoft Entra ID", "Microsoft 365", "Storm-3429"]
description: "Microsoft confirmed unauthorized access to corporate cloud environments via Ivanti. Some attacker-created keys had expiry dates in December 2028."
summary: "Microsoft confirmed unauthorized access to corporate cloud environments via Ivanti. Some attacker-created keys had expiry dates in December 2028."
categories: ["hack"]
localization_review_sha256: "86d3327a6a6514d1001860b04b7396890c074dca25ecf5ba19568bcb0a413c39"
---

*The cover image is illustrative.*

**Microsoft has confirmed that attackers gained access to customers' Microsoft cloud environments using credentials stolen during a cyberattack on Ivanti. Within some compromised systems, the attackers even created their own access keys, establishing additional avenues of unauthorized access independent of the original stolen credentials.**

The incident demonstrates how much a company's security depends on the security of external digital service providers entrusted with access to its business infrastructure.

## What happened?

Ivanti is a US technology company that develops software for managing information systems, devices, user accounts and enterprise IT services. The first suspicious activity was detected on 17 December 2026 in one of its cloud environments. After activity was also detected in other environments, Ivanti suspended its cloud-based IT Service Management (ITSM) platform as a precaution on 21 December.

According to available information, attackers accessed a database storing credentials that enterprise customers had entrusted to the platform to connect with other systems. Ivanti reported that stolen credentials had been used against a limited number of customer environments. Ireland's National Cyber Security Centre published a separate warning.

## Incident timeline

| Date | Event |
|---|---|
| 17 Dec 2026 | Ivanti detects the first suspicious activity |
| 18 Dec 2026 | Microsoft records the first confirmed successful unauthorized access associated with the campaign |
| 20 Dec 2026 | Suspicious activity is identified in additional environments |
| 21 Dec 2026 | Ivanti suspends cloud ITSM services |
| 22 Dec 2026 | Microsoft publishes its technical analysis |
| 23 Dec 2026 | Additional details and customer warnings are published |

Microsoft tracks the threat actor as **Storm-3429**.

## How did the attackers access Microsoft environments?

Enterprise customers often connect different applications to Microsoft 365 to automate everyday processes. For example, a message that a customer sends to a technical support address can automatically be converted into a support ticket within Ivanti's application. For such automation to work, the application requires appropriate permissions and its own access credentials.

In this case, precisely such credentials, known as *client secrets*, were compromised. Unlike ordinary user sign-ins, an application can authenticate without an employee being present. The multifactor authentication that employees use when signing in does not necessarily apply to this form of access.

## Attackers created their own keys – some were set to expire in December 2028

Microsoft discovered that attackers had added their own credentials and certificates to other business applications in several compromised environments. Some newly created access keys had scheduled expiration dates as late as December 2028. Microsoft also confirmed that subsequent sign-ins had been performed using some of these additional credentials.

This means simply replacing the original stolen key is not necessarily sufficient without reviewing other applications and their permissions. A scheduled expiration date does not mean that credentials remain active if they have since been revoked.

## What data could the attackers access?

The scope of access depended on the permissions assigned to each compromised application.

| Potentially accessible resources | Risk |
|---|---|
| Business email | Access to confidential communications |
| User accounts | Collection of employee information |
| Business applications | Unauthorized access to connected services |
| Administrative privileges | Expansion of the compromise |
| Cloud infrastructure | Access to additional corporate resources |
| Application credentials | Longer-term unauthorized access |

Microsoft confirmed searches and retrieval of certain email messages in individual customer environments. It has not been confirmed that all Ivanti customers were compromised.

## What should enterprises review?

- Their inventory of external applications connected to business systems.
- Permissions granted to those applications.
- Validity and age of access keys.
- Unrecognized applications, certificates and credentials.
- Logs of sign-ins and access to business data.
- The possibility of restricting access to essential resources only.

## Our perspective

The incident shows that a company's security is no longer limited to its computers, employees and passwords. A business can have strong protection, multifactor authentication enabled and regularly updated systems, and still be exposed through an external application to which it previously granted access.

It is particularly concerning that such integrations often operate for years without regular reviews of their permissions. The development of artificial intelligence and AI agents further increases the number of applications entrusted with access to corporate email, documents, databases and business processes.

Every new integration increases the need for access controls, independent security reviews and the ability to revoke permissions quickly.

**Securing your own system is not enough if you do not know who holds the keys to it.**

Follow Metaadvisor.eu for independent news and analysis on technology, artificial intelligence and cybersecurity.

*Created in collaboration with AI.*

**Disclaimer:** This content is for informational purposes only and does not constitute professional security, legal or investment advice. The information is based on publicly available reports and may change as the investigation continues.
