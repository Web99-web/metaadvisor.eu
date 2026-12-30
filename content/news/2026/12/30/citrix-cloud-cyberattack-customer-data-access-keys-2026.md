---
title: "Citrix confirms cyberattack: customer data, access tokens and security keys stolen"
slug: "citrix-cloud-cyberattack-customer-data-access-keys-2026"
date: "2026-12-30T20:15:00Z"
category: "cybersecurity"
translationKey: "citrix-cloud-data-breach-access-keys-2026"
editorial_source: "Citrix; CSG; NHS England"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/Citrix-Cloud-Data-Breach.jpg"
featured_image: "/images/Citrix-Cloud-Data-Breach.jpg"
image: "/images/Citrix-Cloud-Data-Breach.jpg"
thumbnail: "/images/Citrix-Cloud-Data-Breach.jpg"
image_alt: "Citrix confirms cyberattack: customer data, access tokens and security keys stolen"
image_credit: "Metaadvisor.eu"
tags: ["Citrix", "Cloud", "Cybersecurity", "CEM", "XenMobile", "Data Breach"]
description: "Citrix confirmed a security incident affecting its Endpoint Management cloud service. Customer data, access tokens, certificates and keys were potentially compromised."
summary: "Citrix confirmed a security incident affecting its Endpoint Management cloud service. Customer data, access tokens, certificates and keys were potentially compromised."
categories: ["cybersecurity"]
localization_review_sha256: "b7e7d4063ddf77e2d002c5877756d6805f79545c832bc676950ec2329ef5de80"
---

*The cover image is illustrative.*

**Citrix has confirmed a serious security incident that affected its Citrix Endpoint Management cloud service on 24 December 2026. An unauthorised individual accessed the production environment and copied customer data. Potentially compromised information includes credentials, digital certificates, security keys and tokens used to connect business information systems.**

The company publicly confirmed the incident on 28 December, while NHS England issued a further high-severity security alert on 30 December.

## What is Citrix Endpoint Management?

Citrix Endpoint Management (CEM) enables companies and other organisations to centrally manage employees' devices, including mobile phones, tablets and computers. Such a platform can be used to establish security policies, distribute business applications, configure network settings and manage access to internal information systems. Consequently, it may contain significantly more sensitive information than a simple database of usernames and email addresses.

## What data was compromised?

Depending on the configuration of an individual business customer, the incident may involve:

* Usernames, email addresses and mobile phone numbers.
* Device information, including location history.
* Business directory and network access system configurations.
* API keys and access tokens.
* Digital certificates and other cryptographic keys.
* Data stored in customer databases and backups.

**Citrix announced that it considers affected customers' credentials and keys to be potentially compromised, including values that were stored in encrypted form.**

## Why is the theft of security keys particularly dangerous?

The theft of ordinary personal data often leads to phishing attempts, identity theft or financial fraud. Compromised security tokens and keys can pose an additional threat because they are used to verify the identity of users, devices or applications when accessing other information systems.

A security incident at one cloud service provider may therefore increase the risk to its business customers' connected systems, even if their own infrastructure was not the initial target of the attack.

{{< support1 >}}

## A known vulnerability was exploited

Citrix linked the incident to vulnerability CVE-2026-90436 in the Apache Axis 1.4 component. The company says it stopped unauthorised access, established a new server environment and replaced credentials under its own management.

A security patch was also issued for XenMobile Server, the version of the system that organisations can operate on their own infrastructure. Citrix stresses that the confirmed data theft from the cloud environment does not mean that all of its products or all XenMobile Server users were compromised.

## What should business customers do?

Citrix and NHS England recommend that organisations using the affected cloud service review their security settings and replace relevant credentials without delay. It is particularly important to check connected accounts and devices, replace potentially compromised certificates and tokens, and analyse activity from 24 December onwards.

Affected organisations should also assess whether employees' or other individuals' personal data has been compromised and whether any notification obligations apply. The number of affected organisations and the final scope of the incident have not been publicly disclosed.

{{< support2 >}}

## Our perspective (Metaadvisor)

Companies are increasingly entrusting the management of their information systems to external service providers. This model reduces the need for their own infrastructure, but it also creates additional security dependencies.

* Outsourcing device management does not remove a company's responsibility for security.
* Compromised access keys may pose a more serious risk than the theft of ordinary personal information.
* Data encryption is important, but it is insufficient if the environment in which the data is processed has been compromised.
* Organisations must have procedures ready for revoking credentials and restoring secure connections.

**When choosing a cloud provider, it is not enough to ask where the data is stored. We also need to know which other systems that provider can access on our behalf.**

**Follow Metaadvisor.eu for more independent news and analysis on artificial intelligence, technology, business and financial markets.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** This content is for informational purposes and does not constitute financial, investment or legal advice.
