---
title: "Claude napisao jezgru API-ja u tjedan dana, ali provjera je trajala mjesecima: zašto je Anthropic prešao s Pythona na Rust"
slug: "claude-prepisao-jezgru-api-python-rust-tjedan-mjeseci-provjere"
date: "2026-12-16T19:00:00Z"
category: "ai"
translationKey: "anthropic-claude-messages-api-rust-migration-2026-11"
editorial_source: "Anthropic Engineering, Migrating our Messages API to Rust, 25 November 2026; Anthropic research on formal verification"
source_url: "https://www.anthropic.com/research/migrating-api-to-rust"
author: "Metaadvisor.eu"
image_url: "/images/AI-general/claude-migrates-api-from-python-to-rust.jpg"
featured_image: "/images/AI-general/claude-migrates-api-from-python-to-rust.jpg"
image: "/images/AI-general/claude-migrates-api-from-python-to-rust.jpg"
thumbnail: "/images/AI-general/claude-migrates-api-from-python-to-rust.jpg"
image_alt: "Ilustracija migracije Anthropicova Messages API-ja s Pythona na Rust uz Claude i dugotrajan postupak provjere."
image_credit: "Metaadvisor.eu"
tags: ["Anthropic", "Claude", "Rust", "Python", "Messages API", "AI Coding", "Software Testing", "Software Engineering"]
description: "Anthropic je objavio tehničku analizu migracije Messages API-ja na Rust: Claude je napisao prvu verziju jezgre za tjedan dana, no pouzdana provjera zahtijevala je mjesece rada."
summary: "Anthropic je objavio tehničku analizu migracije Messages API-ja na Rust: Claude je napisao prvu verziju jezgre za tjedan dana, no pouzdana provjera zahtijevala je mjesece rada."
categories: ["ai"]
localization_review_sha256: "c42e5c9c9c9fe483e2d25e15f27dc3ea99906bf6a373f4c2f634ed95ca4ccd0e"
---

*Naslovna slika je ilustrativna.*

**Claude je izradio početnu verziju jezgre Anthropicova Messages API-ja na Rustu u približno tjedan dana. Međutim, od tog trenutka do pouzdane migracije produkcijskog sustava prošli su mjeseci. U tehničkoj objavi od 25. studenoga 2026. Anthropic opisuje kako je umjetna inteligencija ubrzala pisanje koda, dok je dokazivanje da taj kod ispravno radi postalo glavno usko grlo.**

Prelaskom na Rust kompanija je prema vlastitim mjerenjima smanjila korištenje CPU-a po zahtjevu za približno 70 posto, uz poboljšanja drugih pokazatelja. Važan je i podatak da je promet na API-ju od početka 2024. do jeseni 2026. narastao približno 1.800 puta.

## Što su API, Python i Rust?

API je programsko sučelje koje omogućuje drugim aplikacijama komunikaciju s nekim sustavom. Messages API omogućuje aplikacijama slanje zahtjeva Claudeu i primanje odgovora te sudjeluje u obradi zahtjeva, ograničenja i obračuna korištenja.

Python je programski jezik cijenjen zbog jednostavnijeg razvoja, čitljivosti i bogatog ekosustava biblioteka. Široko se koristi u obradi podataka, automatizaciji i istraživanju umjetne inteligencije.

Rust je jezik projektiran za učinkovito izvršavanje programa uz snažne mehanizme sigurnog upravljanja memorijom. Njegov prevoditelj može spriječiti određene vrste pogrešaka prije pokretanja programa, ali ne može sam dokazati da su poslovna pravila, algoritmi ili sigurnosne postavke ispravni.

Migracija API-ja stoga nije bila ponovno treniranje Claudea, nego promjena softverskog sloja kojim korisnici i aplikacije pristupaju modelu.

## Zašto 98 posto uspješnih testova nije bilo dovoljno?

Anthropic je imao oko 700 integracijskih testova. U travnju je nova verzija API-ja prolazila približno 98 posto testova, ali pri usporedbi ulaznih podataka obrađenih u stvarnom prometu podudaranje je bilo tek oko četvrtine.

Ta razlika ne znači da je 75 posto korisničkih odgovora bilo neupotrebljivo. Mjerilo se podudaranje ulazne obrade dviju verzija, uključujući razlike koje ne moraju proizvesti vidljivu grešku korisniku.

Još je važniji rezultat revizije samih testova: pri prijenosu testova otkriveno je više od 100 oslabljenih provjera. AI je pomagao mijenjati i kod i testove, pa uspješan rezultat nije nužno značio da je nova verzija zadržala sve zahtjeve stare.

Ako se istodobno promijene program i kriterij kojim ga provjeravamo, može se dogoditi da test postane lakše položiti, a program slabije provjeren.

{{< support1 >}}

## Kako provjeriti AI sustav koji ne daje uvijek identičan odgovor?

Jezični model na isti zahtjev može generirati različite odgovore. Dvostruko pokretanje modela zato nije pouzdan način utvrđivanja je li razlika posljedica migracije API-ja ili samog modela.

Anthropic je uspoređivao staru i novu implementaciju na istom stvarnom prometu, uz jedno pokretanje modela i prosljeđivanje njegova rezultata novoj implementaciji radi usporedbe. Provjeravali su se ulazni i izlazni koraci obrade. Posebna pažnja posvećena je tome da promatrani zahtjevi ne budu korisnicima dvostruko naplaćeni.

Sustav za otkrivanje razlika konstruiran je tako da inženjeri i agenti mogu istraživati tip i mjesto odstupanja bez čitanja sadržaja korisničkih razgovora.

Tako su mogli otkriti greške koje postojeći testovi nisu pokrivali, a da pritom ne koriste povjerljive korisničke tekstove kao materijal za ispravljanje koda.

## Tri razine provjere umjesto jednog velikog testa

U procesu migracije uspostavljene su različite povratne petlje:

* Brze, izolirane provjere kojima su AI agenti reproducirali greške i iskušavali popravke.
* Sporije provjere izmjena na stvarnom prometu, uz ljudski nadzor i odobravanje.
* Bilježenje ponovljenih pogrešaka i korekcija kako bi se poboljšale buduće upute agentima.

Takav pristup omogućuje da se jednostavna pogreška provjeri lokalno bez potrebe za ponovnim testiranjem čitavog sustava nakon svakog pokušaja. Šire provjere ostaju potrebne kada se promjena približava stvarnoj produkciji.

## Što je Anthropic dobio migracijom?

| Pokazatelj | Rezultat prema Anthropicu |
|---|---:|
| CPU po zahtjevu | Oko 70 % manje |
| Memorija po zahtjevu | Više od 80 % manje |
| Medijan vremena do početka odgovora modela | Oko 20 % kraće |

Riječ je o mjerenjima iz različitih opsega produkcije. Podatak o vremenu do prvog tokena odnosi se na zahtjeve Claude Codea u promatranom razdoblju. Ne radi se o smanjenju ukupne računalne potrošnje treniranja ili izvođenja AI modela za 70 posto.

Migracija je dovršena za javni promet u rujnu, bez obustave usluge i bez zamrzavanja razvoja novih funkcionalnosti, prema tehničkom izvještaju kompanije.

{{< support2 >}}

## Naš osvrt (Metaadvisor)

* **Napisati kod u tjedan dana nije isto što i isporučiti sustav spreman za produkciju u tjedan dana.**
* Broj uspješnih testova ne dokazuje potpunu kvalitetu testnog pokrića.
* Kada isti AI mijenja i program i testove, neovisna revizija postaje posebno važna.
* AI agentima treba osigurati izolirane radne prostore i jasne kriterije uspjeha.
* Učinkovite provjere trebaju odgovarati riziku promjene; više testova nije automatski isto što i bolja kontrola.
* Ušteda CPU-a i memorije važna je za ekonomiku velikih platformi, ali ne može se nekritički preslikati na druge projekte.

Slučaj Anthropicove migracije posebno je poučan za male i velike organizacije koje koriste AI agente za razvoj softvera. Ljudi ne moraju osobno napisati svaku liniju koda, ali moraju definirati što znači ispravan rezultat, kako se provjerava i pod kojim je uvjetima dopuštena produkcijska objava.

**Pratite Metaadvisor.eu za neovisne vijesti i analize umjetne inteligencije, razvoja softvera i tehnološkog poslovanja.**

<small style="color:#757575; font-size:12px; font-weight:400; font-style:normal;">In collaboration with AI.</small>

**Napomena:** Brojke se odnose na Anthropicovu tehničku objavu od 25. studenoga 2026. i konkretni Messages API, a ne na univerzalnu usporedbu programskih jezika niti na ukupne troškove AI infrastrukture.

<!-- Urednički izvori (ne prikazuju se u tekstu):
https://www.anthropic.com/research/migrating-api-to-rust
https://www.anthropic.com/research/formal-verification
-->
