---
title: "Microsoft und Ivanti: Gestohlene Zugangsschlüssel gefährden Unternehmens-Clouds"
slug: "microsoft-ivanti-gestohlene-zugangsschluessel-unternehmens-clouds"
date: "2026-12-25T18:00:00Z"
category: "hack"
translationKey: "microsoft-ivanti-cloud-security-breach"
editorial_source: "Microsoft Security Blog, 22.12.2026 (https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/); Ivanti – security advisory (https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US); Ireland NCSC (https://www.ncsc.gov.ie/pdfs/Invanti_ITSM_Security_incident.pdf); Obsidian Security (https://www.obsidiansecurity.com/incident-watch/ivanti-integration-suspicious-client-secret-sign-ins-in-multiple-customer-tenants); TechTarget, 22.12.2026 (https://www.techtarget.com/news/ivanti-cloud-itsm-outage-continues-following-security-incident/886593/)"
source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/"
author: "Metaadvisor.eu"
image_url: "/images/hack/Microsoft-Ivanti-Cloud-Security-Breach-2028.jpg"
featured_image: "/images/hack/Microsoft-Ivanti-Cloud-Security-Breach-2028.jpg"
image: "/images/hack/Microsoft-Ivanti-Cloud-Security-Breach-2028.jpg"
thumbnail: "/images/hack/Microsoft-Ivanti-Cloud-Security-Breach-2028.jpg"
image_alt: "Microsoft und Ivanti: Gestohlene Zugangsschlüssel gefährden Unternehmens-Clouds"
image_credit: "Metaadvisor.eu"
tags: ["Microsoft", "Ivanti", "Cloud", "Cybersecurity", "Microsoft Entra ID", "Microsoft 365", "Storm-3429"]
description: "Microsoft bestätigt unbefugte Zugriffe über Ivanti auf Unternehmens-Clouds. Einige von Angreifern erstellte Schlüssel sollten erst im Dezember 2028 ablaufen."
summary: "Microsoft bestätigt unbefugte Zugriffe über Ivanti auf Unternehmens-Clouds. Einige von Angreifern erstellte Schlüssel sollten erst im Dezember 2028 ablaufen."
categories: ["hack"]
localization_review_sha256: "d9d7fa8f16f8f91885efa560fd7ac4d67fbb00a981a5939662dd97ae25f0e709"
---

*Das Titelbild dient der Illustration.*

**Microsoft hat bestätigt, dass Angreifer mit Zugangsdaten, die bei einem Cyberangriff auf Ivanti gestohlen wurden, auf Microsoft-Cloud-Umgebungen von Geschäftskunden zugriffen. In einzelnen kompromittierten Systemen erstellten die Angreifer sogar eigene Zugangsschlüssel und eröffneten damit zusätzliche Möglichkeiten für unbefugte Zugriffe unabhängig von den ursprünglich gestohlenen Zugangsdaten.**

Der Vorfall verdeutlicht, wie stark die Sicherheit eines Unternehmens von externen digitalen Dienstleistern abhängt, denen es Zugriff auf seine geschäftliche Infrastruktur gewährt hat.

## Was ist passiert?

Ivanti ist ein US-amerikanisches Technologieunternehmen, das Software für die Verwaltung von Informationssystemen, Geräten, Benutzerkonten und betrieblichen IT-Dienstleistungen entwickelt. Erste verdächtige Aktivitäten wurden am 17. Dezember 2026 in einer seiner Cloud-Umgebungen festgestellt. Nachdem auch in weiteren Umgebungen entsprechende Aktivitäten beobachtet worden waren, setzte Ivanti am 21. Dezember den Betrieb seiner cloudbasierten IT-Service-Management-Plattform (ITSM) vorsorglich aus.

Nach verfügbaren Informationen griffen die Angreifer auf eine Datenbank zu, in der von Geschäftskunden zur Verbindung mit anderen Systemen hinterlegte Zugangsdaten gespeichert waren. Ivanti berichtete, dass gestohlene Zugangsdaten gegen eine begrenzte Anzahl von Kundenumgebungen eingesetzt worden seien. Irlands Nationales Zentrum für Cybersicherheit veröffentlichte eine gesonderte Warnung.

## Chronologie des Vorfalls

| Datum | Ereignis |
|---|---|
| 17.12.2026 | Ivanti entdeckt erste verdächtige Aktivitäten |
| 18.12.2026 | Microsoft verzeichnet den ersten bestätigten erfolgreichen unbefugten Zugriff im Zusammenhang mit der Kampagne |
| 20.12.2026 | Verdächtige Aktivitäten werden in weiteren Umgebungen festgestellt |
| 21.12.2026 | Ivanti setzt die Cloud-ITSM-Dienste aus |
| 22.12.2026 | Microsoft veröffentlicht eine technische Analyse |
| 23.12.2026 | Weitere Einzelheiten und Warnungen für Kunden werden veröffentlicht |

Microsoft verfolgt die Angreifer unter der Bezeichnung **Storm-3429**.

## Wie griffen die Angreifer auf Microsoft-Umgebungen zu?

Geschäftskunden verbinden häufig verschiedene Anwendungen mit Microsoft 365, um alltägliche Abläufe zu automatisieren. Beispielsweise kann eine Nachricht an den technischen Support eines Unternehmens automatisch in ein Support-Ticket innerhalb der Ivanti-Anwendung umgewandelt werden. Damit diese Automatisierung funktioniert, benötigt die Anwendung entsprechende Berechtigungen und eigene Zugangsdaten.

Genau solche Zugangsdaten, sogenannte *Client Secrets*, wurden in diesem Fall kompromittiert. Anders als bei einer gewöhnlichen Benutzeranmeldung kann sich eine Anwendung ohne Anwesenheit eines Mitarbeiters authentifizieren. Die Mehrfaktor-Authentifizierung, die Mitarbeiter bei der Anmeldung verwenden, gilt für diese Zugriffsart nicht zwangsläufig.

## Angreifer erstellten eigene Schlüssel – einige sollten erst im Dezember 2028 ablaufen

Microsoft stellte fest, dass Angreifer in mehreren kompromittierten Umgebungen eigene Zugangsdaten und Zertifikate zu anderen Geschäftsanwendungen hinzugefügt hatten. Einige neu erstellte Zugangsschlüssel hatten vorgesehene Ablaufdaten bis Dezember 2028. Microsoft bestätigte außerdem, dass spätere Anmeldungen mit einigen dieser zusätzlichen Zugangsdaten durchgeführt wurden.

Das bedeutet, dass ein einfacher Austausch des ursprünglich gestohlenen Schlüssels ohne Überprüfung der anderen Anwendungen und ihrer Berechtigungen nicht zwingend ausreicht. Das vorgesehene Ablaufdatum bedeutet nicht, dass die Schlüssel noch aktiv sind, wenn sie zwischenzeitlich widerrufen wurden.

## Auf welche Daten konnten Angreifer zugreifen?

Der Umfang des Zugriffs hing von den Berechtigungen ab, die der jeweiligen kompromittierten Anwendung zugewiesen waren.

| Potenziell zugängliche Ressourcen | Risiko |
|---|---|
| Geschäftliche E-Mails | Zugriff auf vertrauliche Kommunikation |
| Benutzerkonten | Sammlung von Mitarbeiterinformationen |
| Geschäftsanwendungen | Unbefugter Zugriff auf verbundene Dienste |
| Administratorrechte | Ausweitung der Kompromittierung |
| Cloud-Infrastruktur | Zugriff auf weitere Unternehmensressourcen |
| Anwendungszugangsdaten | Längerfristiger unbefugter Zugriff |

Microsoft bestätigte die Suche nach und den Abruf von bestimmten E-Mail-Nachrichten in einzelnen Kundenumgebungen. Es ist nicht bestätigt, dass alle Ivanti-Kunden kompromittiert wurden.

## Was sollten Unternehmen überprüfen?

- Das Verzeichnis externer Anwendungen, die mit Geschäftssystemen verbunden sind.
- Die diesen Anwendungen erteilten Berechtigungen.
- Gültigkeit und Alter der Zugangsschlüssel.
- Unbekannte Anwendungen, Zertifikate und Zugangsdaten.
- Protokolle von Anmeldungen und Zugriffen auf Geschäftsdaten.
- Möglichkeiten, den Zugriff auf unbedingt erforderliche Ressourcen zu beschränken.

## Unsere Einschätzung

Der Vorfall zeigt, dass sich die Sicherheit eines Unternehmens nicht mehr auf seine eigenen Computer, Mitarbeiter und Passwörter beschränkt. Ein Unternehmen kann über gute Schutzmaßnahmen, aktivierte Mehrfaktor-Authentifizierung und regelmäßig aktualisierte Systeme verfügen und dennoch über eine externe Anwendung gefährdet sein, der es zuvor Zugriff gewährt hat.

Besonders bedenklich ist, dass solche Integrationen häufig jahrelang ohne regelmäßige Überprüfung ihrer Berechtigungen betrieben werden. Die Entwicklung künstlicher Intelligenz und von KI-Agenten erhöht zusätzlich die Anzahl der Anwendungen, denen Unternehmen Zugang zu E-Mails, Dokumenten, Datenbanken und Geschäftsprozessen gewähren.

Mit jeder neuen Integration wächst der Bedarf an Zugriffskontrollen, unabhängigen Sicherheitsprüfungen und der Möglichkeit, Berechtigungen schnell zu widerrufen.

**Die Sicherheit des eigenen Systems reicht nicht, wenn man nicht weiß, wer alles die Zugangsschlüssel besitzt.**

Folgen Sie Metaadvisor.eu für unabhängige Nachrichten und Analysen zu Technologie, künstlicher Intelligenz und Cybersicherheit.

*In Zusammenarbeit mit KI erstellt.*

**Disclaimer:** Dieser Inhalt dient ausschließlich Informationszwecken und stellt keine professionelle Sicherheits-, Rechts- oder Anlageberatung dar. Die Informationen beruhen auf öffentlich verfügbaren Berichten und können sich im Verlauf der Untersuchung ändern.
