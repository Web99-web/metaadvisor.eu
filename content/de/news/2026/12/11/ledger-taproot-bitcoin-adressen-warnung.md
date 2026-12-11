---
title: 'Ledger: gemeldete Bitcoin-Diebstähle von Taproot-Adressen'
slug: ledger-taproot-bitcoin-adressen-warnung
date: '2026-12-11T09:52:00+01:00'
draft: false
category: crypto
translationKey: ledger-taproot-security-alert-2026
editorial_source: Ranije pregledani izvještaji o upozorenju Roberta Clarkea; službena potvrda Ledgera i zahvaćene verzije nisu potvrđene.
source_url: ''
author: Metaadvisor.eu
image_url: /images/hack/Ledger-alert.jpg
featured_image: /images/hack/Ledger-alert.jpg
image: /images/hack/Ledger-alert.jpg
thumbnail: /images/hack/Ledger-alert.jpg
image_alt: 'Ledger: gemeldete Bitcoin-Diebstähle von Taproot-Adressen'
image_credit: Metaadvisor.eu
tags:
- Bitcoin
- Ledger
- Cybersecurity
description: Berichte über unbefugte Transaktionen von Taproot-Adressen werfen Fragen zu einer möglichen Schwachstelle in der Ledger-Software auf.
summary: Berichte über unbefugte Transaktionen von Taproot-Adressen werfen Fragen zu einer möglichen Schwachstelle in der Ledger-Software auf.
categories:
- crypto
localization_review_sha256: "4f08179fdbf3a4b11df4bc7ad7b2ed84209387607e1891cb28befb762398d7d1"
---

*Das Titelbild dient der Illustration.*

**Nutzer von Ledger-Hardware-Wallets wurden vor einer möglichen Sicherheitslücke im Zusammenhang mit Bitcoin-Taproot-Adressen gewarnt. Unbefugte Übertragungen von Guthaben wurden gemeldet, die technische Ursache ist jedoch noch nicht offiziell bestätigt.**

Der Sicherheitsforscher Robert Clarke, Mitgründer von Satflow, warnte am 11. Dezember 2026 vor einem möglichen Problem bei der Verarbeitung von Bitcoin-Transaktionen von Taproot-Adressen durch ältere Versionen der Ledger-Software. Nach eigenen Angaben hat er in den vergangenen Tagen Nutzern geholfen, deren Guthaben unbefugt von solchen Adressen übertragen wurde. Untersucht wird, ob kryptografische Signaturen früherer Transaktionen unter bestimmten Bedingungen den privaten Schlüssel einer einzelnen Adresse offenlegen könnten.

## Wie erkennt man eine Taproot-Adresse?

Bitcoin verwendet je nach eingesetzter Technologie und Art der Transaktionsausführung verschiedene Adressformate.

| Adresstyp | Adresspräfix |
|---|---|
| Legacy | `1` |
| Nested SegWit | `3` |
| Native SegWit | `bc1q` |
| Taproot | `bc1p` |

Taproot wurde im November 2021 eingeführt, um Datenschutz, Effizienz und Flexibilität von Transaktionen zu verbessern. Die aktuellen Meldungen betreffen Taproot-Adressen im Zusammenhang mit Ledger-Geräten. Das bedeutet nicht, dass alle Adressen dieses Formats gefährdet sind.

{{< support1 >}}

## Ein privater Schlüssel ist nicht dasselbe wie die Wiederherstellungsphrase

Ersten Informationen zufolge könnte das Problem mit der Implementierung kryptografischer Signaturen zusammenhängen. Wiederholte Ausgaben von derselben Taproot-Adresse werden als möglicher Risikofaktor genannt. Der private Schlüssel einer einzelnen Adresse ist von der Wiederherstellungsphrase, auch Seed-Phrase genannt, zu unterscheiden, aus der zahlreiche Schlüssel abgeleitet werden können.

| Sicherheitsaspekt | Bisherige Erkenntnisse |
|---|---|
| Privater Schlüssel einer Taproot-Adresse | Laut Meldungen möglicherweise kompromittiert |
| Seed-Phrase | Keine bestätigte Kompromittierung |
| Andere BTC-Adressformate | Von den bisherigen Meldungen nicht erfasst |
| Gesamthöhe des Diebstahls | Unbekannt |
| Offizielle Bestätigung durch Ledger | Bei der bisherigen Prüfung nicht gefunden |

In den Warnungen wird die Version 2.6.0 genannt. Es ist jedoch nicht eindeutig geklärt, ob sich diese Angabe auf das Betriebssystem des Geräts oder die Bitcoin-Anwendung bezieht. Allein anhand dieser Versionsnummer lässt sich daher nicht beurteilen, ob ein bestimmtes Gerät sicher oder anfällig ist.

## Was können Nutzer tun?

Nutzer können das Format ihrer Bitcoin-Adresse und die installierten Softwareversionen überprüfen und die offiziellen Sicherheitshinweise des Herstellers verfolgen. Besonders wichtig ist es, inoffizielle Update-Links, angebliche Sicherheitsmigrationen und private Nachrichten von gefälschten Support-Konten zu vermeiden. Wiederherstellungsphrasen dürfen niemals auf Websites eingegeben oder dem Kundendienst mitgeteilt werden. Ist ein privater Schlüssel bereits kompromittiert, kann ein Softwareupdate dessen frühere Offenlegung nicht rückgängig machen.

## Besteht ein Zusammenhang mit Quantencomputern?

Die aktuellen Meldungen deuten auf ein mögliches Problem bei der Implementierung von Signaturen hin, nicht auf einen bestätigten Bruch der grundlegenden Bitcoin-Kryptografie. Es gibt keine Belege für einen Quantenangriff oder einen Zusammenhang mit früheren Forschungen zur künstlichen Intelligenz.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

Hardware-Wallets ermöglichen die isolierte Aufbewahrung privater Schlüssel. Ihre Sicherheit hängt jedoch auch von der Qualität der Software ab, die Signaturen erzeugt. Sollte sich die gemeldete Schwachstelle bestätigen, würde der Fall zeigen, warum der physische Schutz von Schlüsseln nicht alle Risiken beseitigt. Vorerst sind eine offizielle technische Erklärung, eine genaue Liste betroffener Versionen und verlässliche Hinweise für Nutzer besonders wichtig.

**Folgen Sie Metaadvisor.eu für weitere unabhängige Nachrichten und Analysen zu künstlicher Intelligenz, Technologie, Wirtschaft und Finanzmärkten.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Dieser Inhalt dient der Information und stellt keine Finanz-, Anlage- oder Rechtsberatung dar.
