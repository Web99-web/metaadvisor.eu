---
title: "Kibernetički napad na Mistral AI: ugroženi izvorni kod, dokumenti i pristupni ključevi korisnika"
slug: "mistral-ai-kiberneticki-napad-vibe-izvorni-kod-dokumenti-kljucevi-2026"
date: "2026-12-28T10:00:00Z"
category: "ai"
translationKey: "mistral-ai-vibe-sandbox-breach-2026"
editorial_source: "Cyberattaque.org, 27.12.2026.; AFP, 27.12.2026.; Reuters, 27.–28.12.2026.; The Hacker News, 28.12.2026.; Hacked.com, 27.12.2026.; Mistral AI, službena dokumentacija; GitHub, službena sigurnosna dokumentacija"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/Mistral-AI-Vibe-Sandbox-Breach.jpg"
featured_image: "/images/Mistral-AI-Vibe-Sandbox-Breach.jpg"
image: "/images/Mistral-AI-Vibe-Sandbox-Breach.jpg"
thumbnail: "/images/Mistral-AI-Vibe-Sandbox-Breach.jpg"
image_alt: "Kibernetički napad na Mistral AI: ugroženi izvorni kod, dokumenti i pristupni ključevi korisnika"
image_credit: "Metaadvisor.eu"
tags: ["Mistral AI", "Vibe Code", "Vibe Work", "AI Agents", "GitHub", "Cloud", "Cybersecurity", "Data Breach"]
description: "Mistral AI potvrdio je neovlašteni pristup Vibe radnim okruženjima iz studenoga. Izvorni kod, dokumenti i ključevi korisnika mogli su biti izloženi."
summary: "Mistral AI potvrdio je neovlašteni pristup Vibe radnim okruženjima iz studenoga. Izvorni kod, dokumenti i ključevi korisnika mogli su biti izloženi."
categories: ["ai"]
localization_review_sha256: "c904efed18c0981bbea6d2c04f0b97a9e82b09519cb0a9b4bbc0d6c9b232e857"
---

*Naslovna slika je ilustrativna.*

**Francuska kompanija Mistral AI, jedan od vodećih europskih proizvođača umjetne inteligencije, 27. prosinca 2026. potvrdila je kibernetički napad na dio svoje infrastrukture u oblaku. Neidentificirani napadač ostvario je neovlašteni pristup radnim okruženjima AI agenata Vibe. Potencijalno izloženi podaci uključuju izvorni kod privatnih GitHub repozitorija, povjerljive dokumente, povijest razgovora, API ključeve i druge pristupne podatke. Kompanija ne može precizno utvrditi koje je podatke napadač kopirao.**

Posebnu zabrinutost izaziva činjenica da se incident dogodio početkom studenoga, dok je javno potvrđen tek krajem prosinca.

## Od napada do obavijesti korisnicima prošlo je oko 50 dana

Prema obavijesti kompanije koju je objavio francuski specijalizirani portal Cyberattaque.org, neovlašteni pristup zahvatio je ograničen broj privremenih radnih okruženja kreiranih 3. i 4. studenoga 2026.

| Datum | Događaj |
|---|---|
| 3. i 4.11.2026. | Kreirana kompromitirana radna okruženja |
| 24.12.2026. | Dokumentirana obavijest pogođenom korisniku |
| 27.12.2026. | Mistral javno potvrđuje incident |
| 28.12.2026. | Dodatni međunarodni sigurnosni izvještaji |

Mistral navodi da je neovlašteni pristup zaustavljen unutar nekoliko sati, ukradeni sistemski pristupni podaci opozvani su, a pogođena radna okruženja stavljena izvan funkcije.

Međutim, nije javno precizirano kada je kompanija prvi put otkrila napad niti zašto je do dokumentirane obavijesti korisniku prošlo približno 50 dana.

## Napad na radna okruženja AI agenata Vibe

Incident se odnosi na određene funkcionalnosti proizvoda Vibe Code i Vibe Work.

Vibe Code namijenjen je programerima i omogućuje AI agentima pristup izvornom kodu, uređivanje datoteka, izvršavanje naredbi i rad s GitHub repozitorijima.

Vibe Work omogućuje izvršavanje složenijih poslovnih zadataka, analizu dokumenata, istraživanje i rad s povezanim aplikacijama.

Za izvršavanje određenih zadataka Mistral koristi takozvane sandboxes – privremena, izolirana računalna okruženja smještena u oblaku.

Takvo okruženje može sadržavati kopije korisničkih datoteka, programski kod i pristupne podatke potrebne AI agentu za izvršavanje zadatka.

Izolacija radnog okruženja trebala bi ograničiti sigurnosne rizike, ali incident pokazuje da ni takva arhitektura ne jamči potpunu zaštitu.

{{< support1 >}}

## Koji su podaci potencijalno ugroženi?

Ovisno o zadacima koje su korisnici povjerili AI agentima i konfiguraciji njihovih projekata, izloženi su mogli biti:

* izvorni kod privatnih GitHub repozitorija;
* poslovni dokumenti i povjerljive datoteke;
* sadržaj i povijest Vibe sesija;
* osobni i poslovni podaci;
* API ključevi;
* autentifikacijski tokeni;
* lozinke i drugi pristupni podaci pohranjeni unutar radnog okruženja.

Mistral je u obavijesti korisnicima naveo da ne može precizno potvrditi sadržaj svakog kompromitiranog okruženja niti utvrditi što je napadač stvarno kopirao.

Kompanija tvrdi da informacije podijeljene s Vibeom nakon 4. studenoga nisu zahvaćene ovim incidentom.

Ukupan broj pogođenih korisnika nije javno objavljen.

## Rizik se ne zaustavlja na Mistralovoj platformi

Posebno su osjetljivi pristupni ključevi i autentifikacijski tokeni koji AI agentima omogućuju povezivanje s drugim računalnim sustavima.

Ovisno o dodijeljenim ovlastima, kompromitacija takvih podataka mogla bi ugroziti:

* GitHub repozitorije;
* infrastrukturu u oblaku;
* baze podataka;
* sustave za automatizaciju poslovanja;
* vanjske API servise;
* internetske stranice i produkcijske aplikacije.

Brisanje kompromitiranog radnog okruženja ne znači automatski da su svi pristupni ključevi vanjskih servisa prestali vrijediti.

Zbog toga korisnici koji su primili sigurnosnu obavijest trebaju provjeriti i sustave izvan same Mistralove platforme.

## Dodatni problem: GitHub određene sigurnosne zapise čuva samo sedam dana

Prema službenoj dokumentaciji GitHub Enterprise Clouda, određeni zapisi o Git aktivnostima, među kojima su kloniranje repozitorija i slanje izmjena, standardno se čuvaju sedam dana.

Ako organizacija te zapise nije zasebno arhivirala, dio podataka potrebnih za naknadnu sigurnosnu istragu mogao je postati nedostupan znatno prije prosinačke obavijesti korisnicima.

To ne znači da su svi sigurnosni zapisi izgubljeni, ali pokazuje koliko je pravodobno obavještavanje korisnika važno za mogućnost utvrđivanja posljedica kibernetičkog napada.

## Europska tehnološka suverenost pred sigurnosnim izazovima

Mistral AI osnovan je 2023. godine u Parizu i pozicionirao se kao europska alternativa američkim i kineskim proizvođačima umjetne inteligencije.

U rujnu 2026. kompanija je objavila prikupljanje tri milijarde eura kapitala, uz procjenu vrijednosti nakon ulaganja veću od 21 milijarde eura.

Među kompanijama s kojima surađuje nalaze se Airbus, BMW, ASML, HSBC i CMA CGM. Mistral također surađuje s francuskim državnim institucijama na primjeni umjetne inteligencije.

Nema potvrde da su navedene kompanije ili državne institucije pogođene ovim incidentom.

Slučaj ipak pokazuje da europsko vlasništvo nad tehnološkom infrastrukturom i digitalna suverenost sami po sebi nisu jamstvo kibernetičke sigurnosti.

## Što Mistral preporučuje pogođenim korisnicima?

Kompanija korisnicima koji su primili obavijest preporučuje opoziv i zamjenu pristupnih podataka koji su se mogli nalaziti u kompromitiranim radnim okruženjima te provjeru neuobičajenih aktivnosti na korisničkim računima.

Dodatne preventivne mjere uključuju:

* provjeru aktivnosti na povezanim GitHub računima;
* pregled izmjena izvornog koda i korisničkih ovlasti;
* zamjenu potencijalno izloženih API ključeva;
* provjeru povezanih aplikacija i vanjskih servisa;
* neovisno arhiviranje sigurnosnih zapisa;
* ograničavanje pristupnih ovlasti AI agenata na minimum potreban za izvršavanje zadataka.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

Razvoj autonomnih AI agenata značajno mijenja prirodu kibernetičkih rizika.

Dok su korisnici nekada umjetnoj inteligenciji prvenstveno povjeravali pitanja i tekstualne upite, danas joj sve češće omogućuju pristup vlastitim računalnim sustavima, poslovnim dokumentima, programskom kodu i produkcijskoj infrastrukturi.

Kompromitacija jednog AI servisa stoga može imati posljedice daleko izvan same platforme.

* **Mistral je potvrdio neovlašteni pristup radnim okruženjima AI agenata.**
* Kompanija ne može precizno utvrditi koje je korisničke podatke napadač kopirao.
* Od početka studenoga do dokumentirane obavijesti korisniku prošlo je približno 50 dana.
* Pristupni ključevi vanjskih servisa mogu predstavljati dugotrajan sigurnosni rizik.
* Broj pogođenih korisnika, način kompromitacije i identitet napadača još nisu javno poznati.

U utrci između OpenAI-ja, Anthropica, Googlea, Mistrala i drugih proizvođača umjetne inteligencije ne bi trebalo vrednovati isključivo sposobnosti modela, brzinu izvršavanja zadataka ili cijenu pretplate.

Jednako važni kriteriji trebali bi biti sigurnost korisničkih podataka, transparentnost, mogućnost kontroliranja ovlasti AI agenata i brzina obavještavanja korisnika o sigurnosnim incidentima.

**Što više pristupa vlastitom poslovanju povjeravamo umjetnoj inteligenciji, to je važnije zadržati neovisnu kontrolu nad vlastitim sustavima, pristupnim ključevima, izvornim kodom i sigurnosnim kopijama.**

**Pratite Metaadvisor.eu za više neovisnih vijesti i analiza o umjetnoj inteligenciji, tehnologiji, poslovanju i financijskim tržištima.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Sadržaj je informativan i ne predstavlja financijski, investicijski ni pravni savjet.
