---
title: Microsoft uncovers attack on crypto users involving fake CAPTCHA and an AI agent
slug: microsoft-crypto-attack-fake-captcha-ai-agent
date: '2026-12-10T23:00:00+01:00'
draft: false
category: crypto
translationKey: microsoft-clickfix-crypto-fake-pdf-viewer-2026
editorial_source: Microsoft Threat Intelligence, 8.12.2026.; https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/
source_url: ''
author: Metaadvisor.eu
image_url: /images/hack/Microsoft-spots-crypto-attack-in-PDF.jpg
featured_image: /images/hack/Microsoft-spots-crypto-attack-in-PDF.jpg
image: /images/hack/Microsoft-spots-crypto-attack-in-PDF.jpg
thumbnail: /images/hack/Microsoft-spots-crypto-attack-in-PDF.jpg
image_alt: Microsoft uncovers attack on crypto users involving fake CAPTCHA and an AI agent
image_credit: Metaadvisor.eu
tags:
- Microsoft
- Cybersecurity
- Artificial Intelligence
- Crypto Security
description: A fake CAPTCHA tricks users into running a command that installs a malicious extension called PDF Viewer. Opening PDF documents is not involved in the attack.
summary: A fake CAPTCHA tricks users into running a command that installs a malicious extension called PDF Viewer. Opening PDF documents is not involved in the attack.
categories:
- crypto
localization_review_sha256: "837b6a953f28b4c6b9df21fb8374ea4028c4b6866936f9c991c6e03324c671cd"
---

*The cover image is illustrative.*

**Microsoft security researchers have uncovered a campaign targeting cryptocurrency users by combining a fake CAPTCHA, a malicious browser extension and the legitimate AI coding agent OpenCode. In this case, infection has nothing to do with opening, viewing, creating or editing PDF documents. The name “PDF Viewer” is merely a disguise for malicious software.**

On December 8, 2026, Microsoft Threat Intelligence published research into an attack using a social engineering technique known as ClickFix. Rather than relying solely on prepared malicious code, attackers also abuse existing artificial intelligence tools to carry out tasks on compromised computers.

## How does a user become a victim?

The campaign begins on compromised websites attracting users interested in cryptocurrency prices and trading. Visitors are presented with a fake CAPTCHA that imitates a familiar security interface. Unlike an ordinary verification challenge, in which users might select images of buses or bicycles, the fake challenge displays instructions to use the keyboard and execute a command in Windows.

Simply clicking the fake CAPTCHA is not enough to cause infection in this particular attack. Infection begins when users, believing that they are completing a security check, run a malicious computer command. The attackers can then automatically install additional components without the usual user approval for a browser extension.

| Stage | What happens |
|---|---|
| Fake CAPTCHA | The user sees an apparent security check |
| Additional instructions | The user is tricked into executing a computer command |
| Infection begins | A malicious installer runs |
| PDF Viewer | The extension installs automatically without the usual approval |
| AI agent | A legitimate tool is abused to carry out the attackers' tasks |

## Infection has nothing to do with PDF documents — PDF Viewer is only a disguise

Users are not asked whether they want to install PDF Viewer. Installation takes place automatically after execution of the malicious command, so users may be entirely unaware that additional software has been installed on their device.

The attackers named the malicious extension “PDF Viewer” to make it look like an ordinary, harmless tool and reduce the likelihood that users would suspect malicious software. Microsoft researchers found that the extension contains no functionality for viewing PDF documents. The attack can affect profiles in Google Chrome, Microsoft Edge, Brave and Opera.

**A PDF document is not the cause of infection, and users do not have to open or create a single PDF file for this attack to occur.**

{{< support1 >}}

## Why is the abuse of an AI agent particularly concerning?

OpenCode is a legitimate tool for programming and automating software work. In this case, the attackers use it for unauthorised tasks on already compromised devices. Instead of relying exclusively on predefined malware functions, they can adapt the AI agent's activities. Data at risk can include browser cookies and active user sessions.

Microsoft also identified a mechanism that periodically restores malicious components. Simply removing the suspicious browser extension is therefore insufficient to clean the device completely.

## How to recognise an attempted attack

A legitimate CAPTCHA does not require opening PowerShell, the Windows Run dialog or executing content copied to the clipboard. If a website demands such actions, users should stop immediately and close the page.

Users should keep their operating systems and security tools up to date. If a device is suspected of being compromised, isolate it, carry out a security assessment and use another trusted device to revoke active sessions, change passwords and review accounts at cryptocurrency exchanges, email providers and other financial services.

{{< support2 >}}

## Our perspective (Metaadvisor)

This case illustrates how attackers combine users' trust in familiar internet interfaces with new artificial intelligence capabilities. Particularly concerning is the potential abuse of legitimate AI agents to automate activities on compromised computers. Security warnings must clearly distinguish the actual infection mechanism from the name used to disguise malware. In this case, the danger is not a PDF document but a fake security check that tricks users into executing a malicious command.

**Follow Metaadvisor.eu for more independent news and analysis on artificial intelligence, technology, business and financial markets.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** This content is informational and does not constitute financial, investment or legal advice.
