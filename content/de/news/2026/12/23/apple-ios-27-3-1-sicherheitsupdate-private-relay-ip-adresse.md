---
title: "Apple veröffentlicht iOS 27.3.1: drei Sicherheitslücken, mögliche gezielte Angriffe und IP-Offenlegung trotz Private Relay"
slug: "apple-ios-27-3-1-sicherheitsupdate-private-relay-ip-adresse"
date: "2026-12-23T20:00:00Z"
category: "hack"
translationKey: "apple-ios-27-3-1-security-private-relay-2026-12"
editorial_source: "Apple Security Releases, iOS 27.3.1 and iPadOS 27.3.1, 21 December 2026; Mysk research, August 2026; 120Hertz reporting on December recurrence"
source_url: "https://support.apple.com/en-us/150281"
author: "Metaadvisor.eu"
image_url: "/images/hack/Apple-iOS-27.3.1-security-update.jpg"
featured_image: "/images/hack/Apple-iOS-27.3.1-security-update.jpg"
image: "/images/hack/Apple-iOS-27.3.1-security-update.jpg"
thumbnail: "/images/hack/Apple-iOS-27.3.1-security-update.jpg"
image_alt: "Illustration des Sicherheitsupdates iOS 27.3.1 für Apple-Geräte."
image_credit: "Metaadvisor.eu"
tags: ["Apple", "iPhone", "iOS 27.3.1", "iPadOS", "MobileBackup", "BoringSSL", "WebKit", "Private Relay", "CVE-2026-145459", "CVE-2026-114015", "CVE-2026-145443", "Cybersecurity", "Privacy"]
description: "Apples iOS 27.3.1 behebt drei Schwachstellen, darunter eine mögliche frühere gezielte Ausnutzung von MobileBackup und eine Offenlegung der IP-Adresse bei Private Relay."
summary: "Apples iOS 27.3.1 behebt drei Schwachstellen, darunter eine mögliche frühere gezielte Ausnutzung von MobileBackup und eine Offenlegung der IP-Adresse bei Private Relay."
categories: ["hack"]
localization_review_sha256: "0ad8c35d47a56189ffe2b8d4b247f1d905a398d84af0dbaf6721f7f97a4b82ae"
---

*Das Titelbild dient der Illustration.*

**Apple hat am 21. Dezember 2026 die Sicherheitsupdates iOS 27.3.1 und iPadOS 27.3.1 veröffentlicht, die drei Sicherheitslücken beheben. Eine davon könnte nach Angaben des Unternehmens bereits bei einem außerordentlich ausgefeilten Angriff auf bestimmte Personen ausgenutzt worden sein. Die zweite betrifft die Überprüfung von Sicherheitszertifikaten, während die dritte die tatsächliche IP-Adresse eines Nutzers offenlegen könnte, selbst wenn iCloud Private Relay aktiviert ist.**

Diese Warnung bedeutet weder, dass Apples zentrale Datenbank gehackt wurde, noch dass sämtliche iPhones kompromittiert wurden. Es handelt sich um unterschiedliche Schwachstellen in der Gerätesoftware und um die übliche Empfehlung an Nutzer, das offizielle Update für ihr jeweiliges Modell möglichst zeitnah zu installieren.

## Welche drei Sicherheitslücken wurden behoben?

| Kennung | Komponente | Mögliche Auswirkungen laut Apple |
|---|---|---|
| CVE-2026-145459 | MobileBackup | Ausführung beliebigen Codes bei der Verarbeitung einer manipulierten Datenbank; mögliche vorherige gezielte Ausnutzung |
| CVE-2026-114015 | BoringSSL | Mögliches Abfangen von Netzwerkverkehr aufgrund fehlerhafter Zertifikatsprüfung unter bestimmten Netzwerkbedingungen |
| CVE-2026-145443 | WebKit | Offenlegung der tatsächlichen IP-Adresse trotz Nutzung von Private Relay |

CVE-Kennungen dienen der eindeutigen Identifizierung von Schwachstellen. Allein die Vergabe einer CVE-Kennung sagt nichts darüber aus, wie viele Nutzer betroffen sind, ob die Schwachstelle bereits ausgenutzt wurde oder ob Schutzmaßnahmen existieren.

## MobileBackup: Warum können Sicherungskopien ein Sicherheitsrisiko darstellen?

MobileBackup ist eine Komponente, die an der Verarbeitung von Daten im Zusammenhang mit Gerätesicherungen beteiligt ist. Apple beschreibt ein Problem bei der Verarbeitung einer speziell manipulierten SQLite-Datenbank, das die Ausführung von Code ermöglichen könnte. SQLite ist ein Format und ein lokales Datenbanksystem, das zahlreiche Anwendungen verwenden.

Besonders wichtig ist der Hinweis, dass das Problem möglicherweise bei einem hochentwickelten Angriff auf bestimmte Personen mit Versionen vor iOS 27.3 ausgenutzt wurde. Apple nennt weder die Identität möglicher Opfer noch die Anzahl der Angriffe. In der Sicherheitsmitteilung werden die Forscher Maddie Stone von OpenAI und Bill Marczak vom Citizen Lab unter den Personen genannt, die zur Entdeckung beigetragen haben.

Dies ist keine Empfehlung, keine Sicherungskopien mehr anzulegen. Eine Datensicherung nach dem offiziellen Verfahren ist für den Erhalt der Daten wichtig. Die Schwachstelle ist ein Grund, die Komponente zu aktualisieren und bei ungeprüften Dateien oder Wiederherstellungsverfahren vorsichtig zu sein.

## BoringSSL: Kann jemand verschlüsselten Datenverkehr abfangen?

BoringSSL ist eine kryptografische Bibliothek, die unter anderem den Aufbau sicherer Netzwerkverbindungen ermöglicht. Beim Öffnen einer Internetseite über HTTPS prüft das Gerät das Sicherheitszertifikat, um festzustellen, ob es mit dem richtigen Server kommuniziert.

Apple weist auf einen Fehler bei der Zertifikatsprüfung hin, durch den ein Angreifer mit entsprechendem Netzwerkzugang möglicherweise Datenverkehr abfangen könnte.

Diese Möglichkeit ist von der Annahme zu unterscheiden, dass jede Person im selben WLAN sämtliche Daten lesen kann. Dazu sind die entsprechenden Voraussetzungen und die Möglichkeit zur Ausnutzung der konkreten Schwachstelle erforderlich. Zusätzliche Schutzmaßnahmen und die Ende-zu-Ende-Verschlüsselung bestimmter Anwendungen können die Auswirkungen ebenfalls begrenzen.

Zu den für die Meldung genannten Forschern zählen Personen mit Verbindungen zu Substrate, OpenAI Codex Security und Anthropic Research. Apples Update behebt den konkreten Fehler. Nutzern wird nicht empfohlen, die Zertifikatsprüfung zu deaktivieren, um Warnungen zu umgehen.

{{< support1 >}}

## WebKit und iCloud Private Relay: Wenn die verborgene IP-Adresse sichtbar wird

Die dritte Schwachstelle, CVE-2026-145443, betrifft insbesondere Nutzer von iCloud+, die Private Relay verwenden. WebKit ist eine Browser-Engine, also eine Technologie zur Darstellung und Verarbeitung von Internetseiten, die Safari und andere Anwendungen nutzen.

Private Relay wurde entwickelt, um die Möglichkeiten zur Verknüpfung der Identität eines Nutzers, seiner tatsächlichen IP-Adresse und des Ziels seines Internetverkehrs zu verringern. Unter unterstützten Bedingungen wird der Datenverkehr über zwei getrennte Vermittlungssysteme geleitet, sodass nicht eine einzelne Partei sowohl die tatsächliche IP-Adresse als auch die Zielseite kennen muss.

Es handelt sich nicht um ein umfassendes VPN für sämtliche Anwendungen und den gesamten Datenverkehr des Geräts. Der Schutz hängt von der Art des Datenverkehrs, der Anwendung, den Netzwerkeinstellungen und der Verfügbarkeit des Dienstes ab.

Die von Apple beschriebene Schwachstelle kann dazu führen, dass eine Internetseite die tatsächliche IP-Adresse erfährt, obwohl Private Relay aktiviert ist. Im Sicherheitshinweis zu WebKit werden die Forscher Talal Haj Bakry und Tommy Mysk von Mysk genannt.

Eine IP-Adresse allein verrät in der Regel nicht die genaue Wohnanschrift eines Nutzers. Sie kann eine Einschätzung des geografischen Standorts, die Identifizierung des Netzwerks oder Anbieters und in Verbindung mit weiteren Informationen die Zuordnung von Aktivitäten zu einem Gerät oder Nutzerprofil ermöglichen.

## Probleme mit Private Relay waren schon vor dem Dezember-Update bekannt

Am 4. August 2026 veröffentlichte Mysk eine technische Analyse von WebKit-Problemen, die Proxy-Browser auf Apple-Geräten und iCloud Private Relay betrafen. Ausgangspunkt der Untersuchung war die Meldung eines DNS-Lecks durch einen Nutzer des Browsers Psylo. Dabei wurden auch Fälle einer möglichen Offenlegung der ursprünglichen IP-Adresse festgestellt.

Im Rahmen einer öffentlichen Diskussion im August erläuterten die Forscher zusätzlich ihr Vorgehen bei der Veröffentlichung der Sicherheitsbefunde. Laut einem Medienbericht über den erneuten Befund von Mysk führte das am 14. Dezember 2026 erschienene iOS 27.3 erneut zu einer möglichen Offenlegung der ursprünglichen IP-Adresse über WebTransport, eine Technologie zur Kommunikation zwischen Browser und Server. Die Sicherheitsversion vom 21. Dezember enthält CVE-2026-145443.

| Datum | Entwicklung |
|---|---|
| 4. August 2026 | Mysk veröffentlicht eine Analyse von DNS- und IP-Lecks in WebKit |
| 25. August 2026 | Mysk erläutert das Vorgehen bei der Offenlegung der Schwachstellen näher |
| 14. Dezember 2026 | iOS 27.3; Forscher melden laut Medienbericht ein erneutes Problem mit Private Relay |
| 21. Dezember 2026 | Apple veröffentlicht ein Update zur Behebung von CVE-2026-145443 |

Es wäre nicht gerechtfertigt, alle Probleme aus der August-Analyse als eine einzige Schwachstelle zu bezeichnen oder daraus zu schließen, dass sämtliche Probleme mit demselben Dezember-Patch vollständig behoben wurden. Es handelt sich um zusammenhängende Befunde, bei denen die konkreten Komponenten und Sicherheitskorrekturen unterschieden werden müssen.

## Warum erscheinen Hinweise, dass Private Relay nicht aktiv ist?

Manche Nutzer sehen gelegentlich eine Meldung, dass iCloud Private Relay nicht verfügbar ist, für ein bestimmtes Netzwerk deaktiviert wurde oder wieder aktiviert ist. Solche Hinweise können durch den Wechsel zwischen WLAN und Mobilfunknetzen, Beschränkungen des Netzbetreibers, eine vorübergehende Nichtverfügbarkeit des Dienstes oder die Einstellung zur Beschränkung der IP-Adressverfolgung entstehen.

**Eine Meldung über die geänderte Verfügbarkeit von Private Relay ist für sich genommen kein Beweis dafür, dass jemand CVE-2026-145443 ausgenutzt hat.** Ebenso belegt ein Hinweis auf aktiviertes Private Relay nicht, dass vor der Sicherheitskorrektur kein IP-Adressleck möglich war.

Wer in den vergangenen Monaten wiederholt solche Meldungen gesehen hat, hat einen guten Grund, die Einstellungen zu überprüfen und das Gerät zu aktualisieren. Bestehen die Meldungen nach dem Update fort, sollten das Netzwerk und der offizielle Status der Apple-Dienste überprüft werden. Allein aufgrund dieser Hinweise sollte nicht auf einen gezielten Angriff oder eine Überwachung geschlossen werden.

## Welche Geräte sind betroffen?

Apples Mitteilung zu iOS 27.3.1 umfasst das iPhone 11 und neuere Modelle sowie die entsprechenden iPad-Generationen: iPad Pro 12,9 Zoll ab der vierten Generation, iPad Pro 11 Zoll ab der zweiten Generation, iPad Air ab der vierten Generation, iPad ab der neunten Generation und iPad mini ab der sechsten Generation. Für einige ältere Geräte und andere Betriebssysteme hat Apple gesonderte Updates veröffentlicht. Nicht sämtliche Geräte müssen dieselbe Version oder exakt dieselben Sicherheitskorrekturen erhalten.

Am sichersten ist es, das verfügbare Update direkt in den Einstellungen des eigenen Geräts zu überprüfen und dazu Einstellungen, Allgemein, Softwareupdate auszuwählen.

Befinden sich große Mengen an Fotos, Videos und anderen Daten auf dem Gerät, ist es sinnvoll, vor dem Update eine überprüfte Sicherungskopie zu erstellen, den freien Speicherplatz zu kontrollieren sowie das Gerät mit einer Stromquelle und einem zuverlässigen WLAN zu verbinden. Während des Updates müssen die angezeigten Nutzungsbedingungen akzeptiert werden, sofern Apple dies verlangt. Bei einer normalen Aktualisierung müssen Nutzer ihr Passwort oder ihren Code nicht an Dritte weitergeben.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

* Apples Sicherheitskorrektur ist kein Beweis dafür, dass Apple-Nutzerkonten in großem Umfang kompromittiert wurden.
* Die Warnung vor einer möglichen früheren gezielten Ausnutzung von MobileBackup ist ernst genug, um eine rasche Installation des Updates zu empfehlen.
* Die Schwachstelle in Private Relay ist für Nutzer bedeutsam, die gerade zum Schutz ihrer tatsächlichen IP-Adresse für iCloud+ bezahlen.
* Statusänderungen von Private Relay können mehrere Ursachen haben. Ohne technische Nachweise lassen sie sich nicht mit einem Angriff in Verbindung bringen.
* Updates sollten über die offiziellen Einstellungen installiert werden und nicht über Links in unerwarteten Nachrichten.

Sicherheitswerkzeuge können die Privatsphäre erheblich verbessern, doch auch ein eigens zur Verschleierung der IP-Adresse entwickeltes System kann nicht frei von Softwarefehlern sein. Deshalb sind sowohl die Transparenz des Herstellers über entdeckte Schwachstellen als auch die Geschwindigkeit ihrer Behebung wichtig.

**Folgen Sie Metaadvisor.eu für unabhängige Nachrichten und Analysen zu Technologie, künstlicher Intelligenz, Kryptowerten und Wirtschaft.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Apples Mitteilung bestätigt keine Kompromittierung sämtlicher Geräte. Eine zeitweise Nichtverfügbarkeit von Private Relay ist für sich genommen kein Nachweis für die Ausnutzung einer Schwachstelle.

<!-- Redaktionelle Quellen (werden im Text nicht angezeigt):
https://support.apple.com/en-us/150281
https://support.apple.com/100100
https://mysk.blog/2026/08/04/webkit-proxy-icloud-private-relay-ip-leak/
https://mysk.blog/2026/08/25/responsible-disclosure/
https://120hertz.com/icloud-private-relay-leaks-real-ip-again-ios-27-3-webtransport-mysk-what-to-do/
-->
