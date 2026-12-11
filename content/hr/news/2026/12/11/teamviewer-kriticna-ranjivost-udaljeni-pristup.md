---
title: 'TeamViewer: kritična ranjivost 10/10 omogućuje udaljeni napad bez sudjelovanja korisnika'
slug: teamviewer-kriticna-ranjivost-udaljeni-pristup
date: '2026-12-11T23:00:00+01:00'
draft: false
category: business
translationKey: teamviewer-critical-remote-security-flaw-2026
editorial_source: TeamViewer TV-2026-1017, 7.12.2026.
source_url: ''
author: Metaadvisor.eu
image_url: /images/hack/TeamViewer-critical-remote-hack.jpg
featured_image: /images/hack/TeamViewer-critical-remote-hack.jpg
image: /images/hack/TeamViewer-critical-remote-hack.jpg
thumbnail: /images/hack/TeamViewer-critical-remote-hack.jpg
image_alt: 'TeamViewer: kritična ranjivost 10/10 omogućuje udaljeni napad bez sudjelovanja korisnika'
image_credit: Metaadvisor.eu
tags:
- TeamViewer
- Cybersecurity
- Remote Access
description: TeamViewer je objavio sigurnosno upozorenje zbog kritične ranjivosti ocijenjene s 10 od 10. Napad je moguć bez sudjelovanja korisnika, a sigurnosne zakrpe već su dostupne.
summary: TeamViewer je objavio sigurnosno upozorenje zbog kritične ranjivosti ocijenjene s 10 od 10. Napad je moguć bez sudjelovanja korisnika, a sigurnosne zakrpe već su dostupne.
categories:
- business
localization_review_sha256: "553fd7d40e60f6bc7068f6ca6e2e95ac7d6d0fd23818e890624a9e8c722628fc"
---

*Naslovna slika je ilustrativna.*

**TeamViewer je objavio sigurnosno upozorenje zbog kritične ranjivosti ocijenjene s 10 od 10. Napad je moguć bez sudjelovanja korisnika, a sigurnosne zakrpe već su dostupne.**

TeamViewer je 7. prosinca 2026. objavio upozorenje TV-2026-1017 za lanac ranjivosti CVE-2026-125690, otkriven kroz program nagrađivanja sigurnosnih istraživača. Riječ je o potencijalnom izvršavanju koda preko mreže na ranjivim uređajima.

## Korisnik ne mora ništa kliknuti

Za razliku od prijevara s lažnim CAPTCHA provjerama, napad ne zahtijeva da korisnik otvori privitak ili potvrdi vezu. Napadač mora moći dosegnuti ranjivi klijent preko mreže, ali prethodna autentifikacija nije potrebna. Posljedice mogu uključivati neovlašteni pristup podacima ili instaliranje dodatnog softvera. Točan tehnički mehanizam još nije objavljen.

| Pokazatelj | Podatak |
|---|---|
| CVSS 3.1 | 10,0/10 |
| Interakcija korisnika | Nije potrebna |
| Prethodna autentifikacija | Nije potrebna |
| Zakrpa | Dostupna |
| Iskorištavanje u napadima | Proizvođač nije naveo dokaze |

## Koje verzije treba ažurirati?

Upozorenje obuhvaća TeamViewer Remote, Tensor i ONE. DEX, Frontline i Engage nisu obuhvaćeni.

| Klijent | Platforma | Zakrpana verzija |
|---|---|---|
| Full Client, Host, QuickSupport | Windows, Linux, macOS | 15.84.7 |
| Portable | Windows | 15.84.7 |
| ARM Client | Windows ARM | 15.84.7 |
| QuickSupport | Android | 15.84.325 |
| QuickSupport | iOS | 15.84.419 |
| Host | Android | 15.84.326 |
| Assist AR | Android | 15.84.322 |
| Assist AR | iOS | 15.84.425 |
| Stariji klijenti 15.64 | Windows 7 i 8 | 15.64.12 |

Za pojedine klijente 13.2 i 14.7 također su dostupne zakrpe. Korisnici trebaju provjeriti točan proizvod i platformu u službenom biltenu te instalirati najnoviju dostupnu verziju.

{{< support1 >}}

## Privremena zaštita nije zamjena za zakrpu

TeamViewer je uveo ograničenje novih veza prema ranjivim uređajima; prethodno povezani partneri još mogu uspostaviti vezu. Ako ažuriranje nije odmah moguće, potrebno je zaustaviti aplikaciju i njezine sistemske usluge.

Samo zatvaranje prozora ne mora zaustaviti pozadinski rad. Nekorištene instalacije treba ukloniti, a ažuriranja preuzimati iz službenih izvora. Proizvođač zasad zadržava tehničke detalje kako bi korisnici mogli ažurirati uređaje.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

Programi za udaljenu podršku često ostaju instalirani godinama nakon jednokratne intervencije. Redovit inventar takvih aplikacija, ažuriranje i uklanjanje nepotrebnog softvera posebno su važni za poslovna računala i poslužitelje. Kritična ocjena ranjivosti označava potencijalnu ozbiljnost, a ne dokaz da je svako računalo s TeamViewerom kompromitirano.

**Pratite Metaadvisor.eu za više neovisnih vijesti i analiza o umjetnoj inteligenciji, tehnologiji, poslovanju i financijskim tržištima.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Sadržaj je informativan i ne predstavlja financijski, investicijski ni pravni savjet.
