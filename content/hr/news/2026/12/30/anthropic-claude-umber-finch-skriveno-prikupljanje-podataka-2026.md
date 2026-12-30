---
title: "Anthropic priznao skriveno prikupljanje podataka s računala i mobitela korisnika Claudea"
slug: "anthropic-claude-umber-finch-skriveno-prikupljanje-podataka-2026"
date: "2026-12-30T20:15:00Z"
category: "technology"
translationKey: "anthropic-claude-umber-finch-hidden-device-scan-2026"
editorial_source: "Anthropic; The Verge; BleepingComputer; Notebookcheck; Axios; EDPB; EU"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/Anthropic-Claude-Hidden-Device-Scan.jpg"
featured_image: "/images/Anthropic-Claude-Hidden-Device-Scan.jpg"
image: "/images/Anthropic-Claude-Hidden-Device-Scan.jpg"
thumbnail: "/images/Anthropic-Claude-Hidden-Device-Scan.jpg"
image_alt: "Anthropic priznao skriveno prikupljanje podataka s računala i mobitela korisnika Claudea"
image_credit: "Metaadvisor.eu"
tags: ["Anthropic", "Claude", "Umber Finch", "GDPR", "Privacy", "Device Fingerprinting", "AI"]
description: "Anthropic je potvrdio test prikupljanja podataka o uređajima korisnika Claudea. Slučaj otvara pitanja privatnosti, GDPR-a i jednakog postupanja prema malim poduzetnicima i tehnološkim divovima."
summary: "Anthropic je potvrdio test prikupljanja podataka o uređajima korisnika Claudea. Slučaj otvara pitanja privatnosti, GDPR-a i jednakog postupanja prema malim poduzetnicima i tehnološkim divovima."
categories: ["technology"]
localization_review_sha256: "94374e0e8fbf793bf90e07f162ddee8638513eb9c11829cc6c3ee7d6f3558910"
---

*Naslovna slika je ilustrativna.*

**Američka kompanija Anthropic potvrdila je da je unutar aplikacije Claude provodila prethodno javno neobjašnjen test prikupljanja podataka o uređajima korisnika. Test je obuhvaćao identifikatore računala, podatke o hardveru, antivirusnoj zaštiti, enkripciji diska i korištenju VPN-a. Kompanija je naknadno potvrdila da su sličan programski kod sadržavale i mobilne aplikacije za iOS i Android.**

Slučaj je izazvao brojne rasprave o privatnosti, sigurnosti i granicama pristupa koje kompanije za umjetnu inteligenciju imaju na uređajima svojih korisnika.

## Skriveni modul Umber Finch

Kontroverza je započela kada je neovisni programer otkrio komponentu nazvanu Umber Finch unutar aplikacije Claude Desktop. Tijekom testiranja na računalu s operativnim sustavom Windows zabilježena su 153 sistemska upita i izvještaj sa 136 podatkovnih polja. Riječ je o rezultatima neovisnog tehničkog testiranja, a ne potvrdi da je svih 136 podataka prikupljeno i poslano sa svakog računala na kojem je instaliran Claude.

Anthropic je naknadno potvrdio da je test bio namijenjen otkrivanju zlouporaba korisničkih računa, uključujući masovno otvaranje lažnih računa i preprodaju pristupa korisnicima kojima je korištenje usluge ograničeno. Međutim, kompanija je priznala da je implementirani programski kod imao šire mogućnosti pristupa podacima nego što je bilo potrebno za ostvarivanje cilja testa.

## Koje je podatke Anthropic prikupljao?

Prema službenom objašnjenju kompanije, opseg podataka razlikovao se ovisno o uređaju.

| Vrsta podataka | Prikupljanje potvrđeno |
|---|---|
| Identifikatori računala | Da |
| Serijski brojevi hardvera | Da |
| Javni kriptografski ključevi sigurnosnog TPM čipa | Da |
| Procesor, RAM i grafička kartica | Da |
| Model diska | Da |
| Verzija operativnog sustava | Da |
| Status antivirusne zaštite | Da |
| Status enkripcije diska | Da |
| Korištenje VPN-a ili proxyja | Da |
| Država, jezik i vremenska zona | Da |
| Udaljeni pristup računalu | Da |
| Upravlja li uređajem poslodavac ili obrazovna ustanova | Da |
| Prisutnost određenih softverskih alata | Da |

Anthropic navodi da su identifikatori uglavnom kriptografski obrađeni prije slanja. Međutim, takva obrada sama po sebi ne znači da podatke više nije moguće povezivati s određenim uređajem ili korisničkim računom.

**Kompanija tvrdi da tijekom testa nije čitala sadržaj razgovora s Claudeom, korisničke dokumente niti tekst koji su korisnici tipkali. Također tvrdi da test nije omogućavao upravljanje njihovim računalima.**

## Obuhvaćeni su i korisnici koji plaćaju pretplatu

Test se na računalima provodio od 15. do 27. prosinca 2026. i zahvatio je manje od 10 posto računa koji su koristili aplikaciju Claude Desktop unutar obuhvaćenih paketa.

| Paket ili usluga | Obuhvaćen testom |
|---|---|
| Claude Free | Da |
| Claude Pro | Da |
| Claude Max | Da |
| Claude Ultra | Da |
| Claude Team | Ne |
| Claude Enterprise | Ne |
| Claude API | Ne |
| Claude Code u terminalu | Ne |

Prema Anthropicu, korisnici privatnih računa mogli su biti obuhvaćeni testom čak i kada su Claude koristili na poslovnom računalu. To je posebno važno za zaposlenike koji na računalima svojih poslodavaca koriste osobne AI pretplate.

{{< support1 >}}

## Podaci su prikupljani i putem mobilnih aplikacija

Nakon objave informacija o desktop aplikaciji, Anthropic je potvrdio da su sličan programski kod sadržavale i aplikacije za iPhone i Android. Kompanija zasad nije precizirala broj obuhvaćenih mobilnih korisnika, razdoblje tijekom kojeg je testiranje provedeno niti točan popis podataka prikupljenih s mobitela.

Anthropic tvrdi da je test na svim platformama zaustavljen, da se prikupljeni podaci brišu, osim u ograničenim slučajevima zakonske obveze čuvanja, te da će preostali neaktivni programski kod biti uklonjen ažuriranjem mobilnih aplikacija.

## Što je digitalni otisak uređaja?

Device fingerprinting, odnosno stvaranje digitalnog otiska uređaja, predstavlja kombiniranje različitih tehničkih podataka radi prepoznavanja pojedinog računala, mobitela ili korisničkog okruženja. Takva tehnologija može imati legitimnu primjenu u sprječavanju prijevara, krađe korisničkih računa i automatiziranih zlouporaba. Međutim, može se koristiti i za praćenje korisnika, povezivanje njihovih aktivnosti ili izradu detaljnijih profila.

Problem nastaje kada korisnici nisu dovoljno informirani o opsegu prikupljanja podataka, njihovoj namjeni, vremenu čuvanja i mogućnostima daljnje obrade.

## Instalirana AI aplikacija nije isto što i korištenje AI-ja u pregledniku

Instalirana aplikacija može imati više mogućnosti pristupa lokalnim resursima uređaja od obične internetske stranice otvorene u pregledniku. Ovisno o operativnom sustavu, tehničkoj izvedbi i dodijeljenim dozvolama, aplikacija može pristupati datotekama, sistemskim informacijama, mrežnim postavkama i drugim resursima.

Korištenje AI-ja u pregledniku nije jamstvo potpune privatnosti, ali preglednici u pravilu ograničavaju izravan pristup internim resursima računala. Razlika postaje sve važnija razvojem AI agenata koji mogu samostalno uređivati dokumente, izvršavati programski kod, pristupati datotečnim sustavima i upravljati drugim aplikacijama.

## Što kaže GDPR?

**Opća uredba o zaštiti podataka zahtijeva zakonitu, poštenu i transparentnu obradu osobnih podataka te ograničavanje prikupljanja na podatke koji su potrebni za određenu svrhu.** Sprječavanje prijevara može predstavljati legitiman interes kompanije, ali ne daje automatsko pravo na neograničeno prikupljanje podataka. Potrebno je razmotriti nužnost postupka, proporcionalnost i prava korisnika. Europski odbor za zaštitu podataka u konačnim smjernicama iz 2024. razmatra primjenu pravila elektroničke privatnosti na pristup podacima s korisničkih uređaja, uključujući tehnologije koje nisu kolačići.

Sama činjenica da je Anthropic priznao šire mogućnosti programskog koda ne predstavlja konačan dokaz povrede GDPR-a. Međutim, otvara pitanja koja bi mogla zahtijevati dodatna objašnjenja kompanije i procjenu nadležnih tijela.

## Vrijede li jednaka pravila za male poduzetnike i tehnološke divove?

Dok se od malih internetskih portala, trgovina i poduzetnika zahtijeva precizno upravljanje privolama korisnika čak i za osnovne alate za analizu posjećenosti, velike tehnološke kompanije raspolažu mogućnostima prikupljanja znatno detaljnijih podataka izravno s korisničkih uređaja.

Slučaj Anthropica otvara pitanje proporcionalnosti regulatornog nadzora i jednakog postupanja prema svim sudionicima digitalnog gospodarstva, neovisno o njihovoj veličini, tržišnoj vrijednosti i tehnološkoj moći. Zaštita osobnih podataka ne smije postati administrativno i financijsko opterećenje prvenstveno za male poduzetnike, dok se postupci velikih kompanija preispituju tek nakon što ih neovisni istraživači razotkriju.

**GDPR mora jednako vrijediti za mali internetski portal s nekoliko stotina posjetitelja i za globalnu tehnološku kompaniju s milijunima korisnika.**

## Može li Anthropic biti kažnjen?

Ako nadležna tijela utvrde povredu GDPR-a, za određene povrede predviđene su maksimalne kazne do 20 milijuna eura ili četiri posto ukupnog godišnjeg svjetskog prometa, ovisno o tome koji je iznos veći. Isprika, zaustavljanje testiranja i brisanje podataka ne poništavaju automatski eventualnu prethodnu povredu propisa. Do 30. prosinca 2026. nismo pronašli javnu potvrdu da je europsko nadzorno tijelo otvorilo formalnu istragu upravo zbog ovog testa.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

Na društvenim mrežama pojavili su se pozivi korisnicima da izbrišu Claude i prestanu koristiti njegove aplikacije. Istodobno, drugi smatraju da bi odustajanje od umjetne inteligencije zbog straha od prikupljanja podataka moglo smanjiti konkurentnost pojedinaca i kompanija. Smatramo da je takva rasprava pogrešno postavljena.

* Tehnološki napredak ne bi trebao zahtijevati odricanje od privatnosti.
* Plaćanje AI pretplate ne bi trebalo podrazumijevati neograničen pristup korisničkom uređaju.
* Sprječavanje prijevara mora biti proporcionalno stvarnim sigurnosnim potrebama.
* Korisnici bi trebali znati kojim podacima instalirane AI aplikacije mogu pristupati.
* Posebnu pozornost potrebno je posvetiti poslovnim uređajima i povjerljivim informacijama.

Posebno zabrinjava to što je modul postao predmet javne rasprave nakon što ga je otkrio neovisni programer, a ne nakon prethodnog jasnog predstavljanja testa korisnicima. Što bi se dogodilo da ga nitko nije otkrio?

**Ne moramo birati između umjetne inteligencije i prava na privatnost. Imamo pravo zahtijevati oboje.**

**Pratite Metaadvisor.eu za više neovisnih vijesti i analiza o umjetnoj inteligenciji, tehnologiji, poslovanju i financijskim tržištima.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Sadržaj je informativan i ne predstavlja financijski, investicijski ni pravni savjet.
