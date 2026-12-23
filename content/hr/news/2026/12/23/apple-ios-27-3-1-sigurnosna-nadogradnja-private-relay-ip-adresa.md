---
title: "Apple objavio iOS 27.3.1: tri sigurnosne ranjivosti, mogući ciljani napadi i otkrivanje IP adrese unatoč Private Relayu"
slug: "apple-ios-27-3-1-sigurnosna-nadogradnja-private-relay-ip-adresa"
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
image_alt: "Ilustracija sigurnosne nadogradnje iOS 27.3.1 za Apple uređaje."
image_credit: "Metaadvisor.eu"
tags: ["Apple", "iPhone", "iOS 27.3.1", "iPadOS", "MobileBackup", "BoringSSL", "WebKit", "Private Relay", "CVE-2026-145459", "CVE-2026-114015", "CVE-2026-145443", "Cybersecurity", "Privacy"]
description: "Appleov iOS 27.3.1 ispravlja tri ranjivosti, uključujući moguću prethodnu ciljanu zloupotrebu MobileBackupa i problem otkrivanja IP adrese uz Private Relay."
summary: "Appleov iOS 27.3.1 ispravlja tri ranjivosti, uključujući moguću prethodnu ciljanu zloupotrebu MobileBackupa i problem otkrivanja IP adrese uz Private Relay."
categories: ["hack"]
localization_review_sha256: "2bae65a85b0cb00c00358e6d5b171222185a90f1f0b5d2561950a7034d04463a"
---

*Naslovna slika je ilustrativna.*

**Apple je 21. prosinca 2026. objavio sigurnosnu nadogradnju iOS 27.3.1 i iPadOS 27.3.1 koja ispravlja tri sigurnosne ranjivosti. Za jednu od njih kompanija navodi da je možda već bila iskorištena u iznimno sofisticiranom napadu usmjerenom na konkretne pojedince. Druga se odnosi na provjeru sigurnosnih certifikata, dok treća može omogućiti otkrivanje stvarne IP adrese korisnika čak i kad koristi iCloud Private Relay.**

Ovo upozorenje ne znači da je Appleova centralna baza podataka hakirana niti da su svi iPhone uređaji kompromitirani. Radi se o različitim propustima u softveru uređaja i uobičajenoj preporuci korisnicima da što prije primijene službenu nadogradnju namijenjenu njihovom modelu.

## Koje su tri sigurnosne ranjivosti?

| Oznaka | Komponenta | Moguća posljedica prema Appleu |
|---|---|---|
| CVE-2026-145459 | MobileBackup | Izvršavanje proizvoljnog koda pri obradi zlonamjerno oblikovane baze podataka; moguća prethodna ciljana zloupotreba |
| CVE-2026-114015 | BoringSSL | Mogućnost presretanja mrežnog prometa zbog neispravne provjere certifikata u određenim mrežnim uvjetima |
| CVE-2026-145443 | WebKit | Otkrivanje stvarne IP adrese unatoč korištenju Private Relaya |

CVE oznake služe jednoznačnom identificiranju ranjivosti. Sama dodjela CVE oznake ne govori koliko je korisnika pogođeno, je li nešto već iskorišteno ni postoje li načini zaštite.

## MobileBackup: zašto sigurnosne kopije mogu biti sigurnosni rizik?

MobileBackup je komponenta koja sudjeluje u obradi podataka povezanih sa sigurnosnim kopijama uređaja. Apple navodi problem obrade posebno oblikovane SQLite baze koji bi mogao omogućiti izvršavanje koda. SQLite je format i sustav za lokalnu bazu podataka koji koriste brojne aplikacije.

Posebno je važno upozorenje da je problem možda bio iskorišten u vrlo sofisticiranom napadu na konkretne osobe na verzijama prije iOS-a 27.3. Apple ne navodi identitet potencijalnih žrtava niti broj napada. U sigurnosnoj objavi istraživači Maddie Stone iz OpenAI-ja i Bill Marczak iz Citizen Laba navedeni su među zaslužnima za otkrivanje problema.

Ovo nije preporuka korisnicima da prestanu izrađivati sigurnosne kopije. Sigurnosna kopija po službenom postupku važna je za očuvanje podataka. Ranjivost je razlog za ažuriranje komponente i oprez s neprovjerenim datotekama ili postupcima obnove.

## BoringSSL: može li netko presresti šifrirani promet?

BoringSSL je kriptografska biblioteka koja među ostalim omogućuje uspostavljanje sigurnih mrežnih komunikacija. Prilikom otvaranja internetske stranice putem HTTPS-a uređaj provjerava sigurnosni certifikat kako bi utvrdio komunicira li s pravim poslužiteljem.

Apple navodi nedostatak u provjeri certifikata zbog kojeg bi napadač s odgovarajućim pristupom mreži potencijalno mogao presresti promet.

Važno je razlikovati tu mogućnost od zaključka da bilo koja osoba na istoj Wi-Fi mreži može čitati sve podatke. Potrebni su odgovarajući uvjeti i mogućnost iskorištavanja konkretne ranjivosti. Dodatne zaštite i end-to-end šifriranje određenih aplikacija također mogu ograničiti posljedice.

Zasluga za prijavu uključuje istraživače povezane sa Substrateom, OpenAI Codex Securityjem i Anthropic Researchom. Appleova nadogradnja rješava konkretan nedostatak. Korisnicima se ne preporučuje isključivanje provjere certifikata radi zaobilaženja upozorenja.

{{< support1 >}}

## WebKit i iCloud Private Relay: kada skrivena IP adresa postane vidljiva

Treća ranjivost, CVE-2026-145443, posebno je važna korisnicima iCloud+ usluge koji koriste Private Relay. WebKit je browser engine, tehnologija za prikaz i obradu internetskih stranica koja se koristi u Safariju i drugim aplikacijama.

Private Relay osmišljen je kako bi smanjio mogućnost povezivanja identiteta korisnika, njegove stvarne IP adrese i odredišta internetskog prometa. U podržanim okolnostima promet se prosljeđuje preko dvaju odvojenih posredničkih sustava, tako da jedna strana ne mora imati uvid i u stvarnu IP adresu i u odredišnu stranicu.

To nije potpuni VPN za sve aplikacije i sav promet na uređaju. Zaštita ovisi o vrsti prometa, aplikaciji, mrežnim postavkama i dostupnosti usluge.

Ranjivost koju Apple opisuje može dovesti do toga da internetska stranica sazna stvarnu IP adresu čak i kada je Private Relay aktiviran. Istraživači Talal Haj Bakry i Tommy Mysk iz Myska navedeni su u sigurnosnoj objavi za WebKit.

IP adresa sama po sebi najčešće ne otkriva preciznu kućnu adresu korisnika. Može omogućiti procjenu geografske lokacije, identifikaciju mreže ili operatera i, zajedno s drugim informacijama, povezivanje aktivnosti s uređajem ili korisničkim profilom.

## Problem s Private Relayem bio je poznat i prije prosinačke nadogradnje

Mysk je 4. kolovoza 2026. objavio tehničku analizu problema s WebKitom koji su utjecali na proxy preglednike na Appleovim uređajima i iCloud Private Relay. Istraživanje je započelo nakon prijave DNS curenja korisnika preglednika Psylo, a otkriveni su i slučajevi mogućeg otkrivanja izvorne IP adrese.

U javnoj raspravi tijekom kolovoza istraživači su dodatno objasnili kako su postupili s objavom sigurnosnih nalaza. Prema medijskom izvještaju o ponovljenom nalazu Myska, iOS 27.3 objavljen 14. prosinca 2026. ponovno je donio mogućnost otkrivanja izvorne IP adrese preko WebTransporta, tehnologije za komunikaciju preglednika s poslužiteljem. Sigurnosno izdanje od 21. prosinca sadrži CVE-2026-145443.

| Datum | Razvoj događaja |
|---|---|
| 4. kolovoza 2026. | Mysk objavljuje analizu DNS i IP curenja u WebKitu |
| 25. kolovoza 2026. | Mysk dodatno objašnjava pristup objavi ranjivosti |
| 14. prosinca 2026. | iOS 27.3; istraživači prijavljuju ponovni problem s Private Relayem, prema medijskom izvještaju |
| 21. prosinca 2026. | Apple objavljuje nadogradnju koja ispravlja CVE-2026-145443 |

Nije opravdano sve probleme iz kolovoške analize proglasiti jednom jedinom ranjivošću ili zaključiti da su svi u cijelosti riješeni istom prosinačkom zakrpom. Riječ je o povezanim nalazima koji zahtijevaju razlikovanje konkretnih komponenti i sigurnosnih popravaka.

## Zašto se pojavljuju obavijesti da Private Relay nije aktivan?

Neki korisnici povremeno vide poruku da iCloud Private Relay nije dostupan, da je isključen za određenu mrežu ili da je ponovno aktiviran. Takve obavijesti mogu nastati zbog promjene Wi-Fi ili mobilne mreže, ograničenja mrežnog operatera, privremene nedostupnosti usluge ili postavke ograničavanja praćenja IP adrese.

**Obavijest o promjeni dostupnosti Private Relaya nije sama po sebi dokaz da je netko iskoristio ranjivost CVE-2026-145443.** Jednako tako, oznaka da je Private Relay aktivan nije dokaz da prije sigurnosnog popravka nije postojala mogućnost curenja IP adrese.

Korisnik koji je tijekom proteklih mjeseci više puta vidio takve poruke ima opravdan razlog provjeriti postavke i ažurirati uređaj. Ako se obavijesti nastave i nakon ažuriranja, potrebno je provjeriti mrežu i službeni status Appleovih usluga. Ne treba samo na temelju tih obavijesti zaključiti da je riječ o ciljanom napadu ili nadzoru.

## Koji su uređaji obuhvaćeni?

Appleova obavijest za iOS 27.3.1 obuhvaća iPhone 11 i novije modele te odgovarajuće generacije iPada: iPad Pro 12,9 inča od četvrte generacije, iPad Pro 11 inča od druge generacije, iPad Air od četvrte generacije, iPad od devete generacije i iPad mini od šeste generacije. Za neke starije uređaje i druge operacijske sustave Apple je objavio zasebne nadogradnje. Ne moraju svi uređaji dobiti istu verziju ili potpuno isti skup sigurnosnih popravaka.

Najsigurnije je provjeriti dostupnu nadogradnju unutar postavki vlastitog uređaja, odnosno odabrati Settings (Postavke), General (Općenito), Software Update (Ažuriranje softvera).

Ako je na uređaju velika količina fotografija, videozapisa i drugih podataka, razumno je prije nadogradnje napraviti provjerenu sigurnosnu kopiju, provjeriti slobodan prostor i spojiti uređaj na napajanje i pouzdan Wi-Fi. Tijekom nadogradnje potrebno je prihvatiti prikazane uvjete korištenja ako ih Apple zatraži. Uobičajena nadogradnja ne zahtijeva da korisnik preda lozinku ili kod trećoj osobi.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

* Appleov sigurnosni popravak nije dokaz masovnog kompromitiranja Appleovih korisničkih računa.
* Upozorenje o mogućoj prethodnoj ciljanoj zloupotrebi MobileBackupa dovoljno je ozbiljno da se preporuči brza primjena ažuriranja.
* Ranjivost Private Relaya važna je za korisnike koji su upravo radi zaštite stvarne IP adrese plaćali iCloud+.
* Promjene statusa Private Relaya imaju više mogućih uzroka. Bez tehničkih dokaza ne možemo ih povezati s napadom.
* Nadogradnje treba instalirati iz službenih postavki, a ne kroz poveznice iz neočekivanih poruka.

Sigurnosni alati mogu znatno poboljšati privatnost, ali ni sustav koji je posebno dizajniran kako bi sakrio IP adresu ne može biti izuzet od softverskih propusta. Zato je važna transparentnost proizvođača o otkrivenim nedostacima i brzina kojom ih ispravlja.

**Pratite Metaadvisor.eu za neovisne vijesti i analize tehnologije, umjetne inteligencije, kriptoimovine i poslovanja.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Appleova objava ne potvrđuje kompromitaciju svih uređaja. Povremeni gubitak dostupnosti Private Relaya sam po sebi nije dokaz iskorištavanja ranjivosti.

<!-- Urednički izvori (ne prikazuju se u tekstu):
https://support.apple.com/en-us/150281
https://support.apple.com/100100
https://mysk.blog/2026/08/04/webkit-proxy-icloud-private-relay-ip-leak/
https://mysk.blog/2026/08/25/responsible-disclosure/
https://120hertz.com/icloud-private-relay-leaks-real-ip-again-ios-27-3-webtransport-mysk-what-to-do/
-->
