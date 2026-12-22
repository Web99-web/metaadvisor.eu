---
title: "ARTEX: kako je AI alat za sigurnosno testiranje postao sredstvo globalnih kibernetičkih napada"
slug: "artex-ai-sigurnosno-testiranje-globalni-kiberneticki-napadi"
date: "2026-12-19T14:50:00Z"
category: "hack"
translationKey: "artex-fbi-ai-cyber-threat"
editorial_source: "FBI – FLASH-20261113-001, 13 November 2026; Microsoft Security – ARTEX agentic AI framework, 25 November 2026; Google Threat Intelligence – ARTEX and friends, 30 October 2026; Microsoft – ConnectWise supply-chain incident, 21 October 2026; ConnectWise Trust Center; SANS; CISA"
source_url: "https://www.ic3.gov/CSA/2026/261113.pdf"
author: "Metaadvisor.eu"
image_url: "/images/hack/FBI-cyber-alert-on-ARTEX-threat.jpg"
featured_image: "/images/hack/FBI-cyber-alert-on-ARTEX-threat.jpg"
image: "/images/hack/FBI-cyber-alert-on-ARTEX-threat.jpg"
thumbnail: "/images/hack/FBI-cyber-alert-on-ARTEX-threat.jpg"
image_alt: "FBI upozorenje o kibernetičkim prijetnjama povezanima s AI platformom ARTEX."
image_credit: "Metaadvisor.eu"
tags: ["ARTEX", "FBI", "AI Agents", "Cybersecurity", "Data Breach", "Penetration Testing"]
description: "FBI, Microsoft i Google analiziraju zloupotrebu ARTEX-a. Objašnjavamo Go, Next.js i PostgreSQL, ulogu mobitela, izmjene podataka i obranu od AI automatiziranih napada."
summary: "FBI, Microsoft i Google analiziraju zloupotrebu ARTEX-a. Objašnjavamo Go, Next.js i PostgreSQL, ulogu mobitela, izmjene podataka i obranu od AI automatiziranih napada."
categories: ["hack"]
localization_review_sha256: "754f3d90a325c46626e6eecb1ec6bb2f5771e9e85ad7c0c8dfbbeeb401daccc7"
lastmod: "2026-12-22T08:00:00Z"
---

*Naslovna slika je ilustrativna.*

**Alati razvijeni za otkrivanje sigurnosnih ranjivosti informacijskih sustava sve se češće zloupotrebljavaju. Posebno je zanimljiv primjer ARTEX, platforma otvorenog koda koja primjenjuje umjetnu inteligenciju za automatiziranje sigurnosnog testiranja. Njezin značaj nije u tome da je izumila potpuno novu vrstu kibernetičkog napada, nego u povezivanju postojećih sigurnosnih alata i AI agenata u sustav koji može izvoditi niz povezanih zadataka uz manje ljudskog rada.**

Američki Federalni istražni ured (FBI) objavio je 13. studenoga 2026. sigurnosno upozorenje FLASH-20261113-001 o korištenju ARTEX-a u napadima diljem svijeta. Prema FBI-ju, različite skupine i pojedinci povezani s kibernetičkim prijetnjama koriste platformu najmanje od kolovoza 2026.

U kontekstu novih upozorenja američkih banaka o rastućoj opasnosti od AI potpomognutih napada, ARTEX pokazuje kako se sigurnosno okruženje mijenja. Microsoft i Google objavili su dodatne analize koje omogućuju bolje razumijevanje tehnologije i načina njezine zloupotrebe.

## Što je zapravo ARTEX?

ARTEX nije samostalan veliki jezični model poput ChatGPT-a, Claudea ili Geminija. To je višeagentna platforma koja povezuje velike jezične modele s drugim sigurnosnim alatima i automatizira dio postupka penetracijskog testiranja.

Penetracijsko testiranje je autorizirana provjera otpornosti informacijskog sustava na napade. Stručnjaci pokušavaju otkriti sigurnosne nedostatke, procijeniti njihov učinak i preporučiti popravke. U pravnom i poslovnom smislu ključne su unaprijed dogovorena ovlaštenja i granice testiranja.

Isti alati mogu biti zloupotrijebljeni za ispitivanje sustava bez odobrenja njihovih vlasnika. Problem pritom nije samo u sposobnosti pojedinačnog AI modela, nego u povezivanju automatiziranih aktivnosti koje obuhvaćaju planiranje, raspodjelu zadataka, analizu podataka i pripremu rezultata.

## Programski jezik, web sučelje i baza podataka: od čega se sastoji ARTEX?

Prema tehničkim analizama ARTEX uključuje poslužiteljski dio napisan u jeziku Go, web sučelje razvijeno uz Next.js te relacijsku bazu PostgreSQL. Te tri komponente imaju različite uloge.

Go je programski jezik nastao za razvoj učinkovitih mrežnih i poslužiteljskih sustava. Dobro je prilagođen radu s više istodobnih zadataka. U višeagentnom sustavu takav je poslužiteljski sloj važan zbog koordinacije zahtjeva, procesa, vanjskih alata i razmjene rezultata.

Next.js nije zaseban programski jezik, nego razvojni okvir u JavaScript/TypeScript ekosustavu, povezan s Reactom. Omogućuje izradu web aplikacija kojima korisnik pristupa iz preglednika. PostgreSQL je baza podataka, odnosno sustav za pohranjivanje i obradu strukturiranih podataka.

Višeagentna arhitektura podrazumijeva da različiti agenti mogu imati različite uloge u obradi istog zadatka. Jedan može strukturirati plan, drugi analizirati dostupne informacije, treći provjeravati rezultate, a sustav ih koordinira u zajednički tijek.

Sama upotreba Go-a, Next.js-a, PostgreSQL-a ili više agenata nije sigurnosna prijetnja. To su raširene tehnologije koje se koriste u velikom broju legitimnih poslovnih aplikacija. Rizik ovisi o tome kojim ovlastima cijeli sustav raspolaže i za što se upotrebljava.

{{< support1 >}}

## Može li ARTEX raditi na iPhoneu?

Jedan dio javne rasprave o ARTEX-u usredotočio se na činjenicu da se njegovim web sučeljem može upravljati s mobilnog telefona. Međutim, pristup sučelju s mobitela nije isto što i izvođenje zahtjevne analize na samom telefonu.

Uobičajeno je da web aplikacija na telefonu prikazuje sučelje, dok se zadaci, obrada podataka i komunikacija s AI modelima izvršavaju na udaljenom poslužitelju ili povezanoj infrastrukturi. Mobitel tada služi kao upravljačko sučelje.

To je slično korištenju internetske banke ili aplikacije za administriranje web stranice: ekran telefona ne znači da se bankovni sustav ili web poslužitelj nalaze u telefonu.

ARTEX stoga ne treba predstavljati kao posebnu „iPhone aplikaciju” koja sama od sebe može kompromitirati proizvoljan sustav. To bi bilo pogrešno objašnjenje arhitekture, kao i tvrdnja da pokretanje određenog AI alata korisniku automatski daje sve sposobnosti iskusnog sigurnosnog stručnjaka.

## Otvoreni kod i razvoj više inačica

Prema analizama Microsofta i Googlea, ARTEX je u srpnju 2026. postao javno dostupan kao projekt povezan s pseudonimom Autumn-27. Izvorni repozitorij uklonjen je u listopadu 2026., ali otvoreni kod može biti kopiran, račvan u nove repozitorije i prilagođavan neovisno o prvotnom autoru.

Istraživači su pratili i povezane inačice, uključujući ARTEX Pro. Microsoft navodi da je u studenome tvrtka ThreatBook javno ustvrdila da je vlasnik projekta te počela nuditi komercijalni pristup toj inačici. Tvrdnju o vlasništvu treba razlikovati od neovisno utvrđenog identiteta prvotnog autora. Sigurnosni izvještaji navode više od 1.600 javno izloženih konzola u promatranom razdoblju početkom studenoga. To je broj uočenih dostupnih upravljačkih sučelja, ne potvrđeni broj žrtava, ne broj uspješnih napada i ne nužno broj različitih osoba koje koriste alat.

Pseudonim ili mjesto porijekla autora ne dokazuju da neka vlada upravlja projektom. Microsoftova analiza uporabe alata od pojedine prijetnje povezane s državom ne znači da su sve instalacije i svi korisnici ARTEX-a povezani s tom skupinom.

## Od financijskih institucija do državnih sustava

FBI je opisao korištenje ARTEX-a u napadima na organizacije iz financijskih usluga, državne uprave, obrambene industrije, tehnologije i proizvodnje poluvodiča, energetike, zdravstva, proizvodnje, telekomunikacija i pravnih usluga. Ta raznolikost pokazuje da rizik ne obuhvaća samo tehnološke kompanije.

U jednom dokumentiranom slučaju napadi na južnokorejske financijske institucije rezultirali su krađom osobnih podataka približno 67.000 ljudi. Drugi slučaj odnosio se na korisnike usluge ConnectWise Cloud Backup. Microsoft je 21. listopada izvijestio da su nakon neovlaštenog pristupa aplikacijskoj infrastrukturi evidentirani pokušaji prijave u više od 2.250 Microsoft 365 korisničkih okruženja. U nekim su okruženjima zabilježene i uspješne neovlaštene prijave. FBI u svojem kasnijem sažetku opisuje širok doseg kompromitacije dobavljača, dok je Microsoft preciznije razdvojio pokušaje prijave od utvrđenog pristupa pojedinim okruženjima.

Microsoft je u zasebnom promatranom dijelu iste šire kampanje, od 10. do 14. listopada, zabilježio više od 151.000 neuspjelih prijava usmjerenih na 327 računa u osam organizacija. Za taj promatrani dio nije zabilježena uspješna autentifikacija. Ove brojke ne treba miješati s brojem okruženja obuhvaćenih naknadnim incidentom s ConnectWiseom. Niti 151.000 događaja niti više od 2.250 ciljanih okruženja nije broj neovisno potvrđenih žrtava.

ConnectWise je u vlastitoj obavijesti potvrdio incident koji se odnosi na Cloud Backup te naknadnu obnovu usluge. Za korisnike dobavljača važno je da ponovna dostupnost usluge ne znači automatski da je svako pojedinačno okruženje sigurno. Potrebna je odgovarajuća zasebna provjera vlastitog sustava. Navođenje ARTEX-a u izvještaju o napadu također ne znači da je svaka radnja tijekom incidenta provedena isključivo tim alatom.

## AI agenti nisu samo čitali podatke – mijenjali su ih

Google Threat Intelligence u forenzičkoj analizi od 30. listopada 2026. opisuje i slučaj u kojem je alat djelovao kroz postojeće funkcionalnosti poslovne aplikacije. Promijenjen je zapis zaposlenika u starijoj bazi podataka, a zabilježene su i izmjene drugih evidencija. U istom opisu Google navodi zloupotrebu ugrađenog sustava obavještavanja aplikacije, koji je iskorišten za slanje testnih poruka na adrese više od 1.300 internih korisnika.

To nije dokaz da je svim tim osobama promijenjen identitet, niti da su sve poruke bile pročitane ili da je 1.300 računa kompromitirano. Google nije javno identificirao zaposlenika čiji je zapis izmijenjen ni točna polja njegova zapisa. Primjer je svejedno važan jer kibernetički incident može ugroziti integritet podataka, a ne samo njihovu povjerljivost: netočan zapis može ostati u sustavu i nakon što je pristup napadaču prekinut.

Za organizacije koje obrađuju osobne, zdravstvene, obrazovne ili financijske podatke to znači da uz kontrolu pristupa i zaštitu od krađe moraju imati evidenciju izmjena, mogućnost usporedbe povijesnog i trenutačnog stanja te provjerljiv postupak oporavka podataka.

## Je li ARTEX doista nešto potpuno novo?

Sigurnosni alati dvojne namjene postoje desetljećima. Okviri za penetracijsko testiranje, alati za analizu vjerodajnica i platforme za simuliranje ponašanja napadača razvijani su za legitimne sigurnosne svrhe, ali su se pojedini od njih koristili i u kriminalnim aktivnostima.

Primjeri alata dvojne namjene poznatih iz ranijih razdoblja uključuju Metasploit za ovlašteno sigurnosno testiranje, Cobalt Strike za simuliranje napada i Mimikatz, koji se u sigurnosnom istraživanju koristi pri analizi vjerodajnica. Njihova povijest pokazuje da otvoreni kod, komercijalni softver i broj dostupnih funkcija sami za sebe ne određuju legitimnost uporabe.

Microsoftova analiza ARTEX-a posebno je važna zato što njegovu prijetnju ne svodi na nastanak neke potpuno nove napadačke tehnike. Promjena je u automatizaciji i koordinaciji postojećih postupaka. AI može olakšati analizu rezultata i odabir sljedećeg zadatka te omogućiti ponavljanje procesa na većem broju sustava.

Napadaču i dalje mogu biti potrebni odgovarajuća infrastruktura, dostupno ranjivo okruženje, vjerodajnice ili drugi preduvjeti. Alat nije univerzalni ključ koji automatski otvara zaštićene sustave.

Za branitelje je korisna razlika između sposobnosti alata i stvarne uspješnosti napada. Pokazatelj uspjeha tijekom sigurnosnog testiranja ovisi o uvjetima, opsegu i vrsti cilja. Reklamna tvrdnja ili usporedba platformi na jednom benchmarku nije dokaz da alat može uspješno napasti bilo koju organizaciju.

## Zašto je automatizacija napada posebno opasna?

Složeni kibernetički incidenti tradicionalno mogu zahtijevati mnogo vremena, tehničkog znanja i koordinacije. Platforme s umjetnom inteligencijom mogu automatizirati dio tih aktivnosti, čime se smanjuje količina ljudskog rada potrebnog za određene procese.

Sigurnosni stručnjaci stoga se mogu suočiti ne samo sa složenijim prijetnjama nego i s većim brojem pokušaja. Napadač ne mora nužno postati tehnički napredniji da bi ostvario veći operativni učinak ako dio ponavljajućeg rada obavlja softver.

To je posebno važno za organizacije s malim IT timovima i ograničenim sigurnosnim proračunom. One mogu imati veći broj sustava nego što ih mogu redovito ručno kontrolirati. Napadačima pomažu slabe i ponovno korištene lozinke, nezaštićeni ključevi za pristup aplikacijama, zastarjeli softver, prekomjerne administrativne ovlasti i nedovoljno kontrolirani vanjski dobavljači.

ARTEX ne izumljuje sve te propuste. Automatizacija može povećati brzinu kojom se postojeći propusti identificiraju, a to je već dovoljno ozbiljna promjena.

## Kako se organizacije mogu zaštititi?

Zaštita zahtijeva kombinaciju tehničkih i organizacijskih mjera: redovitu primjenu sigurnosnih zakrpa, višefaktorsku autentifikaciju, ograničavanje administrativnih ovlasti, nadzor neuobičajenih aktivnosti, segmentaciju informacijskih sustava, provjeru vanjskih pružatelja usluga, sigurnosne kopije i planove oporavka.

Pritom je važno pratiti ponašanje sustava, ne samo prepoznatljive nazive određenih napadačkih alata. Ako se iznenada pojavi neuobičajeno mnogo prijava, zahtjeva za pristupom podacima ili pokušaja promjene sigurnosnih postavki, nadzor bi trebao upozoriti na takav događaj bez obzira na to koristi li napadač ARTEX, neki drugi alat ili vlastiti softver.

Organizacije trebaju pregledati i ovlasti vlastitih AI agenata. Agent namijenjen pisanju teksta ne treba neograničen pristup proizvodnoj bazi podataka. Agent koji izrađuje softver ne mora imati pravo samostalno objaviti ga na produkciji. AI sustav ne bi trebao moći dodijeliti sam sebi dodatne ovlasti, proizvoljno nastaviti izvršavanje ili isključiti vlastite nadzorne mehanizme.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

Slučaj ARTEX potvrđuje da prijetnje ne moraju proizlaziti isključivo iz AI modela posebno razvijenih u zlonamjerne svrhe. Legitimni alati stvoreni radi povećanja sigurnosti mogu postati dio napadačke infrastrukture.

To pred regulatore i tehnološke kompanije postavlja težak problem. Ograničavanje razvoja alata za penetracijsko testiranje moglo bi otežati rad stručnjaka koji brane informacijske sustave, dok nekontrolirana zloupotreba povećava rizike za velik broj korisnika. Istodobno, zaštite primijenjene na pojedinačne AI modele ne moraju biti dovoljne kada se više modela, agenata i vanjskih alata poveže u jedan autonomniji sustav.

Važno je ne stvarati dojam da su osnovni sigurnosni propusti postali manje važni pojavom AI agenata. Upravo suprotno: što je brže moguće automatizirano pregledavati sustave, to je važnije ukloniti nepotrebne ovlasti, slabosti u konfiguraciji i ranjivi softver prije nego što ih netko pronađe.

**Sigurnost AI agenata postaje jednako važna kao i sigurnost samih AI modela.** Najopasnija kombinacija nije nužno najnapredniji model, nego vrlo sposoban automatizirani sustav koji naiđe na slabo zaštićenu infrastrukturu i ima mogućnost neovlaštenog djelovanja.

**Pratite Metaadvisor.eu za neovisne vijesti i analize umjetne inteligencije, kibernetičke sigurnosti i tehnološkog poslovanja.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Dopuna izvornog članka od 19. prosinca 2026. Broj 1.600 odnosi se na uočene javno dostupne konzole, a više od 2.250 na okruženja povezana s pokušajima prijava, ne na potvrđeni broj kompromitiranih organizacija. Tehnička analiza ne dokazuje da se obrada izvodi na iPhoneu niti da je ARTEX samostalan AI model. Podatak o izmjeni zapisa zaposlenika temelji se na Googleovoj forenzičkoj analizi od 30. listopada; identitet osobe i sadržaj promijenjenih polja nisu navedeni.

<!-- Urednički izvori (ne prikazuju se u tekstu):
- Primarni: [FBI – FLASH-20261113-001, 13.11.2026.](https://www.ic3.gov/CSA/2026/261113.pdf)
- Primarni: [Microsoft Security – What defenders need to know about ARTEX, 25.11.2026.](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/)
- Primarni: [Google Threat Intelligence – ARTEX and friends enter agentic offensive frameworks](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks)
- Izvorni članak MetaAdvisora (19.12.2026.), zadržati njegov postojeći URL, datum objave i translationKey: https://metaadvisor.eu/news/artex-ai-security-testing-global-cyberattacks/
- Primarni: Microsoft, analiza incidenta ConnectWise (21.10.2026.): https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/
- Primarni: ConnectWise Trust Center, obavijesti o Cloud Backupu: https://www.connectwise.com/company/trust/advisories
- Dodatni stručni izvor: SANS, 15.12.2026.: https://www.sans.org/blog/understanding-connectwise-incident
- CISA – povijesni kontekst alata dvojne namjene: https://www.cisa.gov/sites/default/files/publications/AA20-258A-Chinese_Ministry_of_State_Security-Affiliated_Cyber_Threat_Actor_Activity_S508C.pdf
-->
