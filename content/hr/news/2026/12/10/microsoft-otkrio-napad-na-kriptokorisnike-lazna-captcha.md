---
title: Microsoft otkrio napad na kriptokorisnike putem lažne CAPTCHA provjere i AI agenta
slug: microsoft-otkrio-napad-na-kriptokorisnike-lazna-captcha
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
image_alt: Microsoft otkrio napad na kriptokorisnike putem lažne CAPTCHA provjere i AI agenta
image_credit: Metaadvisor.eu
tags:
- Microsoft
- Cybersecurity
- Artificial Intelligence
- Crypto Security
description: Lažna CAPTCHA navodi korisnika na izvršavanje naredbe koja instalira zlonamjernu ekstenziju nazvanu PDF Viewer. Napad nema veze s otvaranjem PDF dokumenata.
summary: Lažna CAPTCHA navodi korisnika na izvršavanje naredbe koja instalira zlonamjernu ekstenziju nazvanu PDF Viewer. Napad nema veze s otvaranjem PDF dokumenata.
categories:
- crypto
localization_review_sha256: "3f408c9b82f50e3ac7a1f5490e55d054bdf1c3953f236094c0f0db02613e0aa4"
---

*Naslovna slika je ilustrativna.*

**Microsoftovi sigurnosni istraživači otkrili su kampanju koja cilja korisnike kriptovaluta kombiniranjem lažne CAPTCHA provjere, zlonamjerne ekstenzije preglednika i legitimnog AI programskog agenta OpenCode. Zaraza u ovom slučaju nema nikakve veze s otvaranjem, pregledavanjem, izradom ili uređivanjem PDF dokumenata. Naziv „PDF Viewer” služi samo kao paravan za zlonamjerni softver.**

Microsoft Threat Intelligence 8. prosinca 2026. objavio je rezultate istraživanja napada koji koristi tehniku socijalnog inženjeringa poznatu kao ClickFix. Napadači ne koriste samo unaprijed pripremljeni zlonamjerni kod, nego zloupotrebljavaju i postojeće alate umjetne inteligencije za izvršavanje zadataka na kompromitiranim računalima.

## Kako korisnik postaje žrtva napada?

Kampanja započinje na kompromitiranim web-stranicama koje privlače korisnike zainteresirane za cijene i trgovanje kriptovalutama. Posjetitelju se prikazuje lažna CAPTCHA provjera koja oponaša poznato sigurnosno sučelje. Za razliku od uobičajene provjere, tijekom koje korisnik primjerice označava slike autobusa ili bicikala, lažna provjera prikazuje upute za korištenje tipkovnice i izvršavanje naredbe u Windowsima.

Sam klik na lažnu CAPTCHA provjeru nije dovoljan za zarazu u ovom konkretnom napadu. Zaraza započinje kada korisnik, vjerujući da završava sigurnosnu provjeru, pokrene zlonamjernu računalnu naredbu. Napadači tada mogu automatski instalirati dodatne komponente bez uobičajenog korisničkog odobrenja instalacije ekstenzije.

| Faza | Što se događa |
|---|---|
| Lažna CAPTCHA | Korisnik vidi navodnu sigurnosnu provjeru |
| Dodatne upute | Korisnika se navodi na izvršavanje računalne naredbe |
| Početak zaraze | Pokreće se zlonamjerni instalacijski program |
| PDF Viewer | Ekstenzija se automatski instalira bez uobičajenog odobrenja |
| AI agent | Legitimni alat zloupotrebljava se za zadatke napadača |

## Zaraza nema veze s PDF dokumentima – naziv PDF Viewer samo je paravan

Korisnika nitko ne pita želi li instalirati PDF Viewer. Instalacija se odvija automatski nakon izvršavanja zlonamjerne naredbe, pa korisnik može biti potpuno nesvjestan da je na njegov uređaj instaliran dodatni softver.

Napadači su zlonamjernu ekstenziju nazvali „PDF Viewer” kako bi ostavila dojam uobičajenog i bezopasnog alata te smanjila mogućnost da korisnik posumnja na zlonamjerni softver. Microsoftovi istraživači utvrdili su da analizirana ekstenzija uopće ne sadrži funkcionalnost za pregledavanje PDF dokumenata. Napad može zahvatiti korisničke profile preglednika Google Chrome, Microsoft Edge, Brave i Opera.

**PDF dokument nije uzrok zaraze, a za izvođenje ovog napada korisnik ne mora otvoriti niti izraditi ijednu PDF datoteku.**

{{< support1 >}}

## Zašto je zlouporaba AI agenta posebno zabrinjavajuća?

OpenCode je legitiman alat namijenjen programiranju i automatizaciji rada sa softverom. Napadači ga u ovom slučaju koriste za neovlaštene zadatke na već kompromitiranim uređajima. Umjesto da se oslanjaju isključivo na unaprijed definirane funkcije zlonamjernog programa, mogu prilagođavati aktivnosti AI agenta. Među ugroženim podacima mogu se naći kolačići preglednika i aktivne korisničke sesije.

Microsoft je identificirao i mehanizam koji periodično obnavlja zlonamjerne komponente. Zbog toga samo uklanjanje sumnjive ekstenzije preglednika nije dovoljno za potpuno čišćenje uređaja.

## Kako prepoznati pokušaj napada?

Legitimna CAPTCHA provjera ne zahtijeva otvaranje PowerShella, Windowsova prozora za izvršavanje naredbi niti pokretanje sadržaja kopiranog u međuspremnik. Ako internetska stranica zahtijeva takve radnje, potrebno je odmah prekinuti postupak i zatvoriti stranicu.

Korisnici bi trebali redovito ažurirati operativni sustav i sigurnosne alate. Ako postoji sumnja da je uređaj kompromitiran, potrebno je izolirati ga, provesti sigurnosnu provjeru te s drugog pouzdanog uređaja opozvati aktivne sesije, promijeniti lozinke i provjeriti račune na kriptomjenjačnicama, elektroničke pošte i drugih financijskih servisa.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

Ovaj slučaj pokazuje kako napadači kombiniraju povjerenje korisnika u poznata internetska sučelja s novim mogućnostima umjetne inteligencije. Posebno zabrinjava mogućnost zlouporabe legitimnih AI agenata za automatizaciju aktivnosti na kompromitiranim računalima. Sigurnosna upozorenja moraju jasno razlikovati stvarni način zaraze od naziva kojim se zlonamjerni softver prikriva. U ovom slučaju opasnost nije PDF dokument, nego lažna sigurnosna provjera koja navodi korisnika na izvršavanje zlonamjerne naredbe.

**Pratite Metaadvisor.eu za više neovisnih vijesti i analiza o umjetnoj inteligenciji, tehnologiji, poslovanju i financijskim tržištima.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Sadržaj je informativan i ne predstavlja financijski, investicijski ni pravni savjet.
