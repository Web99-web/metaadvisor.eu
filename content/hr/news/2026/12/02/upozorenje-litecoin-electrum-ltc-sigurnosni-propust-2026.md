---
title: "UPOZORENJE: Otkriven sigurnosni propust Litecoin novčanika - korisnici gube LTC pokušavajući ubrzati transakcije"
slug: "upozorenje-litecoin-electrum-ltc-sigurnosni-propust-2026"
date: "2026-12-02T23:05:00Z"
category: "crypto"
translationKey: "electrum-ltc-wallet-exploit-warning-2026"
editorial_source: "Litecoin Foundation; Electrum-LTC documentation; GitHub releases; The Defiant; The Crypto Times"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/crypto/LTC-warning-exploit.jpg"
featured_image: "/images/crypto/LTC-warning-exploit.jpg"
image: "/images/crypto/LTC-warning-exploit.jpg"
thumbnail: "/images/crypto/LTC-warning-exploit.jpg"
image_alt: "UPOZORENJE: Otkriven sigurnosni propust Litecoin novčanika - korisnici gube LTC pokušavajući ubrzati transakcije"
image_credit: "Metaadvisor.eu"
tags: ["Litecoin", "LTC", "Crypto Wallets", "Cybersecurity", "Exploit"]
description: "Litecoin Foundation upozorava na aktivno iskorištavanje propusta zastarjelih Electrum-LTC novčanika. Korisnici mogu izgubiti LTC pri pokušaju ubrzavanja transakcija."
summary: "Litecoin Foundation upozorava na aktivno iskorištavanje propusta zastarjelih Electrum-LTC novčanika. Korisnici mogu izgubiti LTC pri pokušaju ubrzavanja transakcija."
categories: ["crypto"]
localization_review_sha256: "3f77e85a1a1a5506e2284261a8e3b814c6e05683ee401d14fb2d03e9fae76bac"
---

*Naslovna slika je ilustrativna.*

**Litecoin Foundation upozorila je korisnike na aktivno iskorištavanje sigurnosnog propusta u zastarjelim verzijama digitalnog novčanika Electrum-LTC. Napadači mogu manipulirati prikazom nepotvrđenih transakcija, a korisnik pokušavajući ubrzati vlastitu uplatu može nenamjerno autorizirati prijenos sredstava na adresu napadača. Stvarni financijski gubici već su zabilježeni.**

Litecoin Foundation objavila je 1. prosinca 2026. u 21:09 sati prema srednjoeuropskom vremenu sigurnosno upozorenje korisnicima digitalnog novčanika Electrum-LTC, pozivajući ih da odmah prestanu koristiti zastarjele verzije aplikacije. Prema objavljenim informacijama, riječ je o poznatom sigurnosnom propustu visoke ozbiljnosti koji se aktivno iskorištava u stvarnim napadima. Zaklada je potvrdila da su pojedini korisnici već izgubili sredstva, ali nije objavila ukupan broj oštećenih korisnika niti vrijednost ukradenih kriptovaluta. Posebno je zabrinjavajuće što do krađe može doći tijekom korištenja uobičajene funkcije digitalnog novčanika, namijenjene ubrzavanju nepotvrđenih transakcija.

## Što je Electrum-LTC?

Electrum-LTC je softverski digitalni novčanik namijenjen pohrani, slanju i primanju kriptovalute Litecoin (LTC). Razvijen je na temelju izvornog Electrum novčanika za Bitcoin, ali prilagođen Litecoin mreži. Za razliku od novčanika koji preuzimaju i samostalno provjeravaju cijelu povijest blockchaina, Electrum-LTC koristi specijalizirane poslužitelje za pristup informacijama o transakcijama i stanju korisničkih adresa.

Takav pristup omogućuje brže pokretanje aplikacije i manju potrošnju prostora na uređaju. Međutim, sigurnost novčanika ovisi i o načinu na koji aplikacija provjerava informacije dobivene od vanjskih poslužitelja. Aktualni sigurnosni incident upravo pokazuje koliko je važna provjera podataka koji se odnose na transakcije koje još nisu potvrđene na blockchainu.

## Kako korisnik može izgubiti Litecoin pokušavajući ubrzati transakciju?

Kada korisnik pošalje kriptovalutu, transakcija se u aplikaciji može određeno vrijeme prikazivati kao nepotvrđena. To nije neuobičajeno i ne mora značiti da postoji sigurnosni problem. Pojedini digitalni novčanici omogućuju povećavanje naknade za obradu transakcije kako bi ona bila brže potvrđena. Ta se mogućnost naziva Replace-by-Fee (RBF), a u korisničkom sučelju može biti označena kao Bump Fee ili Increase Fee.

U slučaju sigurnosnog propusta Electrum-LTC novčanika, zlonamjerni poslužitelj može korisniku prikazati netočne podatke o njegovoj nepotvrđenoj transakciji. Zastarjela verzija aplikacije pritom ne provjerava na odgovarajući način sve potrebne digitalne potpise. Korisnik koji vjeruje prikazanim informacijama može pokušati povećati naknadu ili otkazati sumnjivu transakciju, ne znajući da zapravo autorizira drugačiji prijenos sredstava.

Posljedica može biti slanje Litecoina na adresu koju kontrolira napadač, umjesto na adresu izvornog primatelja. Problem je posebno opasan zato što korisnik može vjerovati da samo pokušava ubrzati uplatu koju je prethodno već odobrio, a ne da potpisuje novu transakciju s izmijenjenim podacima.

## Je li napadnut Litecoin blockchain?

Prema dosad dostupnim informacijama, sigurnosni propust odnosi se na zastarjele verzije softverskog novčanika Electrum-LTC, a ne na temeljni Litecoin blockchain. To znači da nije utvrđen sigurnosni propust koji bi automatski ugrozio sve vlasnike Litecoina, neovisno o tome koji digitalni novčanik koriste. Razlika je važna jer sigurnost pojedine aplikacije nije isto što i sigurnost blockchain mreže na kojoj se kriptovaluta temelji.

Čak i kada blockchain funkcionira ispravno, korisnik može izgubiti sredstva ako aplikacija putem koje upravlja privatnim ključevima ne provjerava ispravno informacije o transakcijama ili potpisuje drugačiji prijenos od onoga koji je korisnik namjeravao izvršiti.

{{< support1 >}}

## Koje su verzije Electrum-LTC novčanika pogođene?

Litecoin Foundation u svojem upozorenju nije navela potpuni popis pogođenih verzija, ali je korisnicima preporučila da odmah prestanu koristiti zastarjele instalacije Electrum-LTC novčanika. Prema dokumentaciji održavane razvojne grane Electrum-LTC, sigurnosni ispravak naveden je u verziji 4.8.3, dok je prema podacima dostupnima 2. prosinca najnovija verzija te grane bila 4.8.3.1, objavljena 27. listopada 2026.

| Podatak | Stanje prema dostupnim informacijama |
|---|---|
| Sigurnosni incident | Aktivno iskorištavanje propusta |
| Pogođeni softver | Zastarjele verzije Electrum-LTC |
| Stvarni financijski gubici | Potvrđeni |
| Ukupan iznos gubitaka | Nije objavljen |
| Broj oštećenih korisnika | Nije objavljen |
| Verzija s navedenim sigurnosnim ispravkom u održavanoj grani | 4.8.3 |
| Najnovija dostupna verzija održavane grane prema provjeri 2. prosinca | 4.8.3.1 |
| Napad na Litecoin blockchain | Nije utvrđen |

Važno je napomenuti da postoje različite razvojne grane Electrum-LTC softvera. Litecoin Foundation najavila je i dodatno ažuriranje, pa korisnici ne bi trebali pretpostaviti da je svaka aplikacija s nazivom Electrum-LTC automatski sigurna samo zato što nosi noviji broj verzije. Prije instalacije potrebno je provjeriti podrijetlo aplikacije, službenu dokumentaciju i vjerodostojnost dostupnog ažuriranja.

## Što korisnici trebaju odmah napraviti?

Litecoin Foundation preporučuje da korisnici prestanu koristiti zastarjele verzije Electrum-LTC novčanika i ne pokušavaju povećavati naknade ili otkazivati sumnjive nepotvrđene transakcije. Ako korisnik primijeti transakciju koja se neuobičajeno dugo prikazuje kao nepotvrđena, ne bi trebao automatski slijediti prijedloge aplikacije za njezino ubrzavanje. Status transakcije može dodatno provjeriti putem neovisnog Litecoin blockchain preglednika, koristeći javni identifikacijski broj transakcije ili javnu Litecoin adresu. Za takvu provjeru nije potrebno unositi privatni ključ, sigurnosnu frazu ili povezivati digitalni novčanik.

Korisnicima se preporučuje:

* Odmah prestati koristiti zastarjele verzije Electrum-LTC novčanika.
* Ne koristiti funkcije Bump Fee, Increase Fee ili Cancel na sumnjivim nepotvrđenim transakcijama.
* Prije svakog potpisivanja provjeriti cijelu adresu primatelja, a ne samo njezine početne ili završne znakove.
* Ažuriranja preuzimati isključivo iz provjerenih izvora i provjeriti njihove digitalne potpise.
* Prije nadogradnje osigurati sigurnosnu kopiju novčanika i fraze za oporavak.
* Razmotriti korištenje drugih aktivno održavanih Litecoin novčanika.

Ako korisnik sumnja da je već postao žrtva napada, preporučuje se sačuvati identifikacijske brojeve transakcija, podatke o verziji aplikacije i druge relevantne informacije te kontaktirati službene kanale za podršku.

## Dodatna opasnost od lažnih sigurnosnih ažuriranja

Nakon objave sigurnosnih upozorenja korisnici kriptovaluta često počinju tražiti nove verzije digitalnih novčanika, sigurnosne zakrpe ili pomoć pri povratu sredstava. Takve situacije mogu iskoristiti i drugi prevaranti, primjerice objavljivanjem lažnih aplikacija, poveznica za preuzimanje ili poruka koje se predstavljaju kao službena tehnička podrška.

Korisnici bi trebali biti posebno oprezni prema privatnim porukama na društvenim mrežama, navodnim servisima za povrat ukradenih kriptovaluta i internetskim stranicama koje traže sigurnosnu frazu novčanika. Za provjeru statusa transakcije ili instalacijsku nadogradnju legitimnog novčanika nije potrebno slati sigurnosnu frazu nepoznatoj osobi ili unositi je na internetsku stranicu za navodnu sigurnosnu provjeru.

## Može li se ukradeni Litecoin vratiti?

Jedna od temeljnih karakteristika blockchain transakcija jest da se potvrđeni prijenosi sredstava u pravilu ne mogu jednostavno poništiti. Ako je korisnik zbog sigurnosnog propusta potpisao transakciju kojom su sredstva poslana na adresu napadača, a ona je potvrđena na Litecoin mreži, ne postoji središnja institucija koja bi jednostavno mogla vratiti sredstva na njegov račun. Eventualni povrat ovisi o mogućnosti identifikacije napadača, praćenju ukradenih sredstava, suradnji kriptomjenjačnica i djelovanju nadležnih tijela. Do trenutka pisanja članka Litecoin Foundation nije objavila ukupan iznos gubitaka niti potvrdila povrat sredstava oštećenim korisnicima.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

* **Sigurnosni propust aktivno se iskorištava, a stvarni financijski gubici već su potvrđeni.**
* **Korisnik može izgubiti sredstva tijekom pokušaja ubrzavanja ili otkazivanja sumnjive nepotvrđene transakcije.**
* **Problem se odnosi na softver digitalnog novčanika, a ne na temeljni Litecoin blockchain.**
* **Provjera samo nekoliko početnih ili završnih znakova adrese primatelja nije dovoljna.**
* **Potpisivanje izmijenjene transakcije predstavlja novu autorizaciju, čak i kada korisnik vjeruje da samo povećava naknadu.**
* **Sigurnosna ažuriranja potrebno je preuzimati iz provjerenih izvora.**
* **Ukupan broj žrtava i vrijednost ukradenog Litecoina zasad nisu poznati.**

Samostalno upravljanje kriptovalutama korisnicima pruža veću kontrolu nad digitalnom imovinom, ali istodobno povećava važnost sigurnosti aplikacija kojima pristupaju svojim sredstvima. Aktualni slučaj Electrum-LTC pokazuje da za gubitak kriptovaluta nije uvijek potrebno otkriti sigurnosnu frazu ili privatni ključ. Ponekad je dovoljna jedna pogrešno autorizirana transakcija u aplikaciji za koju korisnik vjeruje da radi ispravno.

**Pratite Metaadvisor.eu za više neovisnih vijesti i analiza o umjetnoj inteligenciji, tehnologiji, poslovanju i financijskim tržištima.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Sadržaj je informativan i ne predstavlja financijski, investicijski ni pravni savjet.
