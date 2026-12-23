---
title: "Zcash i kvantna sigurnost: Anthropic istražuje nove kriptografske sustave, a Zcash planira zaštitu starijih sredstava"
slug: "zcash-kvantna-sigurnost-anthropic-claude-sapling-bitcoin"
date: "2026-12-23T20:00:00Z"
category: "crypto"
translationKey: "zcash-post-quantum-security-2026-12"
editorial_source: "Anthropic crypto-notes, 22 December 2026; Zcash Foundation NU8; CoinDesk technical reporting, 23 December; reports on proposed Sapling pause; MEXC screenshot, 22 December 2026"
source_url: "https://github.com/anthropics/crypto-notes/blob/main/notes/000012-pq-zcash/README.md"
author: "Metaadvisor.eu"
image_url: "/images/crypto/Zcash-quantum-security.jpg"
featured_image: "/images/crypto/Zcash-quantum-security.jpg"
image: "/images/crypto/Zcash-quantum-security.jpg"
thumbnail: "/images/crypto/Zcash-quantum-security.jpg"
image_alt: "Ilustracija Zcasha, kvantnog računanja i kriptografske sigurnosti."
image_credit: "Metaadvisor.eu"
tags: ["Zcash", "ZEC", "Bitcoin", "BTC", "Anthropic", "Claude", "Quantum Computing", "Post-Quantum Cryptography", "NU8", "Sapling", "Ironwood", "Blockchain Security"]
description: "Anthropic istražuje postkvantne kriptografske konstrukcije za Zcash i Bitcoin. Zcashova nadogradnja NU8 uvodi prve postkvantne potpise, a zajednica razmatra zaštitu starijih sredstava."
summary: "Anthropic istražuje postkvantne kriptografske konstrukcije za Zcash i Bitcoin. Zcashova nadogradnja NU8 uvodi prve postkvantne potpise, a zajednica razmatra zaštitu starijih sredstava."
categories: ["crypto"]
localization_review_sha256: "a92aa052e94ec11faa6ef3aef2f8fbf6c814ea64a2415cbd09fefabbb05ce59d"
---

*Naslovna slika je ilustrativna.*

**Rasprava o kvantnim računalima i sigurnosti kriptovaluta više nije samo teoretsko pitanje. Anthropicovo istraživanje novih kriptografskih konstrukcija za Zcash pokazuje koliko je složeno zaštititi ne samo vlasništvo nad digitalnim novcem nego i privatnost transakcija. Istodobno se u samoj Zcash zajednici provode prve postkvantne nadogradnje i raspravlja o privremenom zatvaranju jednog od starijih bazena privatnih sredstava.**

Zcash (ZEC) privukao je dodatnu pozornost tijekom naglog tržišnog oporavka 22. prosinca 2026. No dugoročna sigurnost protokola, a ne kratkotrajna promjena cijene, središnja je tema ovog istraživanja. Ne postoji potvrda da je kvantni napad već izvršen na Zcash ili Bitcoin.

## Zašto kvantno računalo predstavlja problem za kriptovalute?

Današnje kriptovalute koriste digitalne potpise kojima vlasnik dokazuje da ima pravo raspolagati sredstvima. Privatni ključ ne objavljuje se, ali se kriptografski provjerava da potpis odgovara javnom ključu. Bitcoin i postojeće konstrukcije Zcasha koriste kriptografiju eliptičkih krivulja u različitim dijelovima sustava.

Dovoljno snažno, pouzdano kvantno računalo moglo bi primjenom Shorova algoritma riješiti određene matematičke probleme na kojima se ta sigurnost temelji. To nije isto što i običan napad kojim netko pogađa lozinku, krade seed phrase ili kompromitira burzu. Radilo bi se o slabljenju matematičke zaštite na kojoj se temelje određeni digitalni potpisi.

Dostupna kvantna računala ne mogu se automatski smatrati sposobnima za takav napad. Potrebni su dovoljno velik broj pouzdanih logičkih kubita, korekcija pogrešaka i znatni računalni resursi. Upravo zato priprema mreže prije pojave takve tehnologije ima smisla: globalne decentralizirane mreže, novčanici i uređaji ne nadograđuju se preko noći.

## Što istražuje Anthropic?

U javnom repozitoriju crypto-notes Anthropic objavljuje istraživačke bilješke koje razmatraju moguće kriptografske nadogradnje Bitcoina i Zcasha. Bilješke o Zcashu obuhvaćaju različite postkvantne konstrukcije, dvanaest eksperimentalnih modela blockchain knjige izgrađenih od početka, modele prijenosa vrijednosti i formalne dokaze dijelova njihovih sigurnosnih svojstava.

Posebno su zahtjevni dokazi bez otkrivanja znanja (zero-knowledge proofs). Takav dokaz omogućuje provjeru da je transakcija dopuštena, bez otkrivanja svih informacija o iznosu, pošiljatelju i primatelju. Za postkvantnu privatnu mrežu nije dovoljno samo zamijeniti jednu vrstu digitalnog potpisa drugom. Potrebno je razmotriti i obveze (commitments), kriptografske dokaze, upravljanje ključevima, gledateljske ključeve i način na koji novčanik prepoznaje vlastite transakcije.

Istraživanje razmatra konstrukcije utemeljene na hash funkcijama i rešetkastoj kriptografiji. Kod jedne skupine predloženih pristupa naglasak je na jednostavnijim sigurnosnim pretpostavkama, dok drugi pristupi ispituju kako postići kraće dokaze ili učinkovitije provjere. Odabrani matematički teoremi provjereni su u sustavu Lean, ali autori izričito razlikuju dokazivanje svojstava modela od testiranja eksperimentalnih programa.

Drugim riječima, **formalno dokazana tvrdnja o matematičkom modelu nije potvrda da je cijeli produkcijski blockchain siguran.** Eksperimentalni kod nije usvojena nadogradnja Zcasha, niti Anthropic samostalno odlučuje koja će se konstrukcija implementirati u mreži.

## Kolika je cijena postkvantne sigurnosti?

Klasični Bitcoinov Schnorrov potpis zauzima 64 bajta. U zasebnoj analizi Bitcoinova prijedloga Anthropic navodi 5.777 bajtova za stateless SHRINCS potpis, oko 90 puta više. To je usporedba konkretnih Bitcoinovih konstrukcija, ne mjerenje veličine svih Zcash potpisa. U jednom testu najnepovoljnijeg slučaja promjene Bitcoinovih pravila, kako prenosi CoinDesk na temelju istraživačkih bilješki, provjera bloka na jednom procesorskom jezgru porasla je s približno tri na 33 sekunde. To nije predviđanje koliko će trajati svaki Bitcoinov blok, nego primjer posljedica nepažljive izmjene pravila provjere. To nije samo pitanje veličine jedne transakcije, nego i ukupne količine podataka koju moraju obraditi svi čvorovi mreže te vremena potrebnog za provjeru blokova.

Ako se poveća veličina digitalnih potpisa ili dokaza, moguće su posljedice:

* veća količina podataka u blockchainu i veći zahtjevi za pohranu;
* veći mrežni promet pri distribuciji transakcija i blokova;
* dulje vrijeme provjere pojedinih složenih transakcija;
* sporije stvaranje kriptografskih dokaza na mobitelima i slabijim računalima;
* mogući rast naknada ili potreba za drukčijim pravilima kapaciteta mreže.

Smisao istraživanja je pronaći prihvatljiv kompromis, a ne jednostavno zamijeniti algoritam bez razmatranja posljedica za cijelu mrežu.

{{< support1 >}}

## Što je Zcash već napravio?

Zcash Foundation objavila je da je nadogradnja NU8 aktivirana na glavnoj mreži u prosincu 2026. Uvedena je nova vrsta transparentne adrese koja koristi postkvantnu potpisnu shemu Bonsai. Za razliku od klasičnih potpisa eliptičkih krivulja, Bonsai se oslanja na hash funkcije.

NU8 također uvodi proširivi format transakcija koji omogućuje buduće nadogradnje privatnih bazena i zatvara Sapling za nove uplate. To ne znači da je sva postojeća imovina automatski postkvantno zaštićena.

| Dio Zcash sustava | Stanje nakon NU8 |
|---|---|
| Nova transparentna adresa | Uvedena postkvantna shema potpisa Bonsai |
| Sapling | Nove uplate onemogućene; postojeća sredstva mogu se povući dok važe sadašnja pravila |
| Orchard | Zaseban privatni bazen |
| Ironwood | Privatni bazen s predviđenim mehanizmom kvantnog oporavka |
| Budući postkvantni privatni bazen | Predmet daljnjeg razvoja |

Privatnost i mogućnost kvantnog oporavka nisu isto što i potpuna postkvantna sigurnost. Mehanizam oporavka treba omogućiti vlasniku da u budućnosti dokaže svoje pravo na sredstva i prijeđe na sigurniju konstrukciju.

## Novi prijedlog: privremeno zaustavljanje povlačenja iz Saplinga

Prema izvještajima koji prenose zajednički prijedlog Zcash Foundationa, Valargroupa, Zcash Labsa, Shielded Labsa i drugih organizacija, 23. prosinca predloženo je privremeno onemogućavanje povlačenja sredstava iz starog Sapling bazena od 12. siječnja 2027., do uvođenja odgovarajućeg mehanizma oporavka. Prema objavljenim informacijama, u Saplingu se nalazi manje od 1,5 posto cirkulirajuće ponude ZEC-a.

Prijedlog se odnosi na promjenu pravila mreže i još nije isto što i aktivirana obustava. Predviđeno je savjetovanje zajednice do 5. siječnja 2027. i postizanje dogovora o implementaciji. Orchard i Ironwood nisu obuhvaćeni tim prijedlogom. Cilj za razvoj mehanizma oporavka jest siječanj 2027., bez zajamčenog datuma dostupnosti.

Prema izvještajima o prijedlogu organizacije navode da nemaju potvrdu trenutačnog napada na Sapling. Ovo je preventivna mjera. Vlasnici koji još koriste starije novčanike trebaju provjeriti koju vrstu adrese i bazena koriste, sačuvati sigurnosne kopije, čitati službene obavijesti i provjeriti kompatibilnost prije prijenosa. Sama činjenica da netko posjeduje ZEC na burzi ne znači da osobno koristi Sapling.

## Što je s Bitcoinom?

Anthropicov repozitorij sadrži i analizu prijedloga za Bitcoinove buduće kriptografske nadogradnje. Između ostalog razmatra se sigurnosna rezervna mogućnost korištenja postkvantnog ključa ako se postojeća vrsta potpisa u budućnosti pokaže nepouzdanom.

Bitcoin ima drukčiju arhitekturu i ne mora rješavati sve zahtjeve koje postavlja privatni Zcash bazen. Ipak, obje mreže moraju odgovoriti na vrlo teško pitanje: kako zaštititi stara sredstva, uključujući ona čiji vlasnici dugo nisu bili aktivni ili nemaju pristup svojim ključevima?

Kada se javni ključ već nalazi u javnom blockchainu, podaci su trajno dostupni. Postkvantna migracija ne može retroaktivno učiniti već objavljeni ključ tajnim. Potrebna je nova konstrukcija i pravodobno premještanje ili drugi način dokazivanja legitimnog vlasništva.

## Je li rast ZEC-a povezan s kvantnom sigurnošću?

Na MEXC-ovu tržišnom prikazu 22. prosinca u 22:12 CET ZEC se trgovao oko 758,05 USDT, uz prikazani rast u 24 sata od 24,01 posto. Prikazani minimum bio je 589, a maksimum 760 USDT. To je presjek trgovanja na jednoj platformi, ne današnja cijena ni dokaz da je ista cijena bila dostupna na svim burzama.

U razdoblju šireg kripto oporavka rast može biti posljedica promjene raspoloženja tržišta, kupnje, zatvaranja kratkih pozicija ili ograničene likvidnosti. Razvoj postkvantne zaštite može biti važan za dugoročnu percepciju Zcasha, ali iz činjenice da su se tehničke vijesti i rast cijene vremenski podudarili ne može se izvesti zaključak o uzročnoj vezi.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

* Kvantna sigurnost nije jednokratna nadogradnja. Potrebno je zaštititi protokol, novčanike, postojeće ključeve i način dokazivanja vlasništva.
* Zcashova NU8 nadogradnja konkretan je korak, ali nije dokaz da je svaki ZEC već postkvantno zaštićen.
* Rasprava o Saplingu pokazuje koliko je važna kompatibilnost starijih novčanika i postupanje s neaktivnim sredstvima.
* AI može ubrzati istraživanje, formalne dokaze i izradu prototipova. Implementacija zahtijeva neovisnu stručnu reviziju, testiranje i odluke zajednice.
* Tržišna cijena tokena i napredak kriptografskog istraživanja različite su stvari.

Zcash je posebno zanimljiv zato što pokušava očuvati privatnost i vlasništvo nad sredstvima u isto vrijeme. Ako u tome uspije, stečena iskustva mogla bi biti važna i za druge mreže koje razvijaju postkvantnu infrastrukturu.

**Pratite Metaadvisor.eu za neovisne vijesti i analize tehnologije, umjetne inteligencije, kriptoimovine i poslovanja.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Istraživački rad nije usvojena nadogradnja Zcasha. Prijedlog obustave povlačenja iz Saplinga prenosi se prema medijskim izvještajima; nije potvrđena njegova aktivacija. Cijena je povijesni presjek s MEXC-a, a ne današnja kotacija. Članak nije financijski savjet.

<!-- Urednički izvori (ne prikazuju se u tekstu):
https://github.com/anthropics/crypto-notes/blob/main/notes/000012-pq-zcash/README.md
https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/README.md
https://forum.zcashcommunity.com/t/nu8-updates/60063
https://forum.zcashcommunity.com/t/nu8-is-live-post-quantum-signatures-arrive-on-zcash-mainnet/60258
https://www.coindesk.com/tech/2026/12/23/anthropic-s-claude-flags-gaps-in-bitcoin-s-plan-to-guard-against-quantum-computers
https://btccast.com/2026/12/23/zcash-groups-propose-january-12-pause-on-sapling-withdrawals/
-->
