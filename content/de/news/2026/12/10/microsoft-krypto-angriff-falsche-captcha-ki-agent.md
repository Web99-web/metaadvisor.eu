---
title: Microsoft entdeckt Angriff auf Kryptonutzer mit falscher CAPTCHA und KI-Agenten
slug: microsoft-krypto-angriff-falsche-captcha-ki-agent
date: '2026-12-10T23:00:00+01:00'
draft: false
category: crypto
translationKey: microsoft-clickfix-crypto-fake-pdf-viewer-2026
editorial_source: Microsoft Threat Intelligence, 8.12.2026.; https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/
source_url: ''
author: Metaadvisor.eu
image_url: /images/hack/Microsoft-spots-crypto-attack-in-PDF.jpg
featured_image: /images/hack/Microsoft-spots-crypto-attack-in-PDF.jpg
image: /images/hack/Microsoft-spots-crypto-attack-in-PDF.jpg
thumbnail: /images/hack/Microsoft-spots-crypto-attack-in-PDF.jpg
image_alt: Microsoft entdeckt Angriff auf Kryptonutzer mit falscher CAPTCHA und KI-Agenten
image_credit: Metaadvisor.eu
tags:
- Microsoft
- Cybersecurity
- Artificial Intelligence
- Crypto Security
description: Eine falsche CAPTCHA verleitet Nutzer zur Ausführung eines Befehls, der eine schädliche Erweiterung namens PDF Viewer installiert. Das Öffnen von PDF-Dokumenten hat mit dem Angriff nichts zu tun.
summary: Eine falsche CAPTCHA verleitet Nutzer zur Ausführung eines Befehls, der eine schädliche Erweiterung namens PDF Viewer installiert. Das Öffnen von PDF-Dokumenten hat mit dem Angriff nichts zu tun.
categories:
- crypto
localization_review_sha256: "623d4e4a2342adbb3c412db1c7af7b95151e800cd257a19b425d04b7affc81ba"
---

*Das Titelbild dient der Illustration.*

**Sicherheitsforscher von Microsoft haben eine Angriffskampagne gegen Kryptonutzer entdeckt, die eine falsche CAPTCHA-Prüfung, eine schädliche Browsererweiterung und den legitimen KI-Programmieragenten OpenCode kombiniert. Die Infektion hat in diesem Fall nichts mit dem Öffnen, Anzeigen, Erstellen oder Bearbeiten von PDF-Dokumenten zu tun. Der Name „PDF Viewer“ dient lediglich als Tarnung für Schadsoftware.**

Microsoft Threat Intelligence veröffentlichte am 8. Dezember 2026 die Ergebnisse einer Untersuchung zu einem Angriff, der die als ClickFix bekannte Social-Engineering-Technik nutzt. Die Angreifer setzen nicht nur vorbereiteten Schadcode ein, sondern missbrauchen auch vorhandene KI-Werkzeuge zur Ausführung von Aufgaben auf kompromittierten Computern.

## Wie werden Nutzer Opfer des Angriffs?

Die Kampagne beginnt auf kompromittierten Webseiten, die Nutzer mit Interesse an Kryptowährungskursen und am Handel anziehen. Besuchern wird eine falsche CAPTCHA-Prüfung angezeigt, die eine vertraute Sicherheitsoberfläche imitiert. Anders als bei einer normalen Prüfung, bei der Nutzer beispielsweise Bilder von Bussen oder Fahrrädern auswählen, zeigt die falsche Prüfung Anweisungen zur Nutzung der Tastatur und zur Ausführung eines Befehls unter Windows.

Ein bloßer Klick auf die falsche CAPTCHA reicht bei diesem konkreten Angriff nicht für eine Infektion aus. Diese beginnt erst, wenn Nutzer in dem Glauben, die Sicherheitsprüfung abzuschließen, einen schädlichen Computerbefehl ausführen. Die Angreifer können dann zusätzliche Komponenten automatisch installieren, ohne die übliche Zustimmung zur Installation einer Browsererweiterung einzuholen.

| Phase | Was passiert? |
|---|---|
| Falsche CAPTCHA | Der Nutzer sieht eine vermeintliche Sicherheitsprüfung |
| Zusätzliche Anweisungen | Der Nutzer wird zur Ausführung eines Computerbefehls verleitet |
| Beginn der Infektion | Ein schädliches Installationsprogramm startet |
| PDF Viewer | Die Erweiterung wird automatisch ohne übliche Zustimmung installiert |
| KI-Agent | Ein legitimes Werkzeug wird für Aufgaben der Angreifer missbraucht |

## Die Infektion hat nichts mit PDF-Dokumenten zu tun – PDF Viewer ist nur Tarnung

Nutzer werden nicht gefragt, ob sie PDF Viewer installieren möchten. Die Installation erfolgt automatisch nach Ausführung des schädlichen Befehls. Daher können Nutzer völlig unbemerkt zusätzliche Software auf ihrem Gerät erhalten.

Die Angreifer nannten die schädliche Erweiterung „PDF Viewer“, damit sie wie ein gewöhnliches, harmloses Werkzeug wirkt und Nutzer weniger schnell Schadsoftware vermuten. Microsofts Forscher stellten fest, dass die Erweiterung keinerlei Funktion zur Anzeige von PDF-Dokumenten enthält. Der Angriff kann Benutzerprofile in Google Chrome, Microsoft Edge, Brave und Opera betreffen.

**Ein PDF-Dokument ist nicht die Ursache der Infektion. Für diesen Angriff müssen Nutzer keine einzige PDF-Datei öffnen oder erstellen.**

{{< support1 >}}

## Warum ist der Missbrauch eines KI-Agenten besonders besorgniserregend?

OpenCode ist ein legitimes Werkzeug zur Programmierung und Automatisierung von Softwarearbeiten. Die Angreifer nutzen es hier für unbefugte Aufgaben auf bereits kompromittierten Geräten. Statt ausschließlich auf vorab definierte Schadsoftwarefunktionen angewiesen zu sein, können sie die Aktivitäten des KI-Agenten anpassen. Zu den gefährdeten Daten können Browser-Cookies und aktive Benutzersitzungen gehören.

Microsoft identifizierte außerdem einen Mechanismus zur regelmäßigen Wiederherstellung schädlicher Komponenten. Das bloße Entfernen der verdächtigen Browsererweiterung reicht deshalb nicht zur vollständigen Bereinigung des Geräts aus.

## Wie erkennt man einen Angriffsversuch?

Eine legitime CAPTCHA-Prüfung verlangt weder das Öffnen von PowerShell oder des Windows-Ausführen-Dialogs noch das Ausführen von Inhalten aus der Zwischenablage. Fordert eine Webseite solche Schritte, sollten Nutzer den Vorgang sofort abbrechen und die Seite schließen.

Betriebssystem und Sicherheitswerkzeuge sollten regelmäßig aktualisiert werden. Besteht der Verdacht auf eine Kompromittierung, sollte das Gerät isoliert und sicherheitstechnisch überprüft werden. Von einem anderen vertrauenswürdigen Gerät aus sollten aktive Sitzungen widerrufen, Passwörter geändert und Konten bei Kryptobörsen, E-Mail-Anbietern und anderen Finanzdiensten überprüft werden.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

Der Fall zeigt, wie Angreifer das Vertrauen in bekannte Internetoberflächen mit neuen Möglichkeiten künstlicher Intelligenz verbinden. Besonders besorgniserregend ist der mögliche Missbrauch legitimer KI-Agenten zur Automatisierung von Aktivitäten auf kompromittierten Computern. Sicherheitswarnungen müssen den tatsächlichen Infektionsweg klar vom Namen unterscheiden, mit dem Schadsoftware getarnt wird. Die Gefahr liegt hier nicht in einem PDF-Dokument, sondern in einer falschen Sicherheitsprüfung, die Nutzer zur Ausführung eines schädlichen Befehls verleitet.

**Folgen Sie Metaadvisor.eu für weitere unabhängige Nachrichten und Analysen zu künstlicher Intelligenz, Technologie, Wirtschaft und Finanzmärkten.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Dieser Inhalt dient der Information und stellt keine Finanz-, Anlage- oder Rechtsberatung dar.
