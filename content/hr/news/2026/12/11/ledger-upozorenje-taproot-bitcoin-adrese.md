---
title: 'Ledger: prijavljene krađe Bitcoina s Taproot adresa'
slug: ledger-upozorenje-taproot-bitcoin-adrese
date: '2026-12-11T09:52:00+01:00'
draft: false
category: crypto
translationKey: ledger-taproot-security-alert-2026
editorial_source: Ranije pregledani izvještaji o upozorenju Roberta Clarkea; službena potvrda Ledgera i zahvaćene verzije nisu potvrđene.
source_url: ''
author: Metaadvisor.eu
image_url: /images/hack/Ledger-alert.jpg
featured_image: /images/hack/Ledger-alert.jpg
image: /images/hack/Ledger-alert.jpg
thumbnail: /images/hack/Ledger-alert.jpg
image_alt: 'Ledger: prijavljene krađe Bitcoina s Taproot adresa'
image_credit: Metaadvisor.eu
tags:
- Bitcoin
- Ledger
- Cybersecurity
description: Prijave neovlaštenih transakcija s Taproot adresa otvaraju pitanje moguće ranjivosti Ledgerova softvera.
summary: Prijave neovlaštenih transakcija s Taproot adresa otvaraju pitanje moguće ranjivosti Ledgerova softvera.
categories:
- crypto
localization_review_sha256: "708d58df2d9054e4a5738c49f392bb5c41c9dcff481844a8736641136746735d"
---

*Naslovna slika je ilustrativna.*

**Korisnici Ledger hardverskih novčanika upozoreni su na moguću sigurnosnu ranjivost povezanu s Bitcoin Taproot adresama. Prijavljeni su slučajevi neovlaštenog premještanja sredstava, no tehnički uzrok još nije službeno potvrđen.**

Sigurnosni istraživač Robert Clarke, suosnivač Satflowa, upozorio je 11. prosinca 2026. na potencijalni problem povezan s načinom na koji starije verzije Ledgerova softvera obrađuju Bitcoin transakcije na Taproot adresama. Prema njegovim navodima, posljednjih je dana pomagao korisnicima kojima su sredstva neovlašteno premještena s takvih adresa. Istražuje se mogućnost da kriptografski potpisi prethodnih transakcija pod određenim uvjetima izlože privatni ključ pojedine adrese.

## Kako prepoznati Taproot adresu?

Bitcoin koristi nekoliko formata adresa, ovisno o primijenjenoj tehnologiji i načinu izvršavanja transakcija.

| Vrsta adrese | Početak adrese |
|---|---|
| Legacy | `1` |
| Nested SegWit | `3` |
| Native SegWit | `bc1q` |
| Taproot | `bc1p` |

Taproot je uveden u studenome 2021. radi unapređenja privatnosti, učinkovitosti i fleksibilnosti transakcija. Aktualne prijave odnose se na Taproot adrese povezane s Ledger uređajima, što ne znači da su sve adrese tog formata ugrožene.

{{< support1 >}}

## Privatni ključ nije isto što i sigurnosne riječi

Prema prvim informacijama, mogući problem povezan je s implementacijom kriptografskih potpisa. Višekratno trošenje sredstava s iste Taproot adrese spominje se kao potencijalni čimbenik rizika. Privatni ključ pojedine adrese treba razlikovati od sigurnosnih riječi, odnosno seed phrasea, iz kojih se mogu generirati brojni ključevi.

| Sigurnosni element | Dosadašnja saznanja |
|---|---|
| Privatni ključ Taproot adrese | Potencijalno ugrožen prema prijavama |
| Seed phrase | Nema potvrde kompromitacije |
| Ostali formati BTC adresa | Nisu obuhvaćeni dosadašnjim prijavama |
| Ukupan iznos krađe | Nepoznat |
| Službena potvrda Ledgera | Nije pronađena u dosadašnjem pregledu |

U upozorenjima se spominje verzija 2.6.0, ali nije nedvojbeno utvrđeno odnosi li se oznaka na operativni sustav uređaja ili Bitcoin aplikaciju. Zbog toga nije opravdano na temelju te brojke proglasiti pojedini uređaj sigurnim ili ranjivim.

## Što korisnici mogu napraviti?

Korisnici mogu provjeriti format svoje Bitcoin adrese i verzije instaliranog softvera te pratiti službene sigurnosne upute proizvođača. Posebno je važno izbjegavati neslužbene poveznice za ažuriranje, navodne sigurnosne migracije i privatne poruke lažne korisničke podrške. Sigurnosne riječi nikada se ne smiju unositi na internetske stranice niti dostavljati korisničkoj podršci. Ako je privatni ključ već kompromitiran, ažuriranje softvera ne može poništiti njegovo prethodno otkrivanje.

## Ima li slučaj veze s kvantnim računalima?

Aktualne prijave upućuju na mogući problem implementacije potpisa, a ne na potvrđeno razbijanje temeljne Bitcoinove kriptografije. Nema dokaza da je riječ o kvantnom napadu ili da je incident povezan s ranijim istraživanjima umjetne inteligencije.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

Hardverski novčanici omogućuju izolirano čuvanje privatnih ključeva, ali njihova sigurnost ovisi i o kvaliteti programskog koda koji generira potpise. Ako se prijavljena ranjivost potvrdi, slučaj će pokazati zašto fizička zaštita ključeva ne uklanja sve rizike. Za sada su najvažniji službeno tehničko obrazloženje, precizan popis zahvaćenih verzija i pouzdane upute korisnicima.

**Pratite Metaadvisor.eu za više neovisnih vijesti i analiza o umjetnoj inteligenciji, tehnologiji, poslovanju i financijskim tržištima.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Sadržaj je informativan i ne predstavlja financijski, investicijski ni pravni savjet.
