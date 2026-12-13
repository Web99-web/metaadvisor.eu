---
title: 'THORChain između decentralizacije i sigurnosti: GitLab prijedlog filtriranja transakcija i postkvantna kriptografija'
slug: thorchain-filtriranje-transakcija-postkvantna-sigurnost-2026
date: '2026-12-13T17:00:00Z'
category: crypto
translationKey: thorchain-address-screening-post-quantum-security-2026-12
editorial_source: THORNode GitLab MR !5476, 11.12.2026; THORChain blog, Soda Labs, 10.12.2026; Cointelegraph
source_url: ''
author: Metaadvisor.eu
image_url: /images/defi/thorchain-at-a-crossroads.jpg
featured_image: /images/defi/thorchain-at-a-crossroads.jpg
image: /images/defi/thorchain-at-a-crossroads.jpg
thumbnail: /images/defi/thorchain-at-a-crossroads.jpg
image_alt: 'THORChain između decentralizacije i sigurnosti: GitLab prijedlog filtriranja transakcija i postkvantna kriptografija'
image_credit: Metaadvisor.eu
tags:
- THORChain
- RUNE
- GitLab
- Bifrost
- TSS
- Post-Quantum Cryptography
- DeFi
description: THORChain raspravlja o dobrovoljnom filtriranju adresa, dok Soda Labs upozorava na izazove zamjene kriptografije koja štiti zajedničke novčanike.
summary: THORChain raspravlja o dobrovoljnom filtriranju adresa, dok Soda Labs upozorava na izazove zamjene kriptografije koja štiti zajedničke novčanike.
categories:
- crypto
localization_review_sha256: "3a9e6129c99a1e68b2f880bae8cf84cff40170ada63743f482370ee1fa613165"
---

*Naslovna slika je ilustrativna.*

**THORChain se suočava s dva različita izazova. Dana 11. prosinca na GitLabu je predložena opcionalna provjera adresa, dok je dan ranije službeni blog objavio raspravu sa Soda Labsom o dugoročnoj kriptografskoj sigurnosti mreže. Obje teme otvaraju pitanje kako zaštititi decentralizirani protokol bez ugrožavanja njegove dostupnosti.**

## Što stvarno predlaže GitLab MR !5476?

Doprinositelj D5 Sammy predložio je mogućnost da pojedini operater uključi provjeru adresa u komponenti Bifrost, koja prati transakcije na povezanim blockchainovima. Funkcija bi po zadanim postavkama bila isključena. Operater bi birao izvore podataka; ne bi postojala jedna obvezna lista za sve čvorove.

Prijedlog ne mijenja pravila konsenzusa. Čvor koji odbije prijaviti transakciju može dobiti kaznene bodove ako ostali čvorovi postignu konsenzus, što smanjuje njegove nagrade, ali u tom slučaju ne dira položeni RUNE. Predloženo je i opcionalno odbijanje sudjelovanja u potpisivanju pojedinih izlaznih transakcija, uključujući povrate sredstava, uz postojeće TSS kazne.

Prijedlog predviđa ograničenja i zaštitu od zastoja pri nedostupnosti vanjskih izvora. Međutim, činjenica da je kod predložen i da autor navodi provedene testove ne znači da je integriran ili aktivan u produkciji. Na dan pripreme članka aktivacija nije potvrđena.

{{< support1 >}}

## Zašto dio zajednice smatra da bi filtriranje moglo biti opasno?

Prema izvještavanju o raspravi, suosnivač JP Thorbjornsen upozorio je na rizik poremećaja mreže i mogućih gubitaka. Operateri mogu imati različite kriterije, a THORChain mora zajednički obrađivati transakcije i povrate. Ako nedovoljan broj čvorova pristane sudjelovati, korisnik se može suočiti s odgodama ili neuspjelom obradom.

S druge strane, zagovornici filtriranja pokušavaju odgovoriti na pravne i sigurnosne rizike povezane s pranjem ukradene imovine. Rasprava se intenzivirala nakon velikih krađa na burzama. Nije utvrđeno da je mreža usvojila obvezni KYC ili jedinstvenu crnu listu.

## Drugi izazov: što ako oslabi kriptografija koja štiti trezore?

THORChain koristi zajedničke kriptografske potpise (TSS), kako bi grupa čvorova autorizirala prijenose bez toga da jedan operater sam raspolaže cijelim privatnim ključem. Avishay Yanai iz Soda Labsa 10. prosinca raspravljao je o rizicima za postojeće matematičke metode, uključujući RSA i eliptičke krivulje. Govorio je o nesigurnostima i glasinama, a ne o potvrđenom kompromitiranju THORChain trezora.

Prema raspravi, razmatra se promjena na 3072-bitni RSA u postojećoj TSS biblioteci te njezino naknadno otvaranje. To nije postkvantno rješenje. Postkvantni zajednički potpisi predstavljaju zaseban problem: najveći primjer koji je Soda Labs prema vlastitoj izjavi vidio podržava oko šest potpisnika, dok THORChainovi trezori imaju približno 19 čvorova. Potencijalna migracija zato zahtijeva znatan inženjerski rad i provjere, uključujući kompatibilnost s povezanim mrežama.



## Od decentralizirane razmjene do regulatornih obveza

THORChain omogućuje razmjenu izvorne imovine između različitih blockchainova bez klasičnog računa na centraliziranoj burzi. Neovisni operatori, fondovi likvidnosti i RUNE kao element ekonomske sigurnosti zamjenjuju dio funkcija tradicionalnog posrednika. No pojedini operatori i dalje mogu imati vlastite pravne obveze. Zagovornici filtriranja pokušavaju odgovoriti na sankcije i nezakonito stečenu imovinu; protivnici upozoravaju na dostupnost mreže i rizik za legitimne korisnike.

| Mehanizam | Status prema dostupnim podacima |
|---|---|
| Opcionalna provjera adresa | Predložena |
| Obvezni KYC svih korisnika | Nije potvrđen |
| Jedinstvena obvezna crna lista | Nije potvrđena |
| Promjena temeljnih pravila konsenzusa | Nije dio opisanog prijedloga |
| Produkcijska aktivacija | Nije potvrđena |

Pogrešno označavanje adresa, nedostupnost vanjskih servisa ili različite pravne interpretacije mogu dovesti do različitih odluka operatora. Ako nedovoljan broj čvorova sudjeluje, mogu nastati odgode ili neuspjeli povrati. To je pitanje pouzdanosti sustava, a ne samo regulatorne politike.

## Zašto postkvantna migracija nije obična nadogradnja ključa?

Povećanje RSA ključa na 3.072 bita može povećati otpornost na određene klasične napade, ali ne predstavlja postkvantni algoritam. Zajedničko potpisivanje zahtijeva koordinaciju neovisnih operatora, pouzdanost, kompatibilnost i prihvatljive performanse. Razlika između primjera sa šest sudionika i približno 19 čvorova THORChainova trezora ilustrira inženjerski izazov, a ne dokaz da rješenje nije moguće.

Otvaranje izvornog koda TSS biblioteke nakon predložene RSA promjene moglo bi olakšati neovisne revizije. Dostupnost izvornog koda sama po sebi ipak ne dokazuje sigurnost. Napredni AI modeli mogu pomoći pri matematičkim istraživanjima i bez kvantnog računala, no rasprave o mogućim slabostima ne dokazuju kompromitiranje trezora.

THORChain mora održavati kompatibilnost s načinima autorizacije transakcija na Bitcoinu, Ethereumu i drugim povezanim mrežama. Njegova dugoročna sigurnost stoga ovisi i o razvoju standarda izvan samog protokola.

## Paralelni razvoj proizvoda

Prema službenom razgovoru od 10. prosinca, THORChain Swap agregator već je povezivao približno deset decentraliziranih burzi. Razvojna verzija v3.22 najavljena je za 11. prosinca uz programske i sigurnosne ispravke te mogućnost postupnog smanjenja vremena između blokova. Najavu izdanja treba razlikovati od potvrde da je nadogradnja aktivirana na mreži. Rasprave o filtriranju i postkvantnoj sigurnosti odvijaju se paralelno s redovnim razvojem proizvoda.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

* **Filtriranje i kriptografska migracija nisu ista promjena.** Prvo se odnosi na politiku obrade transakcija, drugo na matematičku sigurnost sredstava.
* **Dobrovoljno filtriranje nije nužno bez posljedica za ostale korisnike.** Ključni su koordinacija čvorova i pouzdanost povrata.
* **Postkvantna sigurnost ne nastaje običnom zamjenom biblioteke.** Treba provjeriti zajedničko potpisivanje, pragove, performanse i migraciju sredstava.
* **Otvoren prijedlog nije donesena odluka.** Pratit ćemo reviziju koda, eventualno izdanje i stvarnu aktivaciju.

THORChainov slučaj pokazuje da decentralizacija sama po sebi ne rješava ni regulatorne ni kriptografske izazove. Važno je kako se odluke donose i kako se sigurnost dokazuje prije primjene.

**Pratite Metaadvisor.eu za više neovisnih vijesti i analiza o tehnologiji, poslovanju i financijskim tržištima.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Sadržaj je informativan i ne predstavlja financijski, investicijski ni pravni savjet.
