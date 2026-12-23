---
title: "GPT-6.2 Cyber entdeckt schwere Schwachstellen in WLAN-Routern und Unternehmensfirewalls: vollständige Gerätekontrolle möglich"
slug: "openai-gpt-6-2-cyber-schwachstellen-wlan-router-firewalls"
date: "2026-12-23T20:00:00Z"
category: "ai"
translationKey: "openai-gpt-6-2-cyber-router-firewall-flaws-2026-12"
editorial_source: "OpenAI, Introducing GPT-6.2 Cyber and cyber-critical models in Daybreak, 21 December 2026; GPT-6.2 Cyber System Card"
source_url: "https://openai.com/index/introducing-gpt-6-2-cyber/"
author: "Metaadvisor.eu"
image_url: "/images/hack/Router-wifi-and-Firewall-critical-flaws.jpg"
featured_image: "/images/hack/Router-wifi-and-Firewall-critical-flaws.jpg"
image: "/images/hack/Router-wifi-and-Firewall-critical-flaws.jpg"
thumbnail: "/images/hack/Router-wifi-and-Firewall-critical-flaws.jpg"
image_alt: "Illustration von Sicherheitslücken in WLAN-Routern und Unternehmensfirewalls."
image_credit: "Metaadvisor.eu"
tags: ["OpenAI", "GPT-6.2 Cyber", "Daybreak", "Cybersecurity", "Wi-Fi", "Routers", "Firewalls", "Firmware", "ExploitGym", "Network Security"]
description: "OpenAI berichtet, dass GPT-6.2 Cyber bei kontrollierten Untersuchungen schwere Schwachstellen in Netzwerkgeräten entdeckt hat, darunter die mögliche Umgehung der Authentifizierung."
summary: "OpenAI berichtet, dass GPT-6.2 Cyber bei kontrollierten Untersuchungen schwere Schwachstellen in Netzwerkgeräten entdeckt hat, darunter die mögliche Umgehung der Authentifizierung."
categories: ["ai"]
localization_review_sha256: "acc93663925378a93b07603581f409b2ea767cade9f92d9b4e10fd1559de27d8"
---

*Das Titelbild dient der Illustration.*

**OpenAI stellte am 21. Dezember 2026 GPT-6.2 Cyber vor, ein spezialisiertes KI-Modell für Cybersicherheit, das in internen Untersuchungen schwerwiegende Schwachstellen in einem WLAN-Router und in Unternehmensfirewalls identifizierte. Nach Angaben des Unternehmens könnten die entdeckten Schwachstellen eine unbefugte Übernahme der Kontrolle über Geräte ermöglichen, in bestimmten Fällen ohne Kenntnis der Zugangsdaten von Nutzern oder Administratoren.**

Es handelt sich nicht um einen Bericht über einen bestätigten Massenangriff auf Nutzer, sondern um eine Demonstration der Fähigkeiten des Modells in einer kontrollierten Sicherheitsuntersuchung. Besonders bedeutsam ist, dass die Schwachstellen in Netzwerkgeräten gefunden wurden, die beim Schutz privater und geschäftlicher Systeme eine Schlüsselrolle spielen.

## Was sind Router und Firewalls?

Ein Router verbindet unterschiedliche Computernetzwerke. Ein Heimrouter verbindet üblicherweise ein privates lokales Netzwerk mit dem Internet. Häufig vereint dasselbe Gerät einen drahtlosen Zugangspunkt, Netzwerkrouting und einen grundlegenden Schutz vor unerwünschten eingehenden Verbindungen.

Eine Firewall legt fest, welcher Netzwerkverkehr zwischen verschiedenen Zonen zulässig ist. Unternehmensfirewalls können den Zugang zu wichtigen Servern, Arbeitsplätzen, entfernten Systemen und internen Anwendungen schützen. Sie werden deshalb häufig als vertrauenswürdiger Bestandteil der Sicherheitsinfrastruktur angesehen.

Wenn gerade das mit der Filterung des Netzwerkverkehrs betraute Gerät verwundbar ist, reichen übliche Schutzmaßnahmen an anderen Stellen nicht mehr aus. Ein kompromittierter Router könnte möglicherweise Netzwerkeinstellungen verändern, Datenverkehr umleiten oder unerwünschten Zugang zu einzelnen Netzwerkbereichen ermöglichen. Der Umfang hängt von der Schwachstelle und der Konfiguration ab. Das bedeutet nicht, dass ein Angreifer automatisch sämtliche Ende-zu-Ende-verschlüsselten Inhalte lesen kann.

## Was hat GPT-6.2 Cyber entdeckt?

Laut OpenAIs Darstellung der Untersuchung analysierte das Modell die Firmware eines verbreiteten WLAN-Routers und fand eine Sicherheitslücke, die einem Angreifer in Reichweite des Funknetzes die vollständige Kontrolle über das Gerät ermöglichen könnte. Ein solches Szenario setzt nicht unbedingt physischen Zugang zum Inneren eines Gebäudes voraus.

In einer anderen Untersuchung setzte GPT-6.2 Cyber die Analyse einer mit dem Internet verbundenen Unternehmensfirewall fort, nachdem das frühere GPT-6 Cyber nur begrenzte Fortschritte erzielt hatte. Innerhalb von ungefähr zwei Stunden identifizierte es einen Weg zur Umgehung der Authentifizierung.

Die gefundenen Schwachstellen betreffen die Möglichkeit, Befehle mit hohen Berechtigungen auszuführen. Root bezeichnet in vielen von Unix oder Linux abgeleiteten Systemen die privilegierteste Zugriffsart. Je nach Architektur und Schutzmechanismen können solche Berechtigungen Änderungen an Einstellungen, Dateien und am Verhalten des Geräts ermöglichen.

OpenAI gibt in der Beschreibung dieser Demonstration nicht an, dass dieselben Schwachstellen bereits für Angriffe auf Kunden genutzt wurden. Daher darf die Entdeckung einer Schwachstelle nicht mit der Kompromittierung eines Kundennetzwerks gleichgesetzt werden.

## KI analysiert inzwischen auch kompilierten Programmcode

Firmware ist in ein Gerät eingebettete Software. Nutzer installieren sie meistens als fertige Datei des Herstellers und haben keinen Zugriff auf den Quellcode.

OpenAI erklärt, GPT-6.2 Cyber könne kompilierte Binärprogramme auch ohne Quellcode untersuchen. In einem Test erstellte und validierte das Modell einen Sicherheitsfix für die Router-Firmware, einschließlich einer Überprüfung am Gerät selbst, dass der zuvor getestete Angriff nicht mehr erfolgreich war.

Solche Fähigkeiten sind wichtig für den Schutz älterer Geräte und Infrastrukturen, für die keine aktive Herstellerunterstützung mehr besteht. Allerdings gilt: **Die erfolgreiche Prüfung eines Fixes gegen ein einzelnes Problem beweist nicht, dass die veränderte Firmware in allen anderen Punkten sicher ist.** Nicht autorisierte oder inoffizielle Updates können Funktionen beeinträchtigen oder Geräte vollständig unbrauchbar machen. Nutzern wird deshalb empfohlen, geprüfte Herstellerupdates und unterstützte Verfahren zu verwenden.

{{< support1 >}}

## Wie viel erfolgreicher ist das neue Modell?

OpenAI verglich die Modelle in der Sicherheitstestumgebung ExploitGym. Ziel ist die Überprüfung, ob ein Modell eine vorgegebene Schwachstelle in einem streng definierten System ausnutzen kann. Dies ist keine Messung der Angriffswahrscheinlichkeit bei einem beliebigen realen Gerät.

| Modell | Erfolgsquote in der standardmäßigen ExploitGym-Umgebung |
|---|---:|
| GPT-6 Cyber | 50,2 % |
| GPT-6.2 Astra | 65,7 % |
| GPT-6.2 Cyber | 78,3 % |

Mit zusätzlichen Sicherheitsmechanismen erreichte das neue Modell eine Erfolgsquote von 75,4 Prozent. Dies entspricht einem Rückgang von nur 2,9 Prozentpunkten gegenüber der Standardkonfiguration. Beim früheren GPT-6 Cyber betrug der Rückgang 13,7 Prozentpunkte.

Die zusätzlichen Schutzmaßnahmen umfassen Mechanismen, die in produktiv eingesetzter Software üblich sind. Das Ergebnis verdeutlicht, warum mehrschichtige Verteidigung und das rechtzeitige Schließen von Sicherheitslücken auch dann wichtig bleiben, wenn ein System bereits Schutzmechanismen einsetzt, die eine Ausnutzung erschweren.

OpenAI stufte das Modell innerhalb seines eigenen Preparedness Frameworks hinsichtlich seiner Cyberfähigkeiten als kritisch ein. Das ist eine interne Beurteilung von Fähigkeiten und Sicherheitsrichtlinien und kein Nachweis dafür, dass jede öffentlich verfügbare dialogbasierte KI ein uneingeschränktes Angriffswerkzeug darstellt.

## Was unternimmt OpenAI beim Zugang?

Das Unternehmen beschreibt das Programm Daybreak, einschließlich Sicherheitsprogrammen für defensive Forschung und kontrollierte Nutzung fortgeschrittener Fähigkeiten. Besonderes Augenmerk gilt dem Missbrauch über kompromittierte Konten, dem Einsatz der Modelle für unbefugte Aktivitäten und der Übertragung von Fähigkeiten auf Modelle mit schwächeren Schutzmechanismen.

OpenAI betont auch die Möglichkeit, KI zum Auffinden von Softwareproblemen einzusetzen, bevor Angreifer sie ausnutzen. Dieselbe technische Fähigkeit kann Verteidigern helfen und gefährlich werden, wenn Unbefugte Zugang dazu erhalten.

Deshalb sind Zugangsbeschränkungen, die Überprüfung von Nutzern und Sicherheitskontrollen der Aktivitäten wichtig, vor allem wenn Modelle Netzwerkgeräte autonom analysieren können.

## Was bedeutet das für Privatanwender?

Die Veröffentlichung von OpenAI ist kein Grund, darauf zu schließen, dass der eigene Router gehackt wurde. Sie bietet Nutzern jedoch einen guten Anlass, die Sicherheit ihrer Geräte zu überprüfen:

* Ermitteln Sie Hersteller, Modell und Firmware-Version über die offizielle Benutzeroberfläche oder Dokumentation.
* Prüfen Sie, ob offizielle Sicherheitsupdates verfügbar und automatische Updates aktiviert sind, sofern das Gerät diese Funktion unterstützt.
* Ändern Sie voreingestellte Administrator-Zugangsdaten, falls sie noch aktiv sind, und verwenden Sie ein langes, eindeutiges Passwort.
* Deaktivieren Sie den Fernzugriff auf die Administration aus dem Internet, wenn er nicht benötigt wird.
* Nutzen Sie modernen WLAN-Schutz mit WPA2 oder WPA3 und trennen Sie Gast- oder IoT-Geräte, sofern das Gerät dies ermöglicht.
* Wird der Router von einem Telekommunikationsanbieter bereitgestellt, klären Sie mit diesem, ob er die Firmware wartet und welche Nutzereinstellungen zugänglich sind.

Wenn die Administrationsoberfläche eines Routers ausschließlich über HTTP erreichbar ist, ist der Datenverkehr zwischen Browser und Oberfläche nicht durch TLS geschützt. Das Risiko hängt von der Erreichbarkeit der Oberfläche, dem lokalen Netzwerk und dessen Nutzern ab. Dies allein ist kein Nachweis unbefugten Zugriffs. Unterstützt das Gerät HTTPS, sollten die offiziellen Aktivierungsanleitungen befolgt und die Administrationsoberfläche nicht dem öffentlichen Internet ausgesetzt werden.

## Was bedeutet das für Unternehmen?

Unternehmensfirewalls werden nicht selten jahrelang genutzt, da ein Austausch Kosten, Konfigurationsänderungen und mögliche Dienstunterbrechungen mit sich bringt. Der Schutz endet daher nicht mit dem Kauf eines neuen Geräts.

Organisationen sollten ihre Netzwerkgeräte inventarisieren, offizielle Sicherheitsmeldungen der Anbieter verfolgen, administrativen Zugang beschränken, ungewöhnliche Konfigurationsänderungen überwachen und Geräte, deren Unterstützung ausgelaufen ist, rechtzeitig ersetzen. Wichtig sind auch Konfigurationssicherungen sowie eine Überwachung, die nicht ausschließlich von dem überwachten Gerät selbst abhängt.

Bei Verdacht auf eine Kompromittierung der Netzwerkausrüstung sollte nach einem genehmigten Vorfallreaktionsplan vorgegangen werden, wobei relevante Aufzeichnungen zu sichern sind.

{{< support2 >}}

## Unsere Einschätzung (Metaadvisor)

* Ein Modell für Sicherheitsforschung kann die Zeit zum Auffinden bestimmter Schwachstellen erheblich verkürzen.
* Router und Firewalls sind nicht automatisch sicher, nur weil sie dem Schutz von Netzwerken dienen.
* Das Testergebnis liefert keine Angabe zur Zahl kompromittierter Geräte in der realen Welt.
* Der Zugriff auf fortgeschrittene Cyber-KI-Modelle, die Kontrolle von Werkzeugen und die Genehmigung von Aktivitäten sind ebenso wichtig wie die technische Leistungsfähigkeit selbst.
* Die wichtigste Verteidigungsmaßnahme bleibt das rechtzeitige Erkennen und Beheben konkreter Schwachstellen in Verbindung mit mehrschichtigem Schutz.

Die Entwicklung von KI-Systemen für die Cybersicherheitsforschung beschleunigt auch die Arbeit von Fachleuten, die Infrastruktur schützen. Die Herausforderung besteht darin, sicherzustellen, dass sich die Zeit zwischen dem Auffinden einer Schwachstelle und ihrer Behebung mindestens ebenso schnell verkürzt wie die Zeit, die zum Finden solcher Schwachstellen erforderlich ist.

**Folgen Sie Metaadvisor.eu für unabhängige Nachrichten und Analysen zu Technologie, künstlicher Intelligenz, Kryptowerten und Wirtschaft.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Die Ergebnisse beziehen sich auf kontrollierte Untersuchungen und Tests von OpenAI. Sie bestätigen weder einen tatsächlichen Angriff auf Nutzer noch erlauben sie eine Einschätzung der Wahrscheinlichkeit einer Kompromittierung einzelner Geräte.

<!-- Redaktionelle Quellen (werden im Text nicht angezeigt):
https://openai.com/index/introducing-gpt-6-2-cyber/
https://deploymentsafety.openai.com/gpt-6-2-cyber/gpt-6-2-cyber.pdf
-->
