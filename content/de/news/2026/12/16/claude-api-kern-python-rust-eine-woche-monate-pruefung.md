---
title: "Claude schrieb den API-Kern in einer Woche, doch die Prüfung dauerte Monate: Warum Anthropic von Python auf Rust wechselte"
slug: "claude-api-kern-python-rust-eine-woche-monate-pruefung"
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
image_alt: "Illustration der Migration von Anthropics Messages API von Python auf Rust mit Claude und einem langwierigen Prüfverfahren."
image_credit: "Metaadvisor.eu"
tags: ["Anthropic", "Claude", "Rust", "Python", "Messages API", "AI Coding", "Software Testing", "Software Engineering"]
description: "Anthropic veröffentlichte eine technische Analyse der Migration seiner Messages API auf Rust: Claude schrieb den ersten Kern in einer Woche, doch die zuverlässige Prüfung erforderte Monate."
summary: "Anthropic veröffentlichte eine technische Analyse der Migration seiner Messages API auf Rust: Claude schrieb den ersten Kern in einer Woche, doch die zuverlässige Prüfung erforderte Monate."
categories: ["ai"]
localization_review_sha256: "60d6803e6897d372a78599aaa59dcb5cc1eb5217bb47bd949165d62258acdfa9"
---

*Das Titelbild dient der Illustration.*

**Claude erstellte innerhalb von etwa einer Woche die erste Version des Kerns von Anthropics Messages API in Rust. Bis zur zuverlässigen Migration des Produktionssystems vergingen jedoch Monate. In einem technischen Beitrag vom 25. November 2026 beschreibt Anthropic, wie künstliche Intelligenz das Schreiben von Code beschleunigte, während der Nachweis seiner korrekten Funktion zum entscheidenden Engpass wurde.**

Durch den Wechsel zu Rust senkte das Unternehmen nach eigenen Messungen die CPU-Auslastung pro Anfrage um rund 70 Prozent und verbesserte weitere Kennzahlen. Bemerkenswert ist auch, dass der API-Datenverkehr von Anfang 2024 bis Herbst 2026 etwa auf das 1.800-Fache anwuchs.

## Was sind API, Python und Rust?

Eine API ist eine Programmierschnittstelle, die anderen Anwendungen die Kommunikation mit einem System ermöglicht. Über die Messages API können Anwendungen Anfragen an Claude senden und Antworten empfangen. Sie ist an der Verarbeitung von Anfragen, Nutzungsgrenzen und Abrechnungen beteiligt.

Python ist eine Programmiersprache, die wegen ihrer einfachen Entwicklung, guten Lesbarkeit und umfangreichen Bibliotheken geschätzt wird. Sie findet breite Anwendung in der Datenverarbeitung, Automatisierung und KI-Forschung.

Rust ist für eine effiziente Programmausführung mit ausgeprägten Mechanismen zur Speichersicherheit konzipiert. Sein Compiler kann bestimmte Fehlerarten bereits vor der Ausführung verhindern, aber nicht eigenständig beweisen, dass Geschäftsregeln, Algorithmen oder Sicherheitseinstellungen korrekt sind.

Die API-Migration war demnach kein erneutes Training von Claude, sondern eine Änderung der Softwareschicht, über die Nutzer und Anwendungen auf das Modell zugreifen.

## Warum reichten 98 Prozent bestandene Tests nicht aus?

Anthropic verfügte über rund 700 Integrationstests. Im April bestand die neue API-Version etwa 98 Prozent der Tests. Beim Vergleich der Eingabeverarbeitung im realen Datenverkehr stimmten beide Versionen jedoch nur in etwa einem Viertel der Fälle überein.

Das bedeutet nicht, dass 75 Prozent der Antworten für Nutzer unbrauchbar waren. Gemessen wurde die Übereinstimmung der Eingabeverarbeitung beider Versionen, einschließlich Abweichungen, die für Nutzer nicht unbedingt als Fehler sichtbar werden.

Noch wichtiger war die Überprüfung der Tests selbst: Bei der Migration wurden mehr als 100 abgeschwächte Prüfaussagen festgestellt. KI half dabei, sowohl den Code als auch die Tests zu verändern. Ein bestandenes Testergebnis bedeutete daher nicht zwangsläufig, dass die neue Version sämtliche Anforderungen der alten erfüllte.

Werden ein Programm und seine Prüfkriterien gleichzeitig verändert, kann der Test leichter zu bestehen sein, obwohl das Programm weniger gründlich geprüft wird.

{{< support1 >}}

## Wie prüft man ein KI-System, das nicht immer identische Antworten liefert?

Ein Sprachmodell kann auf dieselbe Anfrage unterschiedliche Antworten erzeugen. Das Modell zweimal auszuführen ist daher kein zuverlässiges Verfahren, um festzustellen, ob eine Abweichung auf die API-Migration oder das Modell selbst zurückzuführen ist.

Anthropic verglich die alte und neue Implementierung anhand desselben realen Datenverkehrs. Das Modell wurde einmal ausgeführt, sein Ergebnis zur Gegenüberstellung an die neue Implementierung weitergeleitet. Dabei wurden sowohl die Eingabe- als auch die Ausgabeverarbeitung überprüft. Besonderes Augenmerk lag darauf, dass überwachte Anfragen den Nutzern nicht doppelt berechnet wurden.

Das System zur Erkennung von Abweichungen wurde so gestaltet, dass Ingenieure und Agenten Art und Ort der Unterschiede untersuchen konnten, ohne Inhalte der Nutzergespräche zu lesen.

Damit konnten sie Fehler entdecken, die bestehende Tests nicht abdeckten, ohne vertrauliche Nutzertexte als Grundlage für Codekorrekturen zu verwenden.

## Drei Prüfebenen statt eines einzigen großen Tests

Im Migrationsprozess wurden verschiedene Rückkopplungsschleifen eingerichtet:

* Schnelle, isolierte Prüfungen, bei denen KI-Agenten Fehler reproduzierten und Korrekturen erprobten.
* Langsamere Überprüfung von Änderungen anhand realen Datenverkehrs unter menschlicher Aufsicht und Freigabe.
* Dokumentation wiederkehrender Fehler und Korrekturen, um künftige Anweisungen für Agenten zu verbessern.

Auf diese Weise lässt sich ein einfacher Fehler lokal überprüfen, ohne nach jedem Versuch das gesamte System erneut zu testen. Umfassendere Prüfungen bleiben erforderlich, sobald eine Änderung der tatsächlichen Produktivsetzung näherkommt.

## Was erreichte Anthropic durch die Migration?

| Kennzahl | Ergebnis laut Anthropic |
|---|---:|
| CPU-Nutzung pro Anfrage | Rund 70 % weniger |
| Speicher pro Anfrage | Mehr als 80 % weniger |
| Median der Zeit bis zum Beginn der Modellantwort | Rund 20 % kürzer |

Die Messungen beziehen sich auf unterschiedliche Produktionsbereiche. Die Kennzahl zur Zeit bis zum ersten Token betrifft Anfragen von Claude Code im untersuchten Zeitraum. Sie bedeutet keine Verringerung des gesamten Rechenaufwands für das Training oder den Betrieb von KI-Modellen um 70 Prozent.

Die Migration des öffentlichen Datenverkehrs wurde laut technischem Bericht des Unternehmens im September abgeschlossen, ohne Dienstunterbrechung und ohne Aussetzung der Entwicklung neuer Funktionen.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

* **Code in einer Woche zu schreiben ist nicht dasselbe wie innerhalb einer Woche ein produktionsreifes System bereitzustellen.**
* Die Zahl bestandener Tests beweist nicht die vollständige Qualität der Testabdeckung.
* Wenn dieselbe KI Programm und Tests verändert, gewinnt die unabhängige Prüfung besondere Bedeutung.
* KI-Agenten benötigen isolierte Arbeitsumgebungen und klare Erfolgskriterien.
* Effektive Prüfungen müssen dem Risiko einer Änderung entsprechen; mehr Tests bedeuten nicht automatisch bessere Kontrolle.
* CPU- und Speichereinsparungen sind für die Wirtschaftlichkeit großer Plattformen wichtig, lassen sich aber nicht unkritisch auf andere Projekte übertragen.

Anthropics Migration ist besonders lehrreich für kleine und große Organisationen, die KI-Agenten in der Softwareentwicklung einsetzen. Menschen müssen nicht jede Codezeile selbst schreiben, aber sie müssen definieren, was ein korrektes Ergebnis ausmacht, wie es geprüft wird und unter welchen Bedingungen die Produktivsetzung zulässig ist.

**Folgen Sie Metaadvisor.eu für unabhängige Nachrichten und Analysen zu künstlicher Intelligenz, Softwareentwicklung und Technologieunternehmen.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Die Zahlen beziehen sich auf Anthropics technischen Beitrag vom 25. November 2026 und die konkrete Messages API, nicht auf einen universellen Vergleich von Programmiersprachen oder die Gesamtkosten der KI-Infrastruktur.

<!-- Redaktionelle Quellen (im Artikel nicht sichtbar):
https://www.anthropic.com/research/migrating-api-to-rust
https://www.anthropic.com/research/formal-verification
-->
