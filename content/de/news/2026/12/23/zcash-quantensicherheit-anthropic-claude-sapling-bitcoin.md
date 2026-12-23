---
title: "Zcash und Quantensicherheit: Anthropic erforscht neue kryptografische Systeme, Zcash plant den Schutz älterer Bestände"
slug: "zcash-quantensicherheit-anthropic-claude-sapling-bitcoin"
date: "2026-12-23T20:00:00Z"
category: "crypto"
translationKey: "zcash-post-quantum-security-2026-12"
editorial_source: "Anthropic crypto-notes, 22 December 2026; Zcash Foundation NU8; CoinDesk technical reporting, 23 December; reports on proposed Sapling pause; MEXC screenshot, 22 December 2026"
source_url: "https://github.com/anthropics/crypto-notes/blob/main/notes/000012-pq-zcash/README.md"
author: "Metaadvisor.eu"
image_url: "/images/crypto/Zcash-quantum-security.jpg"
featured_image: "/images/crypto/Zcash-quantum-security.jpg"
image: "/images/crypto/Zcash-quantum-security.jpg"
thumbnail: "/images/crypto/Zcash-quantum-security.jpg"
image_alt: "Illustration von Zcash, Quantencomputing und kryptografischer Sicherheit."
image_credit: "Metaadvisor.eu"
tags: ["Zcash", "ZEC", "Bitcoin", "BTC", "Anthropic", "Claude", "Quantum Computing", "Post-Quantum Cryptography", "NU8", "Sapling", "Ironwood", "Blockchain Security"]
description: "Anthropic erforscht postquantenkryptografische Konstruktionen für Zcash und Bitcoin. Das Zcash-Upgrade NU8 führt erste Post-Quanten-Signaturen ein, und die Community prüft den Schutz älterer Bestände."
summary: "Anthropic erforscht postquantenkryptografische Konstruktionen für Zcash und Bitcoin. Das Zcash-Upgrade NU8 führt erste Post-Quanten-Signaturen ein, und die Community prüft den Schutz älterer Bestände."
categories: ["crypto"]
localization_review_sha256: "cae84fa5d2d8787fe79d5d413233f8596f20fad933e9a58b607e59190b38dd7c"
---

*Das Titelbild dient der Illustration.*

**Die Diskussion über Quantencomputer und die Sicherheit von Kryptowährungen ist längst keine rein theoretische Frage mehr. Anthropics Forschung zu neuen kryptografischen Konstruktionen für Zcash zeigt, wie komplex es ist, nicht nur das Eigentum an digitalem Geld, sondern auch die Privatsphäre von Transaktionen zu schützen. Gleichzeitig werden in der Zcash-Community erste Post-Quanten-Upgrades umgesetzt und die vorübergehende Schließung eines älteren Pools für geschützte Guthaben diskutiert.**

Zcash (ZEC) erhielt während der deutlichen Markterholung am 22. Dezember 2026 zusätzliche Aufmerksamkeit. Im Mittelpunkt dieser Untersuchung steht jedoch die langfristige Sicherheit des Protokolls und nicht eine kurzfristige Preisbewegung. Es gibt keine Bestätigung, dass bereits ein Quantenangriff auf Zcash oder Bitcoin stattgefunden hat.

## Warum stellen Quantencomputer ein Problem für Kryptowährungen dar?

Heutige Kryptowährungen verwenden digitale Signaturen, mit denen Eigentümer nachweisen, dass sie über ihre Guthaben verfügen dürfen. Der private Schlüssel wird nicht offengelegt, doch kryptografisch lässt sich überprüfen, ob die Signatur zum öffentlichen Schlüssel gehört. Bitcoin und bestehende Zcash-Konstruktionen verwenden in unterschiedlichen Systemteilen Elliptische-Kurven-Kryptografie.

Ein ausreichend leistungsfähiger und zuverlässiger Quantencomputer könnte mithilfe des Shor-Algorithmus bestimmte mathematische Probleme lösen, auf denen diese Sicherheit beruht. Das ist etwas anderes als ein gewöhnlicher Angriff, bei dem jemand ein Passwort errät, eine Seed-Phrase stiehlt oder eine Kryptobörse kompromittiert. Es würde die mathematische Grundlage bestimmter digitaler Signaturen schwächen.

Bei heute verfügbaren Quantencomputern kann nicht automatisch davon ausgegangen werden, dass sie zu einem derartigen Angriff fähig sind. Erforderlich wären eine ausreichend große Zahl zuverlässiger logischer Qubits, Fehlerkorrektur und beträchtliche Rechenressourcen. Genau deshalb ist die Vorbereitung eines Netzwerks vor dem Auftreten solcher Technologie sinnvoll: Globale dezentrale Netzwerke, Wallets und Geräte lassen sich nicht über Nacht aktualisieren.

## Was erforscht Anthropic?

Im öffentlichen Repository crypto-notes veröffentlicht Anthropic Forschungsnotizen zu möglichen kryptografischen Upgrades für Bitcoin und Zcash. Die Zcash-Notizen umfassen verschiedene Post-Quanten-Konstruktionen, zwölf von Grund auf entwickelte experimentelle Blockchain-Ledger-Modelle, Modelle für Wertübertragungen und formale Beweise für Teile ihrer Sicherheitseigenschaften.

Besonders anspruchsvoll sind Zero-Knowledge-Beweise. Ein solcher Beweis ermöglicht es, die Zulässigkeit einer Transaktion zu überprüfen, ohne sämtliche Informationen über Betrag, Absender und Empfänger offenzulegen. Für ein quantenresistentes Netzwerk mit Privatsphäre genügt es nicht, eine Art digitaler Signatur einfach durch eine andere zu ersetzen. Auch Commitments, kryptografische Beweise, Schlüsselverwaltung, Betrachtungsschlüssel und die Erkennung eigener Transaktionen durch eine Wallet müssen berücksichtigt werden.

Die Forschung untersucht Konstruktionen auf Grundlage von Hashfunktionen und gitterbasierter Kryptografie. Bei einer Gruppe vorgeschlagener Ansätze stehen einfachere Sicherheitsannahmen im Vordergrund, während andere Ansätze untersuchen, wie kürzere Beweise oder effizientere Prüfungen erreicht werden können. Ausgewählte mathematische Theoreme wurden im System Lean überprüft. Die Autoren unterscheiden jedoch ausdrücklich zwischen dem Beweis von Modelleigenschaften und dem Testen experimenteller Programme.

Anders ausgedrückt: **Eine formal bewiesene Aussage über ein mathematisches Modell belegt nicht, dass die gesamte produktiv eingesetzte Blockchain sicher ist.** Experimenteller Code ist kein verabschiedetes Zcash-Upgrade. Auch entscheidet Anthropic nicht eigenständig darüber, welche Konstruktion im Netzwerk implementiert wird.

## Was kostet Post-Quanten-Sicherheit?

Eine klassische Schnorr-Signatur bei Bitcoin beansprucht 64 Byte. In einer gesonderten Analyse eines Bitcoin-Vorschlags gibt Anthropic für eine zustandslose SHRINCS-Signatur 5.777 Byte an, also etwa 90-mal so viel. Das ist ein Vergleich konkreter Bitcoin-Konstruktionen und keine Messung der Größe sämtlicher Zcash-Signaturen. In einem Worst-Case-Test einer Änderung der Bitcoin-Regeln erhöhte sich die Blockprüfung auf einem Prozessorkern von ungefähr drei auf 33 Sekunden, wie CoinDesk unter Berufung auf die Forschungsnotizen berichtet. Dies ist keine Prognose für die Prüfzeit jedes Bitcoin-Blocks, sondern ein Beispiel für die Folgen unbedachter Änderungen der Prüfregeln. Es geht nicht nur um die Größe einer einzelnen Transaktion, sondern auch um die gesamte Datenmenge, die alle Netzwerkknoten verarbeiten müssen, sowie um die erforderliche Zeit für Blockprüfungen.

Bei größeren digitalen Signaturen oder Beweisen sind folgende Folgen möglich:

* mehr Daten in der Blockchain und höhere Speicheranforderungen;
* mehr Netzwerkverkehr bei der Verteilung von Transaktionen und Blöcken;
* längere Prüfzeiten bei einzelnen komplexen Transaktionen;
* langsamere Erstellung kryptografischer Beweise auf Mobiltelefonen und weniger leistungsfähigen Computern;
* möglicherweise steigende Gebühren oder die Notwendigkeit anderer Regeln für die Netzwerkkapazität.

Ziel der Forschung ist es, einen vertretbaren Kompromiss zu finden, statt lediglich einen Algorithmus auszutauschen, ohne die Folgen für das gesamte Netzwerk zu berücksichtigen.

{{< support1 >}}

## Was hat Zcash bereits umgesetzt?

Die Zcash Foundation teilte mit, dass das Upgrade NU8 im Dezember 2026 auf dem Mainnet aktiviert wurde. Eingeführt wurde ein neuer Typ transparenter Adresse mit dem quantenresistenten Signaturverfahren Bonsai. Im Gegensatz zu klassischen Signaturen auf Basis elliptischer Kurven setzt Bonsai auf Hashfunktionen.

NU8 führt außerdem ein erweiterbares Transaktionsformat ein, das künftige Upgrades geschützter Pools ermöglicht, und schließt Sapling für neue Einzahlungen. Das bedeutet nicht, dass sämtliche bestehenden Vermögenswerte automatisch Post-Quanten-Schutz genießen.

| Teil des Zcash-Systems | Stand nach NU8 |
|---|---|
| Neue transparente Adresse | Quantenresistentes Bonsai-Signaturverfahren eingeführt |
| Sapling | Neue Einzahlungen deaktiviert; bestehende Guthaben bleiben nach den geltenden Regeln auszahlbar |
| Orchard | Separater geschützter Pool |
| Ironwood | Geschützter Pool mit vorgesehenem Quanten-Wiederherstellungsmechanismus |
| Künftiger quantenresistenter geschützter Pool | Gegenstand weiterer Entwicklung |

Privatsphäre und die Möglichkeit einer Wiederherstellung im Quantenzeitalter sind nicht dasselbe wie vollständige Post-Quanten-Sicherheit. Der Wiederherstellungsmechanismus soll es Eigentümern künftig ermöglichen, ihren Anspruch auf Guthaben nachzuweisen und auf eine sicherere Konstruktion umzusteigen.

## Neuer Vorschlag: vorübergehender Stopp von Sapling-Auszahlungen

Berichten über einen gemeinsamen Vorschlag der Zcash Foundation, Valargroup, Zcash Labs, Shielded Labs und weiterer Organisationen zufolge wurde am 23. Dezember vorgeschlagen, Auszahlungen aus dem älteren Sapling-Pool ab dem 12. Januar 2027 vorübergehend zu deaktivieren, bis ein geeigneter Wiederherstellungsmechanismus eingeführt ist. Laut veröffentlichten Informationen befinden sich weniger als 1,5 Prozent des umlaufenden ZEC-Angebots in Sapling.

Der Vorschlag betrifft eine Änderung der Netzwerkregeln und ist nicht mit einem bereits aktivierten Auszahlungsstopp gleichzusetzen. Eine Konsultation der Community ist bis zum 5. Januar 2027 vorgesehen, anschließend soll eine Einigung über die Implementierung erzielt werden. Orchard und Ironwood sind nicht Gegenstand des Vorschlags. Januar 2027 ist das angestrebte Zeitfenster für die Entwicklung des Wiederherstellungsmechanismus, ohne garantierten Verfügbarkeitstermin.

Berichten über den Vorschlag zufolge geben die Organisationen an, keine Bestätigung eines laufenden Angriffs auf Sapling zu haben. Es handelt sich um eine vorbeugende Maßnahme. Eigentümer, die noch ältere Wallets nutzen, sollten prüfen, welche Adress- und Pooltypen sie verwenden, Sicherungskopien aufbewahren, offizielle Ankündigungen lesen und vor einer Übertragung die Kompatibilität prüfen. Allein der Besitz von ZEC auf einer Börse bedeutet nicht, dass jemand persönlich Sapling nutzt.

## Wie sieht es bei Bitcoin aus?

Anthropics Repository enthält auch eine Analyse von Vorschlägen für künftige kryptografische Upgrades bei Bitcoin. Untersucht wird unter anderem eine Sicherheitsreserve durch die Verwendung eines Post-Quanten-Schlüssels für den Fall, dass sich die bestehende Signaturart künftig als unzuverlässig erweist.

Bitcoin weist eine andere Architektur auf und muss nicht sämtliche Anforderungen der geschützten Zcash-Pools erfüllen. Beide Netzwerke müssen jedoch eine äußerst schwierige Frage beantworten: Wie lassen sich ältere Guthaben schützen, auch solche, deren Eigentümer lange inaktiv waren oder keinen Zugang mehr zu ihren Schlüsseln haben?

Wenn sich ein öffentlicher Schlüssel bereits in einer öffentlichen Blockchain befindet, bleiben die Daten dauerhaft verfügbar. Eine Post-Quanten-Migration kann einen bereits veröffentlichten Schlüssel nicht nachträglich geheim machen. Erforderlich sind eine neue Konstruktion und eine rechtzeitige Übertragung oder eine andere Möglichkeit, rechtmäßiges Eigentum nachzuweisen.

## Hängt der ZEC-Kursanstieg mit Quantensicherheit zusammen?

In der Marktanzeige von MEXC wurde ZEC am 22. Dezember um 22:12 Uhr MEZ zu etwa 758,05 USDT gehandelt, bei einem angezeigten Anstieg von 24,01 Prozent innerhalb von 24 Stunden. Das angezeigte Tief betrug 589, das Hoch 760 USDT. Dies ist eine Momentaufnahme des Handels an einer Plattform, kein aktueller Kurs und kein Nachweis, dass derselbe Preis an allen Börsen verfügbar war.

Während einer breiteren Erholung des Kryptomarktes kann ein Kursanstieg auf veränderte Marktstimmung, Käufe, das Schließen von Short-Positionen oder begrenzte Liquidität zurückzuführen sein. Die Entwicklung eines Post-Quanten-Schutzes kann für die langfristige Wahrnehmung von Zcash wichtig sein. Aus dem zeitlichen Zusammentreffen technischer Nachrichten und eines Kursanstiegs lässt sich jedoch kein kausaler Zusammenhang ableiten.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

* Quantensicherheit ist kein einmaliges Upgrade. Protokoll, Wallets, bestehende Schlüssel und der Eigentumsnachweis müssen geschützt werden.
* Das NU8-Upgrade von Zcash ist ein konkreter Schritt, aber kein Beleg dafür, dass jeder ZEC bereits gegen Quantenangriffe geschützt ist.
* Die Sapling-Diskussion zeigt die Bedeutung der Kompatibilität älterer Wallets und des Umgangs mit inaktiven Guthaben.
* KI kann Forschung, formale Beweise und Prototypentwicklung beschleunigen. Die Implementierung erfordert unabhängige fachliche Prüfung, Tests und Entscheidungen der Community.
* Der Marktpreis eines Tokens und der Fortschritt kryptografischer Forschung sind unterschiedliche Dinge.

Zcash ist besonders interessant, weil es gleichzeitig Privatsphäre und Eigentum an Guthaben erhalten will. Falls dies gelingt, könnten die dabei gewonnenen Erfahrungen auch für andere Netzwerke von Bedeutung sein, die Post-Quanten-Infrastruktur entwickeln.

**Folgen Sie Metaadvisor.eu für unabhängige Nachrichten und Analysen zu Technologie, künstlicher Intelligenz, Kryptowerten und Wirtschaft.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Die Forschungsarbeit ist kein verabschiedetes Zcash-Upgrade. Der Vorschlag zur Aussetzung von Sapling-Auszahlungen beruht auf Medienberichten; seine Aktivierung ist nicht bestätigt. Der Kurs ist eine historische Momentaufnahme von MEXC und keine aktuelle Notierung. Dieser Artikel ist keine Finanzberatung.

<!-- Redaktionelle Quellen (werden im Text nicht angezeigt):
https://github.com/anthropics/crypto-notes/blob/main/notes/000012-pq-zcash/README.md
https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/README.md
https://forum.zcashcommunity.com/t/nu8-updates/60063
https://forum.zcashcommunity.com/t/nu8-is-live-post-quantum-signatures-arrive-on-zcash-mainnet/60258
https://www.coindesk.com/tech/2026/12/23/anthropic-s-claude-flags-gaps-in-bitcoin-s-plan-to-guard-against-quantum-computers
https://btccast.com/2026/12/23/zcash-groups-propose-january-12-pause-on-sapling-withdrawals/
-->
