---
title: "Binance poslao sudske naloge putem blockchaina"
slug: "binance-poslao-sudske-naloge-putem-blockchaina-2026"
date: "2026-12-02T11:00:00Z"
category: "crypto"
translationKey: "binance-sent-court-orders-on-blockchain-2026"
editorial_source: "Gibson Dunn; ADGM Courts; NodeWitness; CryptoCompass; mempool.space"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/crypto/Binance-sent-court-orders-on-blockchain.jpg"
featured_image: "/images/crypto/Binance-sent-court-orders-on-blockchain.jpg"
image: "/images/crypto/Binance-sent-court-orders-on-blockchain.jpg"
thumbnail: "/images/crypto/Binance-sent-court-orders-on-blockchain.jpg"
image_alt: "Binance poslao sudske naloge putem blockchaina"
image_credit: "Metaadvisor.eu"
tags: ["Binance", "Bitcoin", "Blockchain", "OP_RETURN", "Cybersecurity", "Crypto Wallets"]
description: "Binance je putem Bitcoin blockchaina dostavio sudske obavijesti na više od 23.000 adresa. Kako pročitati poruku, je li sigurno otvoriti poveznicu i može li pošiljatelj pratiti njezino otvaranje?"
summary: "Binance je putem Bitcoin blockchaina dostavio sudske obavijesti na više od 23.000 adresa. Kako pročitati poruku, je li sigurno otvoriti poveznicu i može li pošiljatelj pratiti njezino otvaranje?"
categories: ["crypto"]
localization_review_sha256: "3f3adf708c7633d98fcf6e2a93e09ecff9cc00e7e4e731088e71881c137b7a44"
---

*Naslovna slika je ilustrativna.*

**Više od 23.000 Bitcoin adresa primilo je sudsku obavijest putem blockchain transakcije. Neuobičajena metoda dostave otvara ozbiljna pitanja o pravnoj odgovornosti vlasnika digitalne imovine, sigurnosti korisnika i mogućnostima provedbe sudskih odluka u decentraliziranom financijskom sustavu.**

Binance je 1. prosinca 2026. iskoristio Bitcoin blockchain za dostavu sudskih obavijesti na 23.444 Bitcoin adrese u sklopu postupka povrata digitalne imovine ukradene tijekom hakerskog napada 29. listopada ove godine. Sud Abu Dhabi Global Market (ADGM) izdao je 18. studenoga međunarodni nalog za zamrzavanje imovine u vrijednosti do 6,5 milijardi američkih dolara. Riječ je o jednom od najvećih javno poznatih sudskih naloga za zamrzavanje imovine. Međutim, način na koji su sudske obavijesti dostavljene mogao bi imati mnogo šire posljedice za budućnost kriptovaluta, privatnih digitalnih novčanika i pravne odgovornosti njihovih vlasnika.

## Bitcoin blockchain kao sudski dostavljač

Za razliku od tradicionalnog financijskog sustava, u kojem banke raspolažu osobnim i kontaktnim podacima svojih klijenata, Bitcoin adrese ne moraju biti izravno povezane s identitetom osobe koja ih kontrolira. Upravo je zbog toga sud odobrio alternativnu metodu dostave sudskih dokumenata.

Na tisuće Bitcoin adresa poslane su transakcije simbolične vrijednosti. Unutar transakcija, u posebnom tehničkom polju poznatom kao OP_RETURN, nalazila se obavijest s poveznicom na sudsku dokumentaciju. Dokumentacija obuhvaća približno 160 stranica, a prateća obavijest napisana je na engleskom, korejskom i kineskom jeziku. Blockchain tako omogućuje trajno i javno provjerljivo evidentiranje dostave. No postoji velika razlika između evidentirane transakcije i stvarne obaviještenosti osobe kojoj je namijenjena.

## Bi li prosječan vlasnik Bitcoina uopće primijetio sudski nalog?

Zamislimo osobu koja je prije nekoliko godina kupila Bitcoin, prebacila ga na privatni digitalni novčanik i odlučila ga dugoročno čuvati. Ta osoba možda mjesecima ili godinama ne otvara aplikaciju svojeg novčanika. Čak i kada provjeri stanje, mala dolazna transakcija vrlo lako može proći nezapaženo.

Dodatni je problem što se sadržaj polja OP_RETURN ne prikazuje nužno u standardnom korisničkom sučelju digitalnog novčanika. Korisnik bi možda morao otvoriti specijalizirani blockchain preglednik i pregledati tehničke podatke transakcije kako bi pronašao obavijest. Koliko prosječnih vlasnika kriptovaluta zna što je OP_RETURN, gdje se nalazi i kako se čita? Za razliku od preporučene pošiljke, kod koje primatelj može potpisom potvrditi primitak, blockchain transakcija sama po sebi ne može potvrditi da je vlasnik adrese pročitao ili razumio sadržaj sudske obavijesti.

## Što je OP_RETURN i kako pročitati poruku?

OP_RETURN je posebna Bitcoin skriptna naredba koja omogućuje zapisivanje dodatnih podataka unutar blockchain transakcije. Ti podaci mogu sadržavati tekst, internetsku poveznicu ili druge informacije. Za razliku od SMS-a ili elektroničke pošte, takva poruka ne mora biti prikazana kao zasebna obavijest korisniku.

Ako želite provjeriti sadržava li određena Bitcoin transakcija poruku, potrebno je napraviti sljedeće:

1. Otvorite aplikaciju svojeg digitalnog novčanika i odaberite Bitcoin (BTC).
2. Otvorite povijest transakcija (Transaction History).
3. Odaberite dolaznu transakciju koju želite provjeriti.
4. Pronađite identifikacijski broj transakcije, označen kao Transaction ID, TXID ili Transaction Hash.
5. Kopirajte identifikacijski broj i unesite ga u tražilicu javnog Bitcoin blockchain preglednika, primjerice [mempool.space](https://mempool.space/).
6. U detaljima transakcije potražite izlazne podatke (Outputs) i oznaku OP_RETURN.
7. Ako transakcija sadržava tekstualnu poruku, preglednik je može prikazati u čitljivom obliku. Ako je prikazana kao niz brojeva i slova, riječ je o zapisu koji je možda potrebno dekodirati iz heksadecimalnog (HEX) formata.

Ako aplikacija ne prikazuje određenu dolaznu transakciju, povijest transakcija može se pregledati i unosom javne Bitcoin adrese u blockchain preglednik. Za takvu provjeru nije potrebno povezivati digitalni novčanik, potvrđivati transakciju, unositi lozinku, privatni ključ ili sigurnosnu frazu za oporavak novčanika.

{{< support1 >}}

## Je li sigurno otvoriti poruku poslanu putem blockchaina?

Važno je razlikovati čitanje poruke zapisane na blockchainu od otvaranja internetske poveznice koja se nalazi unutar te poruke. Samo pregledavanje tekstualnog sadržaja OP_RETURN polja ne daje pošiljatelju pristup digitalnom novčaniku i ne omogućuje mu raspolaganje sredstvima primatelja. Međutim, otvaranje internetske poveznice predstavlja zasebnu radnju koja može nositi sigurnosne rizike.

Poveznica može voditi na lažnu internetsku stranicu, stranicu za krađu osobnih podataka, zlonamjernu datoteku ili aplikaciju koja od korisnika zahtijeva povezivanje digitalnog novčanika i potpisivanje transakcije. Poseban oprez potreban je kod skraćenih internetskih poveznica jer korisnik prije otvaranja ne mora znati na koju će ga adresu poveznica preusmjeriti. Ako poruka tvrdi da sadržava službeni sudski nalog, preporučljivo je ne otvarati automatski navedenu poveznicu, nego vjerodostojnost dokumenta neovisno provjeriti putem službenih stranica nadležnog suda ili kontaktiranjem suda.

## Može li pošiljatelj vidjeti da ste pročitali poruku?

Bitcoin blockchain nema ugrađen sustav potvrde čitanja poruka, kakav postoji u pojedinim aplikacijama za komunikaciju. Ako korisnik samo pročita sadržaj OP_RETURN polja, na blockchainu se ne stvara nova transakcija niti se bilježi potvrda da je poruka pročitana. Situacija se mijenja ako korisnik otvori internetsku poveznicu iz poruke.

Vlasnik ili administrator odredišne internetske stranice, ovisno o tehničkim postavkama, može zabilježiti podatke poput:

* IP adrese posjetitelja
* približne geografske lokacije
* vremena otvaranja poveznice
* vrste uređaja i operativnog sustava
* internetskog preglednika
* zahtjeva za otvaranje ili preuzimanje dokumenta

Ako pošiljatelj koristi individualizirane poveznice, postoji i mogućnost povezivanja posjeta određenoj stranici s Bitcoin adresom kojoj je poruka bila namijenjena. U Binanceovu slučaju ista poveznica korištena je za tisuće Bitcoin adresa, pa samo otvaranje poveznice ne omogućuje automatsko utvrđivanje koji ju je vlasnik novčanika otvorio. Nije potvrđeno je li Binance prikupljao podatke o posjetiteljima koji su otvorili sudsku dokumentaciju. Čak i ako je posjet internetskoj stranici evidentiran, to samo po sebi ne dokazuje da je određena osoba pročitala i razumjela sudski nalog.

## Paradoks kibernetičke sigurnosti

Godinama stručnjaci za kibernetičku sigurnost upozoravaju vlasnike kriptovaluta da ne otvaraju nepoznate poveznice, ne vjeruju neočekivanim transakcijama i budu posebno oprezni prema porukama koje ih pozivaju na hitno djelovanje. Male, neželjene transakcije, poznate kao dust transactions, mogu se koristiti i za praćenje aktivnosti korisnika te povezivanje njihovih Bitcoin adresa. Sada se slična metoda koristi za dostavu službenih sudskih dokumenata.

Savjestan korisnik koji se pridržava sigurnosnih preporuka mogao bi upravo zbog svojeg opreza ignorirati legitimnu sudsku obavijest, smatrajući je pokušajem prijevare. Situacija otvara i prostor za nove oblike prijevara. Kriminalci bi mogli oponašati ovakav način dostave, slati lažne sudske naloge i pokušati navesti korisnike na otvaranje zlonamjernih internetskih stranica ili povezivanje digitalnih novčanika. Posebno zabrinjava mogućnost da se prijetnja sudskim postupkom ili novčanom kaznom koristi za stvaranje osjećaja hitnosti, što je već dobro poznata metoda socijalnog inženjeringa.

## Može li sud zaista zamrznuti Bitcoin u privatnom novčaniku?

Dostava sudskog naloga putem blockchaina ne znači da je Bitcoin tehnički zamrznut. Za razliku od centraliziranih kriptomjenjačnica, koje mogu ograničiti pristup sredstvima kojima upravljaju, Bitcoin nema središnju instituciju koja može jednostavno blokirati pojedinu adresu. Ako vlasnik samostalno kontrolira privatne ključeve, sudska obavijest ne mijenja tehničku mogućnost raspolaganja sredstvima. Međutim, pravna zabrana raspolaganja može postojati neovisno o tehničkim mogućnostima.

Važnu ulogu u provedbi sudskih odluka mogu imati kriptomjenjačnice, skrbnici digitalne imovine i drugi financijski posrednici preko kojih bi se ukradena sredstva mogla pokušati prodati ili zamijeniti. Prema analizi blockchain podataka objavljenoj 1. prosinca, približno 18.270 BTC povezanih s izvornom krađom i dalje se nalazilo na 19 Bitcoin adresa. Istoga dana sud je, prema ranije prenesenim informacijama, zadržao šestotjedni rok za povrat imovine za 11 tuženika.

## Što ako nedužna osoba primi prethodno ukradeni Bitcoin?

Bitcoin blockchain omogućuje praćenje povijesti transakcija, ali prosječan korisnik prilikom primitka Bitcoina ne provjerava nužno cjelokupnu povijest primljenih sredstava. Što ako osoba primi Bitcoin kao naknadu za uslugu, prodaju proizvoda ili neku drugu potpuno zakonitu transakciju, a naknadno se utvrdi da je dio te imovine povezan s krađom?

Sama povezanost Bitcoin adrese s ukradenom imovinom ne dokazuje da je njezin vlasnik sudjelovao u krađi ili da je znao za podrijetlo sredstava. Pravna odgovornost takvih osoba ovisit će o konkretnim okolnostima, sadržaju sudskog naloga i primjenjivom zakonodavstvu. Pitanje kako zaštititi nedužne vlasnike digitalne imovine, posebno u međunarodnim transakcijama, ostaje iznimno važno.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

* **Dostava nije isto što i informiranost.** Blockchain može dokazati postojanje transakcije, ali ne i da je osoba pročitala sudsku obavijest.
* **Digitalni novčanik nije poštanski sandučić.** Vlasnici kriptovaluta ne moraju redovito pregledavati transakcije ni njihove tehničke podatke.
* **Čitanje poruke nije isto što i otvaranje poveznice.** Dok blockchain nema potvrdu čitanja, posjet vanjskoj internetskoj stranici može ostaviti digitalni trag.
* **Sigurnosne preporuke dolaze u sukob s novom metodom dostave.** Ignoriranje nepoznatih poveznica može biti odgovorno ponašanje, a ne namjerno izbjegavanje sudske obavijesti.
* **Postoji opasnost od novih prijevara.** Lažni sudski nalozi poslani putem blockchaina mogli bi postati novi oblik phishing napada.
* **Pravna zabrana nije tehnička blokada.** Decentralizirana priroda Bitcoina i dalje ograničava mogućnost izravnog zamrzavanja sredstava.

Binanceov slučaj pokazuje kako tehnologija osmišljena za prijenos vrijednosti bez središnjeg posrednika može postati infrastruktura za dostavu sudskih odluka. No prije nego što takva praksa postane uobičajena, trebalo bi odgovoriti na jedno temeljno pitanje: **može li se od građana očekivati da poštuju sudske naloge dostavljene na način za koji možda uopće ne znaju da postoji?**

**Pratite Metaadvisor.eu za više neovisnih vijesti i analiza o umjetnoj inteligenciji, tehnologiji, poslovanju i financijskim tržištima.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Sadržaj je informativan i ne predstavlja financijski, investicijski ni pravni savjet.
