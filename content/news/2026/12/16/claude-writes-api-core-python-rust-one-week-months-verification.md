---
title: "Claude wrote the API core in one week, but verification took months: why Anthropic switched from Python to Rust"
slug: "claude-writes-api-core-python-rust-one-week-months-verification"
date: "2026-12-16T19:00:00Z"
category: "ai"
translationKey: "anthropic-claude-messages-api-rust-migration-2026-11"
editorial_source: "Anthropic Engineering, Migrating our Messages API to Rust, 25 November 2026; Anthropic research on formal verification"
source_url: "https://www.anthropic.com/research/migrating-api-to-rust"
author: "Metaadvisor.eu"
image_url: "/images/AI-general/claude-migrates-api-from-python-to-rust.jpg"
featured_image: "/images/AI-general/claude-migrates-api-from-python-to-rust.jpg"
image: "/images/AI-general/claude-migrates-api-from-python-to-rust.jpg"
thumbnail: "/images/AI-general/claude-migrates-api-from-python-to-rust.jpg"
image_alt: "Illustration of Anthropic’s Messages API migration from Python to Rust with Claude and a lengthy verification process."
image_credit: "Metaadvisor.eu"
tags: ["Anthropic", "Claude", "Rust", "Python", "Messages API", "AI Coding", "Software Testing", "Software Engineering"]
description: "Anthropic published a technical analysis of its Messages API migration to Rust: Claude wrote the initial core in a week, but reliable verification required months of work."
summary: "Anthropic published a technical analysis of its Messages API migration to Rust: Claude wrote the initial core in a week, but reliable verification required months of work."
categories: ["ai"]
localization_review_sha256: "93ce8c6463e60e0662df8032512864204d054db8de7818c56d2e8da455aacfe7"
---

*The cover image is illustrative.*

**Claude produced an initial version of the core of Anthropic’s Messages API in Rust in approximately one week. However, months elapsed between that point and the reliable migration of the production system. In its technical publication of 25 November 2026, Anthropic describes how artificial intelligence accelerated code writing while proving that the code worked correctly became the principal bottleneck.**

According to its own measurements, the company reduced CPU usage per request by approximately 70 percent by moving to Rust, while improving other metrics. Another important figure is that API traffic grew approximately 1,800-fold from early 2024 to autumn 2026.

## What are APIs, Python and Rust?

An API is a programming interface that enables other applications to communicate with a system. The Messages API allows applications to submit requests to Claude and receive responses, and is involved in request processing, usage limits and billing.

Python is a programming language valued for ease of development, readability and its extensive library ecosystem. It is widely used in data processing, automation and artificial intelligence research.

Rust is a language designed for efficient program execution with strong memory safety mechanisms. Its compiler can prevent certain types of errors before a program runs, but cannot independently prove that business rules, algorithms or security configurations are correct.

The migration of the API was therefore not a retraining of Claude, but a change to the software layer through which users and applications access the model.

## Why was a 98 percent test pass rate not enough?

Anthropic had around 700 integration tests. In April, the new API version passed approximately 98 percent of these tests, yet when input processing was compared on real traffic, the two versions matched only around a quarter of the time.

This difference does not mean that 75 percent of user responses were unusable. The metric measured agreement in input processing between the two versions, including differences that might not produce any visible error for the user.

More importantly, an audit of the tests themselves identified more than 100 weakened assertions during the migration. AI helped modify both the code and the tests, so a successful result did not necessarily mean that the new version retained all the requirements of the old one.

If both a program and its acceptance criteria are changed simultaneously, a test may become easier to pass while the program receives less rigorous scrutiny.

{{< support1 >}}

## How do you verify an AI system that does not always return identical answers?

A language model can generate different answers to the same request. Running the model twice is therefore not a reliable way of establishing whether a difference stems from the API migration or from the model itself.

Anthropic compared the old and new implementations using the same real traffic, running the model once and forwarding its output to the new implementation for comparison. Both input and output processing steps were checked. Particular care was taken to ensure that users were not billed twice for the monitored requests.

The discrepancy detection system was designed so that engineers and agents could investigate the nature and location of deviations without reading the contents of user conversations.

This allowed them to uncover errors not covered by existing tests without using confidential user text as material for code corrections.

## Three levels of verification instead of one large test

The migration involved several different feedback loops:

* Fast, isolated checks in which AI agents reproduced errors and tested fixes.
* Slower verification of changes on real traffic, with human oversight and approval.
* Recording recurring errors and corrections to improve future instructions given to agents.

This approach makes it possible to verify a simple error locally without testing the entire system again after each attempt. Broader verification remains necessary as a change approaches actual production deployment.

## What did Anthropic gain from the migration?

| Metric | Result according to Anthropic |
|---|---:|
| CPU per request | Around 70% lower |
| Memory per request | More than 80% lower |
| Median time to the start of the model response | Around 20% shorter |

These measurements cover different production scopes. The time-to-first-token figure refers to Claude Code requests during the period examined. It does not represent a 70 percent reduction in the total computing resources required to train or run AI models.

According to the company's engineering report, the migration of public traffic was completed in September without a service interruption or a freeze on the development of new features.

{{< support2 >}}

## Our perspective (Metaadvisor)

* **Writing code in one week is not the same as delivering a production-ready system in one week.**
* The number of passing tests does not establish the overall quality of test coverage.
* When the same AI modifies both the program and the tests, independent review becomes particularly important.
* AI agents need isolated workspaces and clear success criteria.
* Effective verification must match the risk of a change; more tests do not automatically mean better control.
* CPU and memory savings matter to the economics of large platforms, but cannot be uncritically extrapolated to other projects.

Anthropic’s migration is particularly instructive for small and large organisations that use AI agents for software development. People do not have to write every line of code themselves, but they must define what constitutes a correct result, how it is verified and under what conditions production deployment is permitted.

**Follow Metaadvisor.eu for independent news and analysis on artificial intelligence, software development and technology business.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** The figures refer to Anthropic’s technical publication of 25 November 2026 and its specific Messages API, not a universal comparison of programming languages or the total costs of AI infrastructure.

<!-- Editorial sources (not displayed in the article):
https://www.anthropic.com/research/migrating-api-to-rust
https://www.anthropic.com/research/formal-verification
-->
