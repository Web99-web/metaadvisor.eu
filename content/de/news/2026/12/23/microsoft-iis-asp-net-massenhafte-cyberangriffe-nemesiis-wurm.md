---
title: "Microsoft IIS und ASP.NET im Visier massenhafter Cyberangriffe: NemesIIS-Wurm verbreitet sich über kompromittierte Server"
slug: "microsoft-iis-asp-net-massenhafte-cyberangriffe-nemesiis-wurm"
date: "2026-12-23T00:00:00Z"
category: "hack"
translationKey: "microsoft-iis-nemesiis-security-alert"
editorial_source: "Microsoft Security Blog (https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/); NCSC-NL – Aktualisierung vom 17. Dezember (https://www.ncsc.nl/en/alerts/case-microsoft-net-framework-nemesiis); CERT-EU (https://cert.europa.eu/publications/security-advisories/2026-024)"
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

**Über das Internet erreichbare Microsoft-Webserver sind nach der Entdeckung mehrerer schwerwiegender Schwachstellen zum Ziel massenhafter Cyberangriffe geworden. Microsoft bestätigte am 15. Dezember das Auftreten des sich selbst verbreitenden Computerwurms NemesIIS. Das niederländische Nationale Cybersicherheitszentrum (NCSC) teilte am 17. Dezember mit, dass auch eine Schwachstelle in der Komponente HTTP.sys aktiv ausgenutzt wird. Organisationen, die Microsoft IIS und ASP.NET auf Basis des .NET Frameworks einsetzen, sollten überprüfen, ob ihre Systeme aktualisiert wurden und ob sie möglicherweise bereits vor der Installation der Sicherheitsupdates kompromittiert worden sind.**

## Drei Schwachstellen unter besonderer Beobachtung

| Schwachstelle | Status gemäß den verfügbaren Warnmeldungen |
|---|---|
| CVE-2026-142748 | Massenhafte aktive Ausnutzung |
| CVE-2026-105519 | Aktive Ausnutzung bestätigt |
| CVE-2026-145705 | Aktive Ausnutzung am 17. Dezember bestätigt |

Die kritischste Schwachstelle ermöglicht Angreifern, ohne vorherige Anmeldung unbefugten Code auf einem verwundbaren Server auszuführen. Die übrigen Schwachstellen erhöhen zusätzlich das Risiko unbefugter Zugriffe auf Daten und Systeme. Microsoft hat Sicherheitsupdates veröffentlicht, darunter ein zusätzliches außerplanmäßiges Update nach der ursprünglichen Warnung.

Das NCSC weist darauf hin, dass ASP.NET Core und .NET 5 oder neuere Versionen nicht von der konkreten Schwachstelle CVE-2026-142748 betroffen sind. Das bedeutet jedoch nicht, dass sie automatisch vor allen anderen genannten Schwachstellen geschützt sind. Die tatsächlich eingesetzten Komponenten und die Konfiguration jedes Systems müssen überprüft werden.

## Warum erhöht ein Computerwurm die Gefahr?

NemesIIS unterscheidet sich von einem isolierten Angriff auf einen Server, weil der Wurm kompromittierte Systeme zur weiteren Verbreitung auf andere verwundbare Systeme nutzen kann. Microsoft und das NCSC warnen auch vor nachgelagerten Aktivitäten wie dem Diebstahl von Zugangsdaten, der Einrichtung dauerhafter Zugriffsmöglichkeiten, der Installation von Kryptominern und Ransomware sowie einer möglichen Ausbreitung in interne Netzwerke.

## Was sollten Websitebetreiber tun?

Administratoren sollten feststellen, ob ihre Infrastruktur die betroffenen Komponenten verwendet, die entsprechenden Microsoft-Sicherheitsupdates installieren und die Systeme erforderlichenfalls neu starten. Organisationen, die ihre Systeme nicht rechtzeitig aktualisiert haben, sollten in der bloßen Installation der Updates keinen Beweis für ein sauberes System sehen. Das NCSC empfiehlt, die verfügbaren Protokolle ab dem 8. Dezember zu überprüfen, unbekannte Änderungen und Aktivitäten zu analysieren und je nach Untersuchungsergebnis möglicherweise kompromittierte Zugangsdaten zu widerrufen und die Vertrauenswürdigkeit des Systems wiederherzustellen.

Kunden von Shared-Hosting-Diensten sollten von ihrem Anbieter eine Bestätigung hinsichtlich der betroffenen Technologien und der umgesetzten Schutzmaßnahmen einholen. Die bloße Nutzung eines Windows-Computers oder von ASP.NET ist kein Beweis für eine Infektion.

## Unsere Einschätzung

Dieser Vorfall zeigt, warum die Sicherheitswartung von Servern nicht nur die Installation von Updates, sondern auch die Prüfung auf frühere Angriffe umfassen sollte. Ein einmal kompromittierter Server kann selbst nach dem Schließen der ursprünglichen Schwachstelle weiterhin ein Risiko darstellen. Für Portale, Onlineshops und andere digitale Dienste sind regelmäßige Updates, Überwachung, zuverlässige Sicherungskopien und klar definierte Zuständigkeiten für jede Infrastrukturebene von entscheidender Bedeutung.
