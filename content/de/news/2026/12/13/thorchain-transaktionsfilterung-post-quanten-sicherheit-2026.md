---
title: 'THORChain zwischen Dezentralisierung und Sicherheit: GitLab-Vorschlag zur Transaktionsfilterung und Post-Quanten-Kryptografie'
slug: thorchain-transaktionsfilterung-post-quanten-sicherheit-2026
date: '2026-12-13T17:00:00Z'
category: crypto
translationKey: thorchain-address-screening-post-quantum-security-2026-12
editorial_source: THORNode GitLab MR !5476, 11.12.2026; THORChain blog, Soda Labs, 10.12.2026; Cointelegraph
source_url: ''
author: Metaadvisor.eu
image_url: /images/defi/thorchain-at-a-crossroads.jpg
featured_image: /images/defi/thorchain-at-a-crossroads.jpg
image: /images/defi/thorchain-at-a-crossroads.jpg
thumbnail: /images/defi/thorchain-at-a-crossroads.jpg
image_alt: 'THORChain zwischen Dezentralisierung und Sicherheit: GitLab-Vorschlag zur Transaktionsfilterung und Post-Quanten-Kryptografie'
image_credit: Metaadvisor.eu
tags:
- THORChain
- RUNE
- GitLab
- Bifrost
- TSS
- Post-Quantum Cryptography
- DeFi
description: THORChain diskutiert eine freiwillige Adressprüfung, während Soda Labs auf die Herausforderungen beim Austausch der Kryptografie zum Schutz gemeinsamer Wallets hinweist.
summary: THORChain diskutiert eine freiwillige Adressprüfung, während Soda Labs auf die Herausforderungen beim Austausch der Kryptografie zum Schutz gemeinsamer Wallets hinweist.
categories:
- crypto
localization_review_sha256: "d96c63c763eebb64dc640148ede58006f3df5ea21c36000cb57f0814a88158fc"
---

*Das Titelbild dient der Illustration.*

**THORChain steht vor zwei unterschiedlichen Herausforderungen. Am 11. Dezember wurde auf GitLab eine optionale Adressprüfung vorgeschlagen. Einen Tag zuvor veröffentlichte der offizielle Blog ein Gespräch mit Soda Labs über die langfristige kryptografische Sicherheit des Netzwerks. Beide Themen werfen die Frage auf, wie ein dezentrales Protokoll geschützt werden kann, ohne seine Verfügbarkeit zu gefährden.**

## Was schlägt GitLab MR !5476 tatsächlich vor?

Der Mitwirkende D5 Sammy schlug vor, einzelnen Betreibern die Aktivierung einer Adressprüfung in der Komponente Bifrost zu ermöglichen, die Transaktionen auf den angebundenen Blockchains überwacht. Die Funktion wäre standardmäßig deaktiviert. Die Betreiber würden ihre Datenquellen selbst wählen; eine einzige verpflichtende Liste für alle Knoten wäre nicht vorgesehen.

Der Vorschlag ändert die Konsensregeln nicht. Ein Knoten, der die Meldung einer Transaktion verweigert, kann Strafpunkte erhalten, wenn die übrigen Knoten einen Konsens erzielen. Dadurch sinken seine Belohnungen, in diesem Fall bleibt jedoch die hinterlegte RUNE-Sicherheit unberührt. Vorgeschlagen wird außerdem die Möglichkeit, die Mitwirkung bei der Signierung bestimmter ausgehender Transaktionen einschließlich Rückerstattungen zu verweigern, wobei die bestehenden TSS-Sanktionen gelten.

Der Vorschlag sieht Begrenzungen und Schutzmaßnahmen gegen Verzögerungen bei der Nichtverfügbarkeit externer Quellen vor. Dass Code vorgeschlagen wurde und der Autor von durchgeführten Tests berichtet, bedeutet jedoch nicht, dass er integriert oder im Produktivbetrieb aktiv ist. Zum Zeitpunkt der Artikelerstellung war die Aktivierung nicht bestätigt.

{{< support1 >}}

## Warum hält ein Teil der Community die Filterung für potenziell gefährlich?

Berichten über die Diskussion zufolge warnte Mitgründer JP Thorbjornsen vor dem Risiko von Netzwerkstörungen und möglichen Verlusten. Betreiber können unterschiedliche Kriterien anwenden, während THORChain Transaktionen und Rückerstattungen gemeinsam verarbeiten muss. Wenn zu wenige Knoten zur Mitwirkung bereit sind, können Nutzer mit Verzögerungen oder fehlgeschlagener Verarbeitung konfrontiert werden.

Befürworter der Filterung versuchen dagegen, rechtlichen und sicherheitsbezogenen Risiken im Zusammenhang mit der Geldwäsche gestohlener Vermögenswerte zu begegnen. Die Diskussion verschärfte sich nach großen Diebstählen bei Börsen. Es ist nicht festgestellt worden, dass das Netzwerk eine verpflichtende KYC-Prüfung oder eine einheitliche Sperrliste eingeführt hat.

## Die zweite Herausforderung: Was geschieht, wenn die Kryptografie zum Schutz der Tresore geschwächt wird?

THORChain nutzt gemeinsame kryptografische Signaturen (Threshold Signature Scheme, TSS), damit eine Gruppe von Knoten Übertragungen autorisieren kann, ohne dass ein einzelner Betreiber über den vollständigen privaten Schlüssel verfügt. Avishay Yanai von Soda Labs sprach am 10. Dezember über Risiken für bestehende mathematische Verfahren, darunter RSA und elliptische Kurven. Er sprach über Unsicherheiten und Gerüchte, nicht über eine bestätigte Kompromittierung der THORChain-Tresore.

Dem Gespräch zufolge wird ein Wechsel auf 3.072-Bit-RSA in der bestehenden TSS-Bibliothek und die anschließende Offenlegung ihres Quellcodes erwogen. Dies ist keine Post-Quanten-Lösung. Post-Quanten-Schwellwertsignaturen stellen ein eigenständiges Problem dar: Das größte Beispiel, das Soda Labs nach eigenen Angaben gesehen hat, unterstützt etwa sechs Unterzeichner, während THORChain-Tresore rund 19 Knoten umfassen. Eine mögliche Migration erfordert daher erheblichen Entwicklungs- und Prüfaufwand, einschließlich der Kompatibilität mit den angebundenen Netzwerken.

## Vom dezentralen Tausch zu regulatorischen Verpflichtungen

THORChain ermöglicht den Tausch nativer Vermögenswerte zwischen unterschiedlichen Blockchains ohne klassisches Konto bei einer zentralisierten Börse. Unabhängige Betreiber, Liquiditätspools und RUNE als Bestandteil der wirtschaftlichen Sicherheit übernehmen einen Teil der Funktionen eines traditionellen Vermittlers. Einzelne Betreiber können dennoch eigenen rechtlichen Verpflichtungen unterliegen. Befürworter der Filterung wollen auf Sanktionen und rechtswidrig erlangte Vermögenswerte reagieren; Gegner warnen vor Einschränkungen der Netzwerkverfügbarkeit und Risiken für legitime Nutzer.

| Mechanismus | Status nach verfügbaren Informationen |
|---|---|
| Optionale Adressprüfung | Vorgeschlagen |
| Verpflichtendes KYC für alle Nutzer | Nicht bestätigt |
| Einheitliche verpflichtende Sperrliste | Nicht bestätigt |
| Änderung grundlegender Konsensregeln | Nicht Teil des beschriebenen Vorschlags |
| Aktivierung im Produktivbetrieb | Nicht bestätigt |

Falsch gekennzeichnete Adressen, nicht verfügbare externe Dienste oder unterschiedliche rechtliche Auslegungen können zu unterschiedlichen Entscheidungen der Betreiber führen. Wirken zu wenige Knoten mit, können Verzögerungen oder fehlgeschlagene Rückerstattungen entstehen. Dabei geht es um die Zuverlässigkeit des Systems und nicht nur um Regulierungspolitik.

## Warum ist die Post-Quanten-Migration mehr als ein gewöhnliches Schlüssel-Upgrade?

Die Vergrößerung eines RSA-Schlüssels auf 3.072 Bit kann die Widerstandsfähigkeit gegen bestimmte klassische Angriffe erhöhen, stellt aber keinen Post-Quanten-Algorithmus dar. Gemeinsames Signieren erfordert die Koordination unabhängiger Betreiber, Zuverlässigkeit, Kompatibilität und akzeptable Leistung. Der Unterschied zwischen einem Beispiel mit sechs Teilnehmern und den rund 19 Knoten eines THORChain-Tresors verdeutlicht die technische Herausforderung, beweist jedoch nicht, dass keine Lösung möglich ist.

Die Offenlegung des Quellcodes der TSS-Bibliothek nach der vorgeschlagenen RSA-Änderung könnte unabhängige Sicherheitsprüfungen erleichtern. Die Verfügbarkeit des Quellcodes allein belegt jedoch keine Sicherheit. Fortgeschrittene KI-Modelle können mathematische Forschung auch ohne Quantencomputer unterstützen, doch Diskussionen über mögliche Schwächen beweisen keine Kompromittierung der Tresore.

THORChain muss mit den Verfahren zur Transaktionsautorisierung auf Bitcoin, Ethereum und anderen angebundenen Netzwerken kompatibel bleiben. Seine langfristige Sicherheit hängt deshalb auch von der Entwicklung von Standards außerhalb des Protokolls ab.

## Parallele Produktentwicklung

Dem offiziellen Gespräch vom 10. Dezember zufolge verband der THORChain-Swap-Aggregator bereits etwa zehn dezentrale Börsen. Die Entwicklungsversion v3.22 wurde für den 11. Dezember angekündigt, mit Programm- und Sicherheitskorrekturen sowie der Möglichkeit, die Zeit zwischen Blöcken schrittweise zu verkürzen. Eine Versionsankündigung ist von der Bestätigung zu unterscheiden, dass das Upgrade im Netzwerk aktiviert wurde. Die Diskussionen über Filterung und Post-Quanten-Sicherheit laufen parallel zur regulären Produktentwicklung.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

* **Filterung und kryptografische Migration sind nicht dieselbe Veränderung.** Erstere betrifft die Regeln der Transaktionsverarbeitung, letztere die mathematische Sicherheit der Vermögenswerte.
* **Freiwillige Filterung bleibt nicht zwingend ohne Folgen für andere Nutzer.** Die Koordination der Knoten und zuverlässige Rückerstattungen sind entscheidend.
* **Post-Quanten-Sicherheit entsteht nicht durch den bloßen Austausch einer Bibliothek.** Gemeinsame Signaturen, Schwellenwerte, Leistung und die Migration der Vermögenswerte müssen geprüft werden.
* **Ein offener Vorschlag ist keine beschlossene Entscheidung.** Wir werden die Codeprüfung, eine mögliche Veröffentlichung und die tatsächliche Aktivierung beobachten.

THORChain zeigt, dass Dezentralisierung allein weder regulatorische noch kryptografische Herausforderungen löst. Entscheidend ist, wie Entscheidungen getroffen werden und wie die Sicherheit vor der Umsetzung nachgewiesen wird.

**Folgen Sie Metaadvisor.eu für weitere unabhängige Nachrichten und Analysen zu Technologie, Wirtschaft und Finanzmärkten.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Dieser Inhalt dient ausschließlich der Information und stellt keine Finanz-, Anlage- oder Rechtsberatung dar.
