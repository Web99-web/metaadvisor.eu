---
title: 'Bitcoin od 20.000 do 70.000 USD: što otkrivaju božićne PUT i CALL financijske opcije?'
slug: bitcoin-20000-70000-put-call-bozicne-financijske-opcije
date: '2026-12-08T11:18:34+01:00'
draft: false
category: crypto
translationKey: bitcoin-christmas-put-call-options-2026
editorial_source: Deribit; Castle Labs; MarketRiver; OnchainBeat; Curvature Labs; MetaAdvisor calculations (market snapshots require verification)
source_url: ''
author: Metaadvisor.eu
image_url: /images/daily-charts/BTC-PUT-CALL-financial-options.jpg
featured_image: /images/daily-charts/BTC-PUT-CALL-financial-options.jpg
image: /images/daily-charts/BTC-PUT-CALL-financial-options.jpg
thumbnail: /images/daily-charts/BTC-PUT-CALL-financial-options.jpg
image_alt: 'Bitcoin od 20.000 do 70.000 USD: što otkrivaju božićne PUT i CALL financijske opcije?'
image_credit: Metaadvisor.eu
tags:
- Bitcoin
- Options
description: Kako funkcioniraju Bitcoin PUT i CALL opcije, što pokazuju otvorene pozicije i zašto božićni istek nije otključavanje BTC-a.
summary: Kako funkcioniraju Bitcoin PUT i CALL opcije, što pokazuju otvorene pozicije i zašto božićni istek nije otključavanje BTC-a.
categories:
- crypto
weight: 1
priority: 1
localization_review_sha256: "6fb3e7decc99d34f9972e066cb0d4cfb0cb4b7aba9fa03f71f7d3cd6e818e362"
---

*Naslovna slika je ilustrativna.*

**Na Božić, 25. prosinca 2026., istječe velika skupina Bitcoin opcija na Deribitu. Prema tržišnim presjecima korištenima za ovu analizu, nominalna vrijednost ugovora porasla je s približno 9,1 na 9,64 milijarde dolara. Značajne otvorene PUT pozicije nalaze se na razinama od 20.000 do 50.000 USD, dok CALL pozicije uključuju i razine iznad 70.000 USD, sve do 120.000 USD u odabranim podacima. To su izvršne cijene ugovora, a ne prognozirani raspon cijene Bitcoina.**

## Što su financijske opcije?

Opcija kupcu daje pravo, ali ne i obvezu, kupnje (CALL) ili prodaje (PUT) imovine po unaprijed ugovorenoj izvršnoj cijeni (strike). Kupac plaća premiju, a prodavatelj preuzima obvezu isplate ako opcija pri izvršenju ima vrijednost. Datum isteka određuje kada se ugovor završava. Otvorene pozicije (open interest) mjere količinu nepodmirenih ugovora, a nominalna vrijednost veličinu financijske izloženosti. Ni jedno ni drugo nije iznos plaćenih premija.

| Vrsta opcije | Pravo kupca | Uobičajena namjena |
|---|---|---|
| PUT | Prodaja po izvršnoj cijeni | Zaštita od pada ili špekulacija na pad |
| CALL | Kupnja po izvršnoj cijeni | Izloženost rastu cijene |

## PUT opcija – zaštita od pada

Pretpostavimo da je početna tržišna cijena Bitcoina 47.500 USD. Investitor posjeduje jedan BTC kupljen po toj cijeni i plaća ilustrativnu premiju od 1.000 USD za PUT opciju na jedan BTC s izvršnom cijenom 40.000 USD i istekom 25.12.2026. Ne kupuje Bitcoin za 1.000 USD, nego plaća pravo na financijsku zaštitu ispod 40.000 USD. Ako BTC na Božić vrijedi 30.000 USD, bruto isplata iznosi 10.000 USD, a rezultat opcije nakon premije 9.000 USD. Iznad izvršne cijene opcija istječe bez vrijednosti; prag rentabilnosti same opcije je 39.000 USD.

| Cijena BTC-a na Božić | Bruto isplata | Rezultat opcije nakon premije |
|---|---|---|
| 60.000 USD | 0 USD | −1.000 USD |
| 47.500 USD | 0 USD | −1.000 USD |
| 40.000 USD | 0 USD | −1.000 USD |
| 39.000 USD | 1.000 USD | 0 USD |
| 35.000 USD | 5.000 USD | +4.000 USD |
| 30.000 USD | 10.000 USD | +9.000 USD |
| 20.000 USD | 20.000 USD | +19.000 USD |
| 10.000 USD | 30.000 USD | +29.000 USD |

## Kako PUT štiti ukupno ulaganje?

Investitor je ukupno izdvojio 48.500 USD za Bitcoin i zaštitu. Ako cijena padne ispod 40.000 USD, dobitak na PUT opciji kompenzira svaki dodatni dolar pada Bitcoina. Ukupni gubitak pri isteku u ovom pojednostavljenom modelu ograničen je na 8.500 USD, dok investitor i dalje sudjeluje u rastu cijene umanjenom za premiju.

| Cijena BTC-a na Božić | Rezultat BTC-a | Rezultat opcije nakon premije | Ukupan rezultat |
|---|---|---|---|
| 60.000 USD | +12.500 USD | −1.000 USD | +11.500 USD |
| 47.500 USD | 0 USD | −1.000 USD | −1.000 USD |
| 40.000 USD | −7.500 USD | −1.000 USD | −8.500 USD |
| 35.000 USD | −12.500 USD | +4.000 USD | −8.500 USD |
| 30.000 USD | −17.500 USD | +9.000 USD | −8.500 USD |
| 20.000 USD | −27.500 USD | +19.000 USD | −8.500 USD |
| 10.000 USD | −37.500 USD | +29.000 USD | −8.500 USD |

![Ukupan gubitak pri padu BTC-a na 20.000 USD](/images/daily-charts/bitcoin-options/put-protection-hr.svg)


{{< support1 >}}

## CALL opcija – izloženost rastu

Uz istu početnu cijenu BTC-a od 47.500 USD, drugi investitor plaća ilustrativnih 1.000 USD za CALL opciju na jedan BTC s izvršnom cijenom 60.000 USD i istekom 25.12.2026. Ne mora kupiti cijeli Bitcoin. Ako BTC na Božić vrijedi 70.000 USD, bruto isplata iznosi 10.000 USD, a rezultat nakon premije 9.000 USD. Prag rentabilnosti je 61.000 USD. Ako cijena pri isteku ne prijeđe 60.000 USD, gubi cijelu premiju. Rizici prodavatelja nepokrivene opcije mogu biti znatno veći.

| Cijena BTC-a na Božić | Bruto isplata | Rezultat opcije nakon premije |
|---|---|---|
| 30.000 USD | 0 USD | −1.000 USD |
| 47.500 USD | 0 USD | −1.000 USD |
| 60.000 USD | 0 USD | −1.000 USD |
| 61.000 USD | 1.000 USD | 0 USD |
| 65.000 USD | 5.000 USD | +4.000 USD |
| 70.000 USD | 10.000 USD | +9.000 USD |
| 80.000 USD | 20.000 USD | +19.000 USD |
| 100.000 USD | 40.000 USD | +39.000 USD |

## Isprobajte kako se mijenja rezultat PUT i CALL opcije

Pomicanjem klizača moguće je odabrati hipotetsku cijenu Bitcoina na Božić i usporediti rezultat dviju zasebnih kupljenih opcija. Polazna cijena BTC-a iznosi 47.500 USD, izvršna cijena PUT opcije 40.000 USD, izvršna cijena CALL opcije 60.000 USD, a ilustrativna premija za svaku opciju 1.000 USD. Grafikon prikazuje rezultat nakon premije, a ne vrijednost cjelokupnog portfelja.

{{< btc-options-simulator >}}

## Kako se određuje premija?

Premija od 1.000 USD u oba primjera je hipotetska, a ne tržišna kotacija. Stvarna premija ovisi o tržišnoj i izvršnoj cijeni, vremenu do isteka, očekivanoj volatilnosti i ponudi i potražnji. Primjeri pretpostavljaju dolarski obračun bez naknada; kod premija i isplata u BTC-u dolarski rezultat može odstupati.

## Gdje su koncentrirane otvorene opcije?

Odabrani tržišni presjeci prikazuju značajnu koncentraciju PUT ugovora na 35.000, 40.000 i 45.000 USD te CALL ugovora na 60.000, 80.000, 100.000 i 120.000 USD. Nominalne vrijednosti u tablicama izračunate su prema referentnoj cijeni 47.500 USD, a ne prema izvršnoj cijeni. Svaki ugovor ima kupca i prodavatelja; otvorene pozicije same ne dokazuju očekivanja rasta ili pada.

### Otvorene PUT opcije

| Izvršna cijena | Otvorene pozicije (BTC) | Nominalna vrijednost (mil. USD) |
|---|---|---|
| 20.000 USD | 4.753,8 | 225,8 |
| 30.000 USD | 3.143,0 | 149,3 |
| 35.000 USD | 7.017,1 | 333,3 |
| 40.000 USD | 6.304,2 | 299,4 |
| 45.000 USD | 7.301,4 | 346,8 |
| 50.000 USD | 6.560,7 | 311,6 |

![Otvorene PUT opcije](/images/daily-charts/bitcoin-options/put-positions-hr.svg)


### Otvorene CALL opcije

| Izvršna cijena | Otvorene pozicije (BTC) | Nominalna vrijednost (mil. USD) |
|---|---|---|
| 60.000 USD | 7.000,3 | 332,5 |
| 65.000 USD | 3.314,7 | 157,4 |
| 70.000 USD | 3.679,2 | 174,8 |
| 80.000 USD | 8.248,9 | 391,8 |
| 90.000 USD | 5.555,0 | 263,9 |
| 100.000 USD | 6.344,1 | 301,3 |
| 120.000 USD | 5.682,5 | 269,9 |

![Otvorene CALL opcije](/images/daily-charts/bitcoin-options/call-positions-hr.svg)


## Zaštita od ekstremnog pada

Pad s 47.500 na 20.000 USD iznosio bi 57,9%. Kupnja PUT opcije na 20.000 USD može predstavljati osiguranje od ekstremnog događaja, a ne prognozu takvog pada. Kao kod osiguranja kuće, relativno mala premija može štititi od vrlo velikog gubitka. Na razinama 35.000 i 30.000 USD pad bi iznosio 26,3% odnosno 36,8%.

| Izvršna cijena | Promjena prema referentnih 47.500 USD |
|---:|---:|
| 20.000 USD | −57,9% |
| 30.000 USD | −36,8% |
| 35.000 USD | −26,3% |
| 40.000 USD | −15,8% |
| 45.000 USD | −5,3% |
| 60.000 USD | +26,3% |
| 70.000 USD | +47,4% |
| 80.000 USD | +68,4% |
| 100.000 USD | +110,5% |
| 120.000 USD | +152,6% |

## Implicirana volatilnost

Presjek od 6. prosinca pokazivao je impliciranu volatilnost promatranih PUT opcija od 105,6% i usporedivih CALL opcija od 89,2%, razliku od 16,4 postotna boda. Viša implicirana volatilnost može upućivati na skuplju zaštitu od pada. To je godišnje izražen pokazatelj oscilacija, a ne vjerojatnost pada.

## Rast nominalne vrijednosti

Nominalna vrijednost raste i kada raste cijena BTC-a, bez novih ugovora. Stoga je važno pratiti i broj otvorenih ugovora izražen u BTC-u. Presjeci nisu prikupljeni u potpuno istom trenutku.

| Datum | Otvorene pozicije (BTC) | Vrijednost (mlrd. USD) |
|---|---|---|
| 06.12.2026 | 198.059 | 9,10 |
| 07.12.2026 | 198.735 | 9,58 |
| 08.12.2026 | 203.412 | 9,64 |

![Nominalna vrijednost božićnih opcija](/images/daily-charts/bitcoin-options/notional-hr.svg)


## Što znači Max Pain?

Max Pain od približno 65.000 USD predstavlja razinu na kojoj bi ukupna bruto isplata kupcima promatranih opcija pri isteku bila najmanja. To nije prognoza cijene niti obveza tržišta da se približi toj razini.

## Istek nije otključavanje Bitcoina

Istek 25. prosinca u 08:00 UTC (09:00 u Zagrebu) ne znači otključavanje više od 200.000 BTC-a. Opcije se financijski poravnavaju prema pravilima odgovarajućeg ugovora; puna nominalna količina BTC-a ne isporučuje se automatski. Prilagodba zaštitnih pozicija na spot i futures tržištu može pojačati rast ili pad, osobito uz manju blagdansku likvidnost.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

Najvažnije je odvojiti nominalnu izloženost od stvarno uloženog novca i razlikovati zaštitu portfelja od špekulacije. Koncentracija PUT ugovora na 35.000 USD zaslužuje pozornost, ali ne dokazuje budući pad. MetaAdvisor prati promjene otvorenih pozicija, premija i tržišne likvidnosti do isteka opcija.

**Pratite Metaadvisor.eu za više neovisnih vijesti i analiza o umjetnoj inteligenciji, tehnologiji, poslovanju i financijskim tržištima.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Sadržaj je informativan i ne predstavlja financijski, investicijski ni pravni savjet.
