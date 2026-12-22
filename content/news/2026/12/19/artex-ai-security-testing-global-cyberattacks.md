---
title: "ARTEX: How an AI Security Testing Tool Became a Means of Global Cyberattacks"
slug: "artex-ai-security-testing-global-cyberattacks"
date: "2026-12-19T14:50:00Z"
category: "hack"
translationKey: "artex-fbi-ai-cyber-threat"
editorial_source: "FBI – FLASH-20261113-001, 13 November 2026; Microsoft Security – ARTEX agentic AI framework, 25 November 2026; Google Threat Intelligence – ARTEX and friends, 30 October 2026; Microsoft – ConnectWise supply-chain incident, 21 October 2026; ConnectWise Trust Center; SANS; CISA"
source_url: "https://www.ic3.gov/CSA/2026/261113.pdf"
author: "Metaadvisor.eu"
image_url: "/images/hack/FBI-cyber-alert-on-ARTEX-threat.jpg"
featured_image: "/images/hack/FBI-cyber-alert-on-ARTEX-threat.jpg"
image: "/images/hack/FBI-cyber-alert-on-ARTEX-threat.jpg"
thumbnail: "/images/hack/FBI-cyber-alert-on-ARTEX-threat.jpg"
image_alt: "FBI cybersecurity warning concerning the ARTEX AI platform."
image_credit: "Metaadvisor.eu"
tags: ["ARTEX", "FBI", "AI Agents", "Cybersecurity", "Data Breach", "Penetration Testing"]
description: "The FBI, Microsoft and Google analyse ARTEX misuse. We explain Go, Next.js and PostgreSQL, the role of mobile phones, data modifications and defences against AI-automated attacks."
summary: "The FBI, Microsoft and Google analyse ARTEX misuse. We explain Go, Next.js and PostgreSQL, the role of mobile phones, data modifications and defences against AI-automated attacks."
categories: ["hack"]
localization_review_sha256: "bda2bf403e09800930ed11c88a84d182fd8432b5cf0d5bc0d3ae0ef16f64f400"
lastmod: "2026-12-22T08:00:00Z"
---

*The cover image is illustrative.*

**Tools designed to identify security vulnerabilities in information systems are increasingly being misused. One noteworthy example is ARTEX, an open-source platform that uses artificial intelligence to automate security testing. Its significance does not lie in inventing an entirely new type of cyberattack, but in combining existing security tools and AI agents into a system that can carry out a series of connected tasks with less human effort.**

On 13 November 2026, the US Federal Bureau of Investigation (FBI) published security alert FLASH-20261113-001 concerning the use of ARTEX in cyberattacks worldwide. According to the FBI, different groups and individuals associated with cyber threats have used the platform since at least August 2026.

Against the backdrop of new warnings from US banks about the growing threat of AI-assisted attacks, ARTEX demonstrates how the security environment is changing. Microsoft and Google have published additional analyses that help explain the technology and how it is being misused.

## What exactly is ARTEX?

ARTEX is not a stand-alone large language model like ChatGPT, Claude or Gemini. It is a multi-agent platform that connects large language models with other security tools and automates part of the penetration-testing process.

Penetration testing is an authorised assessment of an information system's resilience to attacks. Specialists seek to identify security weaknesses, assess their impact and recommend fixes. In legal and business terms, the agreed authorisation and boundaries of the assessment are essential.

The same tools can be misused to examine systems without their owners' permission. The problem is not only the capability of a single AI model but the combination of automated activities encompassing planning, task allocation, data analysis and preparation of results.

## Programming language, web interface and database: what is ARTEX made of?

According to technical analyses, ARTEX includes a server-side component written in Go, a web interface developed with Next.js, and the PostgreSQL relational database. These three components serve different purposes.

Go is a programming language designed for the development of efficient network and server systems. It is well suited to handling multiple concurrent tasks. In a multi-agent system, such a server layer is important for coordinating requests, processes, external tools and the exchange of results.

Next.js is not a separate programming language but a framework in the JavaScript/TypeScript ecosystem, associated with React. It enables the development of web applications that users access through a browser. PostgreSQL is a database, a system for storing and processing structured information.

A multi-agent architecture means different agents can assume different roles in processing the same task. One may structure a plan, another analyse available information, and a third check the results, while the system coordinates them in a shared workflow.

The use of Go, Next.js, PostgreSQL or multiple agents is not itself a security threat. These are widespread technologies used in many legitimate business applications. The risk depends on the permissions available to the system as a whole and the purpose for which it is used.

{{< support1 >}}

## Can ARTEX run on an iPhone?

Part of the public debate about ARTEX has focused on the fact that its web interface can be controlled from a mobile phone. However, accessing an interface from a phone is not the same as carrying out demanding analysis on the phone itself.

It is common for a web application on a mobile phone to display the interface while tasks, data processing and communication with AI models take place on a remote server or connected infrastructure. The phone then serves as a control interface.

This is similar to using online banking or an application for administering a website: the phone's screen does not imply that the banking system or web server is located inside the phone.

ARTEX should therefore not be portrayed as a special “iPhone application” that can compromise any system on its own. That would be an inaccurate explanation of the architecture, just as it would be inaccurate to claim that launching a particular AI tool automatically gives the user all the skills of an experienced security specialist.

## Open source and the development of multiple versions

According to analyses by Microsoft and Google, ARTEX became publicly available in July 2026 as a project associated with the pseudonym Autumn-27. The original repository was removed in October 2026, but open-source code can be copied, forked into new repositories and modified independently of its original author.

Researchers also tracked related versions, including ARTEX Pro. Microsoft reports that in November the company ThreatBook publicly claimed ownership of the project and began offering commercial access to that version. A claim of ownership must be distinguished from an independently established identity of the original author. Security reports cite more than 1,600 publicly exposed consoles during the observation period in early November. This is the number of accessible control interfaces observed, not a confirmed number of victims, a count of successful attacks or necessarily the number of different individuals using the tool.

An author's pseudonym or place of origin does not prove that a government controls the project. Microsoft's analysis of the tool's use by a particular state-linked threat actor does not mean all ARTEX installations and users are associated with that actor.

## From financial institutions to government systems

The FBI described the use of ARTEX against organisations in financial services, government, defence, technology and semiconductor manufacturing, energy, healthcare, manufacturing, telecommunications and legal services. This diversity shows that the risk extends beyond technology companies.

In one documented case, attacks on South Korean financial institutions resulted in the theft of personal information relating to around 67,000 people. Another case involved ConnectWise Cloud Backup customers. On 21 October, Microsoft reported that following unauthorised access to application infrastructure, attempted sign-ins were recorded in more than 2,250 Microsoft 365 customer environments. Successful unauthorised sign-ins were also recorded in some environments. In its later summary the FBI described the broad reach of the supplier compromise, while Microsoft distinguished the login attempts more precisely from established access to individual environments.

In a separately observed part of the same broader campaign, between 10 and 14 October, Microsoft recorded more than 151,000 unsuccessful sign-ins targeting 327 accounts across eight organisations. No successful authentication was recorded in that observed portion. These figures should not be confused with the number of environments affected by the subsequent ConnectWise incident. Neither 151,000 events nor more than 2,250 targeted environments represents a count of independently confirmed victims.

ConnectWise confirmed the incident involving Cloud Backup in its own notice, as well as the subsequent restoration of the service. Customers of the supplier should recognise that restoration of service does not automatically establish that each individual environment is secure. An appropriate separate assessment of their own systems is necessary. Moreover, the mention of ARTEX in an incident report does not mean every action in the incident was performed exclusively using that tool.

## AI agents did not merely read data – they changed it

In a forensic analysis published on 30 October 2026, Google Threat Intelligence also describes a case in which the tool acted through the existing functionality of a business application. An employee record in a legacy database was modified, and changes to other records were recorded as well. In the same account, Google reports the misuse of the application's built-in notification system to send test messages to more than 1,300 internal users' email addresses.

This does not prove that all of those individuals had their identities changed, that all messages were read or that 1,300 accounts were compromised. Google did not publicly identify the employee whose record was changed or the specific fields in that record. Nevertheless, the example matters because a cyber incident can compromise data integrity as well as confidentiality: an inaccurate record can remain in a system even after the attacker has lost access.

For organisations processing personal, health, education or financial data, this means that alongside access controls and protection against theft, they need records of changes, the ability to compare historical and current states, and a verifiable process for restoring data.

## Is ARTEX really something entirely new?

Dual-use security tools have existed for decades. Penetration-testing frameworks, tools for analysing credentials and platforms for simulating attacker behaviour were developed for legitimate security purposes, but some have also been used in criminal activity.

Examples of dual-use tools known from earlier periods include Metasploit for authorised security testing, Cobalt Strike for attack simulation, and Mimikatz, used in security research to analyse credentials. Their history shows that open source, commercial software and the number of available functions by themselves do not determine the legitimacy of their use.

Microsoft's ARTEX analysis is particularly important because it does not reduce the threat to the emergence of an entirely new attack technique. The change is in automation and coordination of existing processes. AI can simplify analysis of results and selection of the next task, and can enable processes to be repeated across a greater number of systems.

An attacker may still need suitable infrastructure, an accessible vulnerable environment, credentials or other prerequisites. The tool is not a universal key that automatically opens protected systems.

For defenders, the distinction between the tool's capabilities and the actual success of attacks is useful. A success metric during security testing depends on the conditions, scope and type of target. A marketing claim or comparison of platforms on one benchmark is not proof that a tool can successfully attack any organisation.

## Why is attack automation particularly dangerous?

Complex cyber incidents have traditionally required substantial time, technical expertise and coordination. AI platforms can automate some of those activities, reducing the human effort required for particular processes.

Security professionals may therefore face not only more sophisticated threats but a higher number of attempts. An attacker does not necessarily have to become more technically advanced to achieve a greater operational impact when software performs part of the repetitive work.

This is particularly important for organisations with small IT teams and limited security budgets. They may have more systems than they can regularly check manually. Attackers benefit from weak and reused passwords, unprotected application access keys, outdated software, excessive administrative privileges and insufficiently controlled external providers.

ARTEX does not invent all these weaknesses. Automation can increase the speed at which existing weaknesses are identified, which is already a sufficiently serious change.

## How can organisations protect themselves?

Protection requires a combination of technical and organisational measures: regularly applying security patches, implementing multi-factor authentication, limiting administrative privileges, monitoring unusual activity, segmenting information systems, reviewing external service providers, maintaining backups and recovery plans.

It is important to monitor system behaviour rather than just recognisable names of particular attack tools. If an unusually large number of sign-ins, data access requests or attempts to change security settings suddenly occurs, monitoring should alert defenders regardless of whether an attacker is using ARTEX, another tool or their own software.

Organisations should also review the permissions of their own AI agents. An agent designed to write text does not need unlimited access to a production database. An agent developing software need not have the right to deploy it independently in production. An AI system should not be able to grant itself additional permissions, continue execution arbitrarily or disable its own monitoring mechanisms.

{{< support2 >}}

## Our analysis (Metaadvisor)

The ARTEX case confirms that threats need not arise exclusively from AI models specifically developed for malicious purposes. Legitimate tools created to improve security can become part of attack infrastructure.

This presents regulators and technology companies with a difficult problem. Restricting the development of penetration-testing tools could make the work of professionals defending information systems harder, while uncontrolled misuse increases risks for many users. At the same time, safeguards applied to individual AI models may not be sufficient when multiple models, agents and external tools are combined into a more autonomous system.

It is important not to create the impression that basic security weaknesses have become less important with the arrival of AI agents. On the contrary, the faster systems can be examined automatically, the more important it becomes to eliminate unnecessary permissions, configuration weaknesses and vulnerable software before someone finds them.

**The security of AI agents is becoming as important as the security of AI models themselves.** The most dangerous combination is not necessarily the most advanced model but a highly capable automated system that encounters poorly secured infrastructure and has the ability to act without authorisation.

**Follow Metaadvisor.eu for independent news and analysis of artificial intelligence, cybersecurity and technology businesses.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** Expanded and corrected version of the original article of 19 December 2026. The figure of 1,600 refers to observed publicly accessible consoles; more than 2,250 refers to environments associated with login attempts, not a confirmed number of compromised organisations. The technical analysis does not prove that processing takes place on an iPhone or that ARTEX is a stand-alone AI model. The change to an employee record is based on Google's forensic analysis of 30 October; the person's identity and the content of the modified fields were not specified.

<!-- Urednički izvori (ne prikazuju se u tekstu):
- Primarni: [FBI – FLASH-20261113-001, 13.11.2026.](https://www.ic3.gov/CSA/2026/261113.pdf)
- Primarni: [Microsoft Security – What defenders need to know about ARTEX, 25.11.2026.](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/)
- Primarni: [Google Threat Intelligence – ARTEX and friends enter agentic offensive frameworks](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks)
- Izvorni članak MetaAdvisora (19.12.2026.), zadržati njegov postojeći URL, datum objave i translationKey: https://metaadvisor.eu/news/artex-ai-security-testing-global-cyberattacks/
- Primarni: Microsoft, analiza incidenta ConnectWise (21.10.2026.): https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/
- Primarni: ConnectWise Trust Center, obavijesti o Cloud Backupu: https://www.connectwise.com/company/trust/advisories
- Dodatni stručni izvor: SANS, 15.12.2026.: https://www.sans.org/blog/understanding-connectwise-incident
- CISA – povijesni kontekst alata dvojne namjene: https://www.cisa.gov/sites/default/files/publications/AA20-258A-Chinese_Ministry_of_State_Security-Affiliated_Cyber_Threat_Actor_Activity_S508C.pdf
-->
