---
title: "Can AI detect a PIN even when it cannot see the phone screen?"
slug: "can-ai-detect-pin-without-seeing-phone-screen"
date: "2026-12-23T00:00:00Z"
category: "AI"
translationKey: "ai-privacy-can-ai-read-pin"
editorial_source: "Android Authority – interview with Intelligence (https://www.androidauthority.com/gpt-6-3-astra-phone-pin-guessing-intelligence-interview-3747449/); The Register (https://tollbit.theregister.com/security/2026/12/17/openais-gpt-63-astra-guesses-iphone-pins-from-videos-of-thumb-movements/5317387?source=newscura); The Verge (https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine); OpenAI – model introduction (https://openai.com/index/introducing-gpt-6-3-astra/)"
source_url: "https://www.androidauthority.com/gpt-6-3-astra-phone-pin-guessing-intelligence-interview-3747449/"
author: "Metaadvisor.eu"
image_url: "/images/AI/AI-privacy-can-ai-read-PIN.jpg"
featured_image: "/images/AI/AI-privacy-can-ai-read-PIN.jpg"
image: "/images/AI/AI-privacy-can-ai-read-PIN.jpg"
thumbnail: "/images/AI/AI-privacy-can-ai-read-PIN.jpg"
image_alt: "Can AI detect a PIN even when it cannot see the phone screen?"
image_credit: "Metaadvisor.eu"
tags: ["AI", "Privacy", "GPT-6.3 Astra", "PIN", "Cybersecurity", "Surveillance"]
description: "A small experiment with GPT-6.3 Astra suggested that a PIN could be inferred from video footage, but the result has not yet been independently verified."
summary: "A small experiment with GPT-6.3 Astra suggested that a PIN could be inferred from video footage, but the result has not yet been independently verified."
categories: ["AI"]
localization_review_sha256: "8013feea76fe327e87ad78fcfe248c244e7e1375b3f737a9d3e14007005651b2"
---

*The cover image is illustrative.*

**Concealing the screen while entering a PIN has long been regarded as a basic precaution against unwanted observation. However, an experiment published by the company Intelligence highlights a different type of risk. According to its account, the artificial intelligence model GPT-6.3 Astra identified the correct four-digit PIN in four out of five videos in which the phone screen was not visible. The result is interesting, but does not demonstrate that every PIN can be discovered in the same way.**

## What did the experiment show?

The test used five short videos of people entering a PIN on a mobile phone. According to information Intelligence provided to Android Authority, the four-digit codes had been randomly selected. The correct PIN appeared among ten suggested answers in four cases; according to the published demonstration, it was identified on the first attempt in one case.

The videos were recorded using a laptop camera and included sound. The company did not conduct separate testing without audio, nor did it publish the complete instructions and methodology needed to reproduce the experiment independently. It is therefore impossible to determine precisely how much the result was influenced by hand movements, changes in the phone's position, audio cues or other information in the recording.

## Why does this matter for privacy?

Digital systems can reveal information even without displaying its content directly. Movements, sounds and reflections can constitute indirect sources of data. Security researchers have been familiar with such side channels since before the emergence of generative artificial intelligence. The difference is that multimodal models can combine different types of data from the same material and make analysis more accessible to users.

Five videos are not sufficient to reliably assess success rates in real-world conditions. Different phones, hand positions, lighting, camera quality and ways of holding the device can significantly change the result. Furthermore, ten proposed codes are not the same as ten permitted attempts on an actual device, which may restrict access after incorrect entries.

## Cameras in everyday environments

If such capabilities are confirmed in larger samples, organisations that use video surveillance should consider not only what a camera records directly but also what sensitive information could subsequently be inferred from the footage. This is relevant to workplaces, banks, public spaces and videoconferences.

Longer passcodes, biometric authentication where appropriate, restrictions on login attempts and avoiding recording the authentication process remain useful measures. Biometrics do not provide protection against every attack, however, and multifactor authentication does not replace the security of the device itself.

## Our analysis

Privacy is not dead, but the fact that information is not directly visible can no longer be the sole criterion for assessing its security. It is important to distinguish impressive demonstrations from independently validated research. At the same time, there is already good reason to limit the unnecessary collection and retention of video footage and reconsider the conditions under which such material is analysed using artificial intelligence.
