---
title: "Microsoft i Ivanti: ukradeni pristupni ključevi otvorili poslovne cloud sustave"
slug: "microsoft-ivanti-ukradeni-kljucevi-poslovni-cloud-sustavi"
date: "2026-12-25T18:00:00Z"
category: "hack"
translationKey: "microsoft-ivanti-cloud-security-breach"
editorial_source: "Microsoft Security Blog, 22.12.2026 (https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/); Ivanti – security advisory (https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US); Ireland NCSC (https://www.ncsc.gov.ie/pdfs/Invanti_ITSM_Security_incident.pdf); Obsidian Security (https://www.obsidiansecurity.com/incident-watch/ivanti-integration-suspicious-client-secret-sign-ins-in-multiple-customer-tenants); TechTarget, 22.12.2026 (https://www.techtarget.com/news/ivanti-cloud-itsm-outage-continues-following-security-incident/886593/)"
source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/"
author: "Metaadvisor.eu"
image_url: "/images/hack/Microsoft-Ivanti-Cloud-Security-Breach-2028.jpg"
featured_image: "/images/hack/Microsoft-Ivanti-Cloud-Security-Breach-2028.jpg"
image: "/images/hack/Microsoft-Ivanti-Cloud-Security-Breach-2028.jpg"
thumbnail: "/images/hack/Microsoft-Ivanti-Cloud-Security-Breach-2028.jpg"
image_alt: "Microsoft i Ivanti: ukradeni pristupni ključevi otvorili poslovne cloud sustave"
image_credit: "Metaadvisor.eu"
tags: ["Microsoft", "Ivanti", "Cloud", "Cybersecurity", "Microsoft Entra ID", "Microsoft 365", "Storm-3429"]
description: "Microsoft je potvrdio neovlašteni pristup poslovnim cloud okruženjima preko Ivantija. Neki dodatni ključevi napadača imali su rok valjanosti do prosinca 2028."
summary: "Microsoft je potvrdio neovlašteni pristup poslovnim cloud okruženjima preko Ivantija. Neki dodatni ključevi napadača imali su rok valjanosti do prosinca 2028."
categories: ["hack"]
localization_review_sha256: "d6c5dcce25c82a73e7057257709a055a1c010b3e61de12725982d5ca6581ab89"
---

*Naslovna slika je ilustrativna.*

**Microsoft je potvrdio da su napadači, koristeći pristupne podatke ukradene tijekom kibernetičkog napada na kompaniju Ivanti, pristupili Microsoftovim cloud okruženjima poslovnih korisnika. U pojedinim kompromitiranim sustavima napadači su čak kreirali vlastite pristupne ključeve, čime su uspostavili dodatne mogućnosti neovlaštenog pristupa neovisne o izvornim ukradenim vjerodajnicama.**

Incident pokazuje koliko sigurnost jedne kompanije ovisi o sigurnosti vanjskih pružatelja digitalnih usluga kojima je povjerila pristup svojoj poslovnoj infrastrukturi.

## Što se dogodilo?

Ivanti je američka tehnološka kompanija koja razvija softver za upravljanje informacijskim sustavima, uređajima, korisničkim računima i poslovnim IT uslugama. Prve sumnjive aktivnosti otkrivene su 17. prosinca 2026. u jednom od njezinih cloud okruženja. Nakon što su zabilježene aktivnosti i u drugim okruženjima, Ivanti je 21. prosinca preventivno obustavio rad svoje cloud platforme IT Service Management (ITSM).

Prema dostupnim informacijama, napadači su pristupili bazi u kojoj su se čuvale vjerodajnice koje su poslovni korisnici povjerili platformi radi povezivanja s drugim sustavima. Ivanti je izvijestio da su ukradeni pristupni podaci iskorišteni protiv ograničenog broja korisničkih okruženja. Irski Nacionalni centar za kibernetičku sigurnost objavio je zasebno upozorenje.

## Kronologija incidenta

| Datum | Događaj |
|---|---|
| 17.12.2026. | Ivanti otkriva prve sumnjive aktivnosti |
| 18.12.2026. | Microsoft bilježi prvi potvrđeni uspješni neovlašteni pristup povezan s kampanjom |
| 20.12.2026. | Sumnjive aktivnosti zabilježene u dodatnim okruženjima |
| 21.12.2026. | Ivanti obustavlja cloud ITSM usluge |
| 22.12.2026. | Microsoft objavljuje tehničku analizu |
| 23.12.2026. | Objavljeni dodatni detalji i upozorenja korisnicima |

Microsoft napadačku skupinu prati pod oznakom **Storm-3429**.

## Kako su napadači pristupili Microsoftovim sustavima?

Poslovni korisnici često povezuju različite aplikacije s Microsoftom 365 kako bi automatizirali svakodnevne procese. Primjerice, poruka koju kupac pošalje na adresu tehničke podrške može se automatski pretvoriti u zahtjev za rješavanje problema unutar Ivantijeve aplikacije. Kako bi takva automatizacija funkcionirala, aplikacija mora imati odgovarajuće ovlasti i vlastite vjerodajnice za pristup.

U ovom slučaju kompromitirane su upravo takve vjerodajnice, poznate kao *client secrets*. Za razliku od klasične korisničke prijave, aplikacija se može autentificirati bez prisutnosti zaposlenika. Višefaktorska autentifikacija koju zaposlenik koristi prilikom prijave ne mora se primjenjivati i na ovu vrstu pristupa.

## Napadači su kreirali vlastite ključeve – neki imaju rok valjanosti do prosinca 2028.

Microsoft je u više kompromitiranih okruženja otkrio da su napadači dodavali vlastite vjerodajnice i certifikate drugim poslovnim aplikacijama. Neki od novokreiranih pristupnih ključeva imali su predviđeni rok valjanosti sve do prosinca 2028. Microsoft je također potvrdio da su pojedine naknadne prijave izvršene upravo pomoću tih dodatnih vjerodajnica.

To znači da jednostavna zamjena izvornog ukradenog ključa nije nužno dovoljna bez provjere ostalih aplikacija i njihovih ovlasti. Predviđeni rok isteka ne znači da su ključevi i dalje aktivni ako su u međuvremenu opozvani.

## Kojim su podacima napadači mogli pristupiti?

Opseg pristupa ovisio je o pravima dodijeljenim pojedinoj kompromitiranoj aplikaciji.

| Potencijalno dostupni resursi | Rizik |
|---|---|
| Poslovni e-mailovi | Pristup povjerljivoj komunikaciji |
| Korisnički računi | Prikupljanje podataka o zaposlenicima |
| Poslovne aplikacije | Neovlašteni pristup povezanim servisima |
| Administrativne ovlasti | Povećanje opsega kompromitacije |
| Cloud infrastruktura | Pristup dodatnim poslovnim resursima |
| Aplikacijske vjerodajnice | Dugotrajniji neovlašteni pristup |

Microsoft je potvrdio pretraživanje i preuzimanje sadržaja određenih elektroničkih poruka u pojedinim korisničkim okruženjima. Nije potvrđeno da su svi Ivantijevi korisnici kompromitirani.

## Što kompanije trebaju provjeriti?

- Popis vanjskih aplikacija povezanih s poslovnim sustavima.
- Ovlasti dodijeljene tim aplikacijama.
- Valjanost i starost pristupnih ključeva.
- Nepoznate aplikacije, certifikate i vjerodajnice.
- Zapise o prijavama i pristupima poslovnim podacima.
- Mogućnost ograničavanja pristupa samo na nužne resurse.

## Naš osvrt

Ovaj incident pokazuje da sigurnost kompanije više nije ograničena samo na njezina računala, zaposlenike i lozinke. Poduzeće može imati kvalitetnu zaštitu, uključenu višefaktorsku autentifikaciju i redovito ažurirane sustave, a ipak biti izloženo preko vanjske aplikacije kojoj je prethodno odobrilo pristup.

Posebno je zabrinjavajuće što ovakve integracije često rade godinama bez redovitog preispitivanja njihovih ovlasti. Razvoj umjetne inteligencije i AI agenata dodatno povećava broj aplikacija kojima kompanije povjeravaju pristup elektroničkoj pošti, dokumentima, bazama podataka i poslovnim procesima.

Svakom novom integracijom povećava se potreba za kontrolom pristupa, neovisnim sigurnosnim provjerama i mogućnošću brzog opoziva ovlasti.

**Sigurnost vlastitog sustava nije dovoljna ako ne znamo tko sve ima ključeve za njegov pristup.**

Pratite Metaadvisor.eu za neovisne vijesti i analize tehnologije, umjetne inteligencije i kibernetičke sigurnosti.

*Rađeno u suradnji s AI.*

**Disclaimer:** Sadržaj je informativnog karaktera i ne predstavlja profesionalni sigurnosni, pravni ili investicijski savjet. Informacije se temelje na javno dostupnim izvještajima i mogu se promijeniti tijekom nastavka istrage.
