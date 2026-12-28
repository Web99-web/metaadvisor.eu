---
title: "Cloudflare dvaput prijavio poteškoće s administracijskim sučeljem: promet prema stranicama nije bio zahvaćen"
slug: "cloudflare-nedostupno-administracijsko-sucelje-2026"
date: "2026-12-28T10:00:00Z"
category: "technology"
translationKey: "cloudflare-dashboard-access-issues-2026-12"
editorial_source: "Cloudflare Status, 26.–27.12.2026.; HostTracker, 27.12.2026.; OutageDeck, 27.12.2026."
source_url: ""
author: "Metaadvisor.eu"
image_url: "/images/Cloudflare-Dashboard-Issues.jpg"
featured_image: "/images/Cloudflare-Dashboard-Issues.jpg"
image: "/images/Cloudflare-Dashboard-Issues.jpg"
thumbnail: "/images/Cloudflare-Dashboard-Issues.jpg"
image_alt: "Cloudflare dvaput prijavio poteškoće s administracijskim sučeljem: promet prema stranicama nije bio zahvaćen"
image_credit: "Metaadvisor.eu"
tags: ["Cloudflare", "Cloud", "Dashboard", "CDN", "DNS", "Internet Infrastructure", "Service Outage"]
description: "Cloudflare je 26. i 27. prosinca prijavio poteškoće s učitavanjem korisničkog sučelja. Prema kompaniji, promet prema internetskim stranicama nije bio zahvaćen."
summary: "Cloudflare je 26. i 27. prosinca prijavio poteškoće s učitavanjem korisničkog sučelja. Prema kompaniji, promet prema internetskim stranicama nije bio zahvaćen."
categories: ["technology"]
localization_review_sha256: "ac7882ef2dcd019014e31de1fa93a1e149499a1191970d921cb9cd1790f4a4b8"
---

*Naslovna slika je ilustrativna.*

**Cloudflare je tijekom vikenda 26. i 27. prosinca 2026. prijavio dva odvojena incidenta u kojima dio korisnika nije mogao učitati administracijsko sučelje. Prema službenim obavijestima kompanije, promet kroz njezinu infrastrukturu prema internetskim stranicama nije bio zahvaćen. Posljednji incident trajao je jedan sat i 13 minuta te je označen riješenim u nedjelju navečer.**

Cloudflare omogućuje vlasnicima internetskih stranica i aplikacija upravljanje DNS zapisima, sigurnosnim postavkama, mrežnom infrastrukturom, sadržajem i drugim uslugama u oblaku.

## Dva incidenta tijekom dva dana

Prema službenoj evidenciji incidenata, prvi problem zabilježen je 26. prosinca, a drugi sljedećeg dana.

| Datum | Prijava (CET) | Riješeno (CET) | Trajanje |
|---|---:|---:|---:|
| 26.12.2026. | 22:54 | 23:28 | 34 minute |
| 27.12.2026. | 22:22 | 23:35 | 1 sat i 13 minuta |

U subotu je Cloudflare identificirao poteškoće s administracijskim sučeljem, potom objavio da je implementirao popravak i na kraju označio incident riješenim.

U nedjelju je kompanija ponovno prijavila da dio korisnika ne može učitati Cloudflare Dashboard. Problem je u službenoj evidenciji zatvoren u 23:35 CET.

Ukupno vrijeme između početnih i završnih obavijesti za dva odvojena incidenta iznosilo je 107 minuta. To nije dokaz da je isti korisnik bio pogođen tijekom cijelog tog razdoblja.

## Zašto internetske stranice mogu raditi dok administracijsko sučelje ne radi?

U računalnoj infrastrukturi razlikujemo sloj za upravljanje sustavom (control plane) i sloj za obradu korisničkog prometa (data plane).

Administracijsko sučelje omogućuje konfiguriranje usluga, dok mrežna infrastruktura izvršava već definirana pravila, usmjerava promet i isporučuje sadržaj.

Zbog toga je moguće da vlasnik stranice ne može pristupiti upravljačkom sučelju, dok posjetitelji i dalje normalno otvaraju internetsku stranicu.

Cloudflare je izričito naveo da promet kroz data plane nije bio zahvaćen ni jednim od ova dva incidenta.

To ne predstavlja jamstvo da je svaka pojedinačna internetska stranica u svijetu bila dostupna, nego opis utjecaja konkretnih incidenata prema informacijama kompanije.

{{< support1 >}}

## Što to znači za vlasnike internetskih portala?

Privremena nedostupnost Cloudflare Dashboarda može otežati promjenu sigurnosnih postavki, DNS zapisa, konfiguracija preusmjeravanja ili pregled određenih podataka o prometu.

Ona ne znači automatski da su nedostupni svi Cloudflareovi API servisi, da je prestao raditi Cloudflare Pages ili da je postojeći sadržaj uklonjen. Takve posljedice nisu potvrđene u obavijestima o dva navedena incidenta.

Za digitalne izdavače, internetske trgovine i druge poslovne korisnike posebno je važno razlikovati dostupnost javne internetske stranice od mogućnosti upravljanja njome.

Problemi s administracijskim sučeljem mogu se dogoditi upravo u trenutku kada administrator pokušava intervenirati zbog nekog drugog sigurnosnog ili tehničkog incidenta.

## Kako pratiti stvarnu dostupnost sustava?

Provjera službene statusne stranice pruža informacije o incidentima koje je identificirao sam pružatelj usluge. Neovisni nadzor javnih internetskih stranica može dodatno pokazati jesu li korisnici stvarno pogođeni.

Za sustave koji ovise o infrastrukturi u oblaku korisno je odvojeno nadzirati:

* dostupnost javnih internetskih stranica;
* dostupnost administracijskih sučelja;
* stanje DNS usluga i mrežne infrastrukture;
* uspješnost objave novih verzija aplikacija;
* dostupnost API-ja i drugih povezanih servisa.

Različite komponente mogu imati različito stanje čak i kada pripadaju istom pružatelju infrastrukture.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

* Cloudflare je potvrdio dva odvojena incidenta u administracijskom sučelju.
* Kompanija navodi da javni promet kroz njezinu infrastrukturu nije bio zahvaćen tim incidentima.
* Posljednji incident trajao je 73 minute.
* Precizan uzrok i povezanost dvaju incidenata nisu javno utvrđeni.
* Dostupnost javne stranice i mogućnost upravljanja infrastrukturom treba nadzirati zasebno.

Pouzdanost internetske infrastrukture ne može se ocjenjivati samo prema tome otvara li se naslovnica određene stranice. Važna je i mogućnost upravljanja sustavom, osobito kada je potrebna brza sigurnosna intervencija.

**Pratite Metaadvisor.eu za više neovisnih vijesti i analiza o umjetnoj inteligenciji, tehnologiji, poslovanju i financijskim tržištima.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Sadržaj je informativan i ne predstavlja financijski, investicijski ni pravni savjet.
