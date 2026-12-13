# Od hodnot metrik ke konfiguracím: vícemetriková metodologie pro pozorování reprezentací digitální identity
## Metodologie měření DIO (DIO-MF)

**Autor:** Daniel Beránek  
**ORCID:** [0009-0004-0050-0264](https://orcid.org/0009-0004-0050-0264)  
**Publikace:** DIO-MF verze 0.1.0; úplný rukopis (redakční revize 10)  
**Publikováno:** 12. prosince 2026  
**Projekt:** https://method.danielberanek.cz/  
**Referenční model:** https://doi.org/10.5281/zenodo.24085589

---

## Abstrakt

Digitální entity jsou reprezentovány napříč různými platformami, datovými soubory, znalostními grafy, dokumenty a informačními systémy. Tyto reprezentace se mohou překrývat, rozcházet, postrádat relevantní prvky nebo se propojovat s odlišnými okolními entitami. Souhrnné metriky mohou shrnovat vybrané vlastnosti, zatímco rozčleněné výstupy mohou zpřístupnit dílčí hodnoty a jejich provenienci. Zbývajícím metodologickým problémem je, jak tato pozorování reprodukovatelně propojit, pokud se týkají nejistých přiřazení referentů, sdílených linií původu zdrojů a tvrzení s různými obdobími platnosti. Tento článek představuje Metodologii měření DIO (DIO-MF), rozvíjenou vícemetrikovou metodologii pro pozorování, popis, porovnávání a výzkum konfigurací metrik odvozených z pozorování reprezentací digitální identity. Rozlišuje hodnoty metrik, konfigurace metrik, konfigurace jejich výpočtu a hypotézy, které přiřazují reprezentace k referentům. Pozorování organizuje do strukturální, narativní a relační vrstvy a specifikuje předběžný protokol analýzy vzorců napříč metrikami (Cross-Metric Pattern Analysis, CMPA), založený na explicitních identifikátorech reprezentací, tvrzení, dotazů, času, přiřazení a linií původu zdrojů. Pozitivní a negativní syntetický případ zahrnující dvě osoby se stejným jménem, legitimní změnu afiliace a duplicitní kopie jednoho profilu demonstruje diagnostická propojení citlivá na důkazy: sloučení je podloženo tehdy, jsou-li odlišné referenty nezávisle doloženy, a zůstává nevyřešené, pokud jsou tyto důkazy odstraněny. Příklad je deterministický, nejde však o empirickou validační studii. Počáteční katalog obsahuje dvanáct specifikací metrik s různou úrovní zralosti; žádná není klasifikována jako provozní ani validovaná pro vymezený rozsah. Článek vymezuje rozsah a architekturu metodologie, výslovně stanovuje hranice interpretace a nastiňuje validační agendu pro jednotlivé metriky.

**Klíčová slova:** digitální identita; reprezentace entity; rozpoznávání entit; metodologie měření; vícemetriková analýza; sémantické zarovnání; znalostní grafy; provenience; časová platnost; validita měření

## 1. Úvod

Digitální entita se jen zřídka vyskytuje pouze na jednom místě nebo v jediné podobě reprezentace. Osoba, organizace, produkt, výzkumný projekt nebo jiná entita mohou být popsány prostřednictvím webových stránek, strukturovaných záznamů, profilů na sociálních sítích, identifikátorů, znalostních grafů, publikací, adresářů a strojově generovaných souhrnů. Každý zdroj zpřístupňuje pouze dílčí reprezentaci. Jednotlivé reprezentace se mohou shodovat, doplňovat, odporovat si nebo zůstávat nepropojené.

Výsledný analytický problém nespočívá pouze v tom, zda je určitá stránka dobře napsaná nebo zda se entita objevuje ve výsledcích vyhledávání. Jde o to, jak spolu vymezená množina reprezentací souvisí a jak souvisí se zdroji, prvky a vazbami, z nichž jsou tyto reprezentace sestaveny. Rozpoznávání entit (entity resolution) se zabývá identifikací a párováním záznamů, které odkazují na tutéž entitu reálného světa (Köpcke et al., 2010). Širší analýza však může potřebovat zkoumat také sémantické zarovnání, pozici v grafu, pokrytí, chování při vyhledávání a vztahy napříč vrstvami u reprezentací, které jsou předmětem rozpoznávání. Jde o související, nikoli však totožné otázky.

Přístup zaměřený na skóre může tuto složitost zastřít. Souhrnná hodnota může být užitečná pro shrnutí nebo porovnání, zároveň však může skrývat párová pozorování, rozložení kandidátů, struktury grafu, konflikty, vyloučení a podmínky zdrojů, z nichž vznikla. Dvě entity mohou získat stejnou souhrnnou hodnotu z podstatně odlišných důvodů. Naopak změna hodnoty může odrážet změnu reprezentace, jiný vzorek zdrojů, aktualizovaný model embeddingů nebo upravený výpočetní postup. Bez konfigurace metriky a provenience, které za hodnotou stojí, je obtížné tyto možnosti rozlišit.

DIO-MF toto omezení řeší záměrně vícemetrikovým přístupem. Nesnaží se spojit všechna pozorování do univerzálního skóre identity. Namísto toho zachovává konfigurace stojící za výstupy metrik a zpřístupňuje vztahy mezi těmito konfiguracemi pro samostatnou analýzu.

Metodologický princip zní:

> **Hodnota metriky je souhrnným popisem. Konfigurace metriky je předmětem pozorování. Vztahy mezi konfiguracemi napříč metrikami jsou předmětem výzkumu.**

Pojem *konfigurace metriky* v tomto článku označuje pozorovanou strukturu, která stojí za výsledkem metriky: relevantní prvky, rozložení, vztahy, mezivýstupy, vyloučení a provenienci. Nesmí být zaměňován s *konfigurací výpočtu*, která označuje model, software, parametry, předzpracování a další nastavení použitá k vytvoření pozorování. Důležité jsou obě, odpovídají však na odlišné otázky.

### 1.1 Přínosy článku

Tento článek přináší pět metodologických příspěvků:

1. Vymezuje ohraničený, na entitě založený předmět pozorování, který vychází z digitálních reprezentací a jejich identitotvorných prvků, namísto toho, aby za úplný předmět považoval jednotlivou stránku nebo souhrnné skóre.
2. Organizuje pozorování do strukturální, narativní a relační vrstvy a současně umožňuje, aby metriky pokrývaly více než jednu vrstvu.
3. Rozlišuje hodnoty metrik od konfigurací, z nichž vznikají, a odděluje konstrukty metrik od výpočetních metod používaných k jejich operacionalizaci.
4. Zavádí analýzu vzorců napříč metrikami (Cross-Metric Pattern Analysis, CMPA) jako samostatnou analytickou vrstvu pro zkoumání opakujících se nebo vzájemně působících konfigurací bez jejich sloučení do kompozitního skóre.
5. Stanovuje sledovatelnost, explicitní stavy zralosti, hranice interpretace a validační agendu jako nedílné součásti metodologie.

DIO-MF je předkládána jako metodologický návrh a rozvíjený výzkumný artefakt. Přínosem je zde popsaná architektura a disciplína specifikace, nikoli tvrzení, že počáteční katalog již prokázal prediktivní validitu nebo praktickou účinnost.

## 2. Rozsah a předmět měření

### 2.1 Digitální identita jako ohraničená množina reprezentací

Pro účely DIO-MF označuje *digitální identita* množinu digitálních reprezentací, identitotvorných prvků, tvrzení a vztahů spojených s deklarovanou entitou v rámci ohraničeného kontextu pozorování. Tento pojem neznamená, že metodologie měří osobnostní podstatu, vlastní identitu entity ani úplný význam identity v právním, psychologickém či sociálním kontextu. Předmětem pozorování je ohraničená množina digitálních reprezentací a jejich identitotvorných prvků, tvrzení a vztahů.

Studie musí deklarovat zkoumanou entitu, zamýšlenou inferenci, množinu reprezentací, zdroje a období pozorování. Nepředpokládá se, že množina reprezentací je úplná. Jde o vzorek nebo ohraničenou kolekci vybranou podle explicitních pravidel zahrnutí a vyloučení. Výběr zdrojů je proto součástí kontextu měření, nikoli neutrálním technickým detailem.

Pozorování může zahrnovat více reprezentací jedné entity, více identitotvorných prvků v každé reprezentaci a vztahy mezi reprezentacemi, zdroji, koncepty a dalšími entitami. Může zahrnovat také nejistotu: zdroj může být nedostupný, tvrzení může být nejednoznačné nebo vztah může být odvozen namísto toho, aby byl výslovně uveden. Tyto stavy by měly v uchovávaných datech zůstat rozlišitelné.

### 2.2 Tři vrstvy reprezentace

DIO-MF používá k organizaci pozorování identitotvorných prvků tři komplementární vrstvy:

| Vrstva | Rozsah | Příklady prvků |
|---|---|---|
| **Strukturální** | Explicitní složky reprezentace | Jména, identifikátory, atributy, klasifikace, faktická tvrzení |
| **Narativní** | Popisný a sémantický obsah | Biografie, souhrny, popisy, tematické asociace, opakující se sémantická témata |
| **Relační** | Vazby mezi reprezentovanými entitami a informačními objekty | Odkazy mezi entitami, zdroji, koncepty, reprezentacemi a identitotvornými prvky |

Tyto vrstvy představují analytické perspektivy, nikoli vzájemně výlučné přihrádky. Jméno může být strukturálním prvkem a zároveň se vyskytovat v narativním kontextu. Publikace může být zdrojem, relačním uzlem i důkazem strukturálního tvrzení. Metriky mohou pozorovat jednu vrstvu nebo vztahy zasahující do několika vrstev.

Vrstvená organizace má zpřehlednit rozsah pozorování. Nepředpokládá, že každý typ entity vyžaduje stejné prvky nebo že všechny vrstvy musí být zastoupeny stejně. Pozorování zaměřené na konkrétní vrstvu má smysl pouze ve vztahu k deklarované výzkumné otázce a rozsahu zdrojů.

### 2.3 Hranice pozorování

Obhajitelné pozorování vyžaduje přinejmenším:

- deklarovanou entitu a typ entity;
- explicitní množinu reprezentací a postup výběru zdrojů;
- čas pozorování nebo časové okno;
- jazykový, geografický, platformní nebo doménový rozsah, je-li relevantní;
- postupy extrakce, normalizace, deduplikace a vyloučení;
- verze metrik a metod, identifikátory modelů a parametry;
- uchované reference na zdroje a provenienci;
- rozlišení mezi pozorovanou absencí, neznámým stavem, nedostupným důkazem a nepoužitelností.

Hranice určuje, co může výsledek popisovat. Měření založené na úzkém souboru zdrojů nelze zobecnit na všechny digitální reprezentace entity. Stejně tak chybějící tvrzení v pozorovaném korpusu nedokazuje, že toto tvrzení neexistuje jinde.

### 2.4 Referenty, reprezentace a hypotézy přiřazení

DIO-MF nesmí předpokládat, že problém rozpoznávání entit je již vyřešen. Rozlišuje čtyři objekty:

- **Referent:** entita reálného světa, o níž chce studie pojednávat. Referent může být ve studii reprezentován lokálním referenčním záznamem nebo, pokud je nezávisle dostupný, stabilním identifikátorem.
- **Reprezentace:** digitální záznam, stránka, profil, dokument nebo jiný informační objekt omezený konkrétním zdrojem, který obsahuje materiál vztahující se k identitě.
- **Hypotéza přiřazení:** tvrzení, že konkrétní reprezentace odkazuje na konkrétní referent. Zaznamenává navržené nebo posouzené mapování; není totožná s referentem ani s výstupem systému rozpoznávání. Mapování může být časově omezené, tento časový rozsah však musí být stanoven nezávisle na tvrzeních obsažených v reprezentaci.
- **Výstup pozorovacího systému:** kandidát, shoda, shluk, pořadí, hodnota spolehlivosti nebo rozhodnutí vytvořené systémem. Jde o důkaz o chování daného systému, nikoli z definice o referenční pravdě.

Záznam přiřazení by měl uchovávat přinejmenším položky `representation_id`, `referent_hypothesis_id`, `assignment_state`, `evidence_refs`, `recorded_at` a `adjudication_basis`. Položky `valid_from` a `valid_to` na úrovni přiřazení jsou nepovinné: mají být vyplněny pouze tehdy, pokud nezávislé důkazy podporují časově omezené mapování reprezentace na referent. Nesmějí být přebírány z intervalu platnosti tvrzení obsaženého v reprezentaci. Potvrzené přiřazení vyžaduje důkazy nezávislé na výstupu systému, který je hodnocen. Pokud tentýž párovací systém vytváří jak seskupení kandidátů, tak referenční štítky použité k hodnocení tohoto seskupení, je evaluace kruhová.

Je nutné rozlišovat tři časové dimenze. **Doba platnosti tvrzení** popisuje, kdy má podle tvrzení daná skutečnost v reprezentovaném světě platit. **Doba platnosti přiřazení**, pokud je výslovně doložena, popisuje, kdy je podloženo samotné mapování reprezentace na referent. **Čas pozorování** popisuje, kdy byl zdroj zachycen nebo kdy vznikl systémový výstup. Konec platnosti tvrzení sám o sobě neukončuje přiřazení reprezentace, která toto tvrzení obsahuje. Naopak pokračující přiřazení neznamená, že se již neplatné tvrzení stává aktuálním. Pozdější načtení starého profilu nečiní staré tvrzení aktuálním a nově pozorovaná stránka může popisovat dřívější období.

Pokud přiřazení zůstávají nejistá, měly by být výsledky metrik počítány pro explicitně deklarované scénáře nebo hypotézy přiřazení. Analýza by měla zachovat alternativní přiřazení a uvést, zda se interpretace mění, když je sporná reprezentace zahrnuta, vyloučena nebo přiřazena k jinému referentu. Nevyřešené přiřazení se nesmí bez upozornění změnit v potvrzenou vazbu identity.
