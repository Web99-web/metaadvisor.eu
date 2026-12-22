---
title: "Aave und Morpho: Hunderte Millionen US-Dollar mit USDe-Exposure und große Kreditpositionen nahe der Liquidationsschwelle"
slug: "aave-morpho-usde-risikokonzentration-nahe-liquidation"
date: "2026-12-21T22:30:00Z"
category: "crypto"
translationKey: "aave-morpho-usde-concentration-risk-2026-12"
editorial_source: "Primarni: LlamaRisk – Risk Stewards: Add and Draw Cap Increases on Aave V4, 21.12.2026.; Primarni: LlamaRisk – Risk Stewards: Cap Changes on Aave V4, 3.12.2026.; Primarni: Morpho – dokumentacija protokola i izoliranih tržišta; Primarni: Morpho – dokumentacija likvidacija; Podaci tržišta: MorphoWatch – stablecoin markets; Vremenski presjek pojedinačnih pozicija: MetaAdvisor DeFi Whale Watch, 21.12.2026. u 08:32 CET."
source_url: "https://governance.aave.com/t/risk-stewards-add-and-draw-cap-increases-on-aave-v4-2026-12-21/26819"
author: "Metaadvisor.eu"
image_url: "/images/defi/Aave-Morpho-USDe-Concentration-Risk.jpg"
featured_image: "/images/defi/Aave-Morpho-USDe-Concentration-Risk.jpg"
image: "/images/defi/Aave-Morpho-USDe-Concentration-Risk.jpg"
thumbnail: "/images/defi/Aave-Morpho-USDe-Concentration-Risk.jpg"
image_alt: "Illustration der Risikokonzentration bei USDe-Sicherheiten auf Aave- und Morpho-Märkten."
image_credit: "Metaadvisor.eu"
tags: ["Aave", "Aave V4", "Morpho", "Ethena", "USDe", "Avalanche", "DeFi", "Liquidation", "Health Factor", "Risk Management"]
description: "LlamaRisk warnt vor der Dominanz einer USDe-Kreditposition auf Aave V4 auf Avalanche, während beobachtete Morpho-Positionen sehr geringe Sicherheitspuffer haben."
summary: "LlamaRisk warnt vor der Dominanz einer USDe-Kreditposition auf Aave V4 auf Avalanche, während beobachtete Morpho-Positionen sehr geringe Sicherheitspuffer haben."
categories: ["crypto"]
localization_review_sha256: "6e20c334e80040aac87966d04b64988b28f53fb025f582011ce94a3dc05d5f8f"
---

*Das Titelbild dient der Illustration.*

**Neue Daten aus dem offiziellen Aave-Forum zeigen eine ausgeprägte Konzentration von Ethena-USDe-Sicherheiten auf Avalanche. Gleichzeitig überwacht der DeFi Whale Watch von MetaAdvisor große Positionen auf Morpho-Märkten, bei denen der Sicherheitspuffer bis zu einer möglichen Liquidation sehr gering ist. Diese Kennzahlen sind kein Beleg für einen aktuellen Zusammenbruch von USDe, warnen aber davor, wie schnell veränderte Marktbedingungen eine Reihe miteinander verbundener Kreditpositionen unter Druck setzen können.**

LlamaRisk veröffentlichte am 21. Dezember 2026 im Governance-Forum von Aave einen Vorschlag zur Erhöhung von Limits auf mehreren Aave-V4-Märkten. Besonders interessant ist der Ethena Ecosystem Spoke auf Avalanche, auf dem eine Kreditposition nahezu sämtliche USDe-Sicherheiten hält.

## USDe ist nicht dasselbe wie US-Dollar auf einem Bankkonto

Ethena USDe ist ein synthetischer Dollar, der seinen Wert nahe einem US-Dollar halten soll. Das Modell umfasst Sicherheiten und Absicherungsstrategien gegen Marktwertveränderungen, unter anderem den Einsatz von Derivaten. Damit unterscheidet es sich von der vereinfachten Beschreibung eines Stablecoins, der im Verhältnis eins zu eins gegen Barmittel auf einem Bankkonto ausgegeben wird.

Zu den Risiken gehören die Liquidität der Sicherheiten, Preis und Verfügbarkeit von Absicherungspositionen, die Finanzierungssätze von Derivaten, Verwahr- und andere Gegenparteirisiken sowie Kosten und Möglichkeiten der Rücknahme. Auf DeFi-Märkten erfolgt der Zugang zudem über zusätzliche Smart Contracts und Kursquellen (Oracles).

Notiert USDe nahe einem US-Dollar, bedeutet das nicht zwangsläufig, dass eine Kreditposition, die USDe als Sicherheit nutzt, einen großen Sicherheitspuffer hat. Dieser wird von der Höhe der Schulden, dem Verhältnis von Kredit zu Sicherheiten, den Regeln des konkreten Marktes und den vom Protokoll verwendeten Preisen bestimmt.

## Aave V4: nahezu alle USDe-Sicherheiten in einer Position

Laut der Veröffentlichung von LlamaRisk waren 98,8 Prozent des zulässigen Limits von 225 Millionen USDe ausgeschöpft. Das entspricht etwa 222,3 Millionen USDe auf dem gesamten betrachteten Markt beziehungsweise bei einem Kurs nahe der Parität einem ungefähr gleich hohen Betrag in US-Dollar.

Eine Position hält nahezu sämtliche dieser Sicherheiten und nutzt sie zur Aufnahme von Krediten in USDt und USAT. Ihr Health Factor (HF) liegt bei rund 1,06.

| Aave V4, Avalanche | Stand/Vorschlag |
|---|---:|
| Aktuelles USDe-Einlagenlimit | 225 Mio. |
| Auslastung | 98,8 % |
| Insgesamt ausgeschöpftes USDe-Limit, berechnet | 222,3 Mio. |
| Vorgeschlagenes neues USDe-Limit | 325 Mio. |
| Erhöhung des USDe-Limits | 44,4 % |
| Aktuelles USDt-Kreditlimit | 185 Mio. |
| Vorgeschlagenes USDt-Kreditlimit | 300 Mio. |
| Erhöhung des USDt-Kreditlimits | 62,2 % |
| HF der dominierenden Position | 1,06 |

Die genaue Höhe der Sicherheiten und Schulden einer einzelnen Wallet wurde nicht unabhängig ermittelt. Die Angabe von 222,3 Millionen betrifft den gesamten betrachteten Markt. Der Vorschlag zur Erhöhung der Limits bedeutet nicht, dass bereits zusätzliche 100 Millionen USDe hinterlegt oder weitere 115 Millionen USDt aufgenommen wurden.

Schon am 3. Dezember berichtete LlamaRisk über rund 120,88 Millionen USDe auf diesem Markt und einen sehr knappen Health Factor der dominierenden Position. Im Vergleich zum heutigen aggregierten Wert hat sich das Marktengagement um rund 84 Prozent erhöht. Ohne bestätigte Adressen und eine vollständige Transaktionshistorie lässt sich nicht automatisch folgern, dass ein und derselbe Nutzer die gesamte Veränderung verursacht hat.

Die Veröffentlichung schlägt außerdem ein höheres USDt-Einlagenlimit auf dem Haupt-Spoke vor. Die hohe Auslastung der Limits und ein einzelner großer Liquiditätsanbieter weisen auf eine zusätzliche Konzentration auch auf der Gläubigerseite und nicht nur bei verschuldeten Nutzern hin.

{{< support1 >}}

## Morpho: knappe Sicherheitspuffer auf separaten Märkten

Morpho ermöglicht die Einrichtung einzelner Märkte mit eigenen Parametern, darunter Schuldenart, Sicherheiten, Kursquelle und das maximale Kredit-Sicherheiten-Verhältnis, bei dem eine Liquidation ausgelöst werden kann, das LLTV (Liquidation Loan-to-Value).

Nach einer Momentaufnahme des DeFi Whale Watch am 21. Dezember um 08:32 Uhr MEZ:

| Markt | Sicherheiten | Schulden | HF |
|---|---:|---:|---:|
| Base – USDe/USDC | 90,43 Mio. USD | 82,19 Mio. USD | 1,006 |
| Robinhood Chain – USDe/USDG | 105,08 Mio. USD | 94,62 Mio. USD | 1,016 |

MorphoWatch führt Märkte mit USDe-Sicherheiten und einem LLTV von 91,5 Prozent auf. Wird dieser Parameter auf die genannten Sicherheiten und Schulden angewendet, ergeben sich in etwa dieselben Health Factors wie in den beobachteten Momentaufnahmen: ungefähr 1,007 und 1,016.

Dies ist eine mathematische Überprüfung der gegenseitigen Konsistenz der Beträge, keine unabhängige Bestätigung des Eigentümers, der Historie der Position oder des exakten Zeitpunkts aller genannten Werte. Die ursprünglichen Adressen und Blocknummern der Morpho-Positionen standen für eine eigenständige Rekonstruktion nicht zur Verfügung. Die Beträge sind daher als zeitlich bestimmter Befund unseres Monitorings und nicht als von Morpho offiziell bestätigte individuelle Schulden anzugeben.

## Wie gering ist der Puffer bis zur Liquidation?

Der Health Factor zeigt das Verhältnis des effektiven Werts der Sicherheiten nach Anwendung der Liquidationsschwelle zum Wert der Schulden. Erreicht er 1, ist die Position grundsätzlich einer Liquidation ausgesetzt, abhängig von den Regeln des Protokolls.

Unter der Annahme, dass sich nur der Kurs der Sicherheiten proportional verändert, Schulden und die übrigen Bedingungen unverändert bleiben und das Oracle die Veränderung sofort abbildet, beträgt der ungefähre Puffer bis zur Schwelle 1 − 1/HF.

| HF | Beispielhafter Rückgang des effektiven Sicherheitenwerts bis HF 1 |
|---:|---:|
| 1,06 | Rund 5,66 % |
| 1,006 | Rund 0,60 % |
| 1,016 | Rund 1,57 % |

Für die beiden Morpho-Positionen bedeutet dies einen sehr engen Sicherheitspuffer. Es handelt sich jedoch nicht um bestätigte Liquidationskurse an einer Börse. Das Ergebnis wird durch die Oracle-Konfiguration, das Kursverhältnis zwischen Sicherheiten und Schulden, auflaufende Zinsen, weitere Vermögenswerte in der Position und Änderungen der Protokollregeln beeinflusst.

Es gibt keine Hinweise darauf, dass USDe am Veröffentlichungstag seine Parität in einem Ausmaß verlor, das für die genannten Liquidationen ausreichen würde. Hohe Verschuldung und ein geringer Puffer zeigen die Empfindlichkeit gegenüber künftigem Stress, nicht, dass dieser Stress bereits eingetreten ist.

## Was geschieht, wenn mehrere Positionen gleichzeitig riskant werden?

In DeFi-Systemen können Liquidatoren einen Teil problematischer Schulden zurückzahlen und gemäß den Marktregeln entsprechende Sicherheiten übernehmen. Ist genügend Liquidität vorhanden, hilft dies, die Solvenz des Protokolls zu erhalten. Kommt gleichzeitig eine große Menge an Sicherheiten auf den Markt, kann der Kurs unter zusätzlichen Druck geraten.

Die Verbindung mehrerer Märkte über denselben Vermögenswert kann Risiken übertragen. Separate Morpho-Märkte müssen nicht identische Verluste erleiden; sie können jedoch empfindlich auf denselben USDe-Wertverlust oder Schwierigkeiten bei der Umwandlung von USDe reagieren.

Auch sollte nicht angenommen werden, dass die Positionen auf Aave und Morpho derselben Person gehören oder vollständig unabhängige Kapitalbeträge darstellen. Ein Engagement kann möglicherweise über mehrere Protokolle hinweg erneut verwendet werden, doch dies ist im konkreten Fall nicht nachgewiesen.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

Für die Sicherheit eines Kreditmarktes reicht die Angabe des gesamten Sicherheitenwerts allein nicht aus. Es ist notwendig zu beobachten, wer die großen Positionen kontrolliert, welchen Anteil der größte Kreditnehmer und der größte Liquiditätsanbieter haben, wie schnell sich die Health Factors verändern und welche Menge an Sicherheiten Liquidatoren in einer Stresssituation tatsächlich verkaufen können.

Höhere Limits können das Wachstum eines Marktes ermöglichen und neue Nutzer anziehen. Wenn jedoch ein einzelner außergewöhnlich großer Nutzer den größten Teil der verfügbaren Kapazität beansprucht, kann dies die Risiken weiter konzentrieren. Die Erhöhung des Limits allein ist kein Beweis, dass dies geschehen wird.

**Der USDe-Fall zeigt, dass selbst Sicherheiten, die einen Wert nahe einem US-Dollar halten sollen, bei ausreichend hoher Verschuldung zu einer sehr empfindlichen Kreditposition führen können.** Deshalb reicht es nicht, nur den Kurs des Stablecoins zu verfolgen; auch die Struktur der Verschuldung rund um ihn muss überwacht werden.

**Folgen Sie Metaadvisor.eu für unabhängige Nachrichten und Analysen zu Technologie, Kryptowerten und Finanzwirtschaft.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Die Beträge sind zeitgebundene Momentaufnahmen. Vorgeschlagene Limits sind keine ausgeführten Kredite; 222,3 Millionen USDe betreffen den gesamten betrachteten Aave-Markt. Morpho-Positionen wurden nicht unabhängig rekonstruiert; ein Depeg und Liquidationen der genannten Positionen sind nicht bestätigt.

<!-- Redaktionelle Quellen (werden im Text nicht angezeigt):
https://governance.aave.com/t/risk-stewards-add-and-draw-cap-increases-on-aave-v4-2026-12-21/26819
https://governance.aave.com/t/risk-stewards-cap-changes-on-aave-v4-2026-12-03/26642
https://docs.morpho.org/learn/concepts/blue/
https://docs.morpho.org/learn/concepts/blue/liquidation/
https://morphowatch.com/stablecoins/
Vremenski presjek pojedinačnih pozicija: MetaAdvisor DeFi Whale Watch, 21.12.2026. u 08:32 CET.
-->
