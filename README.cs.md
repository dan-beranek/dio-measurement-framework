# Metodologie měření DIO (DIO-MF)

**Vícemetriková metodologie pro pozorování, popis, porovnávání a výzkum konfigurací metrik odvozených z pozorování reprezentací digitální identity.**

Metodologie měření DIO (DIO-MF) je výzkumný a analytický rámec pro studium toho, jak je digitální identita reprezentována ve strukturální, narativní a relační vrstvě. Za předmět pozorování považuje konfiguraci, která stojí za výsledkem metriky, a vztahy mezi konfiguracemi napříč metrikami.

Projekt zachovává kontrolovatelná pozorování na úrovni jednotlivých prvků, jejich rozložení, vztahů a provenience. Podporuje empirický výzkum a tvorbu optimalizačních hypotéz založených na důkazech, aniž by pozorování redukoval na jediné kompozitní skóre nebo předepisoval univerzálně ideální konfiguraci metrik.

- **Web projektu:** <https://method.danielberanek.cz/>
- **Přehled:** <https://method.danielberanek.cz/>
- **Katalog metrik:** <https://method.danielberanek.cz/metrics/>
- **Analytické metody:** <https://method.danielberanek.cz/methods/>
- **Publikace:** <https://method.danielberanek.cz/publications/>
- **Zenodo Concept DOI (identifikátor celého díla):** <https://doi.org/10.5281/zenodo.25141903>
- **Zenodo Version DOI (verze 0.1.0):** <https://doi.org/10.5281/zenodo.25141904>
- **Zdrojový repozitář:** <https://github.com/dan-beranek/dio-measurement-framework>

> Hodnota metriky je souhrnným popisem. Konfigurace metriky je předmětem pozorování. Vztahy mezi konfiguracemi napříč metrikami jsou předmětem výzkumu.

## 1. Účel a metodologické vymezení

DIO-MF reaguje na omezení měření zaměřeného na skóre: agregovaná hodnota může shrnout pozorování, sama však nevysvětluje, které prvky, rozložení, vztahy nebo podmínky zdrojů ji vytvořily.

Metodologie proto rozlišuje:

1. **Entitu a její reprezentace.** Entita může mít více digitálních reprezentací, z nichž každá je pozorována v deklarovaném rozsahu a kontextu.
2. **Pozorování a konfigurace metrik.** Výsledek metriky se interpretuje společně s podkladovými prvky, rozloženími, vztahy, vstupy, parametry a proveniencí, díky nimž lze výsledek kontrolovat.
3. **Vztahy napříč metrikami.** Konfigurace a vzorce opakující se napříč výstupy metrik se zkoumají v samostatné analytické vrstvě.

### Dvě komplementární orientace

| Orientace | Hlavní otázka | Účel |
|---|---|---|
| **Výzkum** | Které prvky, vztahy a konfigurace se vyskytují, opakují nebo se jeví jako nosné? | Identifikovat a interpretovat struktury, vzorce a odchylky prostřednictvím empirického pozorování. |
| **Optimalizace** | Které pozorované mezery nebo nedostatečně zastoupené prvky mohou odůvodnit další zkoumání? | Formulovat hypotézy o možných doplněních nebo intervencích založené na důkazech a následně je vyhodnotit na základě dalších pozorování. |

Optimalizace je založena na hypotézách. Hodnota metriky automaticky nepředepisuje intervenci a pozorovaná mezera sama o sobě nedokazuje, že doplnění prvku povede ke zlepšení výsledku.

### Analýza vzorců napříč metrikami

**Analýza vzorců napříč metrikami (Cross-Metric Pattern Analysis, CMPA)** zkoumá opakující se nebo vzájemně působící konfigurace napříč výstupy metrik. Může se zabývat souběžným výskytem prvků, opakujícími se kombinacemi, asociacemi, shluky, odchylkami, spojovacími prvky a časovými vzorci.

CMPA je analytická vrstva, nikoli další metrika, žebříček nebo kompozitní skóre. Jejím účelem je zpřístupnit vztahy mezi konfiguracemi metrik pro výzkum, aniž by byly sloučeny do jediného čísla.

České průvodce verzovanými syntetickými demonstracemi CMPA: [1.0.0](docs/localization/cmpa-case-002-v1.0.0.cs.md), [1.0.1](docs/localization/cmpa-case-002-v1.0.1.cs.md), [1.0.2](docs/localization/cmpa-case-002-v1.0.2.cs.md) a [1.0.3](docs/localization/cmpa-case-002-v1.0.3.cs.md).

### Tři vrstvy reprezentace digitální identity

DIO-MF rozlišuje tři komplementární vrstvy:

- **Strukturální:** explicitní složky, jako jsou jména, identifikátory, atributy, klasifikace a faktická tvrzení.
- **Narativní:** popisy, biografie, souhrny, tematické asociace a opakující se sémantická témata.
- **Relační:** vazby mezi entitami, zdroji, koncepty, reprezentacemi a identitotvornými prvky.

Tyto vrstvy poskytují organizační perspektivu pro definice metrik. Nejde o vzájemně výlučné přihrádky: metrika může pozorovat jednu vrstvu nebo vztahy zasahující do více vrstev.

### Základní metodologické závazky

- **Vícemetrikový přístup:** komplementární metriky pozorují různé vlastnosti a dimenze.
- **Bez kompozitního skóre:** hodnoty metrik se neslučují do univerzálního skóre, žebříčku ani indexu zralosti.
- **Orientace na konfigurace:** rozložení, prvky a vztahy stojící za agregovanými hodnotami zůstávají kontrolovatelné.
- **Analýza napříč metrikami:** vztahy mezi výstupy metrik se zkoumají jako samostatná analytická vrstva.
- **Empirický přístup:** opakující se konfigurace se odhalují z pozorování, nikoli předepisují předem.
- **Dohledatelnost:** uchovávají se zdroje, kontext, verze metod, parametry a čas pozorování.

## 2. Rozsah a hranice interpretace

DIO-MF má podporovat strukturované pozorování a analýzu reprezentací digitální identity a konfigurací metrik z nich odvozených. Není:

- univerzálním skóre identity, žebříčkem, stupnicí zralosti ani kompozitním indexem;
- katalogem univerzálně validovaných metrik;
- tvrzením, že vysoká hodnota je vždy žádoucí nebo že jedna konfigurace je ideální v každém kontextu;
- automatickým doporučovacím systémem, který přímo převádí výstupy metrik na intervence;
- důkazem kauzality, faktické správnosti, důvěryhodnosti nebo účinnosti v reálném světě jen proto, že metrika vytvoří určitou hodnotu.

Definice metrik uvádějí, co může pozorování indikovat a co z něj nelze vyvozovat. Jejich rovnice, předpoklady, vstupy, výpočetní postupy, výstupy, hranice interpretace a nevyřešené otázky jsou součástí záznamů jednotlivých metrik.

**Na stavu vývoje záleží.** Verze 0.1.0 stanovuje počáteční metodologickou architekturu a předběžný katalog kandidátních metrik a analytických metod. Zařazení do katalogu neznamená empirickou validaci, standardizaci, prediktivní validitu ani provozní připravenost. Stav každé metriky je deklarován samostatně v jejím kanonickém záznamu.

## 3. Katalogy metrik a metod

### Metriky

Aktuální katalog obsahuje **12 záznamů metrik**. Každý záznam je spravován samostatně v adresáři `data/metrics/` a podle potřeby obsahuje:

- identifikátor, název, stav a analytickou oblast;
- souhrn, pozorovaný jev a výzkumné otázky;
- kandidátní rovnici, legendu symbolů a poznámky k rovnici;
- požadované vstupy, výpočetní postup a výstupy, které je třeba zachovat;
- hranice interpretace: co může výsledek indikovat a co z něj nelze vyvozovat;
- relevantní vrstvy digitální identity, související metriky a analytické metody;
- výzkumné otázky napříč metrikami a otevřené otázky specifikace.

Stav metriky je explicitní a strojově validovaný. Schéma rozlišuje stavy kandidátní, vyžadující operacionalizaci, experimentální, provozní a validovaný pro deklarovaný rozsah. Tyto štítky popisují stav specifikace metriky; nejde o žebříček entit ani o souhrnné skóre zralosti.

Prohlédněte si [katalog metrik](https://method.danielberanek.cz/metrics/) nebo kanonické záznamy v adresáři [`data/metrics/`](https://github.com/dan-beranek/dio-measurement-framework/tree/main/data/metrics).

### Analytické a výpočetní metody

Repozitář spravuje samostatný katalog **12 metod** v souboru `data/methods.json`. Pokrývá přístupy používané ve specifikacích metrik, například porovnávání vektorů, informační teorii, analýzu a učení na grafech, vyhledávání informací, shlukování, statistické asociace, analýzu vnitřních procesů modelů a analýzu robustnosti.

Záznamy metod popisují jejich účel, případný matematický zápis, související metriky a metodologické aspekty. Metoda sama o sobě není metrikou: jde o výpočetní nebo analytický postup, který může podporovat jednu či více definic metrik.

Prohlédněte si [katalog metod](https://method.danielberanek.cz/methods/) nebo soubor [`data/methods.json`](data/methods.json).

## 4. Architektura repozitáře

Repozitář používá pro metodologická data architekturu **JSON-first**. Kanonické záznamy a jejich schémata řídí strukturovaný přehled, katalogy metrik a metod i strojově čitelné exporty. Úplný odborný text je spravován samostatně jako verzovaný redakční Markdown a vykresluje se do druhého HTML pohledu; PDF a LaTeX se generují ze stejného textového zdroje. Oba webové pohledy náleží k jedné publikační verzi, ale slouží odlišným potřebám čtenářů.

| Cesta | Role |
|---|---|
| `data/framework.json` | Kanonická identita rámce, abstrakt, metodologický princip, výzkumné orientace, vrstvy digitální identity, závazky a oddíly rukopisu. |
| `data/metrics/` | Jednotlivé kanonické specifikace metrik. Jde o zdroj katalogu metrik. |
| `data/methods.json` | Kanonický katalog analytických a výpočetních metod. |
| `data/references.json` | Bibliografické a výzkumné reference používané rámcem. |
| `data/publications.json` | Registr publikačních záznamů a jejich manifestů. |
| `data/publication.json` | Manifest aktuálního preprintu DIO-MF včetně strukturovaného a úplného textového pohledu, zdroje rukopisu, verze, publikačního stavu a oddělených nastavení archivace. |
| `publications/` | Verzované redakční rukopisy úplného textu; Revision 10 je aktuálním úplným textovým zdrojem publikace 0.1.0, Revision 9 je zachována jako předchozí veřejný redakční stav. |
| `data/keyword_surface_profiles.json` | Připnutá a schválená projekce profilů klíčových slov z Referenčního modelu DIO/ODI, používaná pro metadata vyhledatelnosti jednotlivých stránek webu. |
| `schemas/` | JSON Schema pro kanonické záznamy, publikační manifesty, kontrolu práv a artefakty redakční pipeline. |
| `scripts/` | Validace, deterministické generování, zpracování publikací, generování metadat, kontroly práv a nástroje redakční pipeline. |
| `site/` | Konfigurace webu a vendované prezentační assety. `site/site.json` definuje identitu webu a navigaci; `site/site.css` obsahuje frontendovou šablonu stylů. |
| `docs/` | Provozní dokumentace k publikování, právům a licencování a AI-asistované redakční pipeline. |
| `prompts/` | Strukturované instrukce pro redakční práci a kritickou kontrolu. |
| `tests/` | Automatizované testy validace dat, výstupů buildu, zpracování publikací, kontroly práv a chování redakční pipeline. |
| `.github/workflows/` | CI validace, nasazení GitHub Pages, export preprintu do PDF a LaTeX a workflow verzovaných zdrojových releasů. |
| `rights-review.json` | Strojově čitelné profily práv a schválení pro jednotlivé publikační cíle. |
| `CITATION.cff` | Citační metadata zdrojového repozitáře. |
| `.zenodo.json` | Metadata používaná pro archivaci verzovaného zdrojového repozitáře. |
| `codemeta.json` | Popis zdrojového repozitáře výzkumného softwaru ve formátu CodeMeta 4.0 JSON-LD; nepopisuje preprint ani publikaci PDF. |
| `CHANGELOG.md` a `RELEASE_NOTES/` | Historie změn projektu a poznámky ke konkrétním verzím zdrojového kódu. |
| `archive/initial-draft/` | Historické vývojové návrhy uchovávané pro kontext; kanonické aktuální definice jsou v adresáři `data/`. |

### Kanonická data a generované výstupy

Zamýšlený tok dat:

```text
Kanonické záznamy JSON + JSON Schema
                |
                v
       Validace a build
                |
        +-------+--------+
        |       |        |
        v       v        v
    Markdown  JSON     Webový
    rukopisu exporty  frontend
        |       |        |
        +-------+--------+
                |
                v
       Kontrola a publikace
       prostřednictvím explicitních bran
```

Generované soubory v adresáři `build/` jsou výstupy, nikoli nezávislé zdroje pravdy. Zejména:

- `build/paper.md` je projekce pracovního paperu generovaná z JSON; nejde o úplný odborný rukopis.
- `build/full-text-source.md` je přesná kopie verzovaného redakčního rukopisu registrovaného v publikačním manifestu.
- `build/full-text.md` je deterministicky připravená prezentační verze tohoto zdroje. Zpracovává vložené TeX výrazy a slouží jako společný vstup pro úplný text v HTML, PDF a LaTeXu.
- `build/metrics.json`, `build/methods.json` a `build/references.json` jsou generované exporty katalogů.
- `build/site/` obsahuje vygenerovaný web včetně přehledu, katalogů metrik a metod, katalogu publikací a strojově čitelných zdrojů pro vyhledávání.
- `build/previews/publications/` obsahuje kontrolní náhledy publikačních záznamů. Nevydaný preprint se nekopíruje do veřejné publikační routy.
- `build/evidence/` obsahuje deterministické balíčky důkazů vytvářené redakční pipeline.

Neupravujte generované výstupy jako náhradu změny jejich kanonického zdroje.

## 5. Build a vývoj

Projekt používá v CI Python 3.12. V kořenovém adresáři repozitáře nainstalujte závislosti a spusťte validační a build příkazy:

```sh
python -m pip install -r requirements.txt

# Validace kanonických záznamů a schémat bez generování výstupů.
python scripts/build.py --validate-only

# Validace manifestu kontroly práv a deklarovaných rozsahů.
python scripts/check_rights_review.py --validate-only

# Spuštění testovací sady.
python -m unittest discover -s tests -v

# Generování rukopisu, exportů katalogů, náhledů a webu.
python scripts/build.py

# Vygenerování českých publikačních rout po hlavním buildu.
python scripts/build_czech_publication.py
```

Hlavní build zapisuje generované artefakty do adresáře `build/`. Jde o dočasný adresář, který lze znovu vytvořit z kanonických zdrojů.

### Deterministické redakční důkazy

Repozitář umí připravit strukturovaný balíček důkazů pro následnou redakční práci:

```sh
python scripts/editorial_pipeline.py build-evidence
```

Balíček v `build/evidence/` propojuje kanonické záznamy a schémata s SHA-256 digesty, zaznamenává chráněné metodologické invarianty a deklaruje povolené a zakázané třídy tvrzení. Neobsahuje text generovaný modelem.

## 6. AI-asistovaný redakční workflow

AI je považována za redakční nástroj, nikoli za autonomního autora, validátora výzkumu, kontrolora práv nebo vydavatele.

Dokumentovaný workflow odděluje:

1. deterministickou extrakci důkazů z kanonických záznamů;
2. redakční úpravy s podporou modelu podle verzovaného výstupního schématu;
3. automatizovanou strukturální kontrolu a validaci dohledatelnosti zdrojů;
4. nezávislou kritickou kontrolu se samostatným kontrolním artefaktem;
5. autorské revize a explicitní souhlas autora;
6. stávající publikační a právní kontrolní brány.

Validátory mohou kontrolovat shodu se schématem, vazbu na balíček důkazů, chráněné invarianty, třídy tvrzení a reference na zdroje. Nemohou však prokázat, že je tvrzení pravdivé nebo že jej citovaný zdroj skutečně podporuje. Lidská kontrola zůstává nezbytná.

**CI pipeline repozitáře nevolá žádného poskytovatele AI.** Pipeline autonomně nepublikuje obsah, neschvaluje práva, nevytváří GitHub Release, neukládá materiály do Zenodo ani nepřiděluje DOI.

Viz [český překlad dokumentace AI redakční pipeline](docs/localization/ai-editorial-pipeline.cs.md) a [redakční schémata](schemas/). Původní anglický dokument: [`docs/ai-editorial-pipeline.md`](docs/ai-editorial-pipeline.md).

## 7. Publikační model

DIO-MF používá publikační model **web-first se dvěma pohledy**. Každá vydaná verze nabízí strukturovaný přehled generovaný z kanonického JSON a úplný odborný text vykreslený z verzovaného redakčního Markdownu. Strukturovaný přehled usnadňuje čtenářům seznámit se s hlavními součástmi a přejít přímo ke specifikacím metrik; úplný text nese celý argument, metodologické detaily, demonstrace, reference a přílohy. PDF a LaTeX se generují ze stejného zdroje Markdownu jako HTML úplného textu.

Repozitář rozlišuje tři publikační cíle:

| Cíl | Artefakt | Účel |
|---|---|---|
| **GitHub Pages** | Web projektu a po vydání verzovaný HTML preprint | Veřejná, navigovatelná prezentace metodologie a jejích katalogů. |
| **GitHub Release / softwarový archiv Zenodo** | Verzovaný snímek zdrojového repozitáře | Uchování a citování konkrétního vydání zdrojového kódu a dat. |
| **Samostatný preprint deposit v Zenodo** | Web-first záznam preprintu s volitelným PDF jako doplňkovým materiálem | Publikace a citování metodologického paperu. |

Tyto cíle jsou nezávislé. Release zdrojového repozitáře nepublikuje preprint; DOI preprintu nevyžaduje GitHub Release. Každý cíl má vlastní kontrolu práv a publikační kroky.

### Aktuální stav publikace

Verze **0.1.0** byla vydána 12. prosince 2026 se dvěma propojenými stránkami: [strukturovaným přehledem](https://method.danielberanek.cz/publications/dio-measurement-framework/0.1.0/) a [úplným textem rukopisu](https://method.danielberanek.cz/publications/dio-measurement-framework/0.1.0/full-text/). Exporty PDF a LaTeX se vytvářejí samostatně ze stejného zdroje Markdownu úplného textu. Samostatný PDF-only deposit metodologického preprintu byl publikován v Zenodo dne 13. prosince 2026 pod DOI [10.5281/zenodo.25141904](https://doi.org/10.5281/zenodo.25141904). Archiv verzovaného zdrojového repozitáře je samostatný cíl a zůstává vypnutý.

Autoritativní stav je uveden v souborech [`data/publication.json`](data/publication.json) a [`data/publications.json`](data/publications.json).

### Volitelný export PDF

Manuální workflow GitHub Actions **Build DIO-MF full-text PDF and LaTeX** generuje soubory `DIO-MF-v0.1.0-Full-Text.pdf` a `DIO-MF-v0.1.0-Full-Text.tex` ze souboru `build/full-text.md`, tedy ze stejného prezentačně připraveného vstupu Markdown, který se používá pro HTML úplného textu. Přesný redakční zdroj i připravený Markdown jsou součástí artefaktu. Stejné workflow vytváří také český export `DIO-MF-v0.1.0-Czech-Full-Text.pdf` a `DIO-MF-v0.1.0-Czech-Full-Text.tex` z českého rukopisu Revision 10. Anglické PDF je rovněž archivováno v samostatném PDF-only záznamu preprintu v Zenodo pod DOI [10.5281/zenodo.25141904](https://doi.org/10.5281/zenodo.25141904). Český PDF/LaTeX export je kontrolovatelný build artefakt, nikoli samostatný deposit ani nová verze publikace.

Úplný publikační a DOI postup popisuje [český překlad](docs/localization/publishing.cs.md) a [původní anglická dokumentace](docs/publishing.md).

## 8. Práva a licencování

Repozitář používá cílenou kontrolu práv a licencování (Rights and Licensing Review). Zaznamenává právní základ a publikační rozsah pro stabilní skupiny assetů i pro každý publikační cíl.

Kontrola je publikační kontrolní bod, **nikoli schvalovací fronta pro každou běžnou změnu kódu nebo obsahu**. Změny, které zůstávají v rámci již schváleného profilu práv — včetně běžných revizí autorského textu, záznamů metrik, schémat, generovaného HTML, CSS, testů a build nástrojů — samy o sobě nevyžadují novou kontrolu. Nová kontrola je nutná, pokud se podstatně změní právní základ, materiály třetích stran, oprávnění, důvěrnost, závislosti nebo rozsah publikace.

CI build a publikační brány jsou oddělené: vývojová validace může probíhat i v době, kdy je publikační cíl ve stavu čekání, nasazení nebo release však zůstávají blokovány, dokud nejsou splněny jejich vlastní požadavky na schválení.

Před změnou právního základu, přidáním materiálu třetích stran nebo zahájením formální publikace si přečtěte [český překlad Rights Review](docs/localization/rights-and-licensing.cs.md) nebo [původní anglickou dokumentaci](docs/rights-and-licensing.md). Návrh skupin assetů a licenčních profilů má také [českou verzi](docs/localization/licensing-and-asset-groups-proposal.cs.md) a [anglický originál](docs/licensing-and-asset-groups-proposal.md). Strojově čitelný záznam je v [`rights-review.json`](rights-review.json).

## 9. Validace a průběžná integrace

CI workflow v GitHub Actions validuje kanonický JSON proti schématům, kontroluje manifest práv, spouští testovací sadu, generuje rukopis a web a ověřuje očekávané výstupy. Kontroluje také, že čekající publikační kontrola omylem nepovolí release.

Workflow Pages sestavuje frontend a nasazuje jej pouze tehdy, když je publikační cíl GitHub Pages schválen. Samostatná manuální workflow zajišťují generování PDF a verzované release zdrojového repozitáře. Jejich rozsahy a požadavky na schválení jsou záměrně oddělené.

## 10. Citace a výzkumný kontext

Při používání dat, definic nebo build nástrojů DIO-MF citujte konkrétní verzi repozitáře, kterou jste použili. Repozitář obsahuje citační metadata v souboru [`CITATION.cff`](CITATION.cff).

Metodologie je součástí širšího výzkumného korpusu DIO/ODI a navazuje na [Referenční model DIO/ODI](https://github.com/dan-beranek/dio-odi-reference-model) ([záznam v Zenodo](https://doi.org/10.5281/zenodo.24085589)). Širší výzkumný kontext a manifest jsou dostupné v [centru výzkumu DIO/ODI](https://danielberanek.cz/manifest-dio/).

## 11. Přispívání a změny zdrojů

Změny metodologických definic se mají provádět v příslušném kanonickém JSON záznamu a validovat proti jeho schématu. Změny generovaných stránek se mají obvykle provádět ve zdrojových datech, šablonách, generátoru nebo konfiguraci webu, nikoli v generovaném výstupu.

Při navrhování změny:

1. určete kanonický záznam nebo komponentu buildu, která danou informaci spravuje;
2. aktualizujte zdroj a podle potřeby jeho schéma nebo testy;
3. spusťte validaci, testy a deterministický build;
4. zkontrolujte generovaný rukopis nebo frontendový výstup, kterého se změna týká;
5. ověřte, zda změna nevyvolává explicitní spouštěč Rights Review nebo nemění rozsah některého publikačního cíle.

Šablona pull requestu a CI repozitáře poskytují další kontroly. U změn souvisejících s publikováním postupujte podle dokumentace v `docs/publishing.md`.

---

**Stav projektu:** metodologický návrh, verze 0.1.0. Záznamy katalogu metrik a metod zůstávají podřízeny individuálnímu stavu specifikace a validace. Repozitář netvrdí, že jsou všechny uvedené metriky provozní nebo empiricky validované.
