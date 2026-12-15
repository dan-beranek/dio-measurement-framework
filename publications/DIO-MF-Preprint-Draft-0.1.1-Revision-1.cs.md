# Od hodnot metrik ke konfiguracím: vícemetriková metodologie pro pozorování reprezentací digitální identity v rámci optimalizace digitální identity (DIO)
## Metodologie měření DIO (DIO-MF)

**Daniel Beránek**  
Independent Researcher, Brno, Czech Republic  
[dan@danielberanek.cz](mailto:dan@danielberanek.cz)  
**ORCID:** [0009-0004-0050-0264](https://orcid.org/0009-0004-0050-0264)  
**Publikace:** DIO-MF verze 0.1.1; úplný rukopis (redakční revize 1)  
**Projekt:** https://method.danielberanek.cz/  
**Referenční model:** https://doi.org/10.5281/zenodo.24085589

---

## Abstrakt

Digitální entity jsou reprezentovány napříč různými platformami, datovými soubory, znalostními grafy, dokumenty a informačními systémy. Tyto reprezentace se mohou překrývat, rozcházet, postrádat relevantní prvky nebo se propojovat s odlišnými okolními entitami. Souhrnné metriky mohou shrnovat vybrané vlastnosti, zatímco rozčleněné výstupy mohou zpřístupnit dílčí hodnoty a jejich provenienci. Zbývajícím metodologickým problémem je, jak tato pozorování reprodukovatelně propojit, pokud se týkají nejistých přiřazení referentů, sdílených linií původu zdrojů a tvrzení s různými obdobími platnosti. Tento článek představuje Metodologii měření DIO (DIO-MF), rozvíjenou vícemetrikovou metodologii pro pozorování, popis, porovnávání a výzkum konfigurací metrik odvozených z pozorování reprezentací digitální identity. Rozlišuje hodnoty metrik, konfigurace metrik, konfigurace jejich výpočtu a hypotézy, které přiřazují reprezentace k referentům. Pozorování organizuje do strukturální, narativní a relační vrstvy a specifikuje předběžný protokol analýzy vzorců napříč metrikami (Cross-Metric Pattern Analysis, CMPA), založený na explicitních identifikátorech reprezentací, tvrzení, dotazů, času, přiřazení a linií původu zdrojů. Pozitivní a negativní syntetický případ zahrnující dvě osoby se stejným jménem, legitimní změnu afiliace a duplicitní kopie jednoho profilu demonstruje diagnostická propojení citlivá na důkazy: sloučení je podloženo tehdy, jsou-li odlišné referenty nezávisle doloženy, a zůstává nevyřešené, pokud jsou tyto důkazy odstraněny. Příklad je deterministický, nejde však o empirickou validační studii. Počáteční katalog obsahuje dvanáct specifikací metrik s různou úrovní zralosti; žádná není klasifikována jako provozní ani validovaná pro vymezený rozsah. Článek vymezuje rozsah a architekturu metodologie, výslovně stanovuje hranice interpretace a nastiňuje validační agendu pro jednotlivé metriky.

**Klíčová slova:** Digital Identity Optimization; DIO; Ontology of Digital Identity; ODI; digitální identita; rekonstrukce identity; znalostní grafy; DIO Measurement Methodology; vícemetriková metodologie; konfigurace metrik; Cross-Metric Pattern Analysis; validita měření; doména pozorování; sémantická soudržnost; rozpoznávání entit; Merge Failure; Semantic Fragmentation; Temporal Discontinuity; provenience

## 1. Úvod

Digitální entita se jen zřídka vyskytuje pouze na jednom místě nebo v jediné podobě reprezentace. Osoba, organizace, produkt, výzkumný projekt nebo jiná entita mohou být popsány prostřednictvím webových stránek, strukturovaných záznamů, profilů na sociálních sítích, identifikátorů, znalostních grafů, publikací, adresářů a strojově generovaných souhrnů. Každý zdroj zpřístupňuje pouze dílčí reprezentaci. Jednotlivé reprezentace se mohou shodovat, doplňovat, odporovat si nebo zůstávat nepropojené.

Výsledný analytický problém nespočívá pouze v tom, zda je určitá stránka dobře napsaná nebo zda se entita objevuje ve výsledcích vyhledávání. Jde o to, jak spolu vymezená množina reprezentací souvisí a jak souvisí se zdroji, prvky a vazbami, z nichž jsou tyto reprezentace sestaveny. Rozpoznávání entit (entity resolution) se zabývá identifikací a párováním záznamů, které odkazují na tutéž entitu reálného světa (Köpcke et al., 2010). Širší analýza však může potřebovat zkoumat také sémantické sladění, pozici v grafu, pokrytí, chování při vyhledávání a vztahy napříč vrstvami u reprezentací, které jsou předmětem rozpoznávání. Jde o související, nikoli však totožné otázky.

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


## 3. Architektura měření

### 3.1 Hodnota metriky, konfigurace metriky a konfigurace výpočtu

DIO-MF rozlišuje tři objekty, které bývají často zaměňovány:

**Hodnota metriky.** Skalární nebo souhrnný výstup, který shrnuje pozorování podle definovaného postupu. Může být vhodné jej vykazovat, nepředstavuje však dostatečný popis pozorování.

**Konfigurace metriky.** Podkladové důkazy a struktura relevantní pro interpretaci výstupu. Podle konkrétní metriky může zahrnovat hodnoty na úrovni jednotlivých prvků, párové matice, rozdělení pravděpodobností, seřazené seznamy výsledků, snímky grafu, příslušnost ke shlukům, štítky konfliktů, stavy chybějících údajů nebo příspěvky jednotlivých zdrojů.

**Konfigurace výpočtu.** Podmínky, za nichž bylo pozorování vytvořeno: verze modelů a softwaru, prostor embeddingů, návrh dotazů, postup generování kandidátů, předzpracování, normalizace, konstrukce grafu, metoda agregace, parametry a běhové podmínky.

Toto rozlišení je pro porovnávání zásadní. Změna hodnoty metriky může být důsledkem změny pozorovaných reprezentací entity, změny vzorku reprezentací nebo změny konfigurace výpočtu. Tyto příčiny by neměly být považovány za ekvivalentní.

### 3.2 Metriky a výpočetní metody

Metrika definuje jev nebo konstrukt, který má být pozorován, a interpretaci, kterou lze rozumně spojit s jejími výstupy. Výpočetní metoda je postup používaný k vytvoření nebo analýze těchto výstupů. Jedna metoda může podporovat několik metrik a jedna metrika může vyžadovat několik metod.

Například kosinová podobnost se v kandidátních specifikacích používá pro sémantické sladění a kompatibilitu sousedství. Její matematická operace je znovupoužitelná, konstrukty a pozorování však nejsou zaměnitelné. Shannonova entropie se používá k popisu rozložení kandidátních entit i rozložení kategorií sousedství; tím se z těchto rozložení nestávají ekvivalentní objekty. Grafové metody mohou popisovat pozici uzlu nebo dosažitelnost, žádný z těchto výsledků však nedokládá vnitřní autoritu ani důvěryhodnost.

Toto oddělení předchází známé metodologické chybě: považovat použití zavedené matematické operace za důkaz validity samotného konstruktu metriky. Vzorec může být implementován správně, zatímco konstrukt, výběr vstupů nebo interpretace zůstávají nedostatečně specifikovány.

### 3.3 Vícemetrikový návrh bez kompozitního skóre

Metriky v DIO-MF představují komplementární pozorování. Nejsou součástmi univerzálního váženého indexu, žebříčku identit, stupnice zralosti ani jediného optimalizačního cíle. Metrika může odhalit určitou vlastnost, zatímco jiné vlastnosti zůstávají nepozorované. Dvě metriky mohou sdílet vstupy, metody nebo předpoklady, a proto by neměly být automaticky interpretovány jako nezávislé důkazy.

Vícemetrikový návrh je užitečný proto, že různé otázky vyžadují různá pozorování. Sémantické zarovnání, úspěšnost vyhledávání, rozmanitost kategorií, dosažitelnost v grafu a konflikt napříč vrstvami nelze považovat za zaměnitelné projevy jediné latentní veličiny bez samostatného teoretického a empirického zdůvodnění. DIO-MF proto uchovává profil pozorování a jejich konfigurací namísto vytváření jediného skóre.

Absence kompozitního skóre neznamená, že agregace není nikdy užitečná. Agregace může být vhodná uvnitř konkrétní metriky, pokud ji odůvodňují její konstrukt a postup. Metodologické omezení se týká nepodloženého spojování heterogenních metrik do jediné univerzální hodnoty.

## 4. Katalog metrik a jejich zralost

Počáteční katalog DIO-MF obsahuje dvanáct specifikací metrik. Jejich stavové štítky popisují zralost specifikace, nikoli kvalitu entity nebo pořadí metrik.

| ID | Metrika | Stav | Primární pozorování |
|---|---|---|---|
| SCI | Index sémantické soudržnosti | `candidate` | Párové sémantické sladění mezi vybranými reprezentacemi |
| DE | Entropie rozlišování entit | `candidate` | Koncentrace nebo rozptýlení pravděpodobností kandidátních entit |
| GAS | Skóre grafové pozice | `operationalization_required` | Pozice a vliv v rámci grafu |
| IC | Koeficient invariance | `operationalization_required` | Stabilita extrahovaných identitotvorných prvků při kontrolované změně vstupu |
| LCD | Hustota lokálního shluku | `operationalization_required` | Geometrická kompaktnost a hustota grafu, vykazované odděleně |
| PPR | Dosažitelnost pomocí personalizovaného PageRanku | `candidate` | Dosažitelnost v grafu vzhledem k deklarovanému rozdělení počátečních uzlů |
| NMC | Soudržnost zpráv v sousedství | `candidate` | Sémantická kompatibilita mezi cílovou reprezentací a agregovaným sousedstvím grafu |
| ERQ | Kvalita vyhledávání entit | `candidate` | Výkon vyhledávání vzhledem k posouzení relevance |
| CLC | Konzistence napříč vrstvami | `operationalization_required` | Shoda, komplementarita, konflikt nebo nevyřešený nesoulad napříč vrstvami |
| ABI | Indikátor vazby pozornosti | `experimental` | Vnitřní vzorce pozornosti modelu při kontrolovaném experimentu |
| NME | Entropie zpráv v sousedství | `candidate` | Rozmanitost nebo koncentrace kategorií sousedství |
| LCov | Pokrytí vrstev | `operationalization_required` | Pokrytí deklarované referenční množiny napříč vrstvami reprezentace |

Šest záznamů je klasifikováno jako kandidátní, pět vyžaduje další operacionalizaci a jeden je experimentální. Žádná metrika v tomto počátečním katalogu není klasifikována jako provozní nebo validovaná pro deklarovaný rozsah. Jde o podstatné omezení současného vydání, které musí zůstat viditelné všude, kde je katalog prezentován.

### 4.1 Kandidátní specifikace

**Index sémantické soudržnosti (SCI).** SCI odhaduje sémantické sladění mezi deklarovanou množinou reprezentací pomocí párových kosinových podobností:

`SCI=\frac{2}{n(n-1)}\sum_{i<j}\operatorname{cosim}(z_i,z_j)`

*Průměrná párová kosinová podobnost mezi embeddingy n reprezentací.*

Párová matice je primárním výstupem pozorování; průměr je souhrnným popisem. Průměr může skrývat podskupiny, odlehlé hodnoty a podstatně odlišné párové vzorce. Vhodnost samotné kosinové podobnosti závisí na reprezentaci embeddingu a kontextu evaluace; neměla by být považována za sémantickou míru nezávislou na reprezentaci (Zhelezniak et al., 2019). Embeddingy musí náležet do deklarovaného kompatibilního vektorového prostoru. Podobnost nedokládá faktickou shodu, pravdivost, úplnost, autoritu ani legitimitu. Porovnávání napříč jazyky a modely vyžaduje explicitní důkazy kompatibility.

**Entropie rozlišování entit (DE).** DE popisuje rozložení pravděpodobnostní hmoty mezi kandidátními entitami:

`H(X)=-\sum_{i=1}^{k}p(x_i)\log_2p(x_i),\quad DE_{\mathrm{norm}}=\frac{H(X)}{\log_2 k}`

*Shannonova entropie rozdělení kandidátů, případně normalizovaná pomocí log2(k), pokud k > 1.*

Proces generování kandidátů a kalibrace pravděpodobností jsou součástí pozorování. Normalizovaná entropie není definována pro množinu s jediným kandidátem; tento případ musí být reprezentován explicitně. Entropie popisuje tvar rozdělení, nikoli to, zda je vedoucí kandidát správný nebo zda jsou pravděpodobnosti kalibrovány (Shannon, 1948).

**Dosažitelnost pomocí personalizovaného PageRanku (PPR).** PPR popisuje dosažitelnost v grafu vzhledem k explicitně deklarovanému rozdělení počátečních uzlů nebo restartu:

`r=\alpha P^{\mathsf T}r+(1-\alpha)v`

*Stacionární rozdělení personalizovaného PageRanku s rozdělením restartu v a tlumicím parametrem alpha.*

Snímek grafu, pravidla přechodů, váhy hran, zdůvodnění množiny počátečních uzlů a zacházení s visícími uzly jsou součástí kontextu měření. Vysoké skóre je podmíněno těmito volbami (Brin & Page, 1998; Page et al., 1999). Nedokládá vnitřní důvěryhodnost ani autoritu.

**Soudržnost zpráv v sousedství (NMC).** NMC odhaduje sémantickou kompatibilitu mezi kanonickou reprezentací entity a agregovanou reprezentací jejího deklarovaného sousedství v grafu:

`NMC=\operatorname{cosim}\left(z_e,\operatorname{Agg}\{w_jz_j:j\in N(e)\}\right)`

*Kosinová podobnost mezi kanonickým embeddingem entity a deklarovanou agregací vážených embeddingů sousedství.*

Hranice sousedství, typy vztahů, váhy, konstrukce embeddingů a agregační funkce musí být deklarovány a verzovány. Shoda mezi sousedy není důkazem pravdivosti a nelze předpokládat, že relevance nebo kvalita sousedů je stejná.

**Kvalita vyhledávání entit (ERQ).** ERQ hodnotí seřazené výsledky vyhledávání vůči explicitnímu posouzení relevance. Dvě kandidátní míry jsou:

`\operatorname{Hit@k}(q)=\mathbb{1}[\operatorname{rank}_q\leq k],\quad \operatorname{MRR}=\frac{1}{|Q|}\sum_{q\in Q}\frac{1}{\operatorname{rank}_q}`

*Hit@k a střední reciproční pořadí (MRR) nad deklarovanou množinou dotazů.*

Evaluace vyžaduje deklarovanou množinu dotazů, seřazené seznamy výsledků, referenční identifikátory nebo posouzení relevance a stanovené pravidlo pro dotazy bez relevantního výsledku. Samotné hodnoty spolehlivosti nejsou referenční pravdou. Vykazovaný výkon je omezen rozsahem dotazů a posouzení relevance.

**Entropie zpráv v sousedství (NME).** NME popisuje rozmanitost nebo koncentraci v deklarovaném rozdělení kategorií sousedství:

`NME=-\sum_{i=1}^{k}p(c_i)\log_2p(c_i)`

*Shannonova entropie nad deklarovaným rozdělením kategorií sousedů nebo vztahů.*

Taxonomie kategorií, postup přiřazení a hranice sousedství určují výsledné rozdělení. Vyšší entropie není univerzálně lepší; nevypovídá o relevanci, přesnosti ani kvalitě reprezentovaných sousedů. Surová a normalizovaná entropie nesmějí být zaměňovány.

### 4.2 Specifikace vyžadující další operacionalizaci

**Skóre grafové pozice (GAS).** GAS je v současnosti kandidátní rodinou měr pozice v grafu, nikoli jedinou pevně definovanou skalární metrikou. Možnými přístupy jsou vlastní vektorová centralita (eigenvector centrality) a předávání zpráv v grafových neuronových sítích. ***V této verzi není pro GAS stanovena jediná provozní formule.*** Ještě je třeba specifikovat hranice grafu, orientované a typované hrany, váhy hran, provenienci, odpojené komponenty a zamýšlenou rodinu výstupů. „Autorita“ v názvu nesmí být interpretována jako vnitřní autorita, pravdivost, důvěryhodnost nebo legitimita.

**Koeficient invariance (IC).** IC zkoumá stabilitu extrahovaných identitotvorných prvků napříč sémanticky ekvivalentními variantami promptů nebo dotazů. Kandidátní transformace je:

`IC=\frac{1}{1+D_{\mathrm{out}}}`

*Možná ohraničená transformace explicitně definovaného agregátu vzdáleností výstupů; D_out není provozně definováno.*

Kritéria sémantické ekvivalence, postup generování variant, reprezentace výstupu, funkce vzdálenosti, agregace a zacházení s variabilitou dekódování vyžadují kontrolovaný protokol. Vzorec je ilustrativní; nedefinuje provozně samotnou vzdálenost výstupů.

**Hustota lokálního shluku (LCD).** LCD v současnosti zahrnuje dva odlišné pohledy:

`D_{\mathrm{geo}}(C)=\frac{2}{m(m-1)}\sum_{i<j}d(z_i,z_j),\quad \rho(C)=\frac{2|E_C|}{m(m-1)}`

*Průměrná párová vzdálenost uvnitř shluku a hustota neorientovaného jednoduchého grafu, vykazované odděleně.*

Geometrický výraz je průměrná vzdálenost: nižší hodnoty znamenají těsnější geometrickou koncentraci při zvolené vzdálenosti, zatímco vyšší hustota grafu znamená více hran mezi členy shluku. Jde o různé vlastnosti s odlišným směrem interpretace a odlišnými předpoklady. Musí být vykazovány odděleně; současná specifikace nedefinuje sloučenou skalární hodnotu LCD. Výraz pro hustotu grafu předpokládá neorientovaný jednoduchý graf bez smyček.

**Konzistence napříč vrstvami (CLC).** CLC zkoumá vztahy mezi odpovídajícími tvrzeními napříč strukturální, narativní a relační vrstvou. Její kandidátní vážená agregace je:

`CLC=\frac{\sum_{(i,j)\in A}w_{ij}I(c_{ij})}{\sum_{(i,j)\in A}w_{ij}}`

*Kandidátní vážený agregát odpovídajících párů tvrzení; pravidla korespondence a konzistence je ještě nutné specifikovat.*

Postup párování tvrzení, taxonomie konfliktů, částečná konzistence, chybějící důkazy, vážení a zacházení s nevyřešenými případy zůstávají otevřené. Vysoký agregát nesmí skrývat závažný rozpor. Podkladová tvrzení, párové korespondence, štítky konfliktů a neznámé stavy by měly zůstat kontrolovatelné.

**Pokrytí vrstev (LCov).** LCov popisuje pozorované pokrytí deklarované referenční množiny:

`LCov=\frac{\sum_{i=1}^{n}w_iI_i}{\sum_{i=1}^{n}w_i}`

*Vážené pokrytí deklarované referenční množiny v rozsahu konkrétního výzkumného designu.*

Referenční množina musí být specifická pro typ entity, výzkumnou otázku nebo srovnávací design. Nejde o univerzální kontrolní seznam úplnosti identity. Absence, neznámý stav, nepoužitelnost a nepozorování musí zůstat odlišeny a pokrytí podle jednotlivých vrstev musí být kontrolovatelné.

### 4.3 Experimentální specifikace

**Indikátor vazby pozornosti (ABI).** ABI se týká rozdělení pozornosti uvnitř modelu, které souvisí s deklarovanými identitotvornými tokeny nebo úseky textu. V této verzi není pro ABI definována žádná obecně použitelná provozní rovnice. Konstrukt je experimentální a závislý na architektuře. Váhy pozornosti nesmějí být považovány za přímý důkaz kauzální důležitosti, porozumění, pravdivosti nebo významnosti identity. ABI by nemělo být používáno jako univerzální metrika identity, dokud nebude nejprve stanoven kontrolovaný úkol, metoda extrakce, argument validity konstruktu a posouzení reprodukovatelnosti.


## 5. Analýza vzorců napříč metrikami

Analýza vzorců napříč metrikami (Cross-Metric Pattern Analysis, CMPA) je navrhovaný analytický postup pro zkoumání opakujících se nebo vzájemně působících konfigurací napříč výstupy metrik. Není třináctou metrikou, mechanismem řazení ani kompozitním skóre. Samotný název ještě nedefinuje reprodukovatelnou metodu; tato část proto specifikuje první, záměrně skromný protokol.

CMPA netvrdí, že doménově specifický postup propojování nelze provést pomocí běžných tabulek, databáze nebo grafu provenience. Zkušený analytik může prohlédnout úplné dílčí výstupy a ručně rekonstruovat mnohé stejné vztahy. Navrhovaným přínosem je definovat opakovatelnou jednotku analýzy, explicitní propojovací klíče, časová a liniová pravidla a dohledatelný výstup tak, aby jiný analytik mohl diagnózu rekonstruovat a zpochybnit.

### 5.1 Co CMPA propojuje

CMPA propojuje pozorování metrik prostřednictvím důkazních objektů, které skutečně sdílejí. Může jít o identifikátory reprezentací, tvrzení, párů, dotazů, hypotéz přiřazení, linií původu zdrojů nebo deklarovaný časový interval. Samotný sdílený štítek entity nestačí: jeden referent může mít mnoho reprezentací, tvrzení, verzí a dotazů, zatímco jedna reprezentace může obsahovat mnoho tvrzení.

Potenciální vztahy zahrnují:

- společný výskyt prvků nebo vztahů napříč konfiguracemi metrik;
- opakující se kombinace pozorování;
- asociace mezi výstupy metrik nebo jejich podkladovými proměnnými;
- shluky entit či reprezentací s podobnými vzorci konfigurací;
- odchylky a odlehlé hodnoty skryté souhrnnými hodnotami;
- závislost na linii původu zdrojů, kvůli níž zdánlivě vícenásobné položky nejsou nezávislé;
- časové posloupnosti, které odlišují legitimní změnu od rozporu;
- alternativní scénáře přiřazení, které mění konfiguraci metriky nebo její interpretaci.

Zjištění CMPA zůstávají popisná nebo slouží k tvorbě hypotéz, dokud nejsou podpořena samostatným konfirmačním designem. Korelace, společný výskyt ani sdílená provenience nedokládají kauzalitu.

### 5.2 Předběžný protokol CMPA

Následující protokol je navržen pro ohraničenou studii. Měl by být považován za kandidátní specifikaci, nikoli za již validovaný nebo standardizovaný postup.

**Krok 1 — Deklarovat případ analýzy a jednotku.**  
Vytvořit `case_id` a deklarovat otázku, cílový referent nebo hypotézy referentů, časové okno pozorování, rozsah zdrojů a zamýšlenou inferenci. Základní jednotkou je **instance tvrzení nesoucího důkaz v rámci reprezentace a hypotézy přiřazení**. Párové výstupy metrik zůstávají samostatnými typy pozorování; nerozšiřují se na všechny možné kombinace.

**Krok 2 — Zachovat nejistotu referentů a přiřazení.**  
Reprezentovat referenty nezávisle na reprezentacích. Každé přiřazení reprezentace k referentu uchovávat jako samostatný záznam s jeho stavem, důkazy, časem zaznamenání a základem posouzení. Interval platnosti na úrovni přiřazení přidat pouze tehdy, pokud důkazy nezávisle ohraničují samotné mapování; nepřebírat interval z tvrzení obsaženého v reprezentaci. Shluky nebo pořadí vytvořené systémem uchovávat v samostatném záznamu výstupu pozorovacího systému. Nikdy nepoužívat vlastní výstup systému rozpoznávání jako jediný referenční štítek při hodnocení tohoto systému.

**Krok 3 — Normalizovat identifikátory pozorování, nikoli samotná tvrzení.**  
Každý výsledek metriky získá `metric_observation_id` a `metric_configuration_id`. Podle relevance se zachovávají následující typované klíče:

| Typ pozorování | Povinná propojovací pole |
|---|---|
| Reprezentace | `case_id`, `representation_id`, `source_id`, `source_lineage_id`, `observed_at` |
| Hypotéza přiřazení | `assignment_hypothesis_id`, `representation_id`, `referent_hypothesis_id`, `assignment_state`, `evidence_refs`; nepovinné `valid_from` a `valid_to` na úrovni přiřazení pouze při nezávislém doložení |
| Tvrzení | `assertion_id`, `representation_id`, `assignment_hypothesis_id`, `referent_hypothesis_id` (odvozený ze záznamu přiřazení), `predicate_id`, `value`, `layer`, `valid_from` a `valid_to` na úrovni tvrzení, `source_lineage_id`, `evidence_refs` |
| Pár SCI | `pair_id`, `left_representation_id`, `right_representation_id`, `metric_observation_id` |
| Rozdělení kandidátů DE | `query_id`, `candidate_set_id`, `candidate_assignment_hypothesis_ids` (nebo explicitně rozlišení kandidátní referenti), `probabilities`, `candidate_generation_id` |
| Výsledek ERQ | `query_id`, `ranked_representation_ids`, `judgement_set_id`, `relevance_judgements` |
| Pár tvrzení CLC | `correspondence_id`, `left_assertion_id`, `right_assertion_id`, `annotation_state`, `evidence_refs`; každé tvrzení musí nést `layer` a pro pár na úrovni identity stejné `assignment_hypothesis_id` |
| Provenience výpočtu | `model_version`, `method_version`, `parameters`, `normalization`, `run_id`, `observed_at` |

Přesné názvy polí jsou ilustrativní konvencí tohoto protokolu; jejich sémantika a kardinalita musí být definovány implementačním schématem. Pokud se stejné názvy vlastností `valid_from` a `valid_to` používají u různých typů záznamů, jejich rozsah určuje typ záznamu: data na úrovni přiřazení se vztahují pouze na mapování, zatímco data na úrovni tvrzení pouze na dané tvrzení. Žádný z intervalů se nepřebírá z druhého. Klíčovým pravidlem je, že vztahy na úrovni páru, tvrzení, dotazu a linie původu zdroje musí zůstat explicitní.

**Krok 4 — Propojovat pouze na základě deklarovaných vztahů.**  
Použít `representation_id` k připojení pozorování ke zdrojovému objektu; jeho přiřazení rozřešit pouze prostřednictvím odkazovaného `assignment_hypothesis_id`; pro propojení na úrovni tvrzení použít `assertion_id` a pro rozdělení kandidátů, seřazené výsledky reprezentací a posouzení relevance použít `query_id`. Linie původu zdroje se propojuje pouze prostřednictvím explicitních záznamů linií a doložených hran odvození. Hypotéza referentu může seskupovat pozorování pouze prostřednictvím svého záznamu přiřazení a při zachování stavu přiřazení. Řádky tvrzení se nesmějí propojovat přímo na základě volného textu nebo odvozeného štítku referentu a nesmí se generovat kartézský součin všech párů sdílejících identifikátor referentu. Každé pravidlo propojení musí uvádět kardinalitu, časovou podmínku, podmínku nejistoty, požadavek na důkazy a očekávané nespárované případy.

**Krok 5 — Uplatnit časová pravidla.**  
Odděleně zachovávat dobu platnosti tvrzení, případnou nezávisle doloženou dobu platnosti přiřazení a čas pozorování. Každé tvrzení musí odkazovat na konkrétní hypotézu přiřazení; hypotéza referentu se odvozuje prostřednictvím tohoto přiřazení a nepřebírá se jako nekvalifikovaný štítek identity. Interval přiřazení se vyhodnocuje pouze jako vlastnost mapování reprezentace na referent a pouze tehdy, pokud jej podporují důkazy specifické pro toto mapování. Nelze vyvozovat, že přiřazení zaniká s koncem platnosti jednoho tvrzení v reprezentaci. Stejně tak potvrzené pokračující přiřazení neprodlužuje platnost žádného tvrzení, které obsahuje. U dvou tvrzení o stejném predikátu a nezávisle potvrzené hypotéze referentu v relevantním časovém rozsahu je nejprve nutné sloučit posouzené korespondence napříč vrstvami do jedné kanonické propozice a teprve poté klasifikovat vztahy mezi propozicemi podle intervalů platnosti tvrzení a deklarovaného kontextu. Tím se zabrání tomu, aby se jeden strukturální/narativní pár násobil do několika zdánlivě nezávislých časových porovnání. Nepřekrývající se intervaly platnosti tvrzení mohou znamenat následnost, nikoli konflikt. Překrývající se, ale neslučitelná tvrzení mohou být kandidátními konflikty; stále však vyžadují posouzení rozsahu, spolehlivosti zdrojů a korespondence tvrzení. Pokud je přiřazení referentu kandidátní nebo sporné, zůstává vztah na úrovni identity nevyřešený, i když lze porovnat tvrzení na úrovni zdroje.

**Krok 6 — Prověřit linii původu a závislost zdrojů.**  
Kopírované, syndikované, zrcadlené nebo jinak odvozené zdroje seskupovat podle deklarovaného `source_lineage_id`, pokud je závislost doložena. Pokud by duplicita mohla podstatně ovlivnit výsledek, vykázat původní množinu pozorování i analýzu citlivosti po sloučení podle linií původu. Nepředpokládat, že různé URL, citace, agenti nebo dokumenty představují nezávislé důkazy. Sdílená provenience naopak není automaticky vadou; její relevance závisí na prováděné inferenci.

**Krok 7 — Zachovat nevyřešené a chybějící stavy.**  
Nespárovaná tvrzení, neznámá platnost, sporná přiřazení, chybějící posouzení a nedostupné zdroje zůstávají explicitní. Nesmějí být tiše vypuštěny ze jmenovatele agregátu. Pokud specifikace metriky nedefinuje zacházení s takovými případy, CMPA vykáže nevyřešený stav namísto vymyšlení hodnoty metriky.

**Krok 8 — Vytvořit dohledatelnou diagnózu konfigurace.**  
Výstupem je množina propojených záznamů nebo důkazní graf, který zahrnuje: pozorovaný vzorec; zapojené konfigurace metrik; hypotézy přiřazení a jejich stavy; linii původu zdrojů a časové intervaly; alternativní scénáře; interpretační hypotézu; dodatečné potřebné důkazy; a explicitní vyjádření toho, co z pozorování nevyplývá. Čtenář musí být schopen vysledovat každou diagnózu zpět k příslušným pozorováním a zdrojovým záznamům.

### 5.3 Srovnatelnost a závislosti

Výstupy metrik by se neměly porovnávat pouze proto, že sdílejí číselnou škálu. Platné porovnání vyžaduje zohlednit rozsah entity a reprezentací, pokrytí zdrojů, časové okno, jazyk, verze modelů a metod, normalizaci, parametry a postupy pro referenční pravdu nebo posouzení relevance.

Metriky mohou sdílet vstupy, embeddingy, struktury grafů, množiny kandidátů, zdroje nebo kroky předzpracování. Zdánlivý vztah mezi dvěma výstupy proto může vznikat ze sdílených důkazů nebo metodologických předpokladů, nikoli z nezávislého vztahu mezi pozorovanými vlastnostmi. CMPA by měla tyto závislosti odhalovat, nikoli počítat každý odvozený záznam jako samostatné potvrzení.

Explorativní objevování vzorců musí být odlišeno od konfirmační analýzy. Pokud se zkoumá mnoho metrik, entit nebo konfigurací, analýza by měla deklarovat rodinu porovnání, podle relevance zohlednit vícenásobné testování a zachovat rozhodnutí učiněná před interpretací výsledků. Normalizace není automatickým řešením nekompatibilních konstruktů nebo kontextů pozorování.

### 5.4 Co CMPA přidává nad rámec skóre a běžných rozčleněných výstupů

Tři vykazované podmínky v demonstraci používají **identický balík důkazů**: stejný shluk vytvořený systémem rozpoznávání, hypotézy přiřazení a jejich důkazy, záznamy linií původu zdrojů, anotace vrstev tvrzení, intervaly platnosti, posouzení relevance a výstupy metrik. Režimy se neliší dostupnými fakty. Liší se pouze tím, které části jsou zobrazeny a zda je provedena společná, deklarovaná množina propojení.

| Podmínka vykazování | Dodané skutečnosti | Postup a výstup | Hranice interpretace |
|---|---|---|---|
| **Pouze agregované hodnoty** | Stejný úplný balík důkazů jako u ostatních režimů | Zobrazuje agregované hodnoty SCI, DE a ERQ; typovaná propojení důkazů se nevykreslují | Skalární souhrny nekódují, které záznamy, přiřazení, linie původu zdrojů, tvrzení nebo časové intervaly je vytvořily. |
| **Běžné rozčleněné vykazování** | Stejný úplný balík důkazů včetně všech ID, referencí na důkazy, stavů přiřazení, hran provenience, anotací vrstev a posouzení dotazů | Předkládá úplné dílčí výstupy odděleně; nespouštějí se společná pravidla propojení CMPA | Expert může zkontrolovat stejná fakta a ručně odvodit stejnou diagnózu. Diagnóza však není vytvořena prostřednictvím předem deklarovaného, mechanicky opakovatelného postupu propojování. |
| **Konfigurace propojená pomocí CMPA** | Přesně tentýž úplný balík důkazů; nejsou dodávány žádné další důkazy | Uplatňuje deklarovaná propojení pomocí identifikátorů přiřazení, reprezentací, tvrzení, dotazů, korespondencí a linií původu; vytváří diagnostické záznamy a stopu pravidel a důkazů | Navrhovaným přínosem je opakovatelný, auditovatelný diagnostický záznam a explicitní citlivost na odebrání důkazů, nikoli privilegovaný přístup k jinak nedostupným faktům. |

Hodnota `input_facts_sha256` uváděná reprodukčním skriptem je pro daný scénář ve všech třech režimech totožná. Jde o explicitní kontrolu férovosti. CMPA nedokazuje, že strukturované propojování je přesnější než pečlivá expertní kontrola úplných rozčleněných záznamů. Zda zlepšuje shodu mezi analytiky, časovou náročnost nebo diagnostickou přesnost, zůstává empirickou otázkou. Současné tvrzení je užší: CMPA operacionalizuje znovupoužitelný protokol propojování a rozhodování, jehož vazby a závěry, které z něj nevyplývají, lze kontrolovat a reprodukovat.


### 5.5 Syntetická demonstrace: dvě osoby se stejným jménem, časová změna a duplicitní důkazy

Tato verzovaná syntetická demonstrace testuje protokol, nikoli pouze ilustruje aritmetiku metrik. Všechna jména, identifikátory referentů, zdroje, afiliace, embeddingy, pravděpodobnosti, posouzení a výstupy systému rozpoznávání jsou fiktivní. Pevně dané testovací případy (fixtures), reprodukční skript, úplné očekávané diagnostické záznamy, README a manifest SHA-256 jsou distribuovány společně jako **DIO-MF CMPA Demonstration 1.0.3**. Doprovodný ZIP pracovního balíčku obsahuje úplný reprodukční obsah a manifest SHA-256. Verzionovaný balíček je archivován v [adresáři demonstrace připnutém ke konkrétnímu commitu](https://github.com/dan-beranek/dio-measurement-framework/tree/4ab512f5c9bf933d4a315da0bca0bcf084d6b6c0/demonstrations/cmpa-case-002/v1.0.3/).

**Scénář a sdílené vstupy.** Dvě fiktivní osoby mají stejné jméno „Alex Novak“. V rámci tohoto syntetického testovacího případu se předpokládá, že `REF-A` a `REF-B` označují dvě různé fiktivní osoby; `REF-A` byl afiliován k North Research Institute do 31. 12. 2024 a k South University od 1. 1. 2025. Starý profil osoby A má dvě odvozené kopie. Systém rozpoznávání zařadí všech pět reprezentací do `CLUSTER-17` v obou scénářích. V obou scénářích se používají stejné embeddingy, pravděpodobnosti kandidátů, seřazený seznam reprezentací, definice dotazu, posouzení relevance, obsah tvrzení a intervaly jejich platnosti i hrany linií původu zdrojů. Rozdílná ID referentů v testovacím případu nejsou předkládána jako důkaz skutečné odlišnosti osob: v reálných datech samotná dvě nestejná ID nedokládají, že označují různé osoby.

**Model přiřazení a tvrzení.** Každé tvrzení odkazuje na konkrétní `assignment_hypothesis_id`. Záznam přiřazení poskytuje hypotézu referentu a její stav. Tím se předchází nejednoznačnému propojení `assertion.referent_id = referent.id`, které nedokáže vyjádřit, zda byl štítek referentu potvrzený, kandidátní nebo sporný. `ASG-A-OLD` a `ASG-A-CURRENT` obě odkazují na nezávisle doložený `REF-A`; přiřazení dvou kopií jsou pouze kandidátní, založená na důkazech o odvození. Časová interpretace vyžaduje, aby mapování `ASG-A-OLD` zůstalo nezávisle podloženo i poté, co vyprší platnost tvrzení o afiliaci k North Research Institute: konec platnosti tvrzení neukončuje přiřazení reprezentace k referentu. K datu dotazu lze starou reprezentaci stále přiřadit k `REF-A`, její tvrzení o afiliaci k North Research Institute však již není aktuální, a proto nesplňuje kritérium dotazu na South University. Jakékoli ukončení platnosti přiřazení by vyžadovalo samostatné důkazy o samotném mapování. V pozitivním testovacím případu odkazuje `ASG-B-CURRENT` na `REF-B` prostřednictvím nezávislého důkazu `EV-B-INDEPENDENT-ANCHOR`. V negativním testovacím případu odkazuje pouze na `HYP-B-UNRESOLVED`, má stav `disputed` a nemá nezávislou identifikační oporu. Výstup systému rozpoznávání `EV-RESOLVER-CLUSTER-17` je výslovně označen jako výstup pozorovacího systému a nemůže sloužit jako referenční důkaz při vlastním hodnocení tohoto systému.

**Regresní kontrola času přiřazení a času tvrzení.** Demonstrace 1.0.3 odstraňuje časové údaje `valid_from` a `valid_to` na úrovni přiřazení ze všech čtyř přiřazení A — `ASG-A-OLD`, `ASG-A-COPY-1`, `ASG-A-COPY-2` a `ASG-A-CURRENT` — v pozitivním, negativním i testovacím případu chybějícího mapování. Dostupné důkazy nestanovují nezávislé časové hranice žádného z těchto mapování reprezentace na referent: staré a aktuální přiřazení A se opírají o nezávislý syntetický identifikační kotevní důkaz, zatímco obě přiřazení kopií zůstávají kandidátní a opírají se pouze o odvození podle linie původu zdroje. Intervaly tvrzení zůstávají u samotných tvrzení: obě tvrzení o North Research Institute končí 31. 12. 2024 a obě tvrzení o South University začínají 1. 1. 2025. K deklarovanému datu dotazu 1. 2. 2025 neposkytují `REP-A-OLD` ani její kopie v linii původu aktuální afiliaci k South University; poskytuje ji `REP-A-CURRENT`. Regresní test se spouští nad všemi třemi testovacími případy a kontroluje každý ze čtyř záznamů přiřazení A, jejich ukazatele reprezentací a základ důkazů, historická tvrzení s ukončenou platností a aktuální afiliaci k South University. Hodnoty `recorded_at` v záznamech přiřazení (2025-02-02T10:00:00Z) jsou pozdější než kontext dotazu; jde o retrospektivní metadata posouzení, nikoli o informaci, která by byla prezentována jako dostupná systému vyhledávání dne 1. 2. 2025. Tím zůstávají odděleny identita přiřazení, platnost tvrzení a čas zaznamenání.

Korespondence strukturálních a narativních tvrzení jsou explicitní. Každý pár je navázán na stejnou reprezentaci a hypotézu přiřazení, používá odlišné štítky vrstev a musí mít shodný predikát a interval platnosti. Časové propojení nejprve redukuje každý posouzený pár na jednu kanonickou propozici, čímž brání násobení párů. Například `PAIR-A-CURRENT-STRUCT-NARR` propojuje `ASSERT-A-CURRENT-STRUCT` a `ASSERT-A-CURRENT-NARR`, obě navázaná na `ASG-A-CURRENT`, s vrstvami `structural` a `narrative`, stejným predikátem, hodnotou a intervalem platnosti. `PAIR-A-OLD-STRUCT-NARR` provádí totéž pro starý profil. Pár B zůstává v obou scénářích důkazem na úrovni zdroje, ale interpretace CLC na úrovni identity je v negativním scénáři nevyřešená, protože jeho přiřazení je sporné. Jde o skutečný test korespondence napříč vrstvami; posloupnost afiliace North–South se analyzuje samostatně jako časový vztah a není nesprávně označována jako CLC.

**Aritmetika metrik (v obou scénářích neměnná).** Pět syntetických embeddingů dává průměrnou párovou kosinovou podobnost **SCI = 0,78**. Po sloučení dvou odvozených kopií do jednoho reprezentanta linie původu zdroje vychází **SCI = 0,6667** pro starou A, aktuální A a aktuální B. Při vyloučení kandidáta B a porovnání pouze staré a aktuální A vychází **SCI = 0,8**. Rozdělení kandidátů dotazu podle hypotéz přiřazení je `ASG-B-CURRENT = 0.95` a `ASG-A-CURRENT = 0.05`, což dává normalizovanou hodnotu **DE = 0,2864**. V negativním důkazním stavu zůstává B kandidátní hypotézou s vysokou pravděpodobností, ale jeho přiřazení k referentu je sporné; pravděpodobnost není důkazem, že B je potvrzenou, odlišnou osobou. Dotaz ERQ je přesně definován takto: *vyhledej reprezentaci, která dokládá aktuální afiliaci k South University k 1. 2. 2025*. ERQ řadí **reprezentace**, nikoli štítky referentů: `REP-B-CURRENT` je na 1. místě a `REP-A-CURRENT` na 2. místě. Posouzení relevance vychází z toho, zda reprezentace splňuje kritérium aktuální afiliace k South University, nikoli z toho, zda bylo nezávisle prokázáno, že B je jiná osoba. Platí tedy `Hit@1 = 0`, `Hit@2 = 1` a **MRR = 0,5** pro předem deklarovanou, úplně posouzenou množinu jednoho dotazu v obou scénářích. Stará reprezentace A není považována za relevantní pro tento dotaz na *aktuální afiliaci* pouze proto, že má správný referent.

**Diagnostické propojení napříč metrikami mezi rozdělením kandidátů DE a relevancí ERQ.** Příklad nyní demonstruje diagnózu, která závisí na propojení výstupů dvou metrik. DE označuje `ASG-B-CURRENT` jako kandidáta preferovaného systémem (`p = 0.95`; normalizovaná entropie `0.2864`). Záznam přiřazení tuto hypotézu explicitně mapuje na `REP-B-CURRENT`; ERQ řadí tuto reprezentaci na první místo, ale posuzuje ji jako nerelevantní pro deklarovaný dotaz (`rank = 1`, relevance `0`). Kandidát s nižší pravděpodobností `ASG-A-CURRENT` (`p = 0.05`) se mapuje na `REP-A-CURRENT`, kterou ERQ řadí na druhé místo a posuzuje jako relevantní (`rank = 2`, relevance `1`). Pořadí si neodporují: kandidát s nejvyšší pravděpodobností odpovídá reprezentaci na prvním místě, takže nejde o diagnózu nesouladu pořadí. Nesoulad je mezi kandidátem preferovaným systémem a nezávisle posouzenou relevancí jeho výsledku pro daný dotaz. Pravidlo se proto nazývá `CMPA-RULE-06-TOP-CANDIDATE-RELEVANCE-MISMATCH` a vydává `CMPA-DIAG-DE-ERQ-TOP-CANDIDATE-RELEVANCE-MISMATCH = supported`. Jeho typované propojení je `candidate_probability_distribution.assignment_hypothesis_id → assignment_hypothesis.representation_id → representation.assignment_hypothesis_id → ERQ.ranked_result_representation_id`; jako propojovací klíč se nepoužívá pouze `query_id`. Pravidlo vyhodnocuje jediného kandidáta s nejvyšší pravděpodobností, jeho explicitní mapování kandidáta na reprezentaci, přítomnost reprezentace v seznamu výsledků ERQ a její posouzenou relevanci. Pořadí pravděpodobností určuje kandidáta preferovaného systémem; entropie DE (`0.2864`) pouze popisuje tvar rozdělení a neurčuje diagnózu relevance. Výstup zachovává hodnoty rozdělení a pořadí reprezentace v ERQ jako kontext. Netvrdí, že DE způsobuje ERQ, že jsou pravděpodobnosti kalibrovány ani že dominantní kandidát představuje nesprávnou identitu v reálném světě. V negativním důkazním stavu zůstává tentýž nesoulad relevance nejvyššího kandidáta podpořen, zatímco přiřazení identity B je výslovně označeno jako `disputed`.

**Pozitivní případ: odlišný referent je nezávisle doložen.** Testovací případ obsahuje nezávislé důkazy pro obě přiřazení: `EV-A-INDEPENDENT-ANCHOR` podporuje A, zatímco `EV-B-INDEPENDENT-ANCHOR` je syntetický trvalý identifikátor, který nezávisle dokládá, že B je odlišný od A. Rozlišení je tedy podpořeno důkazy v testovacím případu, nikoli pouze nestejnými ID referentů. Spustitelné pravidlo kontroluje, zda dvě nebo více potvrzených hypotéz přiřazení ve shluku vytvořeném systémem rozpoznávání odkazují na různé hypotézy referentů a každá je podpořena důkazem výslovně označeným jako `independent_of_resolver`. Vydá diagnostiku `referent_merge` se stavem `supported`. Zároveň detekuje linii původu zdroje, legitimní změnu afiliace A a korespondence napříč vrstvami pro A a B.

**Negativní důkazní stav: tvrzení o odlišných referentech zůstává nevyřešené.** Negativní testovací případ je druhým, plně specifikovaným a vnitřně konzistentním důkazním stavem — nejde o tvrzení, že skript mechanicky odvodí posouzení pouhým odstraněním jednoho důkazu. Oproti pozitivnímu testovacímu případu vynechává `EV-B-INDEPENDENT-ANCHOR` a výslovně zaznamenává odpovídající důsledky pro posouzení: `ASG-B-CURRENT` se mění ze stavu `confirmed` / `REF-B` / podloženo kotevním důkazem na `disputed` / `HYP-B-UNRESOLVED` / bez kotevního důkazu; tvrzení navázaná na toto přiřazení používají nevyřešenou hypotézu. Reprodukční skript ověřuje, že jde o deklarované rozdíly a že zbývající obsah tvrzení, pozorování, vstupy metrik, hrany linií původu zdrojů, časové intervaly a shluk vytvořený systémem rozpoznávání zůstávají stejné. Stejné propojovací pravidlo vydá `referent_merge = unresolved`, nikoli `supported`. Linie původu zdroje zůstává `detected`; časová změna A zůstává `supported`; pár B napříč vrstvami je na úrovni identity nevyřešený. Kontrast je tedy porovnáním dvou konzistentních důkazních stavů, nikoli kauzální ablací jediné proměnné.

**Reprodukované diagnostické záznamy.** Skript vytváří párovou matici SCI, rozdělení pravděpodobností hypotéz přiřazení a strukturované diagnostické záznamy s identifikátorem pravidla, stavem, propojenými identifikátory pozorování, referencemi na důkazy a hranicí závěrů, které z nich nevyplývají. Následující tabulka shrnuje všechny tři případy; úplné záznamy a všechny identifikátory důkazů jsou v JSON s očekávaným výstupem:

| Diagnostika | Pozitivní testovací případ | Negativní testovací případ | Testovací případ chybějícího mapování | Příklady referencí na důkazy |
|---|---|---|---|---|
| Sloučení referentů systémem rozpoznávání | `supported` | `unresolved` | `supported` | `EV-RESOLVER-CLUSTER-17`, `EV-A-INDEPENDENT-ANCHOR` a pouze v pozitivním případě `EV-B-INDEPENDENT-ANCHOR` |
| Linie původu starého profilu | `detected` | `detected` | `detected` | `EV-COPY-1-DERIVATION`, `EV-COPY-2-DERIVATION` |
| Časová změna afiliace A | `supported` | `supported` | `supported` | `EV-A-OLD-STRUCT`, `EV-A-CURRENT-STRUCT`, `EV-A-INDEPENDENT-ANCHOR` |
| Strukturální/narativní pár CLC pro A | `consistent` | `consistent` | `consistent` | `EV-PAIR-A-CURRENT`, `EV-A-CURRENT-STRUCT`, `EV-A-CURRENT-NARR` |
| Strukturální/narativní pár CLC pro B | `consistent` | `unresolved` | `consistent` | `EV-PAIR-B-CURRENT`, `EV-B-CURRENT-STRUCT`, `EV-B-CURRENT-NARR`; přiřazení identity je sporné pouze v negativním důkazním stavu |
| Výsledek dotazu ERQ specifický pro dotaz | `rank_miss_at_1` | `rank_miss_at_1` | `rank_miss_at_1` | `EV-QUERY-SPEC`, `EV-QUERY-JUDGEMENTS`, `EV-A-CURRENT-STRUCT`, `EV-B-CURRENT-STRUCT` |
| **Nesoulad relevance nejvyššího kandidáta DE–ERQ** | `supported` | `supported` | `unresolved` | `EV-DE-CANDIDATE-DISTRIBUTION`, `EV-QUERY-JUDGEMENTS`, `EV-A-CURRENT-STRUCT`, `EV-B-CURRENT-STRUCT` |

Třetí **regresní případ chybějícího mapování** zachovává stejné pravděpodobnosti DE, normalizovanou entropii, ID seřazených reprezentací ERQ, posouzení relevance, skóre metrik a výsledek ERQ specifický pro dotaz, ale odstraňuje pouze `ASG-B-CURRENT.representation_id`. Záměrně zachovává opačný ukazatel `REP-B-CURRENT.assignment_hypothesis_id`. Pravidlo neodvozuje mapování kandidáta na reprezentaci z tohoto opačného ukazatele: diagnóza relevance nejvyššího kandidáta musí vrátit stav `unresolved` s důvodem `top_candidate_has_no_declared_candidate_to_representation_mapping`. Tím se izoluje požadovaná dopředná hrana mapování při zachování skóre a pořadí.

Test dvojice důkazních stavů ověřuje, že výstupy metrik (včetně úplné párové matice SCI a pravděpodobností kandidátů), seřazené výsledky reprezentací, výsledek ERQ specifický pro dotaz, nesoulad relevance nejvyššího kandidáta DE–ERQ a členství ve shluku systému rozpoznávání zůstávají přesně stejné, zatímco diagnóza sloučení referentů se liší (`supported` oproti `unresolved`). U dvojice pozitivního a negativního případu skript kontroluje deklarovaný rozdíl důkazních stavů; nepředstírá, že změna posouzení je vypočtena pouze z odstranění kotevního důkazu. U třetího případu kontroluje, že chybí pouze mapovací hrana na straně kandidáta, zatímco výstupy metrik a seřazené výsledky zůstávají nezměněny. Ověřuje očekávané hodnoty SCI, DE, Hit@k a MRR a kontroluje propojení DE s reprezentací, posouzení relevance a podmínky pravidla napříč metrikami. Zásadní je, že výchozí spuštění porovnává **úplná uspořádaná pole diagnostických záznamů** pro všechny tři scénáře s dodaným JSON obsahujícím očekávaný výstup, a to pole po poli — včetně každého `evidence_refs`, propojeného identifikátoru, ID pravidla a tvrzení o tom, co z pozorování nevyplývá. Změněná nebo chybějící reference na důkaz způsobí selhání testu, i když stav a skóre metrik zůstanou stejné. Reprodukce se spouští z adresáře balíčku přesně takto:

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.3.py
```

Vyžadována je pouze standardní knihovna Pythonu.

**Porovnání tří podmínek vykazování.** Každý režim dostává stejnou hodnotu `input_facts_sha256`, kterou ověřuje skript. Vykazování pouze agregovaných hodnot ukazuje hodnoty, nikoli vztahy mezi důkazy. Běžné rozčleněné vykazování dostává všechna stejná podrobná fakta — včetně hypotéz přiřazení, jejich důkazů, linie původu zdrojů, intervalů platnosti, anotací vrstev a posouzení dotazů — a expert může ručně odvodit stejný závěr. CMPA provádí deklarovaná propojení a vrací strukturovanou diagnózu s `evidence_refs`, ID pravidel, nevyřešenými stavy a výslovným uvedením toho, co z pozorování nevyplývá. Příklad tedy demonstruje procedurální opakovatelnost a zdrženlivost při nedostatku důkazů, nikoli převahu CMPA nad expertem, který čte úplné dílčí výstupy.

**Interpretace DIO/ODI založená na výsledku.** Ani jeden testovací případ automaticky nepřiřazuje kanonický režim selhání DIO/ODI. Pokud následný systém v pozitivním případě rekonstruuje dva nezávisle doložené referenty jako jednu pracovní identitu, může výsledný stav kvalifikovat jako **Merge Failure**. Pokud je na dotaz zamýšlený pro A odpovězeno pomocí B, může jít o **Entity Substitution**. Samotné minutí výsledku vyhledávání není **Entity Omission**; mapování DIO/ODI vyžaduje dostatečné podklady v rámci domény pozorování a selhání při vytvoření relevantní rekonstrukce. Samotný rozdíl mezi starou a novou afiliací není **Temporal Discontinuity**; tento koncept je relevantní pouze tehdy, pokud výsledná rekonstrukce nezachová kontinuitu při legitimní transformaci. V negativním testovacím případu samotný shluk systému rozpoznávání nestačí k potvrzení Merge Failure, protože nezávislý důkaz odlišující B byl odstraněn.

Tři JSON testovací případy (pozitivní, negativní a regresní s chybějícím mapováním), reprodukční skript, referenční očekávaný diagnostický výstup, README a manifest SHA-256 jsou distribuovány jako demonstrační balíček CMPA verze `1.0.3`. Testovací případy jsou syntetické a neposkytují empirickou validaci metrik, převahy CMPA, kalibrace pravděpodobností, žádné univerzální hranice koncentrace DE ani shody mezi analytiky.

## 6. Výzkumná a optimalizační orientace

DIO-MF podporuje dvě orientace, které sdílejí stejnou architekturu pozorování, kladou si však odlišné otázky.

### 6.1 Výzkumná orientace

Výzkum zkoumá, které identitotvorné prvky, vztahy a konfigurace se vyskytují, jak jsou rozloženy, které vzorce se opakují a které složky se v rámci deklarovaného rozsahu pozorování jeví jako strukturálně nebo sémanticky důležité. Cílem je popsat a vysvětlit pozorované konfigurace včetně odchylek a nejistoty.

Zjištění, že se určitý prvek opakuje v několika reprezentacích, není automaticky důkazem, že je tento prvek přesný nebo kauzálně důležitý. Označení „nosný“ (load-bearing) by mělo být považováno za výzkumnou hypotézu, dokud není podpořeno vhodným designem, porovnáním nebo intervenční studií.

### 6.2 Optimalizační orientace

Optimalizace využívá pozorované mezery, nedostatečně zastoupené prvky nebo opakující se konflikty k formulaci hypotéz o možných doplněních či intervencích. Pozorovaná mezera sama o sobě nedokazuje nedostatek a hodnota metriky nepředepisuje konkrétní krok. Relevance navrhované změny závisí na typu entity, publiku, zamýšleném systému, ekosystému zdrojů a cíli.

Obhajitelný optimalizační cyklus proto vypadá takto:

1. zdokumentovat výchozí reprezentace, konfigurace metrik a provenienci;
2. formulovat explicitní hypotézu intervence na základě pozorovaného vzorce nebo mezery;
3. zdokumentovat navrhovanou intervenci a očekávanou změnu;
4. shromáždit následné pozorování podle dostatečně srovnatelného protokolu;
5. posoudit, zda očekávaná změna nastala, a zvážit alternativní vysvětlení.

Tento cyklus nedokládá kauzalitu pouze proto, že se hodnota po intervenci změnila. Bez vhodného srovnávacího designu zůstává výsledkem pozorovaný rozdíl před intervencí a po ní. Diagnostické pozorování samo o sobě rovněž neopravňuje k trvalému sloučení entit, změně přiřazení identifikátoru, přepsání záznamu ani jiné nevratné změně. Takové kroky vyžadují samostatně definovaný důkazní práh, oprávnění a proces kontroly.


## 7. Provenience, reprodukovatelnost a časová analýza

Pozorování je interpretovatelné pouze tehdy, pokud lze rekonstruovat jeho kontext. DIO-MF proto považuje provenienci za součást konfigurace metriky, nikoli za volitelná administrativní metadata.

Pozorování metriky by mělo podle potřeby uchovávat:

- identifikátory entity a reprezentace;
- identifikátory zdrojů, URL zdrojů, časová razítka zachycení a podmínky přístupu;
- období pozorování a pravidla výběru zdrojů;
- reference na původní a normalizovaný obsah;
- postupy extrakce, deduplikace a transformace;
- identifikátory a verze metrik a metod;
- verze modelů, tokenizátorů, embeddingů, indexů a softwaru;
- hodnoty parametrů, prahové hodnoty, váhy a volby agregace;
- mezivýstupy, vyloučení, stavy chybějících údajů a výjimky;
- konečnou hodnotu metriky a data, z nichž byla odvozena.

To odpovídá širšímu důrazu na dohledatelnost, přístupnost, interoperabilitu a opětovnou použitelnost výzkumných dat, včetně potřeby podrobných metadat a provenience (Wilkinson et al., 2016). V DIO-MF má tento přístup praktický i archivní účel: umožňuje analytikovi odlišit změnu reprezentace entity od změny postupu pozorování.

Longitudinální porovnávání je na takové změny obzvlášť citlivé. Změna modelu embeddingů, vyhledávacího indexu, postupu generování kandidátů, API platformy, pokrytí zdrojů nebo snímku grafu může změnit výstupy, i když se samotné reprezentace entity nezměnily. Longitudinální studie by proto měla zaznamenávat metodologické změny a pokud možno zachovat překryvný nebo přemosťovací postup, který umožní posoudit jejich vliv.

## 8. Validační a evaluační agenda

Současný katalog DIO-MF je souborem specifikací v různých fázích vývoje. Vzorec ani úspěšná softwarová implementace samy o sobě nedokládají, že metrika měří zamýšlený konstrukt. Validita měření se týká interpretací a použití výsledků, nikoli pouze mechanické správnosti výpočtu. Práce s jednotnou a argumentačně založenou teorií validity poskytují užitečný základ pro strukturování takových zdůvodnění (Messick, 1995; Kane, 2001).

Validace proto musí být specifická pro jednotlivé metriky a jejich rozsah. Obecné tvrzení o validaci „DIO-MF“ by bylo příliš široké, pokud by nebyly jasně vymezeny konstrukty, zamýšlené inference, typy entit, populace, zdroje a podmínky použití.

Budoucí validační program by měl zahrnovat přinejmenším následující oblasti:

**Specifikace konstruktu.** Definovat jev, který má každá metrika pozorovat, jednotku analýzy a vztah mezi konstruktem a jeho operacionalizovanými indikátory. Zaznamenat alternativní vysvětlení a podmínky, za nichž může indikátor selhat.

**Operacionalizace.** Stanovit vstupy, vzorkování, anotaci, transformace, parametry, pravidla pro chybějící údaje, agregaci a uchovávání výstupů. Pokud zůstává možných více vzorců nebo přístupů, výslovně je porovnat namísto tichého výběru jednoho z nich.

**Reliabilita a robustnost.** Testovat opakovatelnost při opakovaných pozorováních, případně mezi anotátory, při kontrolovaných perturbacích vstupů a rozumných změnách parametrů. Identifikovat citlivost na jazyk, typ zdroje, délku dokumentu, hranice grafu, proces generování kandidátů a verzi modelu.

**Důkazy validity.** Vytvořit argument, že uchovávané výstupy podporují zamýšlenou interpretaci. Podle konkrétní metriky to může zahrnovat obsahové a strukturální důkazy, konvergentní a diskriminační vztahy, srovnání s kritérii, zobecnitelnost napříč deklarovanými kontexty a zvážení důsledků spojených s použitím výsledku.

**Benchmarking.** Používat referenční datové soubory nebo posouzení ověřená experty, pokud je to vhodné. ERQ vyžaduje explicitní posouzení relevance nebo referenční pravdu; CLC vyžaduje protokol korespondence tvrzení a anotace konfliktů; DE vyžaduje deklarovaný postup generování kandidátů a kalibrace pravděpodobností. Výběr benchmarku musí být zdůvodněn zamýšleným rozsahem.

**Evaluace napříč metrikami.** Zjišťovat, zda jsou vztahy mezi metrikami stabilní, interpretovatelné a zda nejde pouze o artefakty sdílených vstupů nebo postupů. Rozlišovat explorativní zjištění od předem specifikovaných hypotéz a uvádět i negativní nebo nekonzistentní výsledky.

**Evaluace použití.** Testovat, zda optimalizační hypotézy odvozené z pozorování vedou v rámci vhodného výzkumného designu k očekávaným výsledkům. Účinnost intervence nelze odvozovat pouze z pohybu hodnot metrik.

V tomto článku nejsou uváděny žádné výsledky takové validace. Nejsou tvrzeny žádné výsledky benchmarků, velikost vzorku, prediktivní přesnost, kauzální účinek ani účinnost intervence.

Před nasazením dotčených metrik je rovněž nutné stanovit explicitní provozní pravidla pro několik okrajových případů:

- **SCI:** při méně než dvou způsobilých reprezentacích není párový průměr definován a měl by být uveden jako nedostupný s explicitním důvodem, nikoli jako nula. Kosinová podobnost není definována pro nulový vektor. Takové páry musí zůstat zachovány jako neplatné nebo chybějící; každý agregát platných párů musí uvádět svůj jmenovatel a pokrytí. Matice kosinové podobnosti je symetrická, proto je třeba odstranit každý popis asymetrických párových vzorců nebo jej nahradit odkazem na nestejnorodé párové vztahy, odlehlé hodnoty a podskupiny. Opakované nebo odvozené kopie by měly vést k deklarované analýze citlivosti na linii původu.
- **DE:** rozlišovat prázdnou množinu kandidátů, jediného kandidáta (surová entropie je nula; normalizovaná entropie není definována), množinu kandidátů, v níž chybí nezávisle známý správný referent, a úlohu, pro kterou žádný odpovídající referent neexistuje. Nízká hodnota entropie nad nesprávnou nebo neúplnou množinou kandidátů není úspěšným rozlišením entity.
- **ERQ:** rozlišovat prázdný seřazený seznam, posouzený dotaz, pro který nebyl nalezen žádný relevantní výsledek, neposouzený výsledek a úlohu bez odpovídajícího referentu. Předem deklarovat množinu dotazů a jmenovatel MRR; posouzený dotaz bez relevantního zásahu může přispět recipročním pořadím nula, zatímco neposouzené dotazy a úlohy bez entity se vykazují odděleně.
- **PPR:** popisovat výsledek jako stacionární skórovací hmotu podmíněnou deklarovaným rozdělením restartu, snímkem grafu, pravidly přechodů a parametry. Pokud je cílový uzel zároveň součástí množiny počátečních uzlů, člen restartu přispívá hmotou přímo; skóre proto není samo o sobě důkazem podpory získané pouze průchodem grafem.
- **CLC:** před výpočtem jakéhokoli agregátu zachovat mapu korespondence tvrzení, intervaly platnosti, linii původu zdrojů a nevyřešené páry. Zveřejnit čitatele, jmenovatele, počet způsobilých párů a počet vyloučených či nevyřešených případů. Změna jmenovatele nesmí tiše zlepšit skóre tím, že odstraní obtížné páry.

## 9. Omezení a rizika

DIO-MF zůstává metodologickým návrhem. Jeho současná omezení jsou podstatná:

1. **Nerovnoměrná zralost.** Dvanáct specifikací nemá jednotnou úroveň operacionalizace. Některé jsou kandidátní, několik vyžaduje další operacionalizaci a ABI je experimentální.
2. **Výběr zdrojů.** Výsledky závisí na tom, které reprezentace jsou dostupné a zahrnuté. Neúplné nebo nerovnoměrné pokrytí zdrojů může vytvářet zavádějící dojem absence nebo konzistence.
3. **Závislost na modelech a metodách.** Výstupy embeddingů, vyhledávání, rozlišování entit a grafů závisejí na použitých modelech, indexech, parametrech a postupech.
4. **Nejednoznačnost konstruktů.** Pojmy jako koherence, autorita, dosažitelnost a konzistence mohou svádět k silnějším interpretacím, než jaké odůvodňují současné operační definice.
5. **Ztráta při agregaci.** Skalární souhrny mohou skrývat odlehlé hodnoty, protichůdná tvrzení, nerovnoměrná rozložení nebo chování specifické pro určité kategorie. Podkladová konfigurace musí zůstat dostupná.
6. **Závislost mezi metrikami.** Sdílená data a výpočetní metody mohou vytvářet zdánlivé asociace. Vícemetriková analýza automaticky neposkytuje nezávislé důkazy.
7. **Srovnatelnost.** Porovnávání napříč entitami, jazyky, platformami a časovými obdobími vyžaduje explicitní podmínky kompatibility.
8. **Důsledky použití.** Metrika reprezentace by neměla být používána jako zástupný ukazatel hodnoty, legitimity, důvěryhodnosti nebo způsobilosti osoby pro rozhodnutí se závažnými důsledky bez samostatného a obhajitelného zdůvodnění validity a správy.

Katalog by neměl být interpretován jako univerzální kontrolní seznam. Chybějící prvek nemusí být nutně nedostatkem; rozmanité sousedství nemusí být lepší než koncentrované; sémanticky konzistentní množina reprezentací může být stále fakticky nesprávná; a uzel s centrální pozicí v grafu nemusí být autoritativní v žádném normativním smyslu.

## 10. Postavení v rámci výzkumného rámce DIO/ODI

DIO-MF představuje měřicí a analyticko-metodologickou větev širšího výzkumného korpusu Digital Identity Optimization (DIO) a Ontology of Digital Identity (ODI). Využívá Referenční model jako konceptuální a sémantický základ, nenahrazuje jej však ani širší rámec DIO/ODI.

Toto rozlišení je důležité. DIO se zabývá optimalizací způsobu, jakým jsou digitální entity reprezentovány, rozpoznávány, propojovány a interpretovány napříč informačními systémy. ODI poskytuje související teoretickou, výzkumnou a znalostně-infrastrukturní vrstvu. DIO-MF specifikuje, jak lze pozorovat a analyzovat vybrané vlastnosti reprezentací digitální identity. Jde tedy o podpůrnou metodologii, nikoli o synonymum DIO nebo ODI.

[Referenční slovník DIO/ODI](https://vocab.danielberanek.cz/dio-odi/) a jeho odvozené [mapování DIO Reconstruction Failure Modes × RAG Pipeline](https://vocab.danielberanek.cz/mappings/rag-pipeline/) přidávají diagnostické rozlišení orientované na výsledek. Technický příznak v určité fázi pipeline není automaticky režimem selhání. Klasifikace závisí na výsledné rekonstrukci. Aplikační mapování RAG výslovně uvádí, že režim selhání DIO je definován výslednou rekonstrukcí, nikoli technickou fází, v níž došlo k předcházející chybě. Následující tabulka je **odvozeným analytickým propojením pro tento článek**, nikoli rozšířením nebo změnou kanonického slovníku.

| Pozorování DIO-MF | Možná hypotéza DIO/ODI | Potřebné dodatečné důkazy | Co z pozorování samotného nevyplývá |
|---|---|---|---|
| ERQ nevrátí žádný relevantní výsledek při deklarovaném limitu | Prověřit selhání vyhledávání; Entity Omission pouze tehdy, pokud byly k dispozici dostatečné podklady, ale relevantní rekonstrukce nebyla vytvořena | Rozsah dotazu, posouzená množina relevance, dostupné důkazy, logy vyhledávání a výsledná rekonstrukce | Samotné minutí relevantního výsledku není Entity Omission |
| ERQ vrátí pro zamýšlený referent jinou osobu se stejným jménem | Entity Substitution, pokud výsledná rekonstrukce zamění jeden referent za jiný | Nezávislé důkazy o referentech a skutečná výsledná rekonstrukce | Nesprávné pořadí kandidáta samo o sobě nedokládá výsledek selhání DIO |
| Dva odlišné referenty jsou sloučeny do jedné rekonstruované identity | Merge Failure | Důkazy, že oba referenty byly odlišné a byly rekonstruovány jako jedna referenční identita | Společný štítek shluku ani vysoká podobnost samy o sobě nestačí |
| Nízká SCI mezi reprezentacemi | Prověřit možný rozchod reprezentací; Semantic Fragmentation pouze tehdy, pokud zůstává zachována jednota referentu, ale výsledná rekonstrukce ztrácí sémantickou koherenci potřebnou k zachování identity | Nezávislá přiřazení referentů, párové důkazy, linie původu zdrojů a rekonstrukce na úrovni výstupu | Nízká SCI sama o sobě není Semantic Fragmentation |
| Odlišná tvrzení o afiliaci s nepřekrývajícími se dobami platnosti | Prověřit legitimní transformaci; Temporal Discontinuity pouze tehdy, pokud se při této transformaci nezachová kontinuita identity | Intervaly platnosti, časy pozorování, přiřazení referentů a výsledná rekonstrukce | Změna v čase sama o sobě není diskontinuitou ani rozporem |
| Starší reprezentace převládne v aktuální odpovědi | Temporal Misalignment, pokud je referent správný, ale rekonstruovaný stav časově neodpovídá kontextu | Aktuální kontext úlohy, platnost zdrojů, pořadí výsledků vyhledávání a výsledná odpověď | Samotná přítomnost starého zdroje není Temporal Misalignment |
| Několik záznamů sdílí jednu linii původu zdroje a dominuje důkazům | Prověřit závislost na zdrojích; Reconstruction Capture může být relevantní jako samostatná perspektiva zaměřená na výsledek, pokud malá podmnožina nepřiměřeně dominuje výsledné rekonstrukci | Důkazy o linii původu zdrojů, příspěvek do výsledného kontextu a výsledná rekonstrukce | Více URL nebo duplicitní záznamy samy o sobě nedokládají režim selhání ani Reconstruction Capture |

Referenční slovník poskytuje stabilní identifikátory konceptů a definice; aplikační mapování promítají tyto koncepty do technických domén, aniž by měnila jejich kanonické definice nebo hierarchii. Metriky DIO-MF mohou poskytovat pozorování, která podnítí další zkoumání možného režimu selhání, výstup metriky však tento režim nepřiřazuje automaticky. Klasifikace zůstává interpretací výsledné rekonstrukce podloženou samostatnými důkazy.

Tato hranice platí také pro optimalizaci. Pozorování mohou odůvodnit šetření nebo reverzibilní test hypotézy; sama o sobě však neopravňují k trvalému sloučení, změně přiřazení nebo přepsání záznamů identity. Širší práce DIO/ODI na hranici závazného zápisu (commit boundary) řeší samostatnou otázku autorizace a neměla by být zaměňována s postupem měření popsaným v tomto článku.

Současný Referenční model poskytuje slovník a konceptuální vztahy, na jejichž základě může metodologie sjednocovat své pojmy a strojově čitelné záznamy. Metodologický článek naopak výslovně popisuje logiku pozorování a požadavky na validaci specifikací metrik. Jde o komplementární artefakty s odlišnými rolemi.

## 11. Závěr

DIO-MF navrhuje způsob, jak zkoumat reprezentace digitální identity, aniž by byly redukovány na jediné skóre. Jeho ústředním metodologickým krokem je považovat konfigurace stojící za hodnotami metrik za primární předmět pozorování a vztahy mezi těmito konfiguracemi za samostatný předmět výzkumu.

Počáteční architektura kombinuje tři vrstvy reprezentace, katalog dvanácti specifikací metrik s různou úrovní zralosti, rozlišení metrik a výpočetních metod, analýzu vzorců napříč metrikami (CMPA), explicitní výzkumnou a optimalizační orientaci a model pozorování zohledňující provenienci. Její praktická hodnota bude záviset na tom, zda lze tyto specifikace operacionalizovat, validovat a reprodukovatelně aplikovat ve vymezených rozsazích.

Tento článek netvrdí, že je katalog úplný, že jeho metriky jsou empiricky validované nebo že vyšší hodnota je univerzálně žádoucí. Vymezuje výzkumný program a strukturovanou metodologii pro zkoumání konfigurací metrik a vztahů mezi nimi při pozorování reprezentací digitální identity. Další etapou není vytvoření obsáhlejšího skóre, nýbrž stanovení provozních protokolů pro jednotlivé metriky a získání důkazů pro interpretace, které má každá metrika podporovat.

---

## Literatura

Brin, S., & Page, L. (1998). The anatomy of a large-scale hypertextual Web search engine. *Computer Networks and ISDN Systems, 30*(1–7), 107–117. https://doi.org/10.1016/S0169-7552(98)00110-X

Kane, M. T. (2001). Current concerns in validity theory. *Journal of Educational Measurement, 38*(4), 319–342. https://doi.org/10.1111/j.1745-3984.2001.tb01130.x

Köpcke, H., Thor, A., & Rahm, E. (2010). Evaluation of entity resolution approaches on real-world match problems. *Proceedings of the VLDB Endowment, 3*(1–2), 484–493. https://doi.org/10.14778/1920841.1920904

Messick, S. (1995). Validity of psychological assessment: Validation of inferences from persons' responses and performances as scientific inquiry into score meaning. *American Psychologist, 50*(9), 741–749. https://doi.org/10.1037/0003-066X.50.9.741

Page, L., Brin, S., Motwani, R., & Winograd, T. (1999). *The PageRank citation ranking: Bringing order to the Web*. Stanford InfoLab Technical Report. https://ilpubs.stanford.edu:8090/422/

Shannon, C. E. (1948). A mathematical theory of communication. *The Bell System Technical Journal, 27*(3), 379–423. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x

Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J. J., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data, 3*, 160018. https://doi.org/10.1038/sdata.2016.18

Zhelezniak, V., Savkov, A., Shen, A., & Hammerla, N. (2019). Correlation coefficients and semantic textual similarity. In *Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies* (pp. 951–962). Association for Computational Linguistics. https://doi.org/10.18653/v1/N19-1100

Beránek, D. (2026). *DIO/ODI Reference Model* (Version 0.9.0). Zenodo. https://doi.org/10.5281/zenodo.24085589

---

## Příloha A. Kanonické zápisy rovnic metrik

Tabulka reprodukuje dvanáct kanonických identifikátorů a názvů metrik a jejich prosté textové popisy zajišťované strojově čitelnými specifikacemi. Každá níže zobrazená rovnice reprodukuje beze změny odpovídající hodnotu `equation.latex`. Zobrazené rovnice jsou umístěny mimo tabulku, aby matematické svislé čáry v LCD a ERQ nebylo možné interpretovat jako oddělovače sloupců Markdownu. Položka `null` znamená, že kanonická specifikace pro danou metriku nedefinuje obecně použitelnou rovnici. Přítomnost kandidátní rovnice neznamená operacionalizaci ani empirickou validaci.

| ID | Kanonický název metriky | Český název | Kanonický textový popis – české znění |
|---|---|---|---|
| SCI | Semantic Coherence Index | Index sémantické soudržnosti | Průměrná párová kosinová podobnost mezi embeddingy n reprezentací. |
| DE | Disambiguation Entropy | Entropie rozlišování entit | Shannonova entropie rozdělení kandidátů, případně normalizovaná pomocí log2(k), pokud k > 1. |
| GAS | Graph Authority Score | Skóre grafové pozice | V této verzi není pro GAS stanovena jediná provozní formule. |
| IC | Invariance Coefficient | Koeficient invariance | Možná ohraničená transformace explicitně definovaného agregátu vzdáleností výstupů; D_out není provozně definováno. |
| LCD | Local Cluster Density | Hustota lokálního shluku | Průměrná párová vzdálenost uvnitř shluku a hustota neorientovaného jednoduchého grafu, vykazované odděleně. |
| PPR | Personalized PageRank Reachability | Dosažitelnost pomocí personalizovaného PageRanku | Stacionární rozdělení personalizovaného PageRanku s rozdělením restartu v a tlumicím parametrem alpha. |
| NMC | Neighborhood Message Coherence | Soudržnost zpráv v sousedství | Kosinová podobnost mezi kanonickým embeddingem entity a deklarovanou agregací vážených embeddingů sousedství. |
| ERQ | Entity Retrieval Quality | Kvalita vyhledávání entit | Hit@k a střední reciproční pořadí (MRR) nad deklarovanou množinou dotazů. |
| CLC | Cross-Layer Consistency | Konzistence napříč vrstvami | Kandidátní vážený agregát odpovídajících párů tvrzení; pravidla korespondence a konzistence je ještě nutné specifikovat. |
| ABI | Attention Binding Indicator | Indikátor vazby pozornosti | V této verzi není definována obecně použitelná provozní rovnice pro ABI. |
| NME | Neighborhood Message Entropy | Entropie zpráv v sousedství | Shannonova entropie nad deklarovaným rozdělením kategorií sousedů nebo vztahů. |
| LCov | Layer Coverage | Pokrytí vrstev | Vážené pokrytí deklarované referenční množiny v rozsahu konkrétního výzkumného designu. |

### Kanonické rovnice

**SCI:**

\[
SCI=\frac{2}{n(n-1)}\sum_{i<j}\operatorname{cosim}(z_i,z_j)
\]

**DE:**

\[
H(X)=-\sum_{i=1}^{k}p(x_i)\log_2p(x_i),\quad DE_{\mathrm{norm}}=\frac{H(X)}{\log_2 k}
\]

**GAS:** `null` — V této verzi není pro GAS stanovena jediná provozní formule.

**IC:**

\[
IC=\frac{1}{1+D_{\mathrm{out}}}
\]

**LCD:**

\[
D_{\mathrm{geo}}(C)=\frac{2}{m(m-1)}\sum_{i<j}d(z_i,z_j),\quad \rho(C)=\frac{2|E_C|}{m(m-1)}
\]

**PPR:**

\[
r=\alpha P^{\mathsf T}r+(1-\alpha)v
\]

**NMC:**

\[
NMC=\operatorname{cosim}\left(z_e,\operatorname{Agg}\{w_jz_j:j\in N(e)\}\right)
\]

**ERQ:**

\[
\operatorname{Hit@k}(q)=\mathbb{1}[\operatorname{rank}_q\leq k],\quad \operatorname{MRR}=\frac{1}{|Q|}\sum_{q\in Q}\frac{1}{\operatorname{rank}_q}
\]

**CLC:**

\[
CLC=\frac{\sum_{(i,j)\in A}w_{ij}I(c_{ij})}{\sum_{(i,j)\in A}w_{ij}}
\]

**ABI:** `null` — V této verzi není pro ABI definována obecně použitelná provozní rovnice.

**NME:**

\[
NME=-\sum_{i=1}^{k}p(c_i)\log_2p(c_i)
\]

**LCov:**

\[
LCov=\frac{\sum_{i=1}^{n}w_iI_i}{\sum_{i=1}^{n}w_i}
\]

## Poznámka k verzi a reprodukovatelnosti

Tento úplný rukopis představuje publikační verzi DIO-MF 0.1.1, redakční revizi 1, připravenou jako následnou verzi publikovaného preprintu DIO-MF 0.1.0. Revize zachovává metodologický rozsah, specifikace metrik, matematické výrazy a syntetickou demonstraci CMPA verze 0.1.0. Doplňuje sjednocenou afiliaci a kontaktní řádek autora, obnovuje úplný schválený profil klíčových slov DIO-MF a přidává výslovnou metodologickou poznámku k využití AI. Jde o opravy transparentnosti, bibliografických údajů a metadat; nepřidávají empirickou validaci ani nemění úroveň zralosti dvanácti specifikací metrik. Příloha nadále reprodukuje kanonické identifikátory metrik, jejich stavy a řetězce vzorců ze strojově čitelných specifikací v repozitáři. Syntetická demonstrace zůstává ilustrativní a neposkytuje empirickou validaci metrik, kalibrace pravděpodobností, shody mezi analytiky, prediktivní validity, kauzálního účinku ani převahy CMPA nad expertní kontrolou.

## Metodologická poznámka k využití AI

Vývoj DIO-MF probíhal jako autorem řízený proces s podporou AI. Systémy umělé inteligence byly průběžně využívány jako podpůrné nástroje ve výzkumné a produkční práci, nikoli jako autonomní autoři nebo nezávislí validátoři. Jejich přínos zahrnoval explorativní dialog a prověřování konceptů; oponentní zkoumání definic, předpokladů a hranic interpretace; podporu při strukturování, psaní a redakčních úpravách metodologického argumentu; pomoc s matematickou a výpočetní formalizací; iteraci syntetických příkladů, testovacích případů a kontrol reprodukovatelnosti; vyhledávání zdrojů a jejich předběžnou syntézu; a jazykovou a redakční kontrolu.

V průběhu vývoje DIO-MF hrály hlavní roli systémy Gemini a systémy založené na GPT (včetně ChatGPT). Jejich role se lišily podle úkolu a fáze práce; žádný z těchto systémů neodpovídal za celý rukopis ani nebyl považován za autoritativní zdroj. V širším výzkumném a vývojovém programu DIO/ODI byly v různých fázích využity také další velké jazykové modely; v rozvoji této metodologie však nehrály srovnatelně hlavní roli. Tato poznámka se vztahuje výhradně k DIO-MF a neusiluje o úplný výčet všech systémů využitých v širším programu. Přesná označení verzí modelů nejsou uvedena, protože práce probíhala po delší období, v němž se používané systémy měnily, a průběžné záznamy neobsahují úplnou evidenci verzí.

Návrhy, souhrny, kandidátní definice, vzorce, reference a kód vytvořené s podporou AI byly považovány za předběžný materiál. Autor návrhy vybíral, odmítal, přepracovával a začleňoval. Zdroje a bibliografické údaje ponechané v článku byly podle potřeby kontrolovány proti citovaným záznamům. Matematické výrazy a definice metrik byly porovnávány s kanonickými specifikacemi v repozitáři; generované příklady a kód byly v rámci práce na reprodukovatelnosti kontrolovány a testovány. Syntetické scénáře CMPA představují ilustrativní testovací případy posouzené autorem. Nejde o empirická pozorování vytvořená systémem AI ani o validační data.

Výzkumné otázky, rozsah, konceptuální rámec, metodologické závazky, výběr metrik, požadavky na důkazy, hranice interpretace a konečné závěry určil autor. Podpora AI nepředstavovala nezávislé odborné posouzení, empirickou validaci ani důkaz, že některá z metrik v předběžném katalogu je provozní nebo validovaná. Autor nese výhradní odpovědnost za tvrzení, výběr zdrojů, interpretace, reference a konečné znění rukopisu i za případné zbývající chyby.
