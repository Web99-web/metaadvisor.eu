---
title: "Kritische Vite-Schwachstelle zum Diebstahl von Codex-, Claude- und Cloud-Zugangsdaten ausgenutzt"
slug: "vite-kritische-schwachstelle-codex-claude-2026-12-14"
date: "2026-12-14T21:00:00Z"
category: "cybersecurity"
translationKey: "vite-credentials-vulnerability-2026-12-14"
editorial_source: "Lupovis; The Hacker News; Red Hat Security; CISA"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/hack/Vite-Vulnerability.jpg"
featured_image: "/images/hack/Vite-Vulnerability.jpg"
image: "/images/hack/Vite-Vulnerability.jpg"
thumbnail: "/images/hack/Vite-Vulnerability.jpg"
image_alt: "Illustration der kritischen Vite-Schwachstelle und der Gefährdung von Codex- und Claude-Zugangsdaten."
image_credit: "Metaadvisor.eu"
tags: ["Vite", "Cybersecurity", "Codex", "Claude Code", "AI", "Cloud Security"]
description: "Die kritische Vite-Schwachstelle CVE-2026-140097 wird aktiv zum Diebstahl von Zugangsdaten für KI-Entwicklungswerkzeuge und Cloud-Dienste ausgenutzt."
summary: "Die kritische Vite-Schwachstelle CVE-2026-140097 wird aktiv zum Diebstahl von Zugangsdaten für KI-Entwicklungswerkzeuge und Cloud-Dienste ausgenutzt."
categories: ["cybersecurity"]
localization_review_sha256: "617e7a72c49baa8aad841d672e31dde2d4c92322351238b617c16e6da9d696a4"
---

*Das Titelbild dient der Illustration.*

**Cyberangreifer nutzen aktiv eine kritische Sicherheitslücke im beliebten Entwicklungswerkzeug Vite aus, um auf Computer von Entwicklern zuzugreifen und Authentifizierungsdaten von KI-Entwicklungswerkzeugen wie OpenAI Codex, Anthropic Claude Code und Google Gemini CLI zu stehlen. Die als CVE-2026-140097 bezeichnete Schwachstelle erhielt eine Sicherheitsbewertung von 9,1 von maximal 10 Punkten.**

Sicherheitsforscher des Unternehmens Lupovis identifizierten eine Kampagne, die auf über ein Netzwerk erreichbare Entwicklungsumgebungen abzielt. Die Angreifer versuchen, Schadcode zu installieren, der ihnen unbefugten Zugriff auf sensible Daten und die Ausführung von Befehlen auf betroffenen Computern ermöglicht.

Besonders besorgniserregend ist, dass zu den wichtigsten Zielen die Zugangsdaten von KI-Werkzeugen gehören, die zunehmend für die Entwicklung, Wartung und automatisierte Veröffentlichung von Software eingesetzt werden.

## Was ist Vite und wer verwendet es?

Vite ist ein Open-Source-Entwicklungswerkzeug, das eine schnellere Entwicklung moderner Webanwendungen ermöglicht. Es wird häufig in Projekten verwendet, die auf React, Vue und Svelte basieren.

Zu seinen Nutzern zählen selbstständige Entwickler, Technologieunternehmen und Entwicklungsteams, die Websites, Geschäftsanwendungen und digitale Plattformen erstellen.

Die Schwachstelle betrifft aktive, über ein Netzwerk erreichbare Entwicklungsserver. Laut der Sicherheitsanalyse von Red Hat sind fertiggestellte statische Produktionswebsites von dieser konkreten Sicherheitslücke nicht unmittelbar betroffen.

Eine Kompromittierung eines Entwicklungscomputers kann jedoch auch Folgen für Produktionssysteme haben, wenn darauf Zugangsdaten zur Veröffentlichung und Wartung von Anwendungen gespeichert sind.

{{< support1 >}}

## Angreifer haben KI-Abonnements, Zugriffstoken und Entwicklerkonten im Visier

Zu den identifizierten Zielen gehören:

- OpenAI Codex
- Anthropic Claude Code
- Google Antigravity
- Google Gemini CLI
- OpenCode
- OpenClaw

Durch den Diebstahl von Authentifizierungsdaten können Angreifer möglicherweise Abonnements, API-Ressourcen und Entwicklerkonten der Opfer unbefugt nutzen.

Je nach erteilten Berechtigungen kann ein kompromittierter Zugang auch Quellcode-Repositories, Cloud-Infrastruktur und andere verbundene Geschäftsdienste umfassen.

Wichtig ist, dass sich die Schwachstelle im Vite-Entwicklungsserver befindet und nicht unmittelbar in Codex, Claude oder anderen angegriffenen KI-Werkzeugen.

## US-Sicherheitsbehörde verlangt dringende Aktualisierung

Die US-Behörde für Cybersicherheit und Infrastruktursicherheit (CISA) hat CVE-2026-140097 in ihren Katalog bekannter, aktiv ausgenutzter Sicherheitslücken aufgenommen.

US-Bundesbehörden erhielten eine Frist bis zum 14. Dezember 2026, um die Sicherheitskorrekturen einzuspielen.

Die Aufnahme in den Katalog ist besonders bedeutsam, da sie bestätigt, dass es sich nicht nur um eine theoretische Angriffsmöglichkeit, sondern um eine bereits ausgenutzte Sicherheitslücke handelt.

## Sind automatisierte Sicherheitswarnungen ausreichend?

Entwicklungsteams verlassen sich häufig auf automatisierte Systeme, die Softwareabhängigkeiten analysieren und vor bekannten Sicherheitslücken warnen.

Das Ausbleiben einer Sicherheitswarnung bedeutet jedoch nicht zwangsläufig, dass ein Projekt keine verwundbare Komponente enthält. Warnungen hängen von der Verfügbarkeit von Sicherheitsdaten, der Repository-Konfiguration, den installierten Paketversionen und weiteren technischen Faktoren ab.

Bei kritischen Schwachstellen müssen daher die tatsächlich installierten Softwareversionen überprüft werden, statt sich ausschließlich auf automatisierte Meldungen zu verlassen.

{{< support2 >}}

## Wie kann man sich schützen?

Vite-Nutzern wird empfohlen, die installierten Versionen zu prüfen und die offiziellen Sicherheitsupdates einzuspielen. Entwicklungsserver sollten ohne begründeten Bedarf nicht über nicht vertrauenswürdige Netzwerke erreichbar sein.

Bei Anzeichen einer Kompromittierung sollte die betroffene Umgebung isoliert werden. Kompromittierte Sitzungen sind zu widerrufen, Zugangsdaten zu erneuern und Aktivitäten in verbundenen Entwickler- und Cloud-Konten zu überprüfen.

Eine bloße Aktualisierung verwundbarer Software reicht nicht aus, wenn ein Angreifer bereits unbefugten Zugriff erlangt hat.

## Unsere Einschätzung (Metaadvisor)

* **KI-Entwicklungswerkzeuge werden zu immer attraktiveren Zielen für Cyberangriffe.**
* **Die Kompromittierung eines einzigen Entwicklungscomputers kann mehrere miteinander verbundene Projekte gefährden.**
* **Automatisierte Sicherheitswarnungen ersetzen keine regelmäßige Prüfung der tatsächlich installierten Softwarekomponenten.**
* **Der Diebstahl von Zugangsdaten kann nicht nur zum Verlust von Informationen, sondern auch zur unbefugten Nutzung von KI-Ressourcen führen.**
* **Entwicklungs- und Produktionsumgebungen sollten angemessen voneinander isoliert werden.**
* **KI-Automatisierung sollte nur die zur Ausführung konkreter Aufgaben erforderlichen Berechtigungen erhalten.**

Da künstliche Intelligenz einen immer größeren Teil des Entwicklungsprozesses übernimmt, wird die Sicherheit von KI-Entwicklerkonten ebenso wichtig wie die Sicherheit traditioneller Geschäfts- und Cloud-Systeme.

**Folgen Sie Metaadvisor.eu für weitere unabhängige Nachrichten und Analysen zu künstlicher Intelligenz, Cybersicherheit und Technologie.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Hinweis:** Dieser Inhalt dient Informationszwecken. Das Vorhandensein einer verwundbaren Komponente ist nicht automatisch ein Beleg dafür, dass ein bestimmtes System kompromittiert wurde.
