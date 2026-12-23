---
title: "Microsoft IIS i ASP.NET pod masovnim kibernetičkim napadima: crv NemesIIS širi se preko kompromitiranih poslužitelja"
slug: "microsoft-iis-asp-net-crv-nemesiis-masovni-napadi"
date: "2026-12-23T00:00:00Z"
category: "hack"
translationKey: "microsoft-iis-nemesiis-security-alert"
editorial_source: "Microsoft Security Blog (https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/); NCSC-NL – ažuriranje 17.12. (https://www.ncsc.nl/en/alerts/case-microsoft-net-framework-nemesiis); CERT-EU (https://cert.europa.eu/publications/security-advisories/2026-024)"
source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/"
author: "Metaadvisor.eu"
image_url: "/images/hack/Microsoft-IIS-NemesIIS-Security-Alert.jpg"
featured_image: "/images/hack/Microsoft-IIS-NemesIIS-Security-Alert.jpg"
image: "/images/hack/Microsoft-IIS-NemesIIS-Security-Alert.jpg"
thumbnail: "/images/hack/Microsoft-IIS-NemesIIS-Security-Alert.jpg"
image_alt: "Microsoft IIS i ASP.NET pod masovnim kibernetičkim napadima: crv NemesIIS širi se preko kompromitiranih poslužitelja"
image_credit: "Metaadvisor.eu"
tags: ["Microsoft", "IIS", "ASP.NET", ".NET Framework", "NemesIIS", "Cybersecurity"]
description: "Microsoft i nizozemski NCSC potvrdili su aktivno iskorištavanje ranjivosti i širenje crva NemesIIS. Zakrpe nisu dovoljne ako je sustav već kompromitiran."
summary: "Microsoft i nizozemski NCSC potvrdili su aktivno iskorištavanje ranjivosti i širenje crva NemesIIS. Zakrpe nisu dovoljne ako je sustav već kompromitiran."
categories: ["hack"]
localization_review_sha256: "31291170ebc5b134142082495587a3b46fd3bad4d80a8a5e8cc24f45b8640174"
---

*Naslovna slika je ilustrativna.*

**Microsoftovi web-poslužitelji izloženi internetu postali su meta masovnih kibernetičkih napada nakon otkrivanja nekoliko ozbiljnih ranjivosti. Microsoft je 15. prosinca potvrdio pojavu samopropagirajućeg računalnog crva NemesIIS, a nizozemski nacionalni centar za kibernetičku sigurnost (NCSC) 17. prosinca objavio je da se aktivno iskorištava i ranjivost komponente HTTP.sys. Organizacije koje koriste Microsoft IIS i ASP.NET na .NET Frameworku trebaju provjeriti jesu li njihovi sustavi ažurirani i jesu li eventualno kompromitirani prije instalacije zakrpa.**

## Tri ranjivosti pod posebnim nadzorom

| Ranjivost | Status prema dostupnim upozorenjima |
|---|---|
| CVE-2026-142748 | Masovno aktivno iskorištavanje |
| CVE-2026-105519 | Potvrđeno aktivno iskorištavanje |
| CVE-2026-145705 | Aktivno iskorištavanje potvrđeno 17. prosinca |

Najkritičnija ranjivost omogućuje napadaču izvršavanje neovlaštenog koda na ranjivom poslužitelju bez prethodne prijave. Ostale ranjivosti dodatno povećavaju rizik od neovlaštenog pristupa podacima i sustavima. Microsoft je objavio sigurnosna ažuriranja, uključujući dodatnu izvanrednu zakrpu nakon prvotnog upozorenja.

NCSC navodi da ASP.NET Core i .NET 5 ili novije verzije nisu zahvaćeni konkretnom ranjivošću CVE-2026-142748. To nije potvrda da su automatski zaštićeni od svih drugih navedenih ranjivosti; potrebno je provjeriti stvarne komponente i konfiguraciju svakog sustava.

## Zašto računalni crv povećava opasnost?

NemesIIS se razlikuje od pojedinačnog napada na poslužitelj jer kompromitirane sustave može koristiti za daljnje širenje prema drugim ranjivim sustavima. Microsoft i NCSC upozoravaju i na naknadne aktivnosti poput krađe pristupnih podataka, ugradnje mehanizama za trajni pristup, instaliranja kriptorudara i ransomwarea te mogućeg širenja prema unutarnjoj mreži.

## Što trebaju učiniti vlasnici web-stranica?

Administrator treba utvrditi koristi li infrastruktura pogođene komponente, primijeniti odgovarajuće Microsoftove sigurnosne zakrpe i ponovno pokrenuti sustave kada je to potrebno. Organizacije koje nisu pravodobno izvršile ažuriranja ne bi trebale smatrati sam čin instalacije dokazom da je sustav čist. NCSC preporučuje provjeru dostupnih zapisa od 8. prosinca, analizu nepoznatih promjena i aktivnosti te, prema rezultatima istrage, opoziv potencijalno kompromitiranih vjerodajnica i obnavljanje povjerenja u sustav.

Korisnici dijeljenog hostinga trebaju zatražiti potvrdu pružatelja usluge o pogođenim tehnologijama i provedbi zaštitnih mjera. Samo korištenje Windows računala ili ASP.NET-a nije dokaz zaraze.

## Naš osvrt

Ovaj incident pokazuje zašto bi sigurnosno održavanje poslužitelja trebalo obuhvaćati i provjeru ranijih upada, ne samo instalaciju ažuriranja. Poslužitelj koji je jednom kompromitiran može ostati rizičan čak i nakon zatvaranja prvotne ranjivosti. Za portale, internetske trgovine i druge digitalne usluge važni su redovita ažuriranja, nadzor, pouzdane sigurnosne kopije i jasno utvrđena odgovornost za svaki sloj infrastrukture.
