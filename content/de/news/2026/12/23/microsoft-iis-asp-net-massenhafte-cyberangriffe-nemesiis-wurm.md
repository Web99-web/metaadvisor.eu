---
title: "Microsoft IIS und ASP.NET im Visier massenhafter Cyberangriffe: NemesIIS-Wurm verbreitet sich über kompromittierte Server"
slug: "microsoft-iis-asp-net-massenhafte-cyberangriffe-nemesiis-wurm"
date: "2026-12-23T00:00:00Z"
category: "hack"
translationKey: "microsoft-iis-nemesiis-security-alert"
editorial_source: "Microsoft Security Blog (https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/); NCSC-NL – Aktualisierung vom 17. Dezember (https://www.ncsc.nl/en/alerts/case-microsoft-net-framework-nemesiis); CERT-EU (https://cert.europa.eu/publications/security-advisories/2026-024); SentinelOne, 18.12.2026 (https://www.sentinelone.com/blog/nemesiis-from-one-http-request-to-stolen-machine-keys/); Schneider Electric, SEVD-2026-352-01, 18.12.2026 (https://www.se.com/ph/en/download/document/SEVD-2026-352-01/); Hexastrike Cybersecurity, 20.12.2026 (https://hexastrike.com/resources/blog/threat-intelligence/nemesiis-in-the-wild-a-crowded-server-and-a-self-installed-patch/); Field Effect, 22.12.2026 (https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); CISA KEV (https://www.cisa.gov/known-exploited-vulnerabilities-catalog); CISA KEV official data (https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json); Microsoft MSRC (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748); Microsoft MSRC (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519); Microsoft MSRC (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705)"
source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/"
author: "Metaadvisor.eu"
image_url: "/images/hack/Microsoft-IIS-NemesIIS-Security-Alert.jpg"
featured_image: "/images/hack/Microsoft-IIS-NemesIIS-Security-Alert.jpg"
image: "/images/hack/Microsoft-IIS-NemesIIS-Security-Alert.jpg"
thumbnail: "/images/hack/Microsoft-IIS-NemesIIS-Security-Alert.jpg"
image_alt: "Microsoft IIS und ASP.NET im Visier massenhafter Cyberangriffe: NemesIIS-Wurm verbreitet sich über kompromittierte Server"
image_credit: "Metaadvisor.eu"
tags: ["Microsoft", "IIS", "ASP.NET", ".NET Framework", "NemesIIS", "Cybersecurity"]
description: "Microsoft und das niederländische NCSC bestätigten die aktive Ausnutzung von Schwachstellen und die Verbreitung des NemesIIS-Wurms. Sicherheitsupdates allein reichen nicht aus, wenn ein System bereits kompromittiert wurde."
summary: "Microsoft und das niederländische NCSC bestätigten die aktive Ausnutzung von Schwachstellen und die Verbreitung des NemesIIS-Wurms. Sicherheitsupdates allein reichen nicht aus, wenn ein System bereits kompromittiert wurde."
categories: ["hack"]
localization_review_sha256: "7adb8c1de8489c61b16991394d1b196a6b32283850fd85108ad4d3b8ded8ecb3"
---

*Das Titelbild dient der Illustration.*

*Inhaltlich aktualisiert am 23.12.2026 mit zusätzlichen Untersuchungen und Sicherheitsempfehlungen. Das ursprüngliche Veröffentlichungsdatum bleibt erhalten.*

**Über das Internet erreichbare Microsoft-Webserver sind nach der Entdeckung mehrerer schwerwiegender Schwachstellen zum Ziel massenhafter Cyberangriffe geworden. Microsoft bestätigte am 15. Dezember das Auftreten des sich selbst verbreitenden Computerwurms NemesIIS. Das niederländische Nationale Cybersicherheitszentrum (NCSC) teilte am 17. Dezember mit, dass auch eine Schwachstelle in der Komponente HTTP.sys aktiv ausgenutzt wird. Organisationen, die Microsoft IIS und ASP.NET auf Basis des .NET Frameworks einsetzen, sollten überprüfen, ob ihre Systeme aktualisiert wurden und ob sie möglicherweise bereits vor der Installation der Sicherheitsupdates kompromittiert worden sind.**

## Drei Schwachstellen unter besonderer Beobachtung

| Schwachstelle | Status gemäß den verfügbaren Warnmeldungen |
|---|---|
| CVE-2026-142748 | Massenhafte aktive Ausnutzung |
| CVE-2026-105519 | Aktive Ausnutzung bestätigt |
| CVE-2026-145705 | Aktive Ausnutzung am 17. Dezember bestätigt |

Die kritischste Schwachstelle ermöglicht Angreifern, ohne vorherige Anmeldung unbefugten Code auf einem verwundbaren Server auszuführen. Die übrigen Schwachstellen erhöhen zusätzlich das Risiko unbefugter Zugriffe auf Daten und Systeme. Microsoft hat Sicherheitsupdates veröffentlicht, darunter ein zusätzliches außerplanmäßiges Update nach der ursprünglichen Warnung.

Das NCSC weist darauf hin, dass ASP.NET Core und .NET 5 oder neuere Versionen nicht von der konkreten Schwachstelle CVE-2026-142748 betroffen sind. Das bedeutet jedoch nicht, dass sie automatisch vor allen anderen genannten Schwachstellen geschützt sind. Die tatsächlich eingesetzten Komponenten und die Konfiguration jedes Systems müssen überprüft werden.

### Unterschiede zwischen den drei Schwachstellen

- **CVE-2026-142748 (NemesIIS)** betrifft die dynamische Kompilierung von klassischem ASP.NET im .NET Framework. Auf betroffenen IIS-Servern ist die Ausführung von Code aus der Ferne ohne Authentifizierung möglich. Microsoft veröffentlichte am 8. Dezember das entsprechende .NET-Framework-Update.
- **CVE-2026-105519** betrifft IIS-Anwendungen, die ASP.NET Forms Authentication und konfigurationsbasierte Zugriffsbeschränkungen verwenden. Unter den entsprechenden Voraussetzungen können Angreifer diese Beschränkungen umgehen und möglicherweise Code ausführen oder sensible Anwendungsdaten erlangen. Microsoft veröffentlichte am 10. Dezember ein separates außerplanmäßiges Windows/IIS-Update, das niederländische NCSC nennt ein zusätzliches Update vom 11. Dezember.
- **CVE-2026-145705 (IIS2Bleed)** ist eine Schwachstelle zur Offenlegung von Informationen in der Windows-Komponente HTTP.sys bei der Verarbeitung von HTTP/2 und HTTP/3. Unter bestimmten Konfigurationen können Speicherinhalte oder Konfigurationsinformationen einschließlich geheimer Anwendungsschlüssel offengelegt werden, was das Risiko einer weiteren Kompromittierung erhöht. Das entsprechende Windows-Sicherheitsupdate erschien am 8. Dezember.

Die US-Behörde CISA nahm die drei aktiv ausgenutzten Schwachstellen am 9., 10. und 16. Dezember in ihren KEV-Katalog auf. Für CVE-2026-142748 verzeichnet sie auch eine bekannte Nutzung in Ransomware-Kampagnen. Die Daten bezeichnen die Katalogaufnahme, während das NCSC am 17. Dezember die spätere Bestätigung zur Ausnutzung von HTTP.sys veröffentlichte. CERT-EU empfiehlt die einschlägigen Windows- und .NET-Framework-Updates sowie die Untersuchung möglicher Kompromittierungen. Die konkreten Updatepakete hängen vom Betriebssystem und der Framework-Version ab.

## Warum erhöht ein Computerwurm die Gefahr?

NemesIIS unterscheidet sich von einem isolierten Angriff auf einen Server, weil der Wurm kompromittierte Systeme zur weiteren Verbreitung auf andere verwundbare Systeme nutzen kann. Microsoft und das NCSC warnen auch vor nachgelagerten Aktivitäten wie dem Diebstahl von Zugangsdaten, der Einrichtung dauerhafter Zugriffsmöglichkeiten, der Installation von Kryptominern und Ransomware sowie einer möglichen Ausbreitung in interne Netzwerke.

## SentinelOne: Gestohlene Schlüssel können den ersten Angriff überdauern

SentinelOne beschrieb am 18. Dezember Belege für den Diebstahl von ASP.NET-Maschinenschlüsseln (Machine Keys), darunter einen Fall auf einem Exchange-Server. Diese Geheimnisse schützen die Integrität und Vertraulichkeit von Anwendungsdaten. Gestohlene Schlüssel können einem Angreifer auch nach dem Schließen der ursprünglichen Schwachstelle erneut unbefugten Zugriff ermöglichen. Die Forscher dokumentierten zudem Versuche, über Webshells dauerhaften Zugang einzurichten, Berechtigungen auszuweiten und weitere Systeme im Unternehmensnetz zu erreichen.

Ein Update behebt die Schwachstelle, die den Einbruch ermöglicht hat. Es widerruft keine gestohlenen Geheimnisse und beseitigt keinen bereits eingerichteten Schadzugriff. Sicherheitsteams müssen deshalb Patchmanagement und Incident Response unterscheiden und sowohl den betroffenen Host als auch die verbundene Umgebung untersuchen.

## Schneider Electric: Auswirkungen auf industrielle Systeme

Schneider Electric veröffentlichte am 18. Dezember die Sicherheitsmitteilung SEVD-2026-352-01 und untersucht weiterhin die Auswirkungen der Microsoft-Schwachstelle auf sein Produktportfolio. Die Mitteilung unterscheidet mehrere Formen der Betroffenheit. EcoStruxure Power Operations, Power Monitoring Expert, Site Server und Geo SCADA Expert gelten auf Produktebene als nicht unmittelbar betroffen, während ihre Microsoft-Serverumgebung die entsprechenden Sicherheitsupdates benötigt. Auch die SCADA-Funktionalität von Plant iT / brewmaxx ist nicht direkt betroffen, das Windows-Webportal benötigt jedoch Microsoft-Updates. Kunden von Plant Integrate iT und LINEoptimize werden auf Microsofts Empfehlungen verwiesen.

Für Foxboro DCS Maintenance Advisor und Batch Management empfiehlt der Hersteller Microsoft-Updates bei Off-Mesh-Installationen. Für Mesh-Installationen prüfte Schneider Electric noch die Eignung dieser Updates und empfahl zwischenzeitlich eine Einschränkung des Netzwerkzugriffs. Für industrielle Betreiber ist dieser Unterschied wichtig, da Host-Updates abgestimmte Tests erfordern können. Die Mitteilung beschreibt Betroffenheit und Schutzmaßnahmen, bestätigt aber keine Kompromittierung dieser Produkte oder Anlagen.

## Hexastrike: Wenn ein Angreifer die Schwachstelle schließt

Hexastrike berichtete am 20. Dezember über einen kompromittierten IIS-Server eines mittelständischen deutschen Unternehmens. Innerhalb von fünf Tagen sendeten fast hundert IP-Adressen Exploit-Anfragen, von siebzehn Adressen wurde Code ausgeführt. Verschiedene Eindringlinge verfolgten unterschiedliche Ziele, darunter den Diebstahl von Geheimnissen und Kryptomining. Ein dauerhaft aktiver Angreifer erlangte höhere Berechtigungen und erreichte weitere Systeme im Unternehmensnetz.

Die Ermittler stellten fest, dass ein Eindringling den angreifbaren Pfad vorübergehend schloss, um konkurrierende Angreifer fernzuhalten, während der Schadzugriff fortbestand. Diese unbefugte Änderung konnte nach Systemänderungen ihre Wirkung verlieren. Ein zuvor verwundbarer Server, der auf externe Prüfungen nicht mehr anspricht, kann weiterhin unter Angreiferkontrolle stehen. Verantwortliche sollten das installierte Herstellerupdate und den Neustart bestätigen, frühere Zugriffe untersuchen und unerwartete Konfigurationsänderungen überprüfen.

## Field Effect: 14.341 Anfragen an eigene Sensoren

Field Effect berichtete am 22. Dezember, dass seine Honeypot-Sensoren vom 10. bis 21. Dezember 14.341 Exploit-Anfragen von 63 Quell-IP-Adressen und zehn Payload-Typen erfassten. Sechs Adressen sendeten Anfragen zur Befehlsausführung. Die Forscher registrierten auch Versuche, weitere Schadsoftware bereitzustellen und zu starten. Auf den passiven, nicht verwundbaren Sensoren konnten diese Anfragen nicht ausgeführt werden.

Die Zahlen beziehen sich ausschließlich auf die Sensoren von Field Effect und den Beobachtungszeitraum. Gemessen wurden Anfragen und Quelladressen, nicht die Zahl kompromittierter Server, einzelner Angreifer oder der Gesamtumfang der weltweiten Kampagne. Ein Rückgang des Datenverkehrs in dieser Stichprobe belegt keine allgemeine Entspannung der Bedrohungslage.

## Was sollten Websitebetreiber tun?

Administratoren sollten feststellen, ob ihre Infrastruktur die betroffenen Komponenten verwendet, die entsprechenden Microsoft-Sicherheitsupdates installieren und die Systeme erforderlichenfalls neu starten. Organisationen, die ihre Systeme nicht rechtzeitig aktualisiert haben, sollten in der bloßen Installation der Updates keinen Beweis für ein sauberes System sehen. Das NCSC empfiehlt, die verfügbaren Protokolle ab dem 8. Dezember zu überprüfen, unbekannte Änderungen und Aktivitäten zu analysieren und je nach Untersuchungsergebnis möglicherweise kompromittierte Zugangsdaten zu widerrufen und die Vertrauenswürdigkeit des Systems wiederherzustellen.

Kunden von Shared-Hosting-Diensten sollten von ihrem Anbieter eine Bestätigung hinsichtlich der betroffenen Technologien und der umgesetzten Schutzmaßnahmen einholen. Die bloße Nutzung eines Windows-Computers oder von ASP.NET ist kein Beweis für eine Infektion.

### Prioritäten für Unternehmen und Hostinganbieter

- Erfassen Sie exponierte IIS- und ASP.NET-Dienste und die jeweiligen Windows- und .NET-Framework-Versionen, einschließlich verwalteter Anwendungen und Drittanwendungen. Installieren Sie alle einschlägigen Sicherheitsupdates und kontrollieren Sie den Neustart des Servers. Ein bloßer IIS-Neustart reicht für die erforderlichen Systemupdates nicht aus.
- Isolieren Sie möglicherweise kompromittierte Hosts. Sichern Sie Protokolle, Endpunkt- und Netzwerkdaten ab dem 8. Dezember und ziehen Sie Incident-Response-Fachleute hinzu. Untersuchen Sie unbefugte Konten, Persistenzmechanismen, unerklärlichen ausgehenden Datenverkehr und Zugriffe auf andere Systeme einschließlich Sicherungskopien. Ist ein sauberer Zustand nicht nachweisbar, bauen Sie das System aus einer vertrauenswürdigen Quelle neu auf.
- Ersetzen Sie nach Eindämmung und Aktualisierung exponierte Anwendungsschlüssel, Dienstkonto-Zugangsdaten, API-Token und Cloud-Zugangsdaten gemäß Herstelleranleitung. Koordinieren Sie den Austausch in gemeinsam genutzten Anwendungsumgebungen und widerrufen Sie gegebenenfalls bestehende Sitzungen. Beschränken Sie Berechtigungen, segmentieren Sie Netze und begrenzen Sie unnötigen ausgehenden Datenverkehr.
- Bei nicht mehr unterstütztem Windows Server 2012 und 2012 R2 empfiehlt das NCSC Isolation und Migration oder Außerbetriebnahme, da kein entsprechender NemesIIS-Patch aufgeführt ist. Verwenden Sie die von Microsoft empfohlenen WAF-Maßnahmen als zusätzlichen Schutz neben den erforderlichen Herstellerupdates.

Kunden sollten vom Anbieter eine Bestätigung zum Patch- und Untersuchungsstand einholen und bei einer bestätigten Kompromittierung die offiziellen Hinweise zur Kontosicherheit befolgen. Das unerklärliche Ausbleiben von Warnmeldungen kann die Sicherheit eines gemeinsam genutzten Servers nicht belegen.

## Unsere Einschätzung

Dieser Vorfall zeigt, warum die Sicherheitswartung von Servern nicht nur die Installation von Updates, sondern auch die Prüfung auf frühere Angriffe umfassen sollte. Ein einmal kompromittierter Server kann selbst nach dem Schließen der ursprünglichen Schwachstelle weiterhin ein Risiko darstellen. Für Portale, Onlineshops und andere digitale Dienste sind regelmäßige Updates, Überwachung, zuverlässige Sicherungskopien und klar definierte Zuständigkeiten für jede Infrastrukturebene von entscheidender Bedeutung.

Die neuen Berichte unterstreichen die Bedeutung unabhängiger Nachweise der Wiederherstellung. Die Zahl der schädlichen Anfragen hängt von der Überwachungsabdeckung ab, und ein negativer Schwachstellenscan beschreibt lediglich das aktuell beobachtbare Verhalten. Unternehmen sollten belegen können, dass ihre Updates wirksam, ihre Zugangsdaten vertrauenswürdig und ihre Umgebung untersucht sind. Für Hostinganbieter gehört dazu eine nachvollziehbare Sanierung und angemessene Kommunikation mit betroffenen Kunden. In Industrieumgebungen sind abgestimmte Herstellerempfehlungen und Tests besonders wichtig, weil sowohl Sicherheit als auch Betriebskontinuität gewährleistet werden müssen.
