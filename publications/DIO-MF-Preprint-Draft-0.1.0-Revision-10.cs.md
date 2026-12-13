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
| SCI | Semantic Coherence Index | Index sémantické koherence | Průměrná párová kosinová podobnost mezi embeddingy n reprezentací. |
| DE | Disambiguation Entropy | Entropie rozlišování entit | Shannonova entropie rozdělení kandidátů, případně normalizovaná pomocí log2(k), pokud k > 1. |
| GAS | Graph Authority Score | Skóre grafové autority | V této verzi není pro GAS stanovena jediná provozní formule. |
| IC | Invariance Coefficient | Koeficient invariance | Možná ohraničená transformace explicitně definovaného agregátu vzdáleností výstupů; D_out není provozně definováno. |
| LCD | Local Cluster Density | Hustota lokálního shluku | Průměrná párová vzdálenost uvnitř shluku a hustota neorientovaného jednoduchého grafu, vykazované odděleně. |
| PPR | Personalized PageRank Reachability | Dosažitelnost podle personalizovaného PageRanku | Stacionární rozdělení personalizovaného PageRanku s rozdělením restartu v a tlumicím parametrem alpha. |
| NMC | Neighborhood Message Coherence | Koherence zpráv sousedství | Kosinová podobnost mezi kanonickým embeddingem entity a deklarovanou agregací vážených embeddingů sousedství. |
| ERQ | Entity Retrieval Quality | Kvalita vyhledávání entit | Hit@k a střední reciproční pořadí (MRR) nad deklarovanou množinou dotazů. |
| CLC | Cross-Layer Consistency | Konzistence napříč vrstvami | Kandidátní vážený agregát odpovídajících párů tvrzení; pravidla korespondence a konzistence je ještě nutné specifikovat. |
| ABI | Attention Binding Indicator | Indikátor vazby pozornosti | V této verzi není definována obecně použitelná provozní rovnice pro ABI. |
| NME | Neighborhood Message Entropy | Entropie zpráv sousedství | Shannonova entropie nad deklarovaným rozdělením kategorií sousedů nebo vztahů. |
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

Tento úplný text rukopisu odpovídá publikační verzi DIO-MF 0.1.0, redakční revizi 10. Revize 10 zachovává metodologický rozsah revize 9, opravuje bibliografický název a upřesňuje, že zkoumanými konfiguracemi jsou konfigurace metrik odvozené z pozorování reprezentací digitální identity, nikoli konfigurace digitálních identit. Zlepšuje také stránkování PDF tím, že zachovává každý štítek metriky společně s její rovnicí. Jde o redakční a prezentační opravy; nepřidávají empirickou validaci ani nemění stav dvanácti specifikací metrik. Přímé porovnání souboru Markdown revize 8 na commitu `d79162a` potvrdilo, že řádky rovnic ERQ a NMC již odpovídaly kanonickým řetězcům `equation.latex`; nové kontroly exportu toto ověření rozšiřují i mimo zdrojový rukopis. Demonstrace CMPA 1.0.3 odstraňuje nepodložené časové hranice na úrovni přiřazení ze všech čtyř přiřazení A a z přiřazení ASG-B-CURRENT ve všech třech scénářích fixture. Nezávislý kotevní důkaz pro B potvrzuje, že B je odlišný referent, nikoli okamžik, kdy toto přiřazení reprezentace k referentu začalo; platnost afiliace B zůstává zaznamenána u samotných tvrzení. Regresní testy toto rozlišení zachovávají. Odkaz na demonstraci v tomto rukopisu je připnut ke konkrétnímu commitu obsahujícímu přesný archiv balíčku verze 1.0.3. Příloha A používá zobrazované rovnice a automatizovaná kontrola repozitáře porovnává každou položku rovnice s kanonickým polem `equation.latex` v `data/metrics/*.json`. Stejná kontrola ověřuje, že kanonické vzorce beze změny přecházejí do generovaných zobrazovaných bloků Markdownu a náhledu HTML s MathJax a že všechny nenulové vzorce lze zpracovat přes MathML writer Pandocu. Workflow exportu PDF vykresluje generovaný Markdown prostřednictvím Pandocu a XeLaTeXu. Demonstrace zůstává syntetická a neposkytuje empirickou validaci dvanácti metrik, kalibrace pravděpodobností, shody mezi analytiky, prediktivní validity, kauzálního účinku ani převahy CMPA nad expertní kontrolou. Identifikátory metrik, jejich stavy a řetězce vzorců jsou převzaty z aktuálních kanonických specifikací metrik.
