---
title: "Angriff auf tokenisierte Schweizer Aktien: 11.125 BOSS-Token aus dem Handelssystem von Boss Info AG entnommen"
slug: "schweizer-tokenisierte-aktien-boss-info-aktionariat-angriff-2026"
date: "2026-12-28T10:00:00Z"
category: "crypto"
translationKey: "swiss-tokenized-shares-boss-info-aktionariat-exploit-2026"
editorial_source: "ExVul, 26.12.2026.; SlowMist Hacked, 26.12.2026.; It’s The Coin, 26.12.2026.; Boss Info AG, Tokenisierungsbestimmungen, 24.5.2022.; Aktionariat, Fallstudie Boss Info"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/Swiss-Tokenized-Shares-Exploit.jpg"
featured_image: "/images/Swiss-Tokenized-Shares-Exploit.jpg"
image: "/images/Swiss-Tokenized-Shares-Exploit.jpg"
thumbnail: "/images/Swiss-Tokenized-Shares-Exploit.jpg"
image_alt: "Angriff auf tokenisierte Schweizer Aktien: 11.125 BOSS-Token aus dem Handelssystem von Boss Info AG entnommen"
image_credit: "Metaadvisor.eu"
tags: ["Boss Info AG", "Aktionariat", "Tokenized Shares", "RWA", "Ethereum", "Frankencoin", "Smart Contracts", "Cybersecurity"]
description: "Eine Sicherheitslücke in der Handelsinfrastruktur für tokenisierte Schweizer Aktien ermöglichte die unbefugte Entnahme von 11.125 BOSS-Token aus dem System von Boss Info AG."
summary: "Eine Sicherheitslücke in der Handelsinfrastruktur für tokenisierte Schweizer Aktien ermöglichte die unbefugte Entnahme von 11.125 BOSS-Token aus dem System von Boss Info AG."
categories: ["crypto"]
localization_review_sha256: "106f5b8f7194c9fe6d577317ee84ac39ae90c1730c5d0c13e4c09f1ec252f97b"
---

*Das Titelbild dient der Illustration.*

**Sicherheitsforscher warnten am 26. Dezember 2026 vor einem Angriff auf das Handelssystem für tokenisierte Aktien des Schweizer Technologieunternehmens Boss Info AG. Durch die Ausnutzung einer Schwachstelle in einem Smart Contract erlangte der Angreifer in einer einzigen Transaktion unbefugt 11.125 BOSS-Token. Der Fall ist besonders bedeutsam, da die Token Aktien eines realen Unternehmens repräsentieren und nicht lediglich spekulative digitale Vermögenswerte.**

Eine nachträgliche Analyse der Transaktionen deutet darauf hin, dass dieselbe Art von Sicherheitslücke auch eine Reihe weiterer tokenisierter Aktien betroffen haben könnte.

## Boss Info AG und die Tokenisierung realer Aktien

Boss Info AG ist ein Schweizer Unternehmen, das Unternehmenssoftware und IT-Lösungen anbietet. Laut einer Fallstudie der Plattform Aktionariat tokenisierte das Unternehmen im Jahr 2021 sämtliche 10,65 Millionen Aktien auf Ethereum.

Ein BOSS-Token entspricht einer Aktie. In den offiziellen Tokenisierungsbestimmungen des Unternehmens werden der Smart Contract, das Register und die mit den tokenisierten Aktien verbundenen Rechte beschrieben.

Das Projekt ermöglicht Anlegern, Token in digitalen Wallets zu halten, Aktien zu erwerben und diese über die angeschlossene Infrastruktur auf dem Sekundärmarkt zu handeln.

Anders als bei vielen Kryptowährungen ist der digitale Token hier mit einem realen Eigenkapitalinstrument verbunden. Die Sicherheit des Systems ist somit nicht nur eine Frage des Werts von Kryptowerten, sondern auch der ordnungsgemäßen Erfassung und Durchführung von Eigentumstransaktionen.

## Was geschah am 26. Dezember?

Nach einer Analyse des Sicherheitsunternehmens ExVul betraf der Angriff Brokerbot, ein automatisiertes Aktienhandelssystem, und den damit verbundenen Zahlungs-Smart-Contract PaymentHub.

Es handelt sich um eine als Reentrancy bezeichnete Art von Programmierfehler, bei der ein erneuter Einstieg in die Ausführung eines Vertrags vor Abschluss des vorherigen Vorgangs die korrekte Erfassung des Zustands beeinträchtigen kann.

In diesem Fall unterschied die Zahlungsprüfung wiederholte Vorgänge nicht korrekt voneinander. Laut Sicherheitsanalyse führte eine tatsächliche Zahlung zu 50 Käufen, woraufhin 11.125 BOSS-Token aus dem System freigegeben wurden.

| Kennzahl | Erfasster Wert |
|---|---:|
| Zunächst identifizierte BOSS-Token | 11.125 |
| Mit einer Zahlung verbundene Käufe | 50 |
| Mit der Monetarisierung verbundener ETH-Betrag | ca. 23,42 ETH |
| Gesamte tokenisierte Aktien der Boss Info AG laut Aktionariat | 10,65 Millionen |

Die Zahl der Token entspricht nicht dem endgültigen finanziellen Schaden. Der Wert der Aktien, die Höhe der erhaltenen Finanzierung und eine mögliche spätere Rückführung der Mittel müssen gesondert ermittelt werden.

{{< support1 >}}

## Wurden die Aktien verkauft oder als Kreditsicherheit verwendet?

Erste Berichte besagten, die Token seien gegen rund 23,42 ETH getauscht worden.

Eine nachträgliche Analyse des Portals It's The Coin liefert eine präzisere Darstellung: Die BOSS-Token sollen als Sicherheit im Kreditsystem Frankencoin hinterlegt worden sein, um einen Kredit über 33.375 ZCHF zu erhalten. Anschließend wurden die Mittel in rund 23,4 ETH umgetauscht.

ZCHF ist ein digitaler Vermögenswert, der darauf abzielt, den Wert des Schweizer Frankens abzubilden.

Wenn diese Interpretation der Transaktionen zutrifft, musste der Angreifer nicht sofort einen Käufer für sämtliche Aktien finden, um einen finanziellen Vorteil zu erzielen. Stattdessen wurde ein mit tokenisierten Vermögenswerten verbundenes Kreditsystem genutzt.

Das wirft zusätzliche Fragen zu den Risiken für angeschlossene Finanzprotokolle auf, die solche Token als Kreditsicherheit akzeptieren.

## Mögliche Folgen für weitere Schweizer Unternehmen

It's The Coin berichtete über Transaktionen mit einem ähnlichen Muster bei mindestens 18 weiteren Token, darunter solche mit den Namen Licorn Group, QluPod, Artleasing, EHC Kloten und Aktionariat.

Laut dieser Analyse wurde bei den meisten identifizierten automatisierten Handelssystemen eine gemeinsame Zahlungsinfrastruktur verwendet.

Die Angaben beruhen auf der Analyse von Blockchain-Transaktionen und ersetzen keine abschließende offizielle Bestätigung durch die einzelnen Emittenten. Einige Verträge könnten zu Demonstrationsprojekten gehört haben. Die Zahl der Token in den Transaktionen stellt nicht den endgültigen finanziellen Gesamtschaden dar.

## Ein besonderes Risiko der Tokenisierung realer Vermögenswerte

Die Tokenisierung realer Vermögenswerte (Real World Assets, RWA) soll traditionelle Finanzinstrumente mit Blockchain-Systemen verbinden.

Zu den erwarteten Vorteilen zählen ein leichter zugänglicher Handel, automatisierte Transaktionsabwicklung und transparentere Register. Neben finanziellen und rechtlichen Risiken entsteht jedoch eine zusätzliche Abhängigkeit vom Programmcode.

Wenn mehrere Emittenten denselben Zahlungsvertrag verwenden, kann eine Sicherheitslücke in einer gemeinsamen Komponente ein Risiko für mehrere ansonsten voneinander unabhängige Unternehmen darstellen.

Eine technische Übertragung von Token sollte dabei nicht automatisch mit einer endgültigen, rechtswirksamen Übertragung des Aktieneigentums gleichgesetzt werden. Maßgeblich sind das anwendbare Recht, die Registrierungsregeln, die konkreten Umstände und die Verfahren der zuständigen Beteiligten.

{{< support2 >}}

## Unser Fazit (Metaadvisor)

* Der Angriff betrifft Token, die mit realen Aktien eines Schweizer Unternehmens verbunden sind.
* Die Sicherheitslücke wurde in der Infrastruktur für Zahlungen und automatisierten Handel festgestellt.
* Nachträgliche Analysen warnen vor möglichen weiterreichenden Folgen für andere Emittenten.
* Die Monetarisierung über ein Kreditprotokoll verdeutlicht zusätzliche Verflechtungen zwischen tokenisierten Aktien und dezentralen Finanzanwendungen.
* Der endgültige Schaden, die rechtlichen Folgen und eine mögliche Rückführung der Vermögenswerte sind nicht bestätigt.

Der Erfolg der Tokenisierung traditioneller Vermögenswerte wird nicht nur von regulatorischen Rahmenbedingungen und technischen Möglichkeiten der Blockchain abhängen, sondern auch von unabhängigen Sicherheitsprüfungen, der Überwachung gemeinsam genutzter Infrastruktur und klar definierten Verfahren nach einer Kompromittierung.

**Folgen Sie Metaadvisor.eu für weitere unabhängige Nachrichten und Analysen zu künstlicher Intelligenz, Technologie, Wirtschaft und Finanzmärkten.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Dieser Inhalt dient Informationszwecken und stellt keine Finanz-, Anlage- oder Rechtsberatung dar.
