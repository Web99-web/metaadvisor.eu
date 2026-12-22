---
title: "DarkSword: zlonamjerni kod na web-stranicama Lavazze, upozorenje i za Volvo – što to znači za korisnike iPhonea?"
slug: "darksword-lavazza-volvo-web-stranice-iphone-upozorenje"
date: "2026-12-21T22:30:00Z"
category: "hack"
translationKey: "darksword-lavazza-volvo-iphone-2026-12"
editorial_source: "Primarni: Ask Haris – istraga Lavazza web stranica, AH-GL-2026-005; Primarni: Google Threat Intelligence – DarkSword iOS exploit chain; Primarni: Lookout – analiza DarkSworda; Primarni: Apple – sigurnosni sadržaj iOS-a 18.7.7; Dodatni: Security Affairs – Scott Helme, Lavazza i upozorenje povezano s Volvom"
source_url: "https://intel.askharis.com/global/ah-gl-2026-005/"
author: "Metaadvisor.eu"
image_url: "/images/companies/DarkSword-Lavazza-Volvo-iPhone-Alert.jpg"
featured_image: "/images/companies/DarkSword-Lavazza-Volvo-iPhone-Alert.jpg"
image: "/images/companies/DarkSword-Lavazza-Volvo-iPhone-Alert.jpg"
thumbnail: "/images/companies/DarkSword-Lavazza-Volvo-iPhone-Alert.jpg"
image_alt: "Ilustracija sigurnosnog upozorenja DarkSword povezanog s web-stranicama Lavazze i Volva te rizika za iPhone."
image_credit: "Metaadvisor.eu"
tags: ["DarkSword", "Lavazza", "Volvo", "Apple", "iPhone", "iOS", "Cybersecurity", "Website Security", "Watering Hole"]
description: "Istraživači su pronašli kod povezan s DarkSwordom na stranicama Lavazze i upozorili na moguću sličnu kompromitaciju stranica Volva. Ranjive verzije iOS-a mogu biti izložene napadu posjetom kompromitiranoj stranici."
summary: "Istraživači su pronašli kod povezan s DarkSwordom na stranicama Lavazze i upozorili na moguću sličnu kompromitaciju stranica Volva. Ranjive verzije iOS-a mogu biti izložene napadu posjetom kompromitiranoj stranici."
categories: ["hack"]
localization_review_sha256: "e34bc158f9a60bec699c0cd2d1a63afcef8df7d584ac7e25396b1cdffeb95b3d"
---

*Naslovna slika je ilustrativna.*

**Sigurnosni istraživači pronašli su zlonamjeran kod na nacionalnim internetskim stranicama talijanske kompanije Lavazza, povezan s DarkSwordom, skupom alata za napade na ranjive verzije iOS-a. Nakon toga pojavilo se i zasebno upozorenje povezano sa stranicama Volva. Slučaj je posebno ozbiljan zato što korisnik ne mora namjerno preuzeti zlonamjernu aplikaciju ili kliknuti na sumnjivu poruku da bi bio izložen napadu.**

Sigurnosni istraživač Scott Helme izvijestio je 19. prosinca o nalazu na više desetaka međunarodnih stranica Lavazze. Neovisna analiza Ask Haris utvrdila je prisutnost povezanog koda na 30 provjeravanih nacionalnih ili jezičnih verzija, pri čemu popis odredišta na biraču države nije isto što i popis jedinstvenih domena. Helme je naveo 32 stranice, pa je ispravnije govoriti o približno trideset potvrđeno ili prijavljeno pogođenih web odredišta nego tvrditi da je broj identičan u svakoj analizi.

Prema praćenju Ask Harisa, kod je uklonjen između večeri 19. prosinca i ranog jutra 20. prosinca. Istraživači su nakon toga upozorili na moguću sličnu kompromitaciju stranica Volva, no opseg i status uklanjanja u tom slučaju još nisu neovisno utvrđeni.

## Što je DarkSword?

DarkSword nije obična phishing stranica koja od korisnika traži upis lozinke. Riječ je o skupu međusobno povezanih kibernetičkih tehnika i softverskih komponenti koje koriste ranjivosti iOS-a. Google Threat Intelligence Group i Lookout ranije su objavili tehničke analize tog sustava.

Napad može započeti posjetom kompromitiranoj internetskoj stranici na ranjivom uređaju. Zlonamjerni kod pokušava iskoristiti pogreške u softveru preglednika i operativnom sustavu. Ako je niz pokušaja uspješan, napadač može steći pristup podacima i funkcijama koji inače nisu dostupni internetskoj stranici.

Ovisno o uređaju, verziji sustava i konkretnim komponentama, potencijalno izloženi podaci uključuju poruke, podatke za prijavu, fotografije, dokumente i informacije povezane s kriptonovčanicima. To nije dokaz da su isti podaci ukradeni svakom posjetitelju Lavazzinih stranica. Broj uspješnih infekcija i žrtava u ovom konkretnom slučaju nije objavljen.

## Zašto napadači koriste stranice poznatih kompanija?

Ovaj je obrazac poznat kao napad preko kompromitirane stranice od povjerenja, odnosno watering-hole napad. Umjesto da se korisnika nagovara da posjeti potpuno nepoznatu domenu, zlonamjerni sadržaj pojavljuje se na stranici koju bi korisnik mogao posjetiti iz uobičajenih poslovnih ili privatnih razloga.

Korisnik može vidjeti ispravan naziv domene, legitimni HTTPS certifikat i normalan sadržaj stranice. HTTPS štiti komunikaciju s web poslužiteljem, ali ne jamči da su sav sadržaj i sve skripte na tom poslužitelju sigurni.

Veći broj nacionalnih verzija istog brenda može dijeliti zajedničke predloške, centralne skripte ili druge tehničke komponente. Istraživači su na Lavazzinim stranicama uočili sličan položaj ubačenog koda. No to još ne potvrđuje početnu ranjivost, ulaznu točku, kompromitiranog dobavljača ili identitet napadača. Bilo bi prerano zaključiti da je uzrok konkretan CMS, WordPress ili određena vanjska platforma.

{{< support1 >}}

## Koje su verzije iPhonea ugrožene?

Izvorne analize DarkSworda posebno su se odnosile na ranjive verzije iOS-a iz grane 18, uključujući 18.4 do 18.7. Apple je izdao sigurnosne zakrpe i za starije uređaje, primjerice iOS 18.7.7. Naknadna istraživanja upozorila su i na znakove pokušaja prilagodbe nekih komponenti novijim verzijama iOS-a, ali to nije isto što i dokaz da su svi iPhonei s iOS-om 26 ili novijim uspješno kompromitirani.

Najvažnije je koristiti najnoviju kompatibilnu sigurnosnu nadogradnju koju Apple nudi u službenim postavkama uređaja, a ne oslanjati se na mogućnost da određeno izdanje koje je spomenuto u ranijem istraživanju štiti od svih kasnijih inačica napada.

## Što korisnik može učiniti?

Prvo treba provjeriti verziju sustava u postavkama uređaja i instalirati službenu nadogradnju. Prije nadogradnje poželjno je imati ažurnu sigurnosnu kopiju važnih podataka i pristup Appleovu računu. Ne treba instalirati profile ili „sigurnosne alate” koje nude nepoznate stranice ili lažne poruke o infekciji.

Sam posjet jednoj od prijavljenih stranica ne dokazuje da je uređaj zaražen. Ako postoje konkretni znakovi kompromitacije ili je korisnik bio izložen ciljanoj prijetnji, treba zatražiti stručnu provjeru i s pouzdanog uređaja pregledati aktivne prijave, promijeniti relevantne lozinke i kontaktirati pružatelje financijskih usluga ako postoji rizik za sredstva. Appleov Lockdown Mode je dodatna mogućnost za osobe izložene neuobičajeno visokim rizicima, uz ograničenje nekih uobičajenih funkcija.

## Što ovo znači za internetske izdavače?

Za vlasnike web stranica ključna je kontrola cijelog lanca objave: vlastitog koda, vanjskih skripti, CMS dodataka, sustava za upravljanje oglasima i korisničkih računa s pravom objave. Posebno je važno nadzirati neočekivane izmjene predložaka i povezanih resursa, a ne samo dostupnost stranice.

Sigurnosne politike sadržaja, ograničenja ovlasti, provjera integriteta prikladnih vanjskih resursa i zapisivanje promjena omogućuju ranije otkrivanje nekih vrsta kompromitacije. Nijedna od tih mjera sama nije potpuna zaštita.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

Ovaj je slučaj važan i za korisnike i za vlasnike digitalnih portala. Uobičajen sigurnosni savjet da se ne otvaraju sumnjive poveznice i dalje vrijedi, ali nije dovoljan kada je kompromitirana stranica poznatog brenda.

**Povjerenje u kompaniju i sigurnost njezine internetske stranice nisu ista stvar.** Lavazzin slučaj pokazuje zašto sigurnosni nadzor mora obuhvatiti čitavu infrastrukturu i zašto redovite nadogradnje uređaja ostaju ključne.

Za Volvo je potrebno pričekati dodatnu tehničku potvrdu prije iznošenja tvrdnji o broju pogođenih stranica, trajanju incidenta ili krađi podataka.

**Pratite Metaadvisor.eu za neovisne vijesti i analize tehnologije, kriptoimovine i financijskog poslovanja.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Pronalazak koda na Lavazzinim stranicama nije potvrda krađe podataka svakog posjetitelja. Opseg i status mogućeg incidenta povezanog s Volvom još nisu neovisno utvrđeni.

<!-- Urednički izvori (ne prikazuju se u tekstu):
https://intel.askharis.com/global/ah-gl-2026-005/
https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain
https://security.lookout.com/news-release/lookout-uncovers-darksword-ios-exploit-chain
https://support.apple.com/hr-hr/126793
https://securityaffairs.com/206058/malware/darksword-iphone-exploit-kit-hid-on-lavazzas-websites-volvo-may-be-next.html
-->
