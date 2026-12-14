---
title: "Kritična ranjivost Vitea iskorištena za krađu pristupnih podataka Codexa, Claudea i cloud servisa"
slug: "vite-kriticna-ranjivost-codex-claude-2026-12-14"
date: "2026-12-14T21:00:00Z"
category: "cybersecurity"
translationKey: "vite-credentials-vulnerability-2026-12-14"
editorial_source: "Lupovis; The Hacker News; Red Hat Security; CISA"
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/hack/Vite-Vulnerability.jpg"
featured_image: "/images/hack/Vite-Vulnerability.jpg"
image: "/images/hack/Vite-Vulnerability.jpg"
thumbnail: "/images/hack/Vite-Vulnerability.jpg"
image_alt: "Ilustracija kritične ranjivosti Vitea i ciljanja pristupnih podataka Codexa i Claudea."
image_credit: "Metaadvisor.eu"
tags: ["Vite", "Cybersecurity", "Codex", "Claude Code", "AI", "Cloud Security"]
description: "Kritična ranjivost Vitea CVE-2026-140097 aktivno se iskorištava za krađu pristupnih podataka AI razvojnih alata i cloud servisa."
summary: "Kritična ranjivost Vitea CVE-2026-140097 aktivno se iskorištava za krađu pristupnih podataka AI razvojnih alata i cloud servisa."
categories: ["cybersecurity"]
localization_review_sha256: "940efb29581b71df4960e0d0edf034979a2b84791838795f9a4a7d7a47e3e81a"
---

*Naslovna slika je ilustrativna.*

**Kibernetički napadači aktivno iskorištavaju kritičnu sigurnosnu ranjivost popularnog razvojnog alata Vite kako bi pristupili računalima programera i ukrali autentifikacijske podatke AI razvojnih alata, uključujući OpenAI Codex, Anthropic Claude Code i Google Gemini CLI. Ranjivost, označena kao CVE-2026-140097, dobila je sigurnosnu ocjenu 9,1 od maksimalnih 10.**

Sigurnosni istraživači kompanije Lupovis identificirali su kampanju koja cilja razvojna okruženja dostupna preko mreže. Napadači pokušavaju instalirati zlonamjerni kod koji im omogućuje neovlašteni pristup osjetljivim podacima i izvršavanje naredbi na zahvaćenim računalima.

Posebno zabrinjava činjenica da su među glavnim metama pristupni podaci alata umjetne inteligencije koji se sve češće koriste za razvoj, održavanje i automatizirano objavljivanje softvera.

## Što je Vite i tko ga koristi?

Vite je razvojni alat otvorenog koda koji omogućuje brži razvoj modernih internetskih aplikacija. Često se koristi u projektima koji se temelje na tehnologijama React, Vue i Svelte.

Koriste ga samostalni programeri, tehnološke kompanije i razvojni timovi koji stvaraju internetske stranice, poslovne aplikacije i digitalne platforme.

Ranjivost se odnosi na aktivne razvojne servere dostupne preko mreže. Prema sigurnosnoj analizi Red Hata, dovršene statičke produkcijske stranice nisu izravno zahvaćene ovom konkretnom ranjivošću.

Međutim, kompromitiranje razvojnog računala može imati posljedice i za produkcijske sustave ako su na njemu pohranjeni pristupni podaci za objavljivanje i održavanje aplikacija.

{{< support1 >}}

## Napadači ciljaju AI pretplate, pristupne tokene i razvojne račune

Među identificiranim metama nalaze se:

- OpenAI Codex
- Anthropic Claude Code
- Google Antigravity
- Google Gemini CLI
- OpenCode
- OpenClaw

Krađom autentifikacijskih podataka napadači potencijalno mogu neovlašteno koristiti pretplate, API resurse i razvojne račune žrtava.

Ovisno o dodijeljenim ovlastima, kompromitirani pristup može uključivati i repozitorije programskog koda, cloud infrastrukturu te druge povezane poslovne servise.

Važno je naglasiti da se ranjivost nalazi u Viteovu razvojnom serveru, a ne izravno u Codexu, Claudeu ili drugim ciljanim AI alatima.

## Američka sigurnosna agencija zahtijeva hitno ažuriranje

Američka Agencija za kibernetičku i infrastrukturnu sigurnost (CISA) uvrstila je CVE-2026-140097 među poznate aktivno iskorištavane ranjivosti.

Američkim saveznim institucijama određen je rok za primjenu sigurnosnih popravaka do 14. prosinca 2026.

Uvrštavanje ranjivosti u taj katalog posebno je značajno jer potvrđuje da nije riječ samo o teoretskoj mogućnosti napada, nego o sigurnosnom propustu koji se već iskorištava.

## Jesu li automatizirana sigurnosna upozorenja dovoljna?

Razvojni timovi često se oslanjaju na automatizirane sustave koji analiziraju softverske ovisnosti i upozoravaju na poznate sigurnosne ranjivosti.

Međutim, izostanak sigurnosnog upozorenja ne znači nužno da projekt ne sadržava ranjivu komponentu. Upozorenja ovise o dostupnosti sigurnosnih podataka, konfiguraciji repozitorija, verzijama instaliranih paketa i drugim tehničkim čimbenicima.

Zbog toga je kod kritičnih ranjivosti potrebno provjeriti stvarno instalirane verzije softvera, a ne oslanjati se isključivo na automatizirane obavijesti.

{{< support2 >}}

## Kako se zaštititi?

Korisnicima Vitea preporučuje se provjera instaliranih verzija i primjena službenih sigurnosnih nadogradnji. Razvojni serveri ne bi trebali biti dostupni preko nepouzdanih mreža ako za to ne postoji opravdana potreba.

U slučaju znakova kompromitiranja potrebno je izolirati zahvaćeno okruženje, opozvati kompromitirane sesije, obnoviti pristupne podatke i provjeriti aktivnosti na povezanim razvojnim i cloud računima.

Samo ažuriranje ranjivog softvera nije dovoljno ako je napadač prethodno ostvario neovlašteni pristup.

## Naš osvrt (Metaadvisor)

* **AI razvojni alati postaju sve privlačnija meta kibernetičkih napada.**
* **Kompromitiranje jednog razvojnog računala može ugroziti više međusobno povezanih projekata.**
* **Automatizirana sigurnosna upozorenja ne mogu zamijeniti redovitu provjeru stvarno instaliranih softverskih komponenti.**
* **Krađa pristupnih podataka ne mora rezultirati samo krađom informacija, nego i neovlaštenom potrošnjom AI resursa.**
* **Razvojna i produkcijska okruženja trebaju biti odgovarajuće izolirana.**
* **AI automatizaciji treba dodjeljivati samo ovlasti potrebne za izvršavanje konkretnih zadataka.**

Kako umjetna inteligencija preuzima sve veći dio razvojnog procesa, sigurnost AI razvojnih računa postaje jednako važna kao sigurnost tradicionalnih poslovnih i cloud sustava.

**Pratite Metaadvisor.eu za više neovisnih vijesti i analiza o umjetnoj inteligenciji, kibernetičkoj sigurnosti i tehnologiji.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Sadržaj je informativan. Postojanje ranjive komponente ne predstavlja automatski dokaz da je određeni sustav kompromitiran.
