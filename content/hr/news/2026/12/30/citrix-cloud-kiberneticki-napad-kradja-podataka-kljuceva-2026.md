---
title: "Citrix potvrdio kibernetički napad: ukradeni korisnički podaci, pristupni tokeni i sigurnosni ključevi"
slug: "citrix-cloud-kiberneticki-napad-kradja-podataka-kljuceva-2026"
date: "2026-12-30T20:15:00Z"
category: "cybersecurity"
translationKey: "citrix-cloud-data-breach-access-keys-2026"
editorial_source: "Citrix; CSG; NHS England"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/Citrix-Cloud-Data-Breach.jpg"
featured_image: "/images/Citrix-Cloud-Data-Breach.jpg"
image: "/images/Citrix-Cloud-Data-Breach.jpg"
thumbnail: "/images/Citrix-Cloud-Data-Breach.jpg"
image_alt: "Citrix potvrdio kibernetički napad: ukradeni korisnički podaci, pristupni tokeni i sigurnosni ključevi"
image_credit: "Metaadvisor.eu"
tags: ["Citrix", "Cloud", "Cybersecurity", "CEM", "XenMobile", "Data Breach"]
description: "Citrix je potvrdio sigurnosni incident u Endpoint Management cloud usluzi. Kompromitirani su korisnički podaci, pristupni tokeni, certifikati i ključevi."
summary: "Citrix je potvrdio sigurnosni incident u Endpoint Management cloud usluzi. Kompromitirani su korisnički podaci, pristupni tokeni, certifikati i ključevi."
categories: ["cybersecurity"]
localization_review_sha256: "985d4c5f3d52fccb95235e9e64afb762ba3d1cc9399c117ed1c7947854cd79df"
---

*Naslovna slika je ilustrativna.*

**Citrix je potvrdio ozbiljan sigurnosni incident koji je 24. prosinca 2026. zahvatio njegovu cloud uslugu Citrix Endpoint Management. Neovlaštena osoba pristupila je produkcijskom okruženju i kopirala korisničke podatke. Među potencijalno kompromitiranim informacijama nalaze se pristupni podaci, digitalni certifikati, sigurnosni ključevi i tokeni koji se koriste za povezivanje poslovnih informacijskih sustava.**

Kompanija je incident javno potvrdila 28. prosinca, dok je NHS England 30. prosinca objavio dodatno sigurnosno upozorenje visoke razine ozbiljnosti.

## Što je Citrix Endpoint Management?

Citrix Endpoint Management (CEM) omogućuje kompanijama i drugim organizacijama centralizirano upravljanje uređajima zaposlenika, uključujući mobilne telefone, tablete i računala. Takva platforma može služiti za postavljanje sigurnosnih pravila, distribuciju poslovnih aplikacija, konfiguriranje mrežnih postavki i upravljanje pristupom internim informacijskim sustavima. Zbog toga može sadržavati znatno osjetljivije informacije od obične baze korisničkih imena i e-mail adresa.

## Koji su podaci kompromitirani?

Ovisno o konfiguraciji pojedinog poslovnog korisnika, incident može uključivati:

* Korisnička imena, adrese e-pošte i brojeve mobitela.
* Informacije o uređajima, uključujući povijest lokacije.
* Konfiguracije poslovnih direktorija i mrežnih pristupnih sustava.
* API ključeve i pristupne tokene.
* Digitalne certifikate i druge kriptografske ključeve.
* Podatke pohranjene u korisničkim bazama i sigurnosnim kopijama.

**Citrix je objavio da pristupne podatke i ključeve pogođenih korisnika smatra potencijalno kompromitiranima, uključujući vrijednosti koje su bile pohranjene u enkriptiranom obliku.**

## Zašto je krađa sigurnosnih ključeva posebno opasna?

Krađa običnih osobnih podataka često dovodi do pokušaja phishinga, krađe identiteta ili financijskih prijevara. Kompromitirani sigurnosni tokeni i ključevi mogu predstavljati dodatnu opasnost jer se koriste za potvrđivanje identiteta korisnika, uređaja ili aplikacija prilikom pristupa drugim informacijskim sustavima.

Zbog toga sigurnosni incident kod jednog pružatelja cloud usluge može povećati rizik za povezane sustave njegovih poslovnih korisnika, čak i kada njihova vlastita infrastruktura nije bila početna meta napada.

{{< support1 >}}

## Iskorištena je poznata ranjivost

Citrix je incident povezao s ranjivošću CVE-2026-90436 u komponenti Apache Axis 1.4. Kompanija navodi da je zaustavila neovlašteni pristup, uspostavila novo serversko okruženje i zamijenila pristupne podatke kojima sama upravlja.

Objavljena je i sigurnosna zakrpa za XenMobile Server, verziju sustava koju organizacije mogu koristiti na vlastitoj infrastrukturi. Citrix naglašava da potvrđena krađa podataka iz cloud okruženja ne znači da su kompromitirani svi njegovi proizvodi ili svi korisnici XenMobile Servera.

## Što trebaju učiniti poslovni korisnici?

Citrix i NHS England preporučuju organizacijama koje koriste pogođenu cloud uslugu da bez odgađanja pregledaju sigurnosne postavke i zamijene relevantne pristupne podatke. Posebno je važno provjeriti povezane račune i uređaje, zamijeniti potencijalno kompromitirane certifikate i tokene te analizirati aktivnosti od 24. prosinca nadalje.

Pogođene organizacije također trebaju procijeniti jesu li kompromitirani osobni podaci zaposlenika ili drugih osoba te postoje li obveze obavještavanja nadležnih tijela. Broj pogođenih organizacija i konačan opseg incidenta nisu javno objavljeni.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

Kompanije sve više povjeravaju upravljanje svojim informacijskim sustavima vanjskim pružateljima usluga. Takav model smanjuje potrebu za vlastitom infrastrukturom, ali istodobno stvara dodatne sigurnosne ovisnosti.

* Povjeravanje upravljanja uređajima vanjskom pružatelju ne uklanja odgovornost kompanije za sigurnost.
* Kompromitirani pristupni ključevi mogu predstavljati ozbiljniji rizik od krađe običnih korisničkih podataka.
* Enkripcija podataka važna je, ali nije dovoljna ako je kompromitirano okruženje u kojem se podaci obrađuju.
* Organizacije moraju imati unaprijed pripremljene postupke za opoziv pristupnih podataka i obnovu sigurnih veza.

**Prilikom odabira cloud pružatelja nije dovoljno pitati gdje se podaci pohranjuju. Potrebno je znati i kojim drugim sustavima taj pružatelj može pristupiti u naše ime.**

**Pratite Metaadvisor.eu za više neovisnih vijesti i analiza o umjetnoj inteligenciji, tehnologiji, poslovanju i financijskim tržištima.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Sadržaj je informativan i ne predstavlja financijski, investicijski ni pravni savjet.
