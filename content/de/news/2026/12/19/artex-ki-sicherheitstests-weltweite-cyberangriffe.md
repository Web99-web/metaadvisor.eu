---
title: "ARTEX: Wie ein KI-Werkzeug für Sicherheitstests zum Mittel weltweiter Cyberangriffe wurde"
slug: "artex-ki-sicherheitstests-weltweite-cyberangriffe"
date: "2026-12-19T14:50:00Z"
category: "hack"
translationKey: "artex-fbi-ai-cyber-threat"
editorial_source: "FBI – FLASH-20261113-001, 13 November 2026; Microsoft Security – ARTEX agentic AI framework, 25 November 2026; Google Threat Intelligence – ARTEX and friends, 30 October 2026; Microsoft – ConnectWise supply-chain incident, 21 October 2026; ConnectWise Trust Center; SANS; CISA"
source_url: "https://www.ic3.gov/CSA/2026/261113.pdf"
author: "Metaadvisor.eu"
image_url: "/images/hack/FBI-cyber-alert-on-ARTEX-threat.jpg"
featured_image: "/images/hack/FBI-cyber-alert-on-ARTEX-threat.jpg"
image: "/images/hack/FBI-cyber-alert-on-ARTEX-threat.jpg"
thumbnail: "/images/hack/FBI-cyber-alert-on-ARTEX-threat.jpg"
image_alt: "FBI-Sicherheitswarnung zu Cyberbedrohungen durch die KI-Plattform ARTEX."
image_credit: "Metaadvisor.eu"
tags: ["ARTEX", "FBI", "AI Agents", "Cybersecurity", "Data Breach", "Penetration Testing"]
description: "FBI, Microsoft und Google analysieren den Missbrauch von ARTEX. Wir erklären Go, Next.js und PostgreSQL, die Rolle des Smartphones, Datenänderungen und den Schutz vor KI-automatisierten Angriffen."
summary: "FBI, Microsoft und Google analysieren den Missbrauch von ARTEX. Wir erklären Go, Next.js und PostgreSQL, die Rolle des Smartphones, Datenänderungen und den Schutz vor KI-automatisierten Angriffen."
categories: ["hack"]
localization_review_sha256: "b9195e8c4fab2d08449c1497701bd0893b872d9cdc93a317e9967de872705645"
lastmod: "2026-12-22T08:00:00Z"
---

*Das Titelbild dient der Illustration.*

**Werkzeuge, die zur Erkennung von Sicherheitslücken in Informationssystemen entwickelt wurden, werden zunehmend missbraucht. Ein besonders interessantes Beispiel ist ARTEX, eine Open-Source-Plattform, die künstliche Intelligenz zur Automatisierung von Sicherheitstests einsetzt. Ihre Bedeutung liegt nicht darin, eine völlig neue Art von Cyberangriff erfunden zu haben, sondern in der Verbindung bestehender Sicherheitswerkzeuge und KI-Agenten zu einem System, das eine Reihe zusammenhängender Aufgaben mit weniger menschlichem Arbeitsaufwand ausführen kann.**

Das amerikanische Federal Bureau of Investigation (FBI) veröffentlichte am 13. November 2026 die Sicherheitswarnung FLASH-20261113-001 zum Einsatz von ARTEX bei weltweiten Cyberangriffen. Nach Angaben des FBI nutzen verschiedene mit Cyberbedrohungen in Verbindung stehende Gruppen und Einzelpersonen die Plattform mindestens seit August 2026.

Vor dem Hintergrund neuer Warnungen amerikanischer Banken vor der zunehmenden Gefahr KI-gestützter Angriffe zeigt ARTEX, wie sich das Sicherheitsumfeld verändert. Microsoft und Google veröffentlichten zusätzliche Analysen, die ein besseres Verständnis der Technologie und ihres Missbrauchs ermöglichen.

## Was genau ist ARTEX?

ARTEX ist kein eigenständiges großes Sprachmodell wie ChatGPT, Claude oder Gemini. Es handelt sich um eine Multiagentenplattform, die große Sprachmodelle mit anderen Sicherheitswerkzeugen verbindet und Teile des Ablaufs von Penetrationstests automatisiert.

Ein Penetrationstest ist eine autorisierte Prüfung der Widerstandsfähigkeit eines Informationssystems gegen Angriffe. Fachleute versuchen dabei, Sicherheitsmängel zu erkennen, deren Auswirkungen zu bewerten und Korrekturen zu empfehlen. In rechtlicher und geschäftlicher Hinsicht sind die vorab vereinbarten Berechtigungen und die Grenzen der Prüfung entscheidend.

Dieselben Werkzeuge können missbraucht werden, um Systeme ohne Zustimmung ihrer Eigentümer zu untersuchen. Das Problem liegt dabei nicht nur in den Fähigkeiten eines einzelnen KI-Modells, sondern in der Verknüpfung automatisierter Aktivitäten, die Planung, Aufgabenverteilung, Datenanalyse und Aufbereitung der Ergebnisse umfassen.

## Programmiersprache, Weboberfläche und Datenbank: Woraus besteht ARTEX?

Technischen Analysen zufolge umfasst ARTEX eine in Go geschriebene serverseitige Komponente, eine mit Next.js entwickelte Weboberfläche und die relationale Datenbank PostgreSQL. Die drei Komponenten haben unterschiedliche Aufgaben.

Go ist eine Programmiersprache, die zur Entwicklung effizienter Netzwerk- und Serversysteme konzipiert wurde. Sie eignet sich gut für die Verarbeitung mehrerer gleichzeitiger Aufgaben. In einem Multiagentensystem ist eine solche Serverschicht wichtig, um Anfragen, Prozesse, externe Werkzeuge und den Austausch von Ergebnissen zu koordinieren.

Next.js ist keine eigenständige Programmiersprache, sondern ein Entwicklungsframework aus dem JavaScript/TypeScript-Ökosystem mit Bezug zu React. Es ermöglicht die Erstellung von Webanwendungen, auf die Nutzer über einen Browser zugreifen. PostgreSQL ist eine Datenbank, also ein System zum Speichern und Verarbeiten strukturierter Daten.

Eine Multiagentenarchitektur bedeutet, dass verschiedene Agenten bei der Bearbeitung derselben Aufgabe unterschiedliche Rollen übernehmen können. Ein Agent kann einen Plan strukturieren, ein weiterer verfügbare Informationen analysieren und ein dritter Ergebnisse prüfen, während das System sie in einem gemeinsamen Arbeitsablauf koordiniert.

Die Verwendung von Go, Next.js, PostgreSQL oder mehreren Agenten ist für sich genommen keine Sicherheitsbedrohung. Es handelt sich um verbreitete Technologien, die in zahlreichen legitimen Geschäftsanwendungen eingesetzt werden. Das Risiko hängt davon ab, welche Berechtigungen dem Gesamtsystem zur Verfügung stehen und wofür es eingesetzt wird.

{{< support1 >}}

## Kann ARTEX auf einem iPhone laufen?

Ein Teil der öffentlichen Diskussion über ARTEX konzentrierte sich darauf, dass sich seine Weboberfläche von einem Mobiltelefon aus bedienen lässt. Der Zugriff auf eine Benutzeroberfläche per Smartphone ist jedoch nicht dasselbe wie die Durchführung aufwendiger Analysen auf dem Telefon selbst.

Üblicherweise zeigt eine Webanwendung auf einem Mobiltelefon die Oberfläche an, während Aufgaben, Datenverarbeitung und Kommunikation mit KI-Modellen auf einem entfernten Server oder in einer angebundenen Infrastruktur stattfinden. Das Mobiltelefon dient in diesem Fall als Bedienoberfläche.

Das ist mit Online-Banking oder einer Anwendung zur Verwaltung einer Website vergleichbar: Der Bildschirm eines Smartphones bedeutet nicht, dass sich das Bankensystem oder der Webserver im Telefon befindet.

ARTEX sollte daher nicht als spezielle „iPhone-App“ dargestellt werden, die aus sich heraus beliebige Systeme kompromittieren kann. Das wäre eine falsche Erklärung der Architektur, ebenso wie die Behauptung, dass der Start eines bestimmten KI-Werkzeugs seinem Nutzer automatisch sämtliche Fähigkeiten eines erfahrenen Sicherheitsexperten verleiht.

## Open Source und die Entwicklung mehrerer Versionen

Analysen von Microsoft und Google zufolge wurde ARTEX im Juli 2026 als Projekt öffentlich zugänglich, das mit dem Pseudonym Autumn-27 verbunden ist. Das ursprüngliche Repository wurde im Oktober 2026 entfernt. Open-Source-Code lässt sich jedoch kopieren, in neue Repositorys abzweigen und unabhängig vom ursprünglichen Autor anpassen.

Die Forscher beobachteten auch verwandte Versionen, darunter ARTEX Pro. Microsoft berichtet, das Unternehmen ThreatBook habe im November öffentlich behauptet, Eigentümer des Projekts zu sein, und begonnen, kommerziellen Zugang zu dieser Version anzubieten. Ein Eigentumsanspruch ist von der unabhängig festgestellten Identität des ursprünglichen Autors zu unterscheiden. Die Sicherheitsberichte nennen mehr als 1.600 öffentlich erreichbare Konsolen im beobachteten Zeitraum Anfang November. Das ist die Zahl der beobachteten zugänglichen Bedienoberflächen, nicht die bestätigte Zahl von Opfern, nicht die Zahl erfolgreicher Angriffe und auch nicht zwingend die Zahl unterschiedlicher Personen, die das Werkzeug nutzen.

Ein Pseudonym oder die Herkunft eines Autors beweist nicht, dass eine Regierung das Projekt kontrolliert. Microsofts Analyse der Nutzung des Werkzeugs durch einen bestimmten staatsnahen Bedrohungsakteur bedeutet nicht, dass alle Installationen und Nutzer von ARTEX mit diesem Akteur in Verbindung stehen.

## Von Finanzinstituten bis zu staatlichen Systemen

Das FBI beschrieb den Einsatz von ARTEX bei Angriffen auf Organisationen aus Finanzdienstleistungen, öffentlicher Verwaltung, Verteidigungsindustrie, Technologie und Halbleiterproduktion, Energie, Gesundheitswesen, Fertigung, Telekommunikation und juristischen Dienstleistungen. Diese Vielfalt verdeutlicht, dass sich das Risiko nicht auf Technologieunternehmen beschränkt.

In einem dokumentierten Fall führten Angriffe auf südkoreanische Finanzinstitute zum Diebstahl personenbezogener Daten von rund 67.000 Menschen. Ein anderer Fall betraf Kunden von ConnectWise Cloud Backup. Microsoft meldete am 21. Oktober, dass nach einem unbefugten Zugriff auf die Anwendungsinfrastruktur Anmeldeversuche in mehr als 2.250 Microsoft-365-Kundenumgebungen erfasst wurden. In einigen Umgebungen wurden auch erfolgreiche unbefugte Anmeldungen registriert. Das FBI beschrieb in seiner späteren Zusammenfassung die große Reichweite der Kompromittierung des Dienstleisters, während Microsoft genauer zwischen Anmeldeversuchen und nachgewiesenem Zugriff auf einzelne Umgebungen unterschied.

In einem gesondert beobachteten Teil derselben umfassenderen Kampagne erfasste Microsoft vom 10. bis 14. Oktober mehr als 151.000 fehlgeschlagene Anmeldungen, die auf 327 Konten in acht Organisationen gerichtet waren. In diesem beobachteten Teil wurde keine erfolgreiche Authentifizierung festgestellt. Diese Zahlen sind nicht mit der Anzahl der Umgebungen zu verwechseln, die vom späteren ConnectWise-Vorfall erfasst wurden. Weder 151.000 Ereignisse noch mehr als 2.250 angegriffene Umgebungen entsprechen einer Zahl unabhängig bestätigter Opfer.

ConnectWise bestätigte in einer eigenen Mitteilung den Vorfall im Zusammenhang mit Cloud Backup sowie die anschließende Wiederherstellung des Dienstes. Für die Kunden des Anbieters ist wichtig, dass die erneute Verfügbarkeit der Dienstleistung nicht automatisch bedeutet, dass jede einzelne Umgebung sicher ist. Eine entsprechende eigenständige Prüfung des eigenen Systems ist erforderlich. Auch die Erwähnung von ARTEX in einem Angriffsbericht bedeutet nicht, dass jede Handlung während des Vorfalls ausschließlich mit diesem Werkzeug durchgeführt wurde.

## KI-Agenten haben Daten nicht nur gelesen, sondern verändert

Google Threat Intelligence beschreibt in einer forensischen Analyse vom 30. Oktober 2026 auch einen Fall, in dem das Werkzeug über bestehende Funktionen einer Geschäftsanwendung agierte. Ein Mitarbeiterdatensatz in einer älteren Datenbank wurde verändert; auch Änderungen weiterer Datensätze wurden registriert. Im selben Bericht schildert Google den Missbrauch des in die Anwendung integrierten Benachrichtigungssystems, das dazu genutzt wurde, Testnachrichten an die E-Mail-Adressen von mehr als 1.300 internen Nutzern zu senden.

Das beweist weder, dass die Identität aller dieser Personen verändert wurde, noch dass alle Nachrichten gelesen oder 1.300 Konten kompromittiert wurden. Google nannte weder den Mitarbeiter, dessen Datensatz geändert wurde, noch die konkreten Felder seines Datensatzes öffentlich. Das Beispiel ist dennoch wichtig, weil ein Cybervorfall neben der Vertraulichkeit auch die Integrität der Daten gefährden kann: Ein fehlerhafter Datensatz kann im System verbleiben, selbst nachdem der Zugriff des Angreifers unterbunden wurde.

Für Organisationen, die personenbezogene, Gesundheits-, Bildungs- oder Finanzdaten verarbeiten, bedeutet dies, dass sie neben Zugriffskontrollen und Schutz vor Diebstahl auch eine Änderungsprotokollierung, die Möglichkeit zum Vergleich historischer und aktueller Zustände sowie ein überprüfbares Verfahren zur Datenwiederherstellung benötigen.

## Ist ARTEX tatsächlich etwas völlig Neues?

Sicherheitswerkzeuge mit doppeltem Verwendungszweck gibt es seit Jahrzehnten. Frameworks für Penetrationstests, Werkzeuge zur Analyse von Zugangsdaten und Plattformen zur Simulation von Angreiferverhalten wurden für legitime Sicherheitszwecke entwickelt. Einige davon kamen jedoch auch bei kriminellen Aktivitäten zum Einsatz.

Zu den bereits länger bekannten Werkzeugen mit doppeltem Verwendungszweck gehören Metasploit für autorisierte Sicherheitstests, Cobalt Strike zur Angriffssimulation und Mimikatz, das in der Sicherheitsforschung bei der Analyse von Zugangsdaten eingesetzt wird. Ihre Geschichte zeigt, dass weder Open Source noch kommerzielle Software oder die Anzahl verfügbarer Funktionen für sich genommen die Legitimität ihrer Nutzung bestimmen.

Microsofts Analyse von ARTEX ist besonders wichtig, weil sie die Bedrohung nicht auf die Entstehung einer völlig neuen Angriffstechnik reduziert. Die Veränderung liegt in der Automatisierung und Koordination bestehender Verfahren. KI kann die Auswertung von Ergebnissen und die Auswahl der nächsten Aufgabe erleichtern sowie die Wiederholung von Abläufen auf einer größeren Anzahl von Systemen ermöglichen.

Angreifer können weiterhin geeignete Infrastruktur, eine erreichbare verwundbare Umgebung, Zugangsdaten oder andere Voraussetzungen benötigen. Das Werkzeug ist kein Universalschlüssel, der automatisch geschützte Systeme öffnet.

Für Verteidiger ist die Unterscheidung zwischen den Fähigkeiten eines Werkzeugs und dem tatsächlichen Erfolg von Angriffen von Nutzen. Kennzahlen zum Erfolg bei Sicherheitstests hängen von den Bedingungen, dem Umfang und der Art des Ziels ab. Eine Werbeaussage oder ein Plattformvergleich anhand eines einzelnen Benchmarks beweist nicht, dass ein Werkzeug jede beliebige Organisation erfolgreich angreifen kann.

## Warum ist die Automatisierung von Angriffen besonders gefährlich?

Komplexe Cybervorfälle können traditionell viel Zeit, technisches Wissen und Koordination erfordern. KI-Plattformen können Teile dieser Aktivitäten automatisieren und so den menschlichen Arbeitsaufwand für bestimmte Prozesse verringern.

Sicherheitsexperten können sich daher nicht nur mit komplexeren Bedrohungen, sondern auch mit einer höheren Zahl von Angriffsversuchen konfrontiert sehen. Ein Angreifer muss nicht zwangsläufig technisch versierter werden, um eine größere operative Wirkung zu erzielen, wenn Software einen Teil der sich wiederholenden Arbeit übernimmt.

Das ist besonders für Organisationen mit kleinen IT-Teams und begrenzten Sicherheitsbudgets relevant. Sie können mehr Systeme betreiben, als sie regelmäßig manuell kontrollieren können. Schwache und wiederverwendete Passwörter, ungeschützte Schlüssel für Anwendungszugriffe, veraltete Software, übermäßige Administratorrechte und unzureichend kontrollierte externe Anbieter begünstigen Angreifer.

ARTEX erfindet nicht all diese Schwachstellen. Die Automatisierung kann jedoch die Geschwindigkeit erhöhen, mit der bestehende Schwachstellen entdeckt werden. Schon das ist eine ausreichend schwerwiegende Veränderung.

## Wie können sich Organisationen schützen?

Der Schutz erfordert eine Kombination technischer und organisatorischer Maßnahmen: die regelmäßige Installation von Sicherheitsupdates, Multi-Faktor-Authentifizierung, die Begrenzung administrativer Berechtigungen, die Überwachung ungewöhnlicher Aktivitäten, die Segmentierung von Informationssystemen, die Prüfung externer Dienstleister, Datensicherungen und Wiederherstellungspläne.

Dabei sollte das Verhalten von Systemen überwacht werden, nicht nur erkennbare Namen bestimmter Angriffswerkzeuge. Tritt plötzlich eine ungewöhnlich große Zahl von Anmeldungen, Datenzugriffsanfragen oder Versuchen zur Änderung von Sicherheitseinstellungen auf, sollte die Überwachung entsprechend warnen, unabhängig davon, ob ein Angreifer ARTEX, ein anderes Werkzeug oder eigene Software verwendet.

Organisationen sollten auch die Berechtigungen ihrer eigenen KI-Agenten überprüfen. Ein Agent zum Verfassen von Texten benötigt keinen uneingeschränkten Zugriff auf die Produktivdatenbank. Ein Agent zur Softwareentwicklung muss nicht das Recht haben, diese eigenständig in der Produktionsumgebung zu veröffentlichen. Ein KI-System sollte sich nicht selbst zusätzliche Berechtigungen erteilen, die Ausführung beliebig fortsetzen oder eigene Überwachungsmechanismen deaktivieren können.

{{< support2 >}}

## Unsere Analyse (Metaadvisor)

Der Fall ARTEX bestätigt, dass Bedrohungen nicht ausschließlich von KI-Modellen ausgehen müssen, die gezielt für böswillige Zwecke entwickelt wurden. Legitime Werkzeuge, die zur Verbesserung der Sicherheit geschaffen wurden, können Teil einer Angriffsinfrastruktur werden.

Für Regulierungsbehörden und Technologieunternehmen ergibt sich daraus ein schwieriges Problem. Beschränkungen bei der Entwicklung von Penetrationstestwerkzeugen könnten die Arbeit der Fachleute erschweren, die Informationssysteme verteidigen. Unkontrollierter Missbrauch erhöht dagegen die Risiken für zahlreiche Nutzer. Zugleich können Schutzmechanismen einzelner KI-Modelle unzureichend sein, wenn mehrere Modelle, Agenten und externe Werkzeuge zu einem autonomeren System verbunden werden.

Es ist wichtig, nicht den Eindruck zu erwecken, grundlegende Sicherheitsmängel seien durch das Aufkommen von KI-Agenten weniger bedeutend geworden. Im Gegenteil: Je schneller sich Systeme automatisiert untersuchen lassen, desto wichtiger ist es, unnötige Berechtigungen, Konfigurationsschwächen und verwundbare Software zu beseitigen, bevor sie jemand entdeckt.

**Die Sicherheit von KI-Agenten wird ebenso wichtig wie die Sicherheit der KI-Modelle selbst.** Die gefährlichste Kombination ist nicht unbedingt das fortschrittlichste Modell, sondern ein sehr leistungsfähiges automatisiertes System, das auf schlecht gesicherte Infrastruktur trifft und unbefugt handeln kann.

**Folgen Sie Metaadvisor.eu für unabhängige Nachrichten und Analysen zu künstlicher Intelligenz, Cybersicherheit und Technologieunternehmen.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Erweiterte und korrigierte Fassung des ursprünglichen Artikels vom 19. Dezember 2026. Die Zahl 1.600 bezieht sich auf beobachtete öffentlich zugängliche Konsolen, die Zahl von mehr als 2.250 auf Umgebungen im Zusammenhang mit Anmeldeversuchen, nicht auf eine bestätigte Anzahl kompromittierter Organisationen. Die technische Analyse beweist weder eine Verarbeitung auf dem iPhone noch, dass ARTEX ein eigenständiges KI-Modell ist. Die Angabe zur Änderung eines Mitarbeiterdatensatzes beruht auf Googles forensischer Analyse vom 30. Oktober; die Identität der Person und die Inhalte der veränderten Felder wurden nicht genannt.

<!-- Urednički izvori (ne prikazuju se u tekstu):
- Primarni: [FBI – FLASH-20261113-001, 13.11.2026.](https://www.ic3.gov/CSA/2026/261113.pdf)
- Primarni: [Microsoft Security – What defenders need to know about ARTEX, 25.11.2026.](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/)
- Primarni: [Google Threat Intelligence – ARTEX and friends enter agentic offensive frameworks](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks)
- Izvorni članak MetaAdvisora (19.12.2026.), zadržati njegov postojeći URL, datum objave i translationKey: https://metaadvisor.eu/news/artex-ai-security-testing-global-cyberattacks/
- Primarni: Microsoft, analiza incidenta ConnectWise (21.10.2026.): https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/
- Primarni: ConnectWise Trust Center, obavijesti o Cloud Backupu: https://www.connectwise.com/company/trust/advisories
- Dodatni stručni izvor: SANS, 15.12.2026.: https://www.sans.org/blog/understanding-connectwise-incident
- CISA – povijesni kontekst alata dvojne namjene: https://www.cisa.gov/sites/default/files/publications/AA20-258A-Chinese_Ministry_of_State_Security-Affiliated_Cyber_Threat_Actor_Activity_S508C.pdf
-->
