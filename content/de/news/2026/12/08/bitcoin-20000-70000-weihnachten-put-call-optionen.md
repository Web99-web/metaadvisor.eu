---
title: 'Bitcoin zwischen 20.000 und 70.000 USD: Was verraten die PUT- und CALL-Optionen zu Weihnachten?'
slug: bitcoin-20000-70000-weihnachten-put-call-optionen
date: '2026-12-08T11:18:34+01:00'
draft: false
category: crypto
translationKey: bitcoin-christmas-put-call-options-2026
editorial_source: Deribit; Castle Labs; MarketRiver; OnchainBeat; Curvature Labs; MetaAdvisor calculations (market snapshots require verification)
source_url: ''
author: Metaadvisor.eu
image_url: /images/daily-charts/BTC-PUT-CALL-financial-options.jpg
featured_image: /images/daily-charts/BTC-PUT-CALL-financial-options.jpg
image: /images/daily-charts/BTC-PUT-CALL-financial-options.jpg
thumbnail: /images/daily-charts/BTC-PUT-CALL-financial-options.jpg
image_alt: 'Bitcoin zwischen 20.000 und 70.000 USD: Was verraten die PUT- und CALL-Optionen zu Weihnachten?'
image_credit: Metaadvisor.eu
tags:
- Bitcoin
- Options
description: Wie Bitcoin-PUT- und CALL-Optionen funktionieren, was offene Positionen zeigen und warum der Verfall keine BTC-Freischaltung ist.
summary: Wie Bitcoin-PUT- und CALL-Optionen funktionieren, was offene Positionen zeigen und warum der Verfall keine BTC-Freischaltung ist.
categories:
- crypto
weight: 1
priority: 1
localization_review_sha256: "3bf97e63f51a6a587b27896bf6db5aa78e336aff5f2a85a501626b3c054ef3c1"
---

*Das Titelbild dient der Illustration.*

**Am 25. Dezember 2026 verfällt bei Deribit eine große Gruppe von Bitcoin-Optionen. Die für diese Analyse verwendeten Marktaufnahmen zeigen einen Anstieg des Nominalwerts von rund 9,1 auf 9,64 Milliarden US-Dollar. Bedeutende offene PUT-Positionen liegen bei Ausübungspreisen von 20.000 bis 50.000 USD, während ausgewählte CALL-Positionen über 70.000 USD hinaus bis 120.000 USD reichen. Diese Preise sind vertragliche Ausübungspreise und keine Prognose des Bitcoin-Kurses.**

## Was sind Finanzoptionen?

Eine Option gibt dem Käufer das Recht, aber nicht die Pflicht, einen Vermögenswert zu einem vereinbarten Ausübungspreis (Strike) zu kaufen (CALL) oder zu verkaufen (PUT). Der Käufer zahlt eine Prämie, der Verkäufer übernimmt eine Verpflichtung, wenn die Option bei Ausübung einen Wert hat. Das Verfallsdatum bestimmt das Vertragsende. Open Interest bezeichnet offene Kontrakte, der Nominalwert das finanzielle Exposure. Beide Größen sind nicht mit gezahlten Prämien gleichzusetzen.

| Optionsart | Recht des Käufers | Typischer Zweck |
|---|---|---|
| PUT | Verkauf zum Ausübungspreis | Absicherung gegen Kursverluste oder Spekulation auf fallende Kurse |
| CALL | Kauf zum Ausübungspreis | Teilnahme an Kurssteigerungen |

## PUT-Option: Schutz vor Kursverlusten

Angenommen, Bitcoin kostet heute 47.500 USD. Ein Anleger besitzt einen zu diesem Preis erworbenen BTC und zahlt beispielhaft 1.000 USD für einen PUT auf einen BTC mit einem Strike von 40.000 USD und Verfall am 25.12.2026. Er kauft keinen Bitcoin für 1.000 USD, sondern Schutz unterhalb von 40.000 USD. Bei einem Kurs von 30.000 USD am Verfallstag beträgt die Bruttoauszahlung 10.000 USD und das Ergebnis nach Prämie 9.000 USD. Oberhalb des Strikes verfällt die Option wertlos; die Gewinnschwelle der einzelnen Option beträgt 39.000 USD.

| BTC-Kurs zu Weihnachten | Bruttoauszahlung | Optionsergebnis nach Prämie |
|---|---|---|
| 60.000 USD | 0 USD | −1.000 USD |
| 47.500 USD | 0 USD | −1.000 USD |
| 40.000 USD | 0 USD | −1.000 USD |
| 39.000 USD | 1.000 USD | 0 USD |
| 35.000 USD | 5.000 USD | +4.000 USD |
| 30.000 USD | 10.000 USD | +9.000 USD |
| 20.000 USD | 20.000 USD | +19.000 USD |
| 10.000 USD | 30.000 USD | +29.000 USD |

## Wie ein PUT die Gesamtanlage schützt

Der Anleger hat insgesamt 48.500 USD für Bitcoin und Absicherung ausgegeben. Unterhalb von 40.000 USD gleicht der PUT jeden weiteren Dollar Kursverlust aus. Der Gesamtverlust bei Verfall ist in diesem vereinfachten Modell auf 8.500 USD begrenzt. An Kursanstiegen nimmt der Anleger weiterhin teil, abzüglich der Prämie.

| BTC-Kurs zu Weihnachten | BTC-Ergebnis | Optionsergebnis nach Prämie | Gesamtergebnis |
|---|---|---|---|
| 60.000 USD | +12.500 USD | −1.000 USD | +11.500 USD |
| 47.500 USD | 0 USD | −1.000 USD | −1.000 USD |
| 40.000 USD | −7.500 USD | −1.000 USD | −8.500 USD |
| 35.000 USD | −12.500 USD | +4.000 USD | −8.500 USD |
| 30.000 USD | −17.500 USD | +9.000 USD | −8.500 USD |
| 20.000 USD | −27.500 USD | +19.000 USD | −8.500 USD |
| 10.000 USD | −37.500 USD | +29.000 USD | −8.500 USD |

![Gesamtverlust bei einem BTC-Kurs von 20.000 USD](/images/daily-charts/bitcoin-options/put-protection-de.svg)


{{< support1 >}}

## CALL-Option: Teilhabe am Kursanstieg

Beim gleichen Ausgangskurs von 47.500 USD zahlt ein anderer Anleger beispielhaft 1.000 USD für einen CALL auf einen BTC mit Strike 60.000 USD und Verfall am 25.12.2026. Er muss keinen ganzen Bitcoin kaufen. Bei 70.000 USD beträgt die Bruttoauszahlung 10.000 USD, das Ergebnis nach Prämie 9.000 USD. Die Gewinnschwelle liegt bei 61.000 USD. Bei höchstens 60.000 USD geht die gesamte Prämie verloren. Verkäufer ungedeckter Optionen können erheblich größere Risiken tragen.

| BTC-Kurs zu Weihnachten | Bruttoauszahlung | Optionsergebnis nach Prämie |
|---|---|---|
| 30.000 USD | 0 USD | −1.000 USD |
| 47.500 USD | 0 USD | −1.000 USD |
| 60.000 USD | 0 USD | −1.000 USD |
| 61.000 USD | 1.000 USD | 0 USD |
| 65.000 USD | 5.000 USD | +4.000 USD |
| 70.000 USD | 10.000 USD | +9.000 USD |
| 80.000 USD | 20.000 USD | +19.000 USD |
| 100.000 USD | 40.000 USD | +39.000 USD |

## Testen Sie die Ergebnisse von PUT- und CALL-Optionen

Mit dem Schieberegler können Sie einen hypothetischen Bitcoin-Kurs zu Weihnachten wählen und die Ergebnisse zweier separat gekaufter Optionen vergleichen. Der Ausgangskurs beträgt 47.500 USD, der PUT-Ausübungspreis 40.000 USD, der CALL-Ausübungspreis 60.000 USD und die beispielhafte Prämie je Option 1.000 USD. Das Diagramm zeigt das Ergebnis nach Abzug der Prämie, nicht den Wert des gesamten Portfolios.

{{< btc-options-simulator >}}

## Wie wird die Prämie bestimmt?

Die Prämie von 1.000 USD ist in beiden Beispielen hypothetisch und kein Marktpreis. Tatsächliche Prämien hängen vom Marktpreis, Strike, der Restlaufzeit, erwarteten Volatilität sowie Angebot und Nachfrage ab. Die Beispiele unterstellen eine USD-Abrechnung ohne Gebühren; bei BTC-basierten Prämien und Auszahlungen kann das USD-Ergebnis abweichen.

## Wo konzentrieren sich offene Optionen?

Ausgewählte Marktaufnahmen zeigen bedeutende PUT-Positionen bei 35.000, 40.000 und 45.000 USD sowie CALL-Positionen bei 60.000, 80.000, 100.000 und 120.000 USD. Die Nominalwerte werden mit einem einheitlichen BTC-Referenzkurs von 47.500 USD berechnet, nicht mit dem Strike. Jeder offene Kontrakt hat einen Käufer und Verkäufer; Open Interest allein belegt keine Kursrichtung.

### Offene PUT-Positionen

| Ausübungspreis | Offene Positionen (BTC) | Nominalwert (Mio. USD) |
|---|---|---|
| 20.000 USD | 4.753,8 | 225,8 |
| 30.000 USD | 3.143,0 | 149,3 |
| 35.000 USD | 7.017,1 | 333,3 |
| 40.000 USD | 6.304,2 | 299,4 |
| 45.000 USD | 7.301,4 | 346,8 |
| 50.000 USD | 6.560,7 | 311,6 |

![Offene PUT-Positionen](/images/daily-charts/bitcoin-options/put-positions-de.svg)


### Offene CALL-Positionen

| Ausübungspreis | Offene Positionen (BTC) | Nominalwert (Mio. USD) |
|---|---|---|
| 60.000 USD | 7.000,3 | 332,5 |
| 65.000 USD | 3.314,7 | 157,4 |
| 70.000 USD | 3.679,2 | 174,8 |
| 80.000 USD | 8.248,9 | 391,8 |
| 90.000 USD | 5.555,0 | 263,9 |
| 100.000 USD | 6.344,1 | 301,3 |
| 120.000 USD | 5.682,5 | 269,9 |

![Offene CALL-Positionen](/images/daily-charts/bitcoin-options/call-positions-de.svg)


## Schutz vor einem extremen Kursverlust

Ein Rückgang von 47.500 auf 20.000 USD entspräche 57,9%. Ein PUT bei 20.000 USD kann gegen ein Extremereignis absichern, ohne dieses vorherzusagen. Wie bei einer Gebäudeversicherung kann eine relativ kleine Prämie vor einem großen Verlust schützen. Rückgänge auf 35.000 bzw. 30.000 USD entsprächen 26,3% bzw. 36,8%.

| Ausübungspreis | Veränderung gegenüber 47.500 USD |
|---:|---:|
| 20.000 USD | −57,9% |
| 30.000 USD | −36,8% |
| 35.000 USD | −26,3% |
| 40.000 USD | −15,8% |
| 45.000 USD | −5,3% |
| 60.000 USD | +26,3% |
| 70.000 USD | +47,4% |
| 80.000 USD | +68,4% |
| 100.000 USD | +110,5% |
| 120.000 USD | +152,6% |

## Implizite Volatilität

Die Marktaufnahme vom 6. Dezember zeigte eine implizite Volatilität von 105,6% für die betrachteten PUTs gegenüber 89,2% für vergleichbare CALLs, eine Differenz von 16,4 Prozentpunkten. Höhere implizite Volatilität kann auf teureren Schutz vor Kursverlusten hindeuten. Sie ist eine annualisierte Kennzahl erwarteter Schwankungen, keine Absturzwahrscheinlichkeit.

## Anstieg des Nominalwerts

Der Nominalwert kann auch ohne neue Kontrakte allein durch einen steigenden BTC-Kurs zunehmen. Deshalb ist auch das in BTC gemessene Open Interest relevant. Die Marktaufnahmen stammen nicht exakt vom gleichen Zeitpunkt.

| Datum | Offene Positionen (BTC) | Wert (Mrd. USD) |
|---|---|---|
| 06.12.2026 | 198.059 | 9,10 |
| 07.12.2026 | 198.735 | 9,58 |
| 08.12.2026 | 203.412 | 9,64 |

![Nominalwert der Weihnachtsoptionen](/images/daily-charts/bitcoin-options/notional-de.svg)


## Was bedeutet Max Pain?

Max Pain von rund 65.000 USD bezeichnet den Kurs, bei dem die gesamte Bruttoauszahlung an die Käufer der betrachteten Optionen bei Verfall am geringsten wäre. Das ist weder eine Kursprognose noch eine Verpflichtung des Marktes, sich diesem Wert anzunähern.

## Verfall ist keine Bitcoin-Freischaltung

Der Verfall am 25. Dezember um 08:00 UTC (09:00 Uhr in Zagreb) (09:00 MEZ) schaltet nicht mehr als 200.000 BTC frei. Optionen werden gemäß den jeweiligen Vertragsbedingungen finanziell abgerechnet; die volle nominale BTC-Menge wird nicht automatisch geliefert. Anpassungen von Absicherungspositionen am Spot- und Futuresmarkt können Kursbewegungen in beide Richtungen verstärken, besonders bei geringer Feiertagsliquidität.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

Entscheidend ist die Unterscheidung zwischen Nominalwert und tatsächlich eingesetztem Geld sowie zwischen Portfolioabsicherung und Spekulation. Die PUT-Konzentration bei 35.000 USD verdient Aufmerksamkeit, belegt aber keinen künftigen Kursrückgang. MetaAdvisor verfolgt Open Interest, Prämien und Liquidität bis zum Verfall.

**Folgen Sie Metaadvisor.eu für unabhängige Nachrichten und Analysen zu KI, Technologie, Wirtschaft und Finanzmärkten.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Dieser Inhalt dient ausschließlich der Information und stellt keine Finanz-, Anlage- oder Rechtsberatung dar.
