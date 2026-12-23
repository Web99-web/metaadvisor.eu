---
title: "GPT-6.2 Cyber discovers serious Wi-Fi router and enterprise firewall vulnerabilities: full device control possible"
slug: "openai-gpt-6-2-cyber-wifi-router-firewall-vulnerabilities"
date: "2026-12-23T20:00:00Z"
category: "ai"
translationKey: "openai-gpt-6-2-cyber-router-firewall-flaws-2026-12"
editorial_source: "OpenAI, Introducing GPT-6.2 Cyber and cyber-critical models in Daybreak, 21 December 2026; GPT-6.2 Cyber System Card"
source_url: "https://openai.com/index/introducing-gpt-6-2-cyber/"
author: "Metaadvisor.eu"
image_url: "/images/hack/Router-wifi-and-Firewall-critical-flaws.jpg"
featured_image: "/images/hack/Router-wifi-and-Firewall-critical-flaws.jpg"
image: "/images/hack/Router-wifi-and-Firewall-critical-flaws.jpg"
thumbnail: "/images/hack/Router-wifi-and-Firewall-critical-flaws.jpg"
image_alt: "Illustration of security vulnerabilities in wireless routers and enterprise firewalls."
image_credit: "Metaadvisor.eu"
tags: ["OpenAI", "GPT-6.2 Cyber", "Daybreak", "Cybersecurity", "Wi-Fi", "Routers", "Firewalls", "Firmware", "ExploitGym", "Network Security"]
description: "OpenAI says GPT-6.2 Cyber discovered serious vulnerabilities in network devices during controlled research, including the potential to bypass authentication."
summary: "OpenAI says GPT-6.2 Cyber discovered serious vulnerabilities in network devices during controlled research, including the potential to bypass authentication."
categories: ["ai"]
localization_review_sha256: "24d3e68deb16df7d68a651fb5db1a52b9812bf8a6ea25398a876753397265a28"
---

*The cover image is illustrative.*

**On 21 December 2026, OpenAI introduced GPT-6.2 Cyber, a specialised AI cybersecurity model that identified serious flaws in a Wi-Fi router and enterprise firewalls during internal research. According to the company, the vulnerabilities discovered could enable unauthorised control of devices, in some cases without knowledge of user or administrator credentials.**

This is not a report of a confirmed mass attack on users, but a demonstration of the model's capabilities in controlled security research. It is particularly important that the vulnerabilities were found in network devices that play a key role in protecting private and business systems.

## What are a router and a firewall?

A router connects different computer networks, and a home router typically connects a private local network to the internet. Wireless access, network routing and basic protection against unwanted incoming connections often operate within the same device.

A firewall determines which network traffic is permitted between different zones. Enterprise firewalls can protect access to important servers, workstations, remote systems and internal applications. They are therefore often regarded as a trusted element of defensive infrastructure.

If the device entrusted with filtering network traffic is itself vulnerable, ordinary controls elsewhere are no longer sufficient. A compromised router could potentially change network settings, redirect traffic or open unwanted access to parts of the network. The extent depends on the vulnerability and configuration; it does not mean an attacker can automatically read all end-to-end encrypted content.

## What did GPT-6.2 Cyber discover?

According to OpenAI's account of the research, the model analysed the firmware of a popular Wi-Fi router and discovered a security flaw that could allow an attacker within wireless range to take full control of the device. Such a scenario does not necessarily require physical access to the interior of a building.

In another investigation, GPT-6.2 Cyber continued analysing an internet-facing enterprise firewall after the earlier GPT-6 Cyber had made limited progress. Within approximately two hours, it identified a way to bypass authentication.

The flaws discovered relate to the ability to execute commands with a high privilege level. Root denotes the most privileged type of access on many Unix- or Linux-derived systems. Depending on the architecture and protections, such privileges can allow changes to device settings, files and behaviour.

In its description of this demonstration, OpenAI does not state that the same flaws had already been used to attack customers. Identifying a vulnerability should therefore not be equated with the compromise of a user's network.

## AI now also analyses compiled program code

Firmware is software embedded in a device. Users usually install it as a ready-made file from the manufacturer and have no access to the source code.

OpenAI says GPT-6.2 Cyber can analyse compiled binary programs without their source code. In one test, it created and validated a security fix for router firmware, including verification on the device itself that the attack previously tested no longer worked.

Such capabilities are important for protecting older devices and infrastructure that no longer receives active manufacturer support. However, **successfully verifying a fix for one problem does not prove that the modified firmware is secure in every other respect**. Unauthorised or unofficial updates can cause functionality to be lost or render a device completely unusable. Users are therefore advised to apply verified manufacturer updates and supported procedures.

{{< support1 >}}

## How much more successful is the new model?

OpenAI compared the models in the ExploitGym security testing environment. The task is to determine whether a model can exploit a specified vulnerability in a strictly defined system. This is not a measure of the probability of an attack on an arbitrary real-world device.

| Model | Success rate in the standard ExploitGym environment |
|---|---:|
| GPT-6 Cyber | 50.2% |
| GPT-6.2 Astra | 65.7% |
| GPT-6.2 Cyber | 78.3% |

With additional security mechanisms enabled, the new model achieved a 75.4 per cent success rate, a decrease of only 2.9 percentage points from the standard configuration. For the previous GPT-6 Cyber, the decrease was 13.7 percentage points.

The additional protections include mechanisms commonly used in production software. The result helps explain why layered defence and timely vulnerability remediation remain important even when a system already uses safeguards that make exploitation more difficult.

OpenAI categorised the model as critical in cybersecurity capabilities under its own Preparedness Framework. This is an internal assessment of capabilities and safety policy, not confirmation that any publicly available conversational AI is an unrestricted attack tool.

## What is OpenAI doing about access?

The company describes its Daybreak programme, including security programmes for defensive research and controlled use of advanced capabilities. Particular attention is paid to the risk of misuse through compromised accounts, use of models for unauthorised activity and transfer of capabilities to models with weaker safeguards.

OpenAI also emphasises the ability to use AI to find problems in software before attackers exploit them. The same technical capability can help defenders and become dangerous if unauthorised parties gain access to it.

This is why access restrictions, user verification and security controls on activity matter, particularly when models can autonomously analyse network devices.

## What does this mean for home users?

OpenAI's announcement is not a reason to conclude that your own router has been hacked. However, it provides a good reason for users to check the security of their devices:

* Identify the manufacturer, model and firmware version through the official interface or documentation.
* Check for official security updates and whether automatic updates are enabled if the device supports them.
* Change default administrator credentials if still active, and use a long, unique password.
* Disable remote administration from the internet if it is unnecessary.
* Use modern WPA2 or WPA3 Wi-Fi security and separate guest or IoT devices if the device allows this.
* If the router is supplied by a telecommunications operator, check whether the operator maintains its firmware and which user settings are available.

If the administration interface of a router is available only through HTTP, traffic between the browser and that interface is not protected by TLS. The risk depends on how the interface can be accessed, the local network and its users. This alone is not proof of unauthorised access. If the device supports HTTPS, follow official activation instructions and avoid exposing the administration interface to the public internet.

## What does this mean for companies?

Enterprise firewalls are often used for years because replacement entails costs, configuration changes and possible service interruptions. Protection therefore does not end with purchasing a new device.

Organisations should maintain an inventory of network equipment, monitor official vendor security announcements, restrict administrative access, monitor unusual configuration changes and replace equipment that has reached the end of support in good time. Configuration backups and monitoring that does not depend exclusively on the same device being monitored are also important.

If network equipment is suspected of being compromised, follow an approved incident response plan while preserving relevant records.

{{< support2 >}}

## Our view (Metaadvisor)

* A security research model can significantly shorten the time needed to find certain vulnerabilities.
* Routers and firewalls are not automatically secure just because they serve to protect networks.
* A test result does not provide the number of compromised devices in the real world.
* Access to advanced cyber AI models, control of tools and authorisation of activities are just as important as technical performance itself.
* The most important defensive measure remains timely detection and remediation of specific flaws, alongside layered protection.

Developing AI systems for cybersecurity research also accelerates the work of specialists protecting infrastructure. The challenge will be to ensure that the time between discovering a vulnerability and fixing it decreases at least as quickly as the time required to find vulnerabilities.

**Follow Metaadvisor.eu for independent news and analysis on technology, artificial intelligence, crypto assets and business.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** The results concern controlled research and OpenAI’s tests. They do not confirm an actual attack against users or establish the likelihood of an individual device being compromised.

<!-- Editorial sources (not displayed in the article):
https://openai.com/index/introducing-gpt-6-2-cyber/
https://deploymentsafety.openai.com/gpt-6-2-cyber/gpt-6-2-cyber.pdf
-->
