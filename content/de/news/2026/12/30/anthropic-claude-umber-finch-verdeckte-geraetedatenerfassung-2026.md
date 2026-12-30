---
title: "Anthropic bestätigt verdeckte Datenerfassung auf Computern und Mobiltelefonen von Claude-Nutzern"
slug: "anthropic-claude-umber-finch-verdeckte-geraetedatenerfassung-2026"
date: "2026-12-30T20:15:00Z"
category: "technology"
translationKey: "anthropic-claude-umber-finch-hidden-device-scan-2026"
editorial_source: "Anthropic; The Verge; BleepingComputer; Notebookcheck; Axios; EDPB; EU"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/Anthropic-Claude-Hidden-Device-Scan.jpg"
featured_image: "/images/Anthropic-Claude-Hidden-Device-Scan.jpg"
image: "/images/Anthropic-Claude-Hidden-Device-Scan.jpg"
thumbnail: "/images/Anthropic-Claude-Hidden-Device-Scan.jpg"
image_alt: "Anthropic bestätigt verdeckte Datenerfassung auf Computern und Mobiltelefonen von Claude-Nutzern"
image_credit: "Metaadvisor.eu"
tags: ["Anthropic", "Claude", "Umber Finch", "GDPR", "Privacy", "Device Fingerprinting", "AI"]
description: "Anthropic bestätigte einen Test zur Erfassung von Gerätedaten. Der Fall wirft Fragen zum Datenschutz, zur DSGVO und zur Gleichbehandlung kleiner Unternehmen und Technologiekonzerne auf."
summary: "Anthropic bestätigte einen Test zur Erfassung von Gerätedaten. Der Fall wirft Fragen zum Datenschutz, zur DSGVO und zur Gleichbehandlung kleiner Unternehmen und Technologiekonzerne auf."
categories: ["technology"]
localization_review_sha256: "7add95c2b37ca902e6c2c933cb815e66a1b08d6bf191fd1edde85bbb1ce7f706"
---

*Das Titelbild dient der Illustration.*

**Das US-Unternehmen Anthropic hat bestätigt, dass es innerhalb seiner Claude-Anwendung einen zuvor nicht öffentlich erläuterten Test zur Erfassung von Informationen über die Geräte seiner Nutzer durchgeführt hat. Der Test umfasste Computerkennungen, Hardwareinformationen, Virenschutz, Festplattenverschlüsselung und VPN-Nutzung. Anschließend bestätigte das Unternehmen, dass auch seine mobilen Anwendungen für iOS und Android ähnlichen Programmcode enthielten.**

Der Vorfall hat zahlreiche Diskussionen über Datenschutz, Sicherheit und die Grenzen des Zugriffs ausgelöst, den Anbieter künstlicher Intelligenz auf die Geräte ihrer Nutzer haben.

## Das versteckte Modul Umber Finch

Die Kontroverse begann, als ein unabhängiger Entwickler eine Komponente namens Umber Finch in Claude Desktop entdeckte. Bei einem Test auf einem Windows-Computer wurden 153 Systemabfragen und ein Bericht mit 136 Datenfeldern festgestellt. Dabei handelt es sich um Ergebnisse eines unabhängigen technischen Tests, nicht um eine Bestätigung, dass alle 136 Datenfelder von jedem Computer, auf dem Claude installiert war, erfasst und übertragen wurden.

Anthropic bestätigte anschließend, dass der Test dazu dienen sollte, den Missbrauch von Benutzerkonten zu erkennen, darunter die massenhafte Erstellung gefälschter Konten und der Weiterverkauf von Zugängen an Nutzer, deren Nutzung des Dienstes eingeschränkt ist. Das Unternehmen räumte jedoch ein, dass der implementierte Programmcode umfangreichere Möglichkeiten zum Datenzugriff bot, als für das Ziel des Tests erforderlich waren.

## Welche Daten hat Anthropic erfasst?

Nach der offiziellen Erklärung des Unternehmens unterschied sich der Umfang der erfassten Daten je nach Gerät.

| Datenart | Erfassung bestätigt |
|---|---|
| Computerkennungen | Ja |
| Hardware-Seriennummern | Ja |
| Öffentliche kryptografische Schlüssel des TPM-Sicherheitschips | Ja |
| Prozessor, Arbeitsspeicher und Grafikkarte | Ja |
| Festplattenmodell | Ja |
| Version des Betriebssystems | Ja |
| Status des Virenschutzes | Ja |
| Status der Festplattenverschlüsselung | Ja |
| Nutzung von VPN oder Proxy | Ja |
| Land, Sprache und Zeitzone | Ja |
| Fernzugriff auf den Computer | Ja |
| Verwaltung des Geräts durch Arbeitgeber oder Bildungseinrichtung | Ja |
| Vorhandensein bestimmter Softwarewerkzeuge | Ja |

Anthropic erklärt, dass die Kennungen vor der Übertragung überwiegend kryptografisch verarbeitet wurden. Eine solche Verarbeitung bedeutet jedoch nicht automatisch, dass sich die Daten keinem bestimmten Gerät oder Benutzerkonto mehr zuordnen lassen.

**Das Unternehmen erklärt, dass während des Tests weder Gespräche mit Claude noch Dokumente der Nutzer oder von ihnen eingegebene Texte gelesen wurden. Nach eigenen Angaben ermöglichte der Test auch keine Steuerung ihrer Computer.**

## Auch zahlende Abonnenten waren betroffen

Der Test auf Computern lief vom 15. bis zum 27. Dezember 2026 und betraf weniger als zehn Prozent der Konten, die Claude Desktop in den erfassten Tarifen nutzten.

| Tarif oder Dienst | Vom Test erfasst |
|---|---|
| Claude Free | Ja |
| Claude Pro | Ja |
| Claude Max | Ja |
| Claude Ultra | Ja |
| Claude Team | Nein |
| Claude Enterprise | Nein |
| Claude API | Nein |
| Claude Code im Terminal | Nein |

Laut Anthropic konnten auch Nutzer privater Konten betroffen sein, wenn sie Claude auf einem Arbeitscomputer verwendeten. Das ist besonders wichtig für Beschäftigte, die auf Computern ihrer Arbeitgeber private KI-Abonnements nutzen.

{{< support1 >}}

## Daten wurden auch über mobile Anwendungen erfasst

Nachdem Informationen über die Desktop-Anwendung öffentlich geworden waren, bestätigte Anthropic, dass auch die Anwendungen für iPhone und Android ähnlichen Programmcode enthielten. Das Unternehmen hat bisher weder die Anzahl der betroffenen mobilen Nutzer noch den Zeitraum des Tests oder die genaue Liste der von Mobiltelefonen erfassten Daten veröffentlicht.

Anthropic erklärt, dass der Test auf allen Plattformen beendet wurde, die gesammelten Daten gelöscht werden, außer in begrenzten Fällen gesetzlicher Aufbewahrungspflichten, und der verbliebene inaktive Programmcode durch Updates der mobilen Anwendungen entfernt werden soll.

## Was ist ein digitaler Gerätefingerabdruck?

Device Fingerprinting, also die Erstellung eines digitalen Gerätefingerabdrucks, bezeichnet die Kombination verschiedener technischer Daten zur Wiedererkennung eines bestimmten Computers, Mobiltelefons oder einer Nutzerumgebung. Diese Technologie kann legitimen Zwecken dienen, etwa der Verhinderung von Betrug, Kontodiebstahl und automatisiertem Missbrauch. Sie kann jedoch auch zur Verfolgung von Nutzern, zur Verknüpfung ihrer Aktivitäten oder zur Erstellung detaillierterer Profile eingesetzt werden.

Problematisch wird es, wenn Nutzer nicht ausreichend über den Umfang der Datenerfassung, deren Zweck, die Speicherdauer und mögliche weitere Verarbeitung informiert werden.

## Eine installierte KI-Anwendung ist nicht dasselbe wie die Nutzung von KI im Browser

Eine installierte Anwendung kann über weiterreichende Zugriffsmöglichkeiten auf lokale Geräteressourcen verfügen als eine gewöhnliche Website im Browser. Abhängig vom Betriebssystem, der technischen Umsetzung und den erteilten Berechtigungen kann eine Anwendung auf Dateien, Systeminformationen, Netzwerkeinstellungen und weitere Ressourcen zugreifen.

Die Nutzung von KI im Browser garantiert keine vollständige Privatsphäre, doch Browser beschränken in der Regel den direkten Zugriff auf interne Ressourcen des Computers. Dieser Unterschied wird mit der Entwicklung von KI-Agenten, die selbstständig Dokumente bearbeiten, Programmcode ausführen, auf Dateisysteme zugreifen und andere Anwendungen verwalten können, immer wichtiger.

## Was besagt die DSGVO?

**Die Datenschutz-Grundverordnung verlangt eine rechtmäßige, faire und transparente Verarbeitung personenbezogener Daten sowie die Beschränkung der Erhebung auf die für einen bestimmten Zweck erforderlichen Daten.** Betrugsprävention kann ein berechtigtes Interesse eines Unternehmens darstellen, begründet aber nicht automatisch ein Recht auf unbegrenzte Datenerfassung. Die Erforderlichkeit und Verhältnismäßigkeit des Verfahrens sowie die Rechte der Nutzer müssen berücksichtigt werden. In seinen endgültigen Leitlinien von 2024 behandelt der Europäische Datenschutzausschuss die Anwendung der Regeln zur elektronischen Privatsphäre auf den Zugriff auf Daten in Endgeräten, auch bei Technologien außerhalb von Cookies.

Allein die Tatsache, dass Anthropic weiterreichende Möglichkeiten des Programmcodes eingeräumt hat, ist kein abschließender Beweis für einen Verstoß gegen die DSGVO. Sie wirft jedoch Fragen auf, die weitere Erklärungen des Unternehmens und eine Bewertung durch die zuständigen Behörden erfordern könnten.

## Gelten für kleine Unternehmen und Technologiekonzerne dieselben Regeln?

Während kleine Internetportale, Geschäfte und Unternehmer selbst bei grundlegenden Werkzeugen zur Analyse von Websitebesuchen die Einwilligungen der Nutzer sorgfältig verwalten müssen, verfügen große Technologieunternehmen über Möglichkeiten, wesentlich detailliertere Daten direkt von den Geräten ihrer Nutzer zu erfassen.

Der Fall Anthropic wirft die Frage nach der Verhältnismäßigkeit der regulatorischen Aufsicht und der Gleichbehandlung aller Beteiligten der digitalen Wirtschaft auf, unabhängig von ihrer Größe, ihrem Marktwert und ihrer technologischen Macht. Datenschutz darf nicht vor allem für kleine Unternehmen zu einer administrativen und finanziellen Belastung werden, während die Praktiken großer Unternehmen erst überprüft werden, nachdem unabhängige Forscher sie aufgedeckt haben.

**Die DSGVO muss für ein kleines Internetportal mit einigen Hundert Besuchern ebenso gelten wie für einen globalen Technologiekonzern mit Millionen von Nutzern.**

## Kann Anthropic mit einer Geldbuße belegt werden?

Stellen die zuständigen Behörden einen Verstoß gegen die DSGVO fest, sind für bestimmte Verstöße Höchstgeldbußen von 20 Millionen Euro oder vier Prozent des gesamten weltweiten Jahresumsatzes vorgesehen, je nachdem, welcher Betrag höher ist. Eine Entschuldigung, die Beendigung des Tests und die Löschung der Daten machen einen möglichen früheren Verstoß nicht automatisch ungeschehen. Bis zum 30. Dezember 2026 haben wir keine öffentliche Bestätigung gefunden, dass eine europäische Aufsichtsbehörde speziell zu diesem Test eine formelle Untersuchung eingeleitet hat.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

In den sozialen Netzwerken wurde dazu aufgerufen, Claude zu löschen und seine Anwendungen nicht mehr zu nutzen. Andere vertreten zugleich die Ansicht, dass der Verzicht auf künstliche Intelligenz aus Angst vor Datenerfassung die Wettbewerbsfähigkeit von Einzelpersonen und Unternehmen beeinträchtigen könnte. Wir halten diese Gegenüberstellung für falsch.

* Technologischer Fortschritt sollte keinen Verzicht auf Privatsphäre verlangen.
* Die Bezahlung eines KI-Abonnements sollte keinen unbegrenzten Zugriff auf das Gerät des Nutzers bedeuten.
* Betrugsprävention muss im Verhältnis zum tatsächlichen Sicherheitsbedarf stehen.
* Nutzer sollten wissen, auf welche Daten installierte KI-Anwendungen zugreifen können.
* Arbeitsgeräten und vertraulichen Informationen muss besondere Aufmerksamkeit gelten.

Besorgniserregend ist insbesondere, dass das Modul erst nach seiner Entdeckung durch einen unabhängigen Entwickler Gegenstand einer öffentlichen Diskussion wurde und nicht, nachdem Nutzer vorab klar über den Test informiert worden waren. Was wäre geschehen, wenn ihn niemand entdeckt hätte?

**Wir müssen uns nicht zwischen künstlicher Intelligenz und dem Recht auf Privatsphäre entscheiden. Wir haben das Recht, beides zu verlangen.**

**Folgen Sie Metaadvisor.eu für weitere unabhängige Nachrichten und Analysen zu künstlicher Intelligenz, Technologie, Wirtschaft und Finanzmärkten.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Dieser Inhalt dient ausschließlich Informationszwecken und stellt keine Finanz-, Anlage- oder Rechtsberatung dar.
