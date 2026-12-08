---
title: 'Drei neue DeFi-Angriffe: Dory, Hydration und Hegic verlieren 6,42 Millionen US-Dollar'
slug: defi-angriffe-dory-hydration-hegic
date: '2026-12-08T11:18:34+01:00'
draft: false
category: crypto
translationKey: defi-hacks-dory-hydration-hegic-2026
editorial_source: SlowMist; DefiLlama; PublicAML; vorläufige Sicherheitsanalysen (Originalberichte vor Veröffentlichung prüfen)
source_url: ''
author: Metaadvisor.eu
image_url: /images/hack/Hack-Dory-Hydration-Hegic.jpg
featured_image: /images/hack/Hack-Dory-Hydration-Hegic.jpg
image: /images/hack/Hack-Dory-Hydration-Hegic.jpg
thumbnail: /images/hack/Hack-Dory-Hydration-Hegic.jpg
image_alt: 'Drei neue DeFi-Angriffe: Dory, Hydration und Hegic verlieren 6,42 Millionen US-Dollar'
image_credit: Metaadvisor.eu
tags:
- DeFi
- Cybersecurity
description: Drei Sicherheitsvorfälle im dezentralen Finanzwesen werfen erneut Fragen zum Schutz von Kundengeldern und administrativen Schlüsseln auf.
summary: Drei Sicherheitsvorfälle im dezentralen Finanzwesen werfen erneut Fragen zum Schutz von Kundengeldern und administrativen Schlüsseln auf.
categories:
- crypto
localization_review_sha256: "99546b9e7eae19dbb63d5723e494d726b3ae99b69543bd306480b6f05dcb8072"
---

*Das Titelbild dient der Illustration.*

**Innerhalb weniger Tage wurden drei Sicherheitsvorfälle im dezentralen Finanzwesen registriert. Vorläufigen Schätzungen zufolge verursachten die Angriffe auf Dory, Hydration und Hegic Verluste von insgesamt rund 6,42 Millionen US-Dollar. Die Vorfälle werfen erneut Fragen zur Sicherheit von Smart Contracts, administrativen Schlüsseln und Nutzergeldern auf.**

Während sich der globale Kryptomarkt vom Ausverkauf Anfang Dezember zu erholen versucht, sehen sich dezentrale Finanzprotokolle mit neuen Sicherheitsvorfällen konfrontiert. Zwischen dem 3. und 7. Dezember wurden drei Projekte angegriffen. Vorläufige Analysen betreffen unterschiedliche Bereiche der Blockchain-Infrastruktur: Smart Contracts, die Prüfung von Preisdaten und administrative Berechtigungen.

| Protokoll | Datum | Geschätzter Verlust |
|---|---|---:|
| Hydration | 03.12.2026 | 2,23 Mio. USD |
| Dory | 06.12.2026 | 2,31 Mio. USD |
| Hegic | 06.12.2026 | 1,88 Mio. USD |
| **Gesamt** | | **6,42 Mio. USD** |

Die Beträge sind erste Schätzungen vor einer möglichen Rückführung oder Entschädigung, keine endgültigen Nettoverluste.

## Dory: Tausende Nutzeradressen betroffen

Vorläufigen Berichten über das auf Arbitrum basierende Projekt Dory zufolge betraf der Vorfall vom 6. Dezember DORY-Token an rund 2.250 Nutzeradressen. Sicherheitsanalysen berichten zudem von der Erzeugung einer Million zusätzlicher Token und deren Verkauf über eine dezentrale Börse. Der geschätzte Erlös des Angreifers beträgt rund 2,31 Millionen USDC.

Der Vorfall wird mit einem Vertrag zur Verteilung von Belohnungen in Verbindung gebracht, doch die genaue technische Ursache muss noch bestätigt werden. Besonders wichtig ist die Unterscheidung zwischen unbefugten Token-Transfers über einen Smart Contract und der Kompromittierung privater Nutzerschlüssel. Ein betroffener Token bedeutet nicht automatisch, dass sämtliche anderen Vermögenswerte derselben Adresse gefährdet sind.

## Hydration: Probleme bei der Bewertung von Sicherheiten

Hydration, ein dezentrales Finanzprotokoll im Polkadot-Ökosystem, verlor ersten Berichten zufolge am 3. Dezember rund 1.421 ETH, damals etwa 2,23 Millionen US-Dollar. Der Vorfall wird mit einer fehlerhaften Prüfung blockchainübergreifender Daten zum Wert der als Kreditsicherheit verwendeten Vermögenswerte in Verbindung gebracht.

Eine zuverlässige Bewertung von Sicherheiten ist eine Grundlage dezentraler Kreditmärkte. Akzeptiert ein System einen falschen Wert als Kreditsicherheit, kann die tatsächliche Deckung deutlich geringer sein als die daraus entstehende Verbindlichkeit. Berichten zufolge stoppte das Protokoll die betroffenen Vorgänge, ergriff Sicherheitsmaßnahmen und bot eine Belohnung für die Rückgabe der Gelder an.

Eine spätere Blockchain-Analyse bringt einen Teil der Gelder mit Tornado Cash in Verbindung. Die Nutzung dieses Protokolls allein bestätigt jedoch keinen Zusammenhang zwischen dem Angriff und der kryptografischen Warnung zur Kurve BN254.

{{< support1 >}}

## Hegic: Verdacht auf Kompromittierung eines Administratorschlüssels

Der jüngste Vorfall betrifft Hegic, ein dezentrales Optionshandelsprotokoll auf Arbitrum. Vorläufigen Analysen vom 7. Dezember zufolge wurden rund 1,88 Millionen US-Dollar aus mehreren Fonds des Protokolls abgezogen.

| Vermögenswert | Geschätzter Betrag |
|---|---:|
| USDC.e | 1.580.000 |
| USDC | 300.000 |
| **Gesamt** | **1.880.000** |

Vorläufige Erkenntnisse deuten auf die mögliche Kompromittierung einer administrativen Adresse mit weitreichenden Berechtigungen hin. Berichte nennen die operative Treasury, den Versicherungsfonds, den Absicherungsfonds und das Staking. Eine vollständige offizielle technische Erklärung der Ursache, des Umfangs und einer möglichen Entschädigung der Nutzer muss noch bestätigt werden.

## Warum administrative Berechtigungen ein Sicherheitsrisiko darstellen

Viele dezentrale Protokolle behalten administrative Berechtigungen, um Verträge zu aktualisieren, Gelder zu verwalten oder Vorgänge bei einem Sicherheitsvorfall anzuhalten. Sind weitreichende Rechte auf eine einzige Adresse konzentriert, kann die Kompromittierung eines Schlüssels gravierende Folgen für das gesamte System haben. Mehrfachsignaturen, begrenzte Rechte, Zeitverzögerungen bei sensiblen Transaktionen und unabhängige Sicherheitsprüfungen können diese Risiken verringern.

## Besteht ein Zusammenhang mit künstlicher Intelligenz?

Die Angriffe ereigneten sich in einer Phase erhöhter Besorgnis über kryptografische Sicherheit. Es gibt jedoch keine bestätigten Belege dafür, dass bei den Vorfällen auf Dory, Hydration oder Hegic Quantencomputer oder neue KI-gestützte kryptanalytische Methoden eingesetzt wurden. Fehler in Smart Contracts, Zugriffskontrollen und der Schutz administrativer Schlüssel stellen eigenständige Sicherheitsherausforderungen dar.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

Die drei Vorfälle zeigen, dass die Sicherheit dezentraler Finanzsysteme nicht allein von kryptografischen Algorithmen abhängt. Eine zuverlässige Datenprüfung, begrenzte administrative Berechtigungen und sichere Smart Contracts sind ebenso wichtig. Geschätzte Bruttoverluste sollten von tatsächlichen Nettoverlusten nach einer möglichen Rückführung unterschieden werden, ebenso wie vorläufige technische Erkenntnisse von offiziell bestätigten Ursachen.

**Folgen Sie Metaadvisor.eu für unabhängige Nachrichten und Analysen zu KI, Technologie, Wirtschaft und Finanzmärkten.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Dieser Inhalt dient ausschließlich der Information und stellt keine Finanz-, Anlage- oder Rechtsberatung dar.
