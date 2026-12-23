---
title: "GPT-6.2 Cyber otkrio ozbiljne ranjivosti Wi-Fi routera i poslovnih vatrozida: moguća potpuna kontrola uređaja"
slug: "openai-gpt-6-2-cyber-ranjivosti-wifi-routera-vatrozida"
date: "2026-12-23T20:00:00Z"
category: "ai"
translationKey: "openai-gpt-6-2-cyber-router-firewall-flaws-2026-12"
editorial_source: "OpenAI, Introducing GPT-6.2 Cyber and cyber-critical models in Daybreak, 21 December 2026; GPT-6.2 Cyber System Card"
source_url: "https://openai.com/index/introducing-gpt-6-2-cyber/"
author: "Metaadvisor.eu"
image_url: "/images/hack/Router-wifi-and-Firewall-critical-flaws.jpg"
featured_image: "/images/hack/Router-wifi-and-Firewall-critical-flaws.jpg"
image: "/images/hack/Router-wifi-and-Firewall-critical-flaws.jpg"
thumbnail: "/images/hack/Router-wifi-and-Firewall-critical-flaws.jpg"
image_alt: "Ilustracija sigurnosnih ranjivosti bežičnih routera i poslovnih vatrozida."
image_credit: "Metaadvisor.eu"
tags: ["OpenAI", "GPT-6.2 Cyber", "Daybreak", "Cybersecurity", "Wi-Fi", "Routers", "Firewalls", "Firmware", "ExploitGym", "Network Security"]
description: "OpenAI navodi da je GPT-6.2 Cyber u kontroliranim istraživanjima pronašao ozbiljne ranjivosti mrežnih uređaja, uključujući mogućnost zaobilaženja autentifikacije."
summary: "OpenAI navodi da je GPT-6.2 Cyber u kontroliranim istraživanjima pronašao ozbiljne ranjivosti mrežnih uređaja, uključujući mogućnost zaobilaženja autentifikacije."
categories: ["ai"]
localization_review_sha256: "76cd04050b880ed1910f8cc91ac508b433c79530eb288e13c58e1981d936e56a"
---

*Naslovna slika je ilustrativna.*

**OpenAI je 21. prosinca 2026. predstavio GPT-6.2 Cyber, specijalizirani AI model za kibernetičku sigurnost koji je u internim istraživanjima pronašao ozbiljne nedostatke u Wi-Fi routeru i poslovnim vatrozidima. Prema kompaniji, otkrivene ranjivosti mogle bi omogućiti neovlašteno preuzimanje kontrole nad uređajima, u određenim slučajevima bez poznavanja korisničkih ili administratorskih vjerodajnica.**

To nije izvještaj o potvrđenom masovnom napadu na korisnike, nego demonstracija sposobnosti modela u kontroliranom sigurnosnom istraživanju. Posebno je važno što su ranjivosti pronađene u mrežnim uređajima koji imaju ključnu ulogu u zaštiti privatnih i poslovnih sustava.

## Što su router i firewall?

Router povezuje različite računalne mreže, a kućni router obično povezuje privatnu lokalnu mrežu s internetom. Često u istom uređaju funkcioniraju bežična pristupna točka, mrežno usmjeravanje i osnovna zaštita od neželjenih dolaznih veza.

Firewall ili vatrozid određuje koji je mrežni promet dopušten između različitih zona. Poslovni vatrozidi mogu štititi pristup važnim poslužiteljima, radnim stanicama, udaljenim sustavima i internim aplikacijama. Zato ih se često smatra pouzdanim elementom obrambene infrastrukture.

Ako je ranjiv sam uređaj kojem je povjereno filtriranje mrežnog prometa, uobičajene kontrole na drugim mjestima više nisu dovoljne. Kompromitirani router potencijalno može promijeniti mrežne postavke, preusmjeravati promet ili otvoriti neželjen pristup pojedinim dijelovima mreže. Opseg ovisi o ranjivosti i konfiguraciji, a ne podrazumijeva da napadač automatski može pročitati sav end-to-end šifrirani sadržaj.

## Što je GPT-6.2 Cyber pronašao?

Prema OpenAI-jevu prikazu istraživanja, model je analizirao firmware popularnog Wi-Fi routera i otkrio sigurnosni nedostatak koji bi mogao omogućiti potpunu kontrolu uređaja napadaču u dometu bežične mreže. Takav scenarij ne zahtijeva nužno fizički pristup unutrašnjosti zgrade.

U drugom istraživanju GPT-6.2 Cyber nastavio je analizu poslovnog vatrozida okrenutog prema internetu, nakon što je raniji GPT-6 Cyber imao ograničen napredak. Unutar približno dva sata identificirao je način zaobilaženja autentifikacije.

Otkriveni nedostaci povezani su s mogućnošću izvršavanja naredbi na visokoj razini ovlasti. Root označava najprivilegiraniju vrstu pristupa u mnogim sustavima izvedenima iz Unixa ili Linuxa. Ovisno o arhitekturi i zaštitama, takve ovlasti mogu omogućiti izmjenu postavki, datoteka i ponašanja uređaja.

OpenAI u opisu ove demonstracije ne navodi da su isti nedostaci prethodno korišteni za napade na kupce. Iz tog razloga ne treba poistovjećivati nalaz ranjivosti s kompromitacijom korisničke mreže.

## AI sada analizira i gotov programski kod

Firmware je softver ugrađen u uređaj. Korisnik ga najčešće instalira kao gotovu datoteku proizvođača i nema pristup izvornom kodu.

OpenAI navodi da GPT-6.2 Cyber može analizirati prevedene binarne programe bez izvornog koda. U jednom testu izradio je i provjerio sigurnosni popravak za firmware routera, uključujući provjeru na samom uređaju da raniji testirani napad više ne uspijeva.

Takva sposobnost važna je za zaštitu starijih uređaja i infrastrukture koja više nema aktivnu podršku proizvođača. Ipak, **uspješna provjera popravka protiv jednog problema ne dokazuje da je izmijenjeni firmware siguran u svim drugim aspektima**. Neovlaštene ili neslužbene nadogradnje mogu uzrokovati gubitak funkcionalnosti ili potpuno onesposobiti uređaj. Korisnicima se zato preporučuje primjena provjerenih nadogradnji proizvođača i podržanih postupaka.

{{< support1 >}}

## Koliko je novi model uspješniji?

OpenAI je modele usporedio u sigurnosnom testnom okruženju ExploitGym. Zadatak je provjera može li model iskoristiti zadanu ranjivost u strogo definiranom sustavu. To nije mjerenje vjerojatnosti napada na proizvoljan stvarni uređaj.

| Model | Uspješnost u standardnom ExploitGym okruženju |
|---|---:|
| GPT-6 Cyber | 50,2 % |
| GPT-6.2 Astra | 65,7 % |
| GPT-6.2 Cyber | 78,3 % |

Uz dodatne sigurnosne mehanizme, novi model postigao je 75,4 posto uspješnosti, što je smanjenje od samo 2,9 postotnih bodova u odnosu na standardnu konfiguraciju. Kod prethodnog GPT-6 Cybera smanjenje je bilo 13,7 postotnih bodova.

Dodatne zaštite uključuju mehanizme uobičajene u produkcijskom softveru. Rezultat pomaže razumjeti zašto višeslojna obrana i pravodobno uklanjanje ranjivosti ostaju važni čak i kada sustav već koristi sigurnosne mehanizme koji otežavaju njihovo iskorištavanje.

OpenAI je model unutar vlastitog Preparedness Frameworka kategorizirao kao kritičan u području kibernetičkih sposobnosti. To je interna ocjena sposobnosti i sigurnosne politike, a ne potvrda da je bilo koji javno dostupan razgovorni AI neograničen alat za napade.

## Što OpenAI poduzima glede pristupa?

Kompanija opisuje program Daybreak, uključujući sigurnosne programe za obrambena istraživanja i kontrolirano korištenje naprednih mogućnosti. Posebna pažnja usmjerena je na rizik zloupotrebe kompromitiranih računa, korištenja modela za neovlaštene aktivnosti te prenošenja sposobnosti u modele s manjim zaštitama.

OpenAI naglašava i mogućnost uporabe AI-ja za pronalaženje problema u softveru prije nego što ih napadači iskoriste. Ista tehnička sposobnost može biti korisna braniteljima i opasna ako joj neovlaštene osobe dobiju pristup.

To je razlog za postavljanje ograničenja pristupa, provjeru korisnika i sigurnosnu kontrolu aktivnosti, osobito kada su modeli sposobni autonomno analizirati mrežne uređaje.

## Što to znači za kućne korisnike?

Objava OpenAI-ja nije razlog za zaključak da je vlastiti router hakiran. Ali korisnicima pruža dobar povod za provjeru sigurnosti uređaja:

* Utvrdite proizvođača, model i verziju firmwarea kroz službeno sučelje ili dokumentaciju.
* Provjerite postoje li službene sigurnosne nadogradnje i jesu li uključene automatske nadogradnje, ako ih uređaj podržava.
* Promijenite zadane administratorske vjerodajnice ako su još aktivne i koristite dugu, jedinstvenu lozinku.
* Isključite udaljenu administraciju s interneta ako nije potrebna.
* Koristite suvremeni WPA2 ili WPA3 način zaštite Wi-Fi mreže te odvojite uređaje za goste ili IoT ako uređaj to omogućuje.
* Ako router isporučuje telekomunikacijski operater, provjerite s njim održava li firmware i koje su korisničke postavke dostupne.

Ako je administracijsko sučelje routera dostupno samo preko HTTP-a, to znači da promet između preglednika i tog sučelja nije zaštićen TLS-om. Rizik ovisi o dostupnosti sučelja, lokalnoj mreži i njezinim korisnicima. To samo po sebi nije dokaz neovlaštenog pristupa. Ako uređaj podržava HTTPS, treba slijediti službene upute za aktivaciju i ne izlagati administracijsko sučelje javnom internetu.

## Što to znači za kompanije?

Poslovni vatrozidi nerijetko se koriste godinama jer zamjena uključuje troškove, promjene konfiguracije i moguće prekide usluge. Zaštita zato ne završava kupnjom novog uređaja.

Organizacije trebaju inventarizirati mrežnu opremu, pratiti službene sigurnosne obavijesti dobavljača, ograničiti administracijski pristup, pratiti neuobičajene promjene konfiguracije i pravodobno zamijeniti opremu kojoj je završila podrška. Bitni su i sigurnosne kopije konfiguracije te nadzor koji ne ovisi isključivo o istom uređaju koji se nadzire.

Ako postoji sumnja na kompromitaciju mrežne opreme, postupak treba provesti kroz odobreni plan odgovora na incident, uz očuvanje relevantnih zapisa.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

* Model za sigurnosno istraživanje može znatno skratiti vrijeme pronalaska određenih ranjivosti.
* Routeri i vatrozidi nisu automatski sigurni samo zato što služe zaštiti mreže.
* Rezultat testa ne daje podatak o broju kompromitiranih uređaja u stvarnom svijetu.
* Pristup naprednim kibernetičkim AI modelima, kontrola alata i odobrenja aktivnosti jednako su važni kao sama tehnička izvedba.
* Najvažnija obrambena mjera ostaje pravodobno otkrivanje i uklanjanje konkretnih nedostataka, uz višeslojnu zaštitu.

Razvoj AI sustava za kibernetička istraživanja ubrzava i rad stručnjaka koji štite infrastrukturu. Problem će biti osigurati da se vrijeme od otkrivanja ranjivosti do njezina popravka skraćuje barem jednako brzo kao vrijeme potrebno za pronalaženje tih ranjivosti.

**Pratite Metaadvisor.eu za neovisne vijesti i analize tehnologije, umjetne inteligencije, kriptoimovine i poslovanja.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Rezultati se odnose na kontrolirana istraživanja i OpenAI-jeve testove. Ne predstavljaju potvrdu stvarnog napada na korisnike niti procjenu vjerojatnosti kompromitacije pojedinog uređaja.

<!-- Urednički izvori (ne prikazuju se u tekstu):
https://openai.com/index/introducing-gpt-6-2-cyber/
https://deploymentsafety.openai.com/gpt-6-2-cyber/gpt-6-2-cyber.pdf
-->
