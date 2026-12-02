---
title: "Binance sent court orders via the blockchain"
slug: "binance-sent-court-orders-on-blockchain-2026"
date: "2026-12-02T11:00:00Z"
category: "crypto"
translationKey: "binance-sent-court-orders-on-blockchain-2026"
editorial_source: "Gibson Dunn; ADGM Courts; NodeWitness; CryptoCompass; mempool.space"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/crypto/Binance-sent-court-orders-on-blockchain.jpg"
featured_image: "/images/crypto/Binance-sent-court-orders-on-blockchain.jpg"
image: "/images/crypto/Binance-sent-court-orders-on-blockchain.jpg"
thumbnail: "/images/crypto/Binance-sent-court-orders-on-blockchain.jpg"
image_alt: "Binance sent court orders via the blockchain"
image_credit: "Metaadvisor.eu"
tags: ["Binance", "Bitcoin", "Blockchain", "OP_RETURN", "Cybersecurity", "Crypto Wallets"]
description: "Binance used the Bitcoin blockchain to serve court notices on more than 23,000 addresses. How can you read the message, is it safe to open the link, and can the sender track whether it has been opened?"
summary: "Binance used the Bitcoin blockchain to serve court notices on more than 23,000 addresses. How can you read the message, is it safe to open the link, and can the sender track whether it has been opened?"
categories: ["crypto"]
localization_review_sha256: "63e7a19dfcad9745a4015ce6971b4cfd2e8a9ff1649faea6e58c1a38d3cbe382"
---

*The cover image is illustrative.*

**More than 23,000 Bitcoin addresses received a court notice through blockchain transactions. This unusual method of service raises serious questions about the legal responsibilities of digital asset holders, user security and the enforcement of court orders in a decentralised financial system.**

On 1 December 2026, Binance used the Bitcoin blockchain to serve court notices on 23,444 Bitcoin addresses as part of proceedings to recover digital assets stolen in a hacking incident on 29 October this year. On 18 November, the Abu Dhabi Global Market (ADGM) Courts issued a worldwide freezing order covering assets worth up to $6.5 billion. It is one of the largest publicly known asset freezing orders. However, the method used to serve the notices could have much broader implications for the future of cryptocurrencies, private digital wallets and the legal responsibilities of their owners.

## The Bitcoin blockchain as a process server

Unlike the traditional financial system, where banks hold their customers’ personal and contact details, Bitcoin addresses do not necessarily reveal the identity of the person controlling them. This is precisely why the court authorised an alternative method of serving legal documents.

Transactions of nominal value were sent to thousands of Bitcoin addresses. A special technical field within the transactions, known as OP_RETURN, contained a notice linking to the court documents. The documentation comprises approximately 160 pages, and the accompanying notice was written in English, Korean and Chinese. The blockchain therefore provides a permanent, publicly verifiable record of service. There is, however, a significant difference between a recorded transaction and the intended recipient actually becoming aware of it.

## Would the average Bitcoin holder even notice a court order?

Imagine someone who bought Bitcoin several years ago, transferred it to a private digital wallet and decided to hold it for the long term. That person might not open their wallet application for months or even years. Even when checking their balance, a small incoming transaction could easily go unnoticed.

Another problem is that the contents of the OP_RETURN field are not necessarily displayed in a digital wallet’s standard user interface. Users might have to open a specialised blockchain explorer and examine the technical transaction data to find the notice. How many ordinary cryptocurrency holders know what OP_RETURN is, where to find it and how to read it? Unlike registered mail, where recipients can acknowledge receipt with a signature, a blockchain transaction alone cannot establish that the address holder has read or understood the court notice.

## What is OP_RETURN and how can you read a message?

OP_RETURN is a special Bitcoin Script instruction that allows additional data to be recorded within a blockchain transaction. This data can contain text, a web link or other information. Unlike an SMS or email, such a message need not appear as a separate notification for the user.

To check whether a particular Bitcoin transaction contains a message, follow these steps:

1. Open your digital wallet application and select Bitcoin (BTC).
2. Open the transaction history (Transaction History).
3. Select the incoming transaction you want to inspect.
4. Locate its transaction identifier, labelled Transaction ID, TXID or Transaction Hash.
5. Copy the identifier and enter it into the search bar of a public Bitcoin blockchain explorer, such as [mempool.space](https://mempool.space/).
6. In the transaction details, look for the Outputs section and the OP_RETURN label.
7. If the transaction contains a text message, the explorer may display it in readable form. If it appears as a string of numbers and letters, it may need to be decoded from hexadecimal (HEX) format.

If the application does not display a particular incoming transaction, you can also review transaction history by entering the public Bitcoin address into a blockchain explorer. This check does not require connecting your digital wallet, approving a transaction, entering a password, disclosing a private key or providing your wallet recovery phrase.

{{< support1 >}}

## Is it safe to open a message sent through the blockchain?

It is important to distinguish between reading a message recorded on the blockchain and opening a web link contained within it. Simply viewing the text in the OP_RETURN field does not give the sender access to your digital wallet or allow them to control your funds. Opening a web link, however, is a separate action that can carry security risks.

The link may lead to a fraudulent website, a page designed to steal personal data, a malicious file or an application that asks users to connect their digital wallet and sign a transaction. Particular caution is warranted with shortened links, because users may not know where they will be redirected before opening them. If a message claims to contain an official court order, rather than automatically opening the supplied link, it is advisable to verify the document independently through the competent court’s official website or by contacting the court directly.

## Can the sender see whether you have read the message?

The Bitcoin blockchain has no built-in read receipt system of the kind found in some messaging applications. If a user merely reads the contents of an OP_RETURN field, no new blockchain transaction is created and no read receipt is recorded. The situation changes if the user opens a web link contained in the message.

Depending on the technical settings, the owner or administrator of the destination website may record information such as:

* The visitor’s IP address
* Approximate geographical location
* The time the link was opened
* Device type and operating system
* Web browser
* Requests to open or download the document

If the sender uses individualised links, visits to a particular page may also be associated with the Bitcoin address for which the message was intended. In Binance’s case, the same link was used for thousands of Bitcoin addresses, so opening it alone does not automatically identify which wallet owner accessed it. It has not been confirmed whether Binance collected data about visitors who opened the court documentation. Even if a website visit is recorded, that alone does not establish that a particular person read and understood the court order.

## The cybersecurity paradox

For years, cybersecurity experts have warned cryptocurrency holders not to open unfamiliar links, not to trust unexpected transactions and to be particularly cautious about messages demanding urgent action. Small, unsolicited transactions, known as dust transactions, can also be used to track users’ activity and associate their Bitcoin addresses. A similar method is now being used to serve official court documents.

A conscientious user following security advice might ignore a legitimate court notice precisely because of that caution, assuming it to be a scam. The situation also creates opportunities for new forms of fraud. Criminals could imitate this method of service, send fake court orders and attempt to persuade users to open malicious websites or connect their digital wallets. Particularly concerning is the possibility of using threats of legal proceedings or financial penalties to create a sense of urgency, a well-known social engineering technique.

## Can a court actually freeze Bitcoin in a private wallet?

Serving a court order through the blockchain does not mean that Bitcoin is technically frozen. Unlike centralised cryptocurrency exchanges, which can restrict access to funds under their control, Bitcoin has no central institution that can simply block a particular address. If owners control their own private keys, a court notice does not change their technical ability to transfer the funds. A legal prohibition on dealing with assets can, however, exist independently of technical capabilities.

Cryptocurrency exchanges, digital asset custodians and other financial intermediaries through which stolen funds might be sold or exchanged can play an important role in enforcing court orders. According to an analysis of blockchain data published on 1 December, approximately 18,270 BTC linked to the original theft remained at 19 Bitcoin addresses. On the same day, according to previously reported information, the court maintained a six-week deadline for 11 defendants to return the assets.

## What if an innocent person receives previously stolen Bitcoin?

The Bitcoin blockchain makes it possible to trace transaction history, but ordinary users do not necessarily inspect the entire history of the funds they receive. What if someone receives Bitcoin as payment for a service, the sale of a product or another entirely lawful transaction, only to discover later that part of those assets is linked to a theft?

The mere association of a Bitcoin address with stolen assets does not prove that its owner participated in the theft or knew where the funds came from. The legal responsibility of such individuals will depend on the specific circumstances, the terms of the court order and applicable law. Protecting innocent digital asset holders, particularly in cross-border transactions, remains an extremely important issue.

{{< support2 >}}

## Our perspective (Metaadvisor)

* **Service is not the same as awareness.** The blockchain can prove that a transaction exists, but not that someone has read a court notice.
* **A digital wallet is not a mailbox.** Cryptocurrency holders do not necessarily review their transactions or technical details regularly.
* **Reading a message is not the same as opening a link.** While the blockchain has no read receipts, visiting an external website can leave a digital trail.
* **Security advice conflicts with the new method of service.** Ignoring unfamiliar links may be responsible behaviour rather than an intentional attempt to avoid a court notice.
* **New forms of fraud may emerge.** Fake court orders sent through the blockchain could become another form of phishing attack.
* **A legal prohibition is not a technical block.** Bitcoin’s decentralised nature continues to limit the ability to freeze funds directly.

The Binance case demonstrates how technology designed to transfer value without a central intermediary can become infrastructure for serving court orders. Before this practice becomes commonplace, however, one fundamental question needs to be answered: **can citizens be expected to comply with court orders served through a method they may not even know exists?**

**Follow Metaadvisor.eu for more independent news and analysis on artificial intelligence, technology, business and financial markets.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Note:** This content is for informational purposes and does not constitute financial, investment or legal advice.
