---
title: "Aave i Morpho: stotine milijuna dolara izložene USDe-u, a velike kreditne pozicije blizu praga likvidacije"
slug: "aave-morpho-usde-koncentracija-rizika-blizu-likvidacije"
date: "2026-12-21T22:30:00Z"
category: "crypto"
translationKey: "aave-morpho-usde-concentration-risk-2026-12"
editorial_source: "Primarni: LlamaRisk – Risk Stewards: Add and Draw Cap Increases on Aave V4, 21.12.2026.; Primarni: LlamaRisk – Risk Stewards: Cap Changes on Aave V4, 3.12.2026.; Primarni: Morpho – dokumentacija protokola i izoliranih tržišta; Primarni: Morpho – dokumentacija likvidacija; Podaci tržišta: MorphoWatch – stablecoin markets; Vremenski presjek pojedinačnih pozicija: MetaAdvisor DeFi Whale Watch, 21.12.2026. u 08:32 CET."
source_url: "https://governance.aave.com/t/risk-stewards-add-and-draw-cap-increases-on-aave-v4-2026-12-21/26819"
author: "Metaadvisor.eu"
image_url: "/images/defi/Aave-Morpho-USDe-Concentration-Risk.jpg"
featured_image: "/images/defi/Aave-Morpho-USDe-Concentration-Risk.jpg"
image: "/images/defi/Aave-Morpho-USDe-Concentration-Risk.jpg"
thumbnail: "/images/defi/Aave-Morpho-USDe-Concentration-Risk.jpg"
image_alt: "Ilustracija koncentracije rizika USDe kolaterala na Aave i Morpho tržištima."
image_credit: "Metaadvisor.eu"
tags: ["Aave", "Aave V4", "Morpho", "Ethena", "USDe", "Avalanche", "DeFi", "Liquidation", "Health Factor", "Risk Management"]
description: "LlamaRisk upozorava na dominaciju jedne USDe kreditne pozicije na Aave V4 tržištu na Avalancheu, dok praćene Morpho pozicije imaju vrlo uske sigurnosne margine."
summary: "LlamaRisk upozorava na dominaciju jedne USDe kreditne pozicije na Aave V4 tržištu na Avalancheu, dok praćene Morpho pozicije imaju vrlo uske sigurnosne margine."
categories: ["crypto"]
localization_review_sha256: "ecd652939c0da085b344f6709b8d53b172bb6f8386bf21eab0066ca8b506f292"
---

*Naslovna slika je ilustrativna.*

**Novi podaci s Aaveova službenog foruma pokazuju izrazitu koncentraciju Ethena USDe kolaterala na Avalancheu. Istodobno, MetaAdvisorov DeFi Whale Watch prati velike pozicije na Morpho tržištima u kojima je sigurnosna margina do moguće likvidacije vrlo mala. Ti pokazatelji ne dokazuju aktualni slom USDe-a, ali upozoravaju koliko brzo promjena tržišnih uvjeta može stvoriti pritisak na niz povezanih kreditnih pozicija.**

LlamaRisk je 21. prosinca 2026. na upravljačkom forumu Aavea objavio prijedlog povećanja limita na nekoliko Aave V4 tržišta. Posebno je zanimljiv Ethena Ecosystem Spoke na Avalancheu, na kojem jedna kreditna pozicija drži gotovo sav USDe kolateral.

## USDe nije isto što i dolari na bankovnom računu

Ethena USDe je sintetički dolar koji nastoji zadržati vrijednost blizu jednog američkog dolara. Njegov model uključuje kolateral i strategije zaštite od promjene tržišne vrijednosti, među ostalim primjenom izvedenica. Time se razlikuje od jednostavnog opisa stablecoina koji je izdan u odnosu jedan prema jedan za gotovinu na bankovnom računu.

Rizici uključuju likvidnost kolateralne imovine, cijenu i dostupnost zaštitnih pozicija, stope financiranja izvedenica, rizike skrbnika ili drugih ugovornih strana te troškove i mogućnost otkupa. Na DeFi tržištima pristupa im se i kroz dodatne pametne ugovore i cjenovne izvore (oracle).

Ako USDe vrijedi blizu jednog dolara, to ne znači da kreditna pozicija u kojoj je korišten kao kolateral nužno ima veliku sigurnosnu marginu. Marginu određuju iznos duga, omjer posudbe prema kolateralu, pravila konkretnog tržišta i cijene koje koristi protokol.

## Aave V4: gotovo sav USDe kolateral kod jedne pozicije

Prema objavi LlamaRiska, 98,8 posto dopuštenog limita od 225 milijuna USDe bilo je iskorišteno. To je približno 222,3 milijuna USDe na cijelom promatranom tržištu, odnosno približno isti iznos u dolarima uz pretpostavku cijene blizu pariteta.

Jedna pozicija drži gotovo sav taj kolateral i koristi ga za zaduživanje u USDt-u i USAT-u. Njezin faktor zdravlja (health factor, HF) iznosi približno 1,06.

| Aave V4, Avalanche | Stanje/prijedlog |
|---|---:|
| Trenutačni limit USDe depozita | 225 milijuna |
| Iskorištenost | 98,8 % |
| Ukupni iskorišteni USDe limit, izračun | 222,3 milijuna |
| Predloženi novi limit USDe | 325 milijuna |
| Povećanje limita USDe | 44,4 % |
| Trenutačni limit USDt zaduživanja | 185 milijuna |
| Predloženi limit USDt zaduživanja | 300 milijuna |
| Povećanje limita USDt zaduživanja | 62,2 % |
| HF dominantne pozicije | 1,06 |

Nije neovisno utvrđen točan iznos kolaterala i duga pojedinačnog novčanika. Iznos od 222,3 milijuna odnosi se na cjelokupno promatrano tržište. Prijedlog povećanja limita ne znači da je dodatnih 100 milijuna USDe već položeno ili da je 115 milijuna dodatnog USDt-a već pozajmljeno.

LlamaRisk je još 3. prosinca izvijestio o približno 120,88 milijuna USDe na tom tržištu i vrlo tijesnom faktoru zdravlja dominantne pozicije. U odnosu na današnji agregat, izloženost tržišta povećala se za približno 84 posto. Bez potvrđenih adresa i cjelovite povijesti transakcija ne može se automatski zaključiti da je jedan isti korisnik izvršio cijelu tu promjenu.

Objava također predlaže veći limit za USDt depozite na glavnom Spokeu. Podaci o visokoj popunjenosti limita i jednom velikom dobavljaču likvidnosti upozoravaju na dodatnu koncentraciju i na strani kreditora, ne samo zaduženih korisnika.

{{< support1 >}}

## Morpho: male sigurnosne margine na zasebnim tržištima

Morpho omogućuje stvaranje pojedinačnih tržišta s vlastitim parametrima, uključujući vrstu duga, kolateral, cjenovni izvor i maksimalni omjer posudbe pri kojem se aktivira likvidacija, LLTV (liquidation loan-to-value).

Prema očitanju DeFi Whale Watcha u 08:32 CET 21. prosinca:

| Tržište | Kolateral | Dug | HF |
|---|---:|---:|---:|
| Base – USDe/USDC | 90,43 milijuna USD | 82,19 milijuna USD | 1,006 |
| Robinhood Chain – USDe/USDG | 105,08 milijuna USD | 94,62 milijuna USD | 1,016 |

MorphoWatch evidentira tržišta s USDe kolateralom i LLTV-om od 91,5 posto. Pomoću tog parametra navedeni kolateral i dug daju približno iste faktore zdravlja kao u promatranim očitanjima: oko 1,007 i 1,016.

To je matematička provjera međusobne dosljednosti iznosa, ne neovisna potvrda vlasnika, povijesti pozicije ili točnog trenutka svih navedenih vrijednosti. Izvorne adrese i blokovi Morpho pozicija nisu bili dostupni za samostalnu rekonstrukciju. Stoga se ti iznosi moraju navoditi kao vremenski određen nalaz našeg monitoringa, a ne kao službeno potvrđeni pojedinačni dugovi od strane Morpha.

## Koliko je mala margina do likvidacije?

Health factor pokazuje omjer efektivne vrijednosti kolaterala, nakon primjene praga likvidacije, i vrijednosti duga. Kada dosegne 1, pozicija je načelno izložena likvidaciji, ovisno o pravilima protokola.

Ako se pretpostavi da se samo cijena kolaterala proporcionalno mijenja, da dug i ostali uvjeti ostaju nepromijenjeni te da oracle odmah odražava tu promjenu, približna margina pada do praga iznosi 1 − 1/HF.

| HF | Ilustrativni pad efektivne vrijednosti kolaterala do HF 1 |
|---:|---:|
| 1,06 | Oko 5,66 % |
| 1,006 | Oko 0,60 % |
| 1,016 | Oko 1,57 % |

Za dvije Morpho pozicije to znači da je sigurnosna margina vrlo uska. Međutim, to nisu potvrđene burzovne cijene likvidacije. Na rezultat utječu konfiguracija oraclea, valutni odnos između kolaterala i duga, obračun kamate, ostala imovina u poziciji i promjene pravila protokola.

Nema dokaza da je na dan objave USDe izgubio paritet u mjeri dovoljnoj za navedene likvidacije. Visoka zaduženost i mala margina pokazuju osjetljivost na budući stres, ne da se stres već dogodio.

## Što se događa ako više pozicija istodobno postane rizično?

U DeFi sustavima likvidatori mogu otplatiti dio problematičnog duga i preuzeti odgovarajući kolateral prema pravilima tržišta. Ako je likvidnost dovoljna, to pomaže održavati solventnost protokola. Ako se na tržištu istodobno pojavi velika količina kolaterala za prodaju, cijena može biti pod dodatnim pritiskom.

Povezanost više tržišta preko iste imovine može proširiti rizik. Odvojena tržišta Morpha ne moraju imati identične gubitke, ali mogu biti osjetljiva na isti pad vrijednosti USDe-a ili poteškoće njegove konverzije.

Ne treba pretpostaviti ni da su pozicije na Aaveu i Morphu u vlasništvu iste osobe ili da predstavljaju potpuno neovisne iznose kapitala. Moguće je ponovno korištenje izloženosti kroz više protokola, ali ono u konkretnom slučaju nije dokazano.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

Za sigurnost kreditnog tržišta nije dovoljan samo podatak o ukupnoj vrijednosti kolaterala. Potrebno je pratiti tko kontrolira velike pozicije, koliki je udio najvećeg dužnika i najvećeg dobavljača likvidnosti, koliko se brzo mijenjaju faktori zdravlja te koliko imovine likvidatori u stresnoj situaciji stvarno mogu prodati.

Povećanje limita može omogućiti rast tržišta i privući nove korisnike. Ako većinu dostupnog prostora zauzme jedan iznimno veliki korisnik, ono može i dodatno koncentrirati rizik. Samo povećanje limita nije dokaz da će se to dogoditi.

**Slučaj USDe pokazuje da čak i kolateral osmišljen za održavanje vrijednosti blizu jednog dolara može stvoriti vrlo osjetljivu kreditnu poziciju uz dovoljno velik dug.** Zato nije dovoljno pratiti samo cijenu stablecoina; potrebno je pratiti i strukturu zaduženja oko njega.

**Pratite Metaadvisor.eu za neovisne vijesti i analize tehnologije, kriptoimovine i financijskog poslovanja.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Iznosi su vremenski određeni. Predloženi limiti nisu izvršeno zaduživanje, a 222,3 milijuna USDe odnosi se na cijelo promatrano tržište Aavea. Morpho pozicije nisu neovisno rekonstruirane; depeg i likvidacije navedenih pozicija nisu potvrđeni.

<!-- Urednički izvori (ne prikazuju se u tekstu):
https://governance.aave.com/t/risk-stewards-add-and-draw-cap-increases-on-aave-v4-2026-12-21/26819
https://governance.aave.com/t/risk-stewards-cap-changes-on-aave-v4-2026-12-03/26642
https://docs.morpho.org/learn/concepts/blue/
https://docs.morpho.org/learn/concepts/blue/liquidation/
https://morphowatch.com/stablecoins/
Vremenski presjek pojedinačnih pozicija: MetaAdvisor DeFi Whale Watch, 21.12.2026. u 08:32 CET.
-->
