---
title: "DarkSword: Schadcode auf Lavazza-Websites, Warnung auch zu Volvo – was bedeutet das für iPhone-Nutzer?"
slug: "darksword-lavazza-volvo-websites-iphone-warnung"
date: "2026-12-21T22:30:00Z"
category: "hack"
translationKey: "darksword-lavazza-volvo-iphone-2026-12"
editorial_source: "Primarni: Ask Haris – istraga Lavazza web stranica, AH-GL-2026-005; Primarni: Google Threat Intelligence – DarkSword iOS exploit chain; Primarni: Lookout – analiza DarkSworda; Primarni: Apple – sigurnosni sadržaj iOS-a 18.7.7; Dodatni: Security Affairs – Scott Helme, Lavazza i upozorenje povezano s Volvom"
source_url: "https://intel.askharis.com/global/ah-gl-2026-005/"
author: "Metaadvisor.eu"
image_url: "/images/companies/DarkSword-Lavazza-Volvo-iPhone-Alert.jpg"
featured_image: "/images/companies/DarkSword-Lavazza-Volvo-iPhone-Alert.jpg"
image: "/images/companies/DarkSword-Lavazza-Volvo-iPhone-Alert.jpg"
thumbnail: "/images/companies/DarkSword-Lavazza-Volvo-iPhone-Alert.jpg"
image_alt: "Illustration einer DarkSword-Sicherheitswarnung zu Lavazza- und Volvo-Websites und dem Risiko für iPhones."
image_credit: "Metaadvisor.eu"
tags: ["DarkSword", "Lavazza", "Volvo", "Apple", "iPhone", "iOS", "Cybersecurity", "Website Security", "Watering Hole"]
description: "Forscher fanden mit DarkSword verbundenen Code auf Lavazza-Websites und warnten vor einer möglichen ähnlichen Kompromittierung bei Volvo. Anfällige iOS-Versionen können beim Besuch einer kompromittierten Website gefährdet sein."
summary: "Forscher fanden mit DarkSword verbundenen Code auf Lavazza-Websites und warnten vor einer möglichen ähnlichen Kompromittierung bei Volvo. Anfällige iOS-Versionen können beim Besuch einer kompromittierten Website gefährdet sein."
categories: ["hack"]
localization_review_sha256: "ab6cbc1b1d5f117999987845c3fa0d8e444f7865fbe888dd59dcb6d9d4f0e780"
---

*Das Titelbild dient der Illustration.*

**Sicherheitsforscher haben auf den länderspezifischen Websites des italienischen Unternehmens Lavazza Schadcode entdeckt, der mit DarkSword in Verbindung steht, einer Sammlung von Werkzeugen für Angriffe auf anfällige iOS-Versionen. Anschließend erschien eine separate Warnung im Zusammenhang mit Websites von Volvo. Der Fall ist besonders ernst, weil Nutzer nicht absichtlich eine schädliche App herunterladen oder auf eine verdächtige Nachricht klicken müssen, um einem Angriff ausgesetzt zu sein.**

Der Sicherheitsforscher Scott Helme berichtete am 19. Dezember über den Fund auf mehreren Dutzend internationalen Lavazza-Websites. Eine unabhängige Analyse von Ask Haris stellte zugehörigen Code auf 30 untersuchten Länder- oder Sprachversionen fest, wobei die Liste der Ziele in einer Länderauswahl nicht mit einer Liste eindeutiger Domains gleichzusetzen ist. Helme nannte 32 Websites. Es ist daher genauer, von rund dreißig bestätigten oder gemeldeten betroffenen Webzielen zu sprechen, als in jeder Analyse dieselbe Zahl vorauszusetzen.

Laut der Beobachtung von Ask Haris wurde der Code zwischen dem Abend des 19. Dezember und dem frühen Morgen des 20. Dezember entfernt. Anschließend warnten Forscher vor einer möglichen ähnlichen Kompromittierung von Volvo-Websites. Umfang und Stand der Bereinigung sind in diesem Fall jedoch noch nicht unabhängig festgestellt worden.

## Was ist DarkSword?

DarkSword ist keine gewöhnliche Phishing-Website, die zur Eingabe eines Passworts auffordert. Es handelt sich um eine Sammlung miteinander verbundener Cyberangriffstechniken und Softwarekomponenten, die Schwachstellen in iOS ausnutzen. Die Google Threat Intelligence Group und Lookout hatten bereits technische Analysen dieses Systems veröffentlicht.

Ein Angriff kann mit dem Besuch einer kompromittierten Website auf einem anfälligen Gerät beginnen. Der Schadcode versucht, Fehler in der Browser- und Betriebssystemsoftware auszunutzen. Ist die Abfolge erfolgreich, kann der Angreifer Zugriff auf Daten und Funktionen erlangen, die einer Website normalerweise nicht zur Verfügung stehen.

Abhängig vom Gerät, der Systemversion und den konkreten Komponenten können unter Umständen Nachrichten, Anmeldedaten, Fotos, Dokumente und Informationen zu Krypto-Wallets betroffen sein. Das ist kein Beweis dafür, dass allen Besuchern der Lavazza-Websites dieselben Daten gestohlen wurden. Die Anzahl erfolgreicher Infektionen und Opfer in diesem konkreten Fall wurde nicht veröffentlicht.

## Warum nutzen Angreifer Websites bekannter Unternehmen?

Dieses Muster ist als Angriff über eine kompromittierte vertrauenswürdige Website beziehungsweise als Watering-Hole-Angriff bekannt. Statt einen Nutzer zum Besuch einer völlig unbekannten Domain zu überreden, erscheinen schädliche Inhalte auf einer Website, die er aus normalen geschäftlichen oder privaten Gründen besuchen könnte.

Der Nutzer kann den korrekten Domainnamen, ein gültiges HTTPS-Zertifikat und normale Website-Inhalte sehen. HTTPS schützt die Kommunikation mit dem Webserver, garantiert jedoch nicht, dass sämtliche Inhalte und Skripte auf diesem Server sicher sind.

Mehrere Länderversionen derselben Marke können gemeinsame Vorlagen, zentrale Skripte oder andere technische Komponenten nutzen. Auf den Lavazza-Websites beobachteten die Forscher eine ähnliche Platzierung des eingeschleusten Codes. Dies bestätigt jedoch noch nicht die ursprüngliche Schwachstelle, den Zugangspunkt, einen kompromittierten Dienstleister oder die Identität des Angreifers. Es wäre verfrüht, ein bestimmtes CMS, WordPress oder eine konkrete externe Plattform als Ursache zu benennen.

{{< support1 >}}

## Welche iPhone-Versionen sind gefährdet?

Die ursprünglichen DarkSword-Analysen betrafen insbesondere anfällige Versionen der iOS-18-Reihe, darunter 18.4 bis 18.7. Apple veröffentlichte auch Sicherheitsupdates für ältere Geräte, beispielsweise iOS 18.7.7. Spätere Untersuchungen warnten zudem vor Anzeichen von Versuchen, bestimmte Komponenten an neuere iOS-Versionen anzupassen. Dies ist jedoch nicht mit einem Nachweis gleichzusetzen, dass alle iPhones mit iOS 26 oder neuer erfolgreich kompromittiert wurden.

Am wichtigsten ist es, das neueste kompatible Sicherheitsupdate zu nutzen, das Apple über die offiziellen Geräteeinstellungen anbietet. Man sollte sich nicht darauf verlassen, dass eine bestimmte, in älteren Untersuchungen genannte Version gegen alle späteren Angriffsvarianten schützt.

## Was können Nutzer tun?

Zunächst sollte die Systemversion in den Geräteeinstellungen überprüft und das offizielle Update installiert werden. Vor dem Update empfiehlt es sich, über eine aktuelle Sicherung wichtiger Daten und Zugriff auf den Apple Account zu verfügen. Profile oder vermeintliche Sicherheitstools, die unbekannte Websites oder gefälschte Infektionswarnungen anbieten, sollte man nicht installieren.

Der Besuch einer der gemeldeten Websites allein beweist keine Infektion. Liegen konkrete Anzeichen einer Kompromittierung vor oder war ein Nutzer einer gezielten Bedrohung ausgesetzt, sollte er eine professionelle Überprüfung veranlassen, von einem vertrauenswürdigen Gerät aus aktive Anmeldungen kontrollieren und relevante Passwörter ändern sowie bei einer möglichen Gefährdung von Vermögenswerten Finanzdienstleister kontaktieren. Apples Blockierungsmodus (Lockdown Mode) ist eine zusätzliche Option für Personen mit ungewöhnlich hoher Gefährdung, schränkt aber einige übliche Funktionen ein.

## Was bedeutet das für Online-Publisher?

Für Website-Betreiber ist die Kontrolle der gesamten Veröffentlichungskette entscheidend: des eigenen Codes, externer Skripte, CMS-Erweiterungen, Systeme zur Anzeigenverwaltung und Benutzerkonten mit Veröffentlichungsrechten. Besonders wichtig ist es, unerwartete Änderungen an Vorlagen und verbundenen Ressourcen zu überwachen, statt lediglich die Verfügbarkeit einer Website zu prüfen.

Sicherheitsrichtlinien für Inhalte, Berechtigungsbeschränkungen, Integritätsprüfungen geeigneter externer Ressourcen und die Protokollierung von Änderungen können eine frühere Erkennung bestimmter Arten der Kompromittierung ermöglichen. Keine dieser Maßnahmen bietet für sich allein vollständigen Schutz.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

Der Fall ist sowohl für Nutzer als auch für Betreiber digitaler Portale wichtig. Der übliche Sicherheitshinweis, keine verdächtigen Links zu öffnen, gilt weiterhin. Er reicht jedoch nicht aus, wenn die Website einer bekannten Marke kompromittiert wurde.

**Vertrauen in ein Unternehmen und die Sicherheit seiner Website sind nicht dasselbe.** Der Lavazza-Fall zeigt, weshalb die Sicherheitsüberwachung die gesamte Infrastruktur umfassen muss und regelmäßige Geräteupdates entscheidend bleiben.

Bei Volvo ist eine weitere technische Bestätigung abzuwarten, bevor Angaben zur Zahl betroffener Websites, zur Dauer des Vorfalls oder zu einem Datendiebstahl gemacht werden.

**Folgen Sie Metaadvisor.eu für unabhängige Nachrichten und Analysen zu Technologie, Kryptowerten und Finanzwirtschaft.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Der Fund von Schadcode auf Lavazza-Websites bestätigt keinen Datendiebstahl bei allen Besuchern. Umfang und Status des möglichen Volvo-Vorfalls wurden noch nicht unabhängig ermittelt.

<!-- Redaktionelle Quellen (werden im Text nicht angezeigt):
https://intel.askharis.com/global/ah-gl-2026-005/
https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain
https://security.lookout.com/news-release/lookout-uncovers-darksword-ios-exploit-chain
https://support.apple.com/hr-hr/126793
https://securityaffairs.com/206058/malware/darksword-iphone-exploit-kit-hid-on-lavazzas-websites-volvo-may-be-next.html
-->
