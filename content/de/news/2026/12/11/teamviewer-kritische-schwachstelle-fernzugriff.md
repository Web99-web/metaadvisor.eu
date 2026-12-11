---
title: 'TeamViewer: Kritische Schwachstelle mit 10/10 ermöglicht Fernangriff ohne Nutzerinteraktion'
slug: teamviewer-kritische-schwachstelle-fernzugriff
date: '2026-12-11T23:00:00+01:00'
draft: false
category: business
translationKey: teamviewer-critical-remote-security-flaw-2026
editorial_source: TeamViewer TV-2026-1017, 7.12.2026.
source_url: ''
author: Metaadvisor.eu
image_url: /images/hack/TeamViewer-critical-remote-hack.jpg
featured_image: /images/hack/TeamViewer-critical-remote-hack.jpg
image: /images/hack/TeamViewer-critical-remote-hack.jpg
thumbnail: /images/hack/TeamViewer-critical-remote-hack.jpg
image_alt: 'TeamViewer: Kritische Schwachstelle mit 10/10 ermöglicht Fernangriff ohne Nutzerinteraktion'
image_credit: Metaadvisor.eu
tags:
- TeamViewer
- Cybersecurity
- Remote Access
description: TeamViewer hat eine Sicherheitswarnung zu einer kritischen Schwachstelle mit einer Bewertung von 10 von 10 veröffentlicht. Ein Angriff ist ohne Nutzerinteraktion möglich; Sicherheitsupdates stehen bereits bereit.
summary: TeamViewer hat eine Sicherheitswarnung zu einer kritischen Schwachstelle mit einer Bewertung von 10 von 10 veröffentlicht. Ein Angriff ist ohne Nutzerinteraktion möglich; Sicherheitsupdates stehen bereits bereit.
categories:
- business
localization_review_sha256: "8fece689ea81c986d70c35eb8e995314578eaf47bebee1748656a9aa4a2e9e98"
---

*Das Titelbild dient der Illustration.*

**TeamViewer hat eine Sicherheitswarnung zu einer kritischen Schwachstelle mit einer Bewertung von 10 von 10 veröffentlicht. Ein Angriff ist ohne Nutzerinteraktion möglich; Sicherheitsupdates stehen bereits bereit.**

TeamViewer veröffentlichte am 7. Dezember 2026 die Sicherheitsmeldung TV-2026-1017 zur Schwachstellenkette CVE-2026-125690, die im Rahmen des Bug-Bounty-Programms entdeckt wurde. Sie betrifft die potenzielle Ausführung von Programmcode über ein Netzwerk auf verwundbaren Geräten.

## Nutzer müssen nichts anklicken

Anders als bei Betrugsversuchen mit gefälschten CAPTCHA-Abfragen muss der Nutzer bei diesem Angriff weder einen Anhang öffnen noch eine Verbindung bestätigen. Ein Angreifer muss den verwundbaren Client über ein Netzwerk erreichen können, benötigt aber keine vorherige Authentifizierung. Mögliche Folgen sind unbefugter Datenzugriff oder die Installation zusätzlicher Software. Der genaue technische Mechanismus wurde noch nicht veröffentlicht.

| Merkmal | Angabe |
|---|---|
| CVSS 3.1 | 10,0/10 |
| Nutzerinteraktion | Nicht erforderlich |
| Vorherige Authentifizierung | Nicht erforderlich |
| Sicherheitsupdate | Verfügbar |
| Ausnutzung bei Angriffen | Hersteller hat keine Belege genannt |

## Welche Versionen müssen aktualisiert werden?

Die Warnung umfasst TeamViewer Remote, Tensor und ONE. DEX, Frontline und Engage sind nicht erfasst.

| Client | Plattform | Version mit Sicherheitsupdate |
|---|---|---|
| Full Client, Host, QuickSupport | Windows, Linux, macOS | 15.84.7 |
| Portable | Windows | 15.84.7 |
| ARM Client | Windows ARM | 15.84.7 |
| QuickSupport | Android | 15.84.325 |
| QuickSupport | iOS | 15.84.419 |
| Host | Android | 15.84.326 |
| Assist AR | Android | 15.84.322 |
| Assist AR | iOS | 15.84.425 |
| Ältere Clients 15.64 | Windows 7 und 8 | 15.64.12 |

Auch für bestimmte Clients der Versionen 13.2 und 14.7 stehen Sicherheitsupdates zur Verfügung. Nutzer sollten das genaue Produkt und die Plattform anhand des offiziellen Sicherheitsbulletins prüfen und die neueste verfügbare Version installieren.

{{< support1 >}}

## Vorübergehender Schutz ersetzt kein Sicherheitsupdate

TeamViewer hat neue Verbindungen zu verwundbaren Geräten eingeschränkt; zuvor verbundene Partner können weiterhin eine Verbindung herstellen. Ist eine Aktualisierung nicht sofort möglich, sollten die Anwendung und ihre Systemdienste beendet werden.

Das bloße Schließen des Fensters beendet den Hintergrundbetrieb möglicherweise nicht. Nicht mehr genutzte Installationen sollten entfernt und Updates aus offiziellen Quellen bezogen werden. Der Hersteller hält technische Details vorerst zurück, damit Nutzer ihre Geräte aktualisieren können.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

Fernwartungsprogramme bleiben häufig noch Jahre nach einem einmaligen Einsatz installiert. Eine regelmäßige Bestandsaufnahme solcher Anwendungen, Aktualisierungen und das Entfernen unnötiger Software sind besonders für Geschäftsrechner und Server wichtig. Eine kritische Schwachstellenbewertung beschreibt den potenziellen Schweregrad und ist kein Beweis dafür, dass jeder Rechner mit TeamViewer kompromittiert wurde.

**Folgen Sie Metaadvisor.eu für weitere unabhängige Nachrichten und Analysen zu künstlicher Intelligenz, Technologie, Wirtschaft und Finanzmärkten.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Dieser Inhalt dient Informationszwecken und stellt keine Finanz-, Anlage- oder Rechtsberatung dar.
