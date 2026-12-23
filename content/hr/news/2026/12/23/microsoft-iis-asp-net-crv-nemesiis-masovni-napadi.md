---
title: "Microsoft IIS i ASP.NET pod masovnim kibernetičkim napadima: crv NemesIIS širi se preko kompromitiranih poslužitelja"
slug: "microsoft-iis-asp-net-crv-nemesiis-masovni-napadi"
date: "2026-12-23T00:00:00Z"
category: "hack"
translationKey: "microsoft-iis-nemesiis-security-alert"
editorial_source: "Microsoft Security Blog (https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/); NCSC-NL – ažuriranje 17.12. (https://www.ncsc.nl/en/alerts/case-microsoft-net-framework-nemesiis); CERT-EU (https://cert.europa.eu/publications/security-advisories/2026-024); SentinelOne, 18.12.2026 (https://www.sentinelone.com/blog/nemesiis-from-one-http-request-to-stolen-machine-keys/); Schneider Electric, SEVD-2026-352-01, 18.12.2026 (https://www.se.com/ph/en/download/document/SEVD-2026-352-01/); Hexastrike Cybersecurity, 20.12.2026 (https://hexastrike.com/resources/blog/threat-intelligence/nemesiis-in-the-wild-a-crowded-server-and-a-self-installed-patch/); Field Effect, 22.12.2026 (https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748); CISA KEV (https://www.cisa.gov/known-exploited-vulnerabilities-catalog); CISA KEV official data (https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json); Microsoft MSRC (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748); Microsoft MSRC (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519); Microsoft MSRC (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705)"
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

*Sadržajno ažurirano 23.12.2026. dodatnim istraživanjima i sigurnosnim preporukama. Izvorni datum objave zadržan je.*

**Microsoftovi web-poslužitelji izloženi internetu postali su meta masovnih kibernetičkih napada nakon otkrivanja nekoliko ozbiljnih ranjivosti. Microsoft je 15. prosinca potvrdio pojavu samopropagirajućeg računalnog crva NemesIIS, a nizozemski nacionalni centar za kibernetičku sigurnost (NCSC) 17. prosinca objavio je da se aktivno iskorištava i ranjivost komponente HTTP.sys. Organizacije koje koriste Microsoft IIS i ASP.NET na .NET Frameworku trebaju provjeriti jesu li njihovi sustavi ažurirani i jesu li eventualno kompromitirani prije instalacije zakrpa.**

## Tri ranjivosti pod posebnim nadzorom

| Ranjivost | Status prema dostupnim upozorenjima |
|---|---|
| CVE-2026-142748 | Masovno aktivno iskorištavanje |
| CVE-2026-105519 | Potvrđeno aktivno iskorištavanje |
| CVE-2026-145705 | Aktivno iskorištavanje potvrđeno 17. prosinca |

Najkritičnija ranjivost omogućuje napadaču izvršavanje neovlaštenog koda na ranjivom poslužitelju bez prethodne prijave. Ostale ranjivosti dodatno povećavaju rizik od neovlaštenog pristupa podacima i sustavima. Microsoft je objavio sigurnosna ažuriranja, uključujući dodatnu izvanrednu zakrpu nakon prvotnog upozorenja.

NCSC navodi da ASP.NET Core i .NET 5 ili novije verzije nisu zahvaćeni konkretnom ranjivošću CVE-2026-142748. To nije potvrda da su automatski zaštićeni od svih drugih navedenih ranjivosti; potrebno je provjeriti stvarne komponente i konfiguraciju svakog sustava.

### Po čemu se tri ranjivosti razlikuju

- **CVE-2026-142748 (NemesIIS)** zahvaća dinamičko prevođenje klasičnog ASP.NET-a na .NET Frameworku. Omogućuje udaljeno izvršavanje koda bez autentikacije na ranjivom IIS poslužitelju. Microsoft je odgovarajuću zakrpu za .NET Framework objavio 8. prosinca.
- **CVE-2026-105519** zahvaća IIS aplikacije koje koriste ASP.NET Forms autentikaciju i konfiguracijska ograničenja pristupa. U odgovarajućim uvjetima napadač može zaobići ta ograničenja, potencijalno izvršiti kod ili doći do osjetljivih podataka aplikacije. Microsoft je 10. prosinca objavio zasebno izvanredno ažuriranje za Windows/IIS, a nizozemski NCSC navodi dodatno ažuriranje 11. prosinca.
- **CVE-2026-145705 (IIS2Bleed)** ranjivost je čitanja osjetljivih informacija u Windowsovoj komponenti HTTP.sys pri obradi HTTP/2 i HTTP/3. U određenim konfiguracijama može izložiti sadržaj memorije ili konfiguracijske podatke, uključujući tajne ključeve aplikacije, čime raste opasnost od naknadne kompromitacije. Odgovarajuće sigurnosno ažuriranje Windowsa objavljeno je 8. prosinca.

CISA je u katalog aktivno iskorištavanih ranjivosti KEV dodala te tri ranjivosti 9., 10. i 16. prosinca. Za CVE-2026-142748 evidentirana je i uporaba u ransomware kampanjama. Datumi se odnose na uvrštavanje u katalog, dok je NCSC 17. prosinca objavio naknadnu potvrdu iskorištavanja HTTP.sys-a. CERT-EU preporučuje primjenu odgovarajućih ažuriranja Windowsa i .NET Frameworka te istragu moguće kompromitacije. Točni paketi ovise o operacijskom sustavu i verziji frameworka.

## Zašto računalni crv povećava opasnost?

NemesIIS se razlikuje od pojedinačnog napada na poslužitelj jer kompromitirane sustave može koristiti za daljnje širenje prema drugim ranjivim sustavima. Microsoft i NCSC upozoravaju i na naknadne aktivnosti poput krađe pristupnih podataka, ugradnje mehanizama za trajni pristup, instaliranja kriptorudara i ransomwarea te mogućeg širenja prema unutarnjoj mreži.

## SentinelOne: ukradeni ključevi mogu nadživjeti prvi napad

SentinelOne je 18. prosinca opisao dokaze krađe sigurnosnih ključeva ASP.NET-a (machine keys), uključujući slučaj poslužitelja Exchange. Ti ključevi štite cjelovitost i povjerljivost aplikacijskih podataka. Ako su ukradeni, napadaču mogu omogućiti ponovni neovlašteni pristup čak i nakon zatvaranja prvotne ranjivosti. Istraživači su dokumentirali i pokušaje uspostavljanja trajnog pristupa putem web shellova, povećavanja ovlasti i pristupa drugim sustavima unutar poslovne mreže.

Ažuriranje otklanja ranjivost koja je omogućila upad. Ono ne opoziva ukradene tajne niti uklanja već uspostavljeni zlonamjerni pristup. Sigurnosni timovi zato trebaju razlikovati upravljanje zakrpama od odgovora na incident te procijeniti pogođeni sustav i povezano okruženje.

## Schneider Electric: posljedice za industrijske sustave

Schneider Electric objavio je 18. prosinca sigurnosno upozorenje SEVD-2026-352-01 i nastavlja istraživati utjecaj Microsoftove ranjivosti na svoj portfelj. Upozorenje razlikuje nekoliko razina izloženosti. EcoStruxure Power Operations, Power Monitoring Expert, Site Server i Geo SCADA Expert opisani su kao proizvodi koji nisu izravno zahvaćeni, dok njihovo Microsoftovo poslužiteljsko okruženje zahtijeva odgovarajuća sigurnosna ažuriranja. Ni SCADA funkcionalnost Plant iT / brewmaxx nije izravno zahvaćena, ali Windowsov web-portal zahtijeva Microsoftove zakrpe. Korisnici Plant Integrate iT i LINEoptimize upućeni su na Microsoftove preporuke.

Za Foxboro DCS Maintenance Advisor i Batch Management proizvođač preporučuje Microsoftova ažuriranja u konfiguracijama Off Mesh. Za konfiguracije Mesh Schneider Electric još je provjeravao kompatibilnost zakrpa i u međuvremenu preporučio ograničavanje mrežnog pristupa. Ta je razlika važna u industrijskim okruženjima gdje ažuriranje poslužitelja može zahtijevati usklađeno testiranje. Upozorenje utvrđuje izloženost i mjere zaštite, ali ne potvrđuje kompromitaciju tih proizvoda ili pogona.

## Hexastrike: kada napadač zatvori ranjivost

Hexastrike je u izvještaju od 20. prosinca opisao kompromitirani IIS poslužitelj srednje velike njemačke kompanije. U pet dana gotovo stotinu IP adresa slalo je zahtjeve za iskorištavanje ranjivosti, a sa sedamnaest adresa zabilježeno je izvršavanje koda. Različiti napadači imali su različite ciljeve, uključujući krađu tajni i rudarenje kriptovaluta. Jedan je napadač zadržao pristup, stekao veće ovlasti i proširio se na druge sustave kompanije.

Istražitelji su utvrdili da je jedan napadač privremeno zatvorio put iskorištavanja kako bi spriječio daljnji pristup konkurenata, dok je zlonamjerni pristup i dalje postojao. Radilo se o neovlaštenoj izmjeni koja je mogla prestati djelovati nakon promjena sustava. Poslužitelj koji je prethodno bio ranjiv, a više ne reagira na vanjske provjere, može i dalje biti pod kontrolom napadača. Treba potvrditi instalaciju proizvođačeve zakrpe i ponovno pokretanje, istražiti tragove prethodnog pristupa i nepoznate konfiguracijske promjene.

## Field Effect: 14.341 zahtjev na vlastitim senzorima

Field Effect je 22. prosinca objavio da su njegovi nadzorni senzori (honeypot) od 10. do 21. prosinca zabilježili 14.341 zahtjev za iskorištavanje ranjivosti sa 63 izvorne IP adrese i deset vrsta zlonamjernih zahtjeva. Sa šest adresa poslani su zahtjevi namijenjeni izvršavanju naredbi. Istraživači su zabilježili i pokušaje isporuke i pokretanja dodatnog zlonamjernog softvera. Ti se zahtjevi nisu mogli izvršiti na pasivnim senzorima koji nisu ranjivi.

Brojke se odnose isključivo na senzore Field Effecta i razdoblje promatranja. Mjere pokušaje i izvorne adrese, a ne broj kompromitiranih poslužitelja, pojedinačnih napadača ili ukupnu veličinu globalne kampanje. Smanjenje prometa u tom uzorku ne može potvrditi da je ukupna opasnost manja.

## Što trebaju učiniti vlasnici web-stranica?

Administrator treba utvrditi koristi li infrastruktura pogođene komponente, primijeniti odgovarajuće Microsoftove sigurnosne zakrpe i ponovno pokrenuti sustave kada je to potrebno. Organizacije koje nisu pravodobno izvršile ažuriranja ne bi trebale smatrati sam čin instalacije dokazom da je sustav čist. NCSC preporučuje provjeru dostupnih zapisa od 8. prosinca, analizu nepoznatih promjena i aktivnosti te, prema rezultatima istrage, opoziv potencijalno kompromitiranih vjerodajnica i obnavljanje povjerenja u sustav.

Korisnici dijeljenog hostinga trebaju zatražiti potvrdu pružatelja usluge o pogođenim tehnologijama i provedbi zaštitnih mjera. Samo korištenje Windows računala ili ASP.NET-a nije dokaz zaraze.

### Prioriteti odgovora za kompanije i hosting providere

- Utvrditi izložene IIS i ASP.NET servise i odgovarajuće verzije Windowsa i .NET Frameworka, uključujući upravljane aplikacije i aplikacije trećih strana. Primijeniti sva odgovarajuća sigurnosna ažuriranja i potvrditi ponovno pokretanje poslužitelja. Samo ponovno pokretanje IIS-a nije dovoljno za potrebna sistemska ažuriranja.
- Izolirati potencijalno kompromitirane sustave. Sačuvati zapise, podatke zaštite krajnjih uređaja i mrežne dokaze od 8. prosinca te uključiti stručnjake za odgovor na incidente. Istražiti neovlaštene račune, mehanizme trajnog pristupa, neobjašnjiv odlazni promet i pristup drugim sustavima, uključujući sigurnosne kopije. Ako se ne može potvrditi čisto stanje, obnoviti sustav iz pouzdanog izvora.
- Nakon ograničavanja incidenta i zakrpa zamijeniti izložene sigurnosne ključeve aplikacija, vjerodajnice servisnih računa, API tokene i vjerodajnice za oblak prema uputama proizvođača. Uskladiti zamjenu u zajedničkim aplikacijskim okruženjima i prema potrebi opozvati postojeće sesije. Primijeniti najmanje potrebne ovlasti, segmentirati mrežu i ograničiti nepotreban odlazni promet.
- Za nepodržane Windows Server 2012 i 2012 R2 NCSC preporučuje izolaciju i migraciju ili povlačenje iz uporabe jer odgovarajuća zakrpa za NemesIIS nije navedena. Microsoftove preporučene WAF mjere treba koristiti kao dodatnu zaštitu uz obvezna proizvođačeva ažuriranja.

Korisnici trebaju zatražiti potvrdu pružatelja o stanju zakrpa i istrage te slijediti službene upute za zaštitu računa ako je potvrđen incident. Neobjašnjiv izostanak upozorenja ne može potvrditi sigurnost dijeljenog poslužitelja.

## Naš osvrt

Ovaj incident pokazuje zašto bi sigurnosno održavanje poslužitelja trebalo obuhvaćati i provjeru ranijih upada, ne samo instalaciju ažuriranja. Poslužitelj koji je jednom kompromitiran može ostati rizičan čak i nakon zatvaranja prvotne ranjivosti. Za portale, internetske trgovine i druge digitalne usluge važni su redovita ažuriranja, nadzor, pouzdane sigurnosne kopije i jasno utvrđena odgovornost za svaki sloj infrastrukture.

Novi izvještaji dodatno potvrđuju važnost neovisnih dokaza oporavka. Broj zlonamjernih zahtjeva odražava obuhvat nadzora, a negativan rezultat provjere ranjivosti opisuje samo trenutačno vidljivo ponašanje. Kompanija treba moći dokazati da su ažuriranja djelotvorna, vjerodajnice pouzdane i okruženje istraženo. Za hosting providere to uključuje jasnu evidenciju sanacije i odgovarajuću komunikaciju s pogođenim korisnicima. U industrijskim sustavima posebno su važni usklađivanje s uputama proizvođača i testiranje jer treba zaštititi i sigurnost i kontinuitet rada.
