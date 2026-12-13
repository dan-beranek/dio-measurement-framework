# Česká lokalizace DIO-MF – stav

**Pracovní větev:** `localization/czech-edition`  
**Výchozí větev:** `main`  
**Kontrola:** 13. 12. 2026  
**Stav:** rozpracováno; české statické stránky jsou implementovány a ověřeny v CI, zatím nejsou nasazeny. Katalog metod i všech 12 metrických specifikací mají české lokalizační záznamy.

## Aktuální pokrytí

| Oblast | Stav | Důkaz / zbývající práce |
|---|---|---|
| Lokalizační architektura | základní implementace hotova | `scripts/build.py` načítá česká data a generuje samostatný strom `build/site/cs/`; anglické kanonické záznamy zůstávají beze změny. |
| Glosář | pracovní verze hotova | `docs/localization/cs-glossary.md`; doplňovat při překladu katalogů a paperu. |
| Framework / úvodní texty | překladová data připravena | `locales/cs/framework.json`; zatím nejsou vykreslována na webu. |
| Metody (12) | katalogový překlad hotov | `locales/cs/methods.json` obsahuje všech 12 kanonických ID, české názvy, kategorie, popisy a interpretační upozornění; vzorce a vazby na metriky jsou převzaty beze změny z kanonického zdroje. Renderer stále není napojen. |
| Metriky (12) | 12/12 lokalizačních specifikací | `locales/cs/metric-specifications.json` obsahuje všech 12 kanonických ID a úplná česká textová pole včetně legend, vstupů, výpočtů, výstupů, interpretace, kontextu a otevřených otázek. Ověřena shoda klíčů, strojových identifikátorů, stavů, pořadí, typů rovnic, LaTeX, vrstev, metod a vazeb s kanonickými soubory. Nejde o empirickou validaci. |
| CMPA a demonstrace | částečně | Přidán český překlad README demonstrace CMPA 1.0.3 (`docs/localization/cmpa-case-002-v1.0.3.cs.md`). Strojová data, reprodukční skripty a očekávané diagnostiky zůstávají beze změny; další verze a obecná dokumentace CMPA čekají na překlad. |
| README a dokumentace | částečně | `README.cs.md` je český přehled. Přeloženy jsou také publikační workflow a kontrola práv (`docs/localization/publishing.cs.md`, `docs/localization/rights-and-licensing.cs.md`). README a další dokumentace čekají na úplný překlad. |
| Web, navigace a přepínač | částečně implementováno | Vygenerovány `/cs/`, `/cs/metrics/`, všech 12 detailů metrik a `/cs/methods/`; česká navigace a odkazy na anglické ekvivalenty. Publikace zatím nemají českou routu. |
| Jazykové SEO | základní implementace hotova | České stránky mají `lang=cs`, self-canonical, obousměrné `hreflang`; sitemap obsahuje české routy a jazykové alternativy. Připraveny jsou také `/cs/llms.txt` a `/cs/llms-full.txt`. ARD/ai-catalog a úplné metadata review čekají. |
| Paper 0.1.0 – celý text | nepřeloženo | Zdroj: `publications/DIO-MF-Preprint-Draft-0.1.0-Revision-10.md`; přeložit celý dokument včetně příloh a referencí, kde je překlad vhodný. |
| Český PDF/LaTeX | nepřipraveno | Až po překladu paperu; ověřit české fonty, diakritiku, odkazy a sazbu. |
| ARD, ai-catalog, JSON-LD, CodeMeta, llms | nepřezkoumáno | Lokalizovat pouze prezentační texty, zachovat kanonické identifikátory a význam. |
| QA a CI | český renderer a SEO smoke testy v CI | CI `49110908286` proběhlo úspěšně. Ověřuje existenci českých rout, `lang`, `hreflang`, sitemap a český metodický princip; unit testy ověřují renderer a lokalizační kontrakty. |

## Rozhodovací log

1. Čeština bude paralelně pod `/cs/`; stávající anglické URL zůstanou beze změny.
2. Stabilní ID, URI, DOI, JSON klíče, názvy schémat, symboly, vzorce a strojové hodnoty se nepřekládají.
3. Každá jazyková stránka musí mít vlastní canonical a obousměrné `hreflang` pouze vůči skutečně existujícím ekvivalentům.
4. Chybějící překlad se vykáže jako chybějící; anglický text se nesmí vydávat za češtinu.
5. Zahrnutí metriky do katalogu neznamená její empirickou validaci.
6. CMPA je samostatná analytická vrstva, nikoli metrika, žebříček ani kompozitní index.
7. Reprodukovatelnost syntetické demonstrace neprokazuje empirickou validitu.
8. Žádný deploy, GitHub Release, Zenodo deposit ani DOI. Licence softwaru se nemění.

## Kontrola větve

Aktuální porovnání `main...localization/czech-edition` ukazuje větev 52 commitů napřed a 0 commitů pozadu. CI běh `49110285316` na lokalizační větvi skončil úspěšně. Job `validate-build` dokončil všechny kroky včetně nově přidané kontroly českého pokrytí metrik a testu zachování kanonických kontraktů. Jde o validaci lokalizačních dat, nikoli o důkaz, že český web je vykreslen nebo nasazen.

## Další nutné kroky

1. Implementovat český renderer pro katalog, jednotlivé metriky a metody; vytvořit routy `/cs/`.
2. Dokončit překlad CMPA, dalších verzí demonstrací a související dokumentace.
3. Dokončit překlad CMPA, dalších verzí demonstrací a dokumentace AI editorial pipeline; README zůstává přehledovou verzí.
4. Přeložit celý paper Revision 10 a doplnit českou publikační routu; teprve poté sestavit a zkontrolovat pracovní české PDF/LaTeX.
5. Provést úplné review ARD, ai-catalog, JSON-LD, CodeMeta, sitemap a `llms` výstupů.
6. Provést finální QA a otevřít PR pouze tehdy, pokud všechny deklarované výstupy a testy odpovídají skutečnému pokrytí.

## Aktualizace po kontrole 13. 12. 2026, 13:xx CET

- Dokončen český katalog všech 12 metod v `locales/cs/methods.json` (commit `0eea959`).
- Stabilní ID, vzorce a vazby `used_by` byly převzaty z kanonického `data/methods.json`; nebyly překládány ani upravovány.
- Ověřena shoda počtu a množiny ID: 12/12.
- Tato kontrola je kontrolou obsahové shody a JSON parsování při práci; automatické CI pro tento commit zatím není doloženo.

**Výslovně nedokončeno:** úplný překlad metrických specifikací, CMPA a demonstrací, český web a navigace, jazykové SEO, úplný paper a PDF/LaTeX. Česká edice proto není připravena k publikaci ani k nasazení.


## Aktualizace po doplnění CMPA 1.0.3

- Přidán český překlad README syntetické demonstrace CMPA 1.0.3.
- Překlad zachovává identifikátory, názvy scénářů, názvy souborů, příkazy, časové údaje a strukturu protokolu; nepřekládá ani neupravuje strojová data.
- Dokument výslovně zachovává omezení demonstrace: syntetická reprodukovatelnost není empirickou validací metrik ani důkazem převahy CMPA.
- Zbývající části CMPA a další demonstrace nejsou tímto souborem pokryty.


## Aktualizace: úplné lokalizační specifikace SCI a DE

- Vytvořen `locales/cs/metric-specifications.json` se všemi textovými poli kanonických specifikací SCI a DE: rovnice/legendy, vstupy, výpočet, výstupy, interpretace, kontext, vazby a otevřené otázky.
- Strojové hodnoty `id`, `slug`, `status`, `order`, `layers`, `methods` a `related_metrics` zůstaly zachovány; LaTeX rovnic je totožný s kanonickým zdrojem.
- Automatická kontrola JSON parsování a shody klíčů, LaTeX, vrstev a metod proběhla pro obě položky. Nejde o běh CI ani o empirickou validaci metrik.
- Pokrytí úplnými specifikacemi: 2 z 12. Souhrnný katalog zůstává 12 z 12.


## Stav po poslední iteraci

- Větev `localization/czech-edition` je 18 commitů napřed a 0 pozadu vůči `main`.
- Pro poslední commit `b3c2a07774b48e24e99320f6e9b035f156a47894` nebyl přes GitHub Actions dohledán žádný push workflow run. Úspěšný historický CI běh se proto nepovažuje za ověření aktuálních změn.
- PR nebyl otevřen; nic nebylo sloučeno ani nasazeno.


## Aktualizace: úplná lokalizace 12 metrických specifikací

- `locales/cs/metric-specifications.json` nyní obsahuje všech 12 kanonických metrik.
- Zachovány byly kanonické `id`, `slug`, `status`, `order`, `layers`, `methods`, `related_metrics`, typy rovnic a LaTeX. Česká lokalizace se týká textových polí; symboly ve vzorcích a strojové hodnoty zůstávají beze změny.
- Pro všech 12 položek byla ověřena přítomnost, shoda množiny klíčů, identifikátorů, stavů, pořadí, vrstev, metod a vazeb. U rovnic byla ověřena shoda typu a LaTeX; opravena byla i metadata konceptuální rovnice GAS.
- Toto je kontrola konzistence lokalizačních dat proti kanonickým JSON zdrojům, nikoli automatický CI běh ani empirická validace metrik.


## Aktualizace po CI 49110285316

- Český CMPA překlad je uložen v `docs/localization/cmpa-case-002-v1.0.3.cs.md`, mimo adresář deterministického distribučního balíčku.
- CI běh `49110285316` skončil úspěšně; deterministická kontrola CMPA 1.0.3 i nové lokalizační validační testy prošly.
- Lokalizační validace kontroluje přesné pokrytí kanonických ID metrik a metod, zachování klíčů, stavů, pořadí, vztahů, typů rovnic, LaTeX a symbolů legend.
- Český renderer, `/cs/` routy, `lang`, canonical, `hreflang`, český paper a úplná dokumentace zůstávají nedokončené.


## Aktualizace: český statický web a jazykové SEO

- Generátor nyní vytváří `/cs/`, `/cs/metrics/`, 12 detailů metrik a `/cs/methods/` výhradně z českých lokalizačních dat; chybějící česká publikace se nevydává za přeloženou.
- České stránky používají `lang=cs`, self-referencing canonical a obousměrné `hreflang` vůči existujícím anglickým ekvivalentům. Anglické stránky dostávají odpovídající zpětné `hreflang` odkazy.
- Sitemap obsahuje české routy a jazykové alternativy; přidány jsou také české strojově čitelné soubory `cs/llms.txt`, `cs/llms-full.txt` a lokalizované JSON exporty pod `cs/data/`.
- CI běh `49110908286` skončil úspěšně; kromě unit testů prošly kontroly skutečně generovaných českých rout, `lang`, `hreflang`, sitemap a metodického principu.
- Web není nasazen. Český paper, publikační stránka, úplná lokalizace CMPA a dalších dokumentů a review ARD/ai-catalog zůstávají otevřené.


## Aktualizace: publikační a právní dokumentace

- Přidán český překlad `docs/publishing.md` do `docs/localization/publishing.cs.md`.
- Přidán český překlad `docs/rights-and-licensing.md` do `docs/localization/rights-and-licensing.cs.md`.
- Překlady zachovávají příkazy, cesty, ID, názvy workflow, DOI a právní rozlišení mezi licencováním metadat CodeMeta a licencí samotného softwaru.
- Jde o dokumentační lokalizaci; nepřináší změnu právního profilu, licencování ani publikačního stavu repozitáře.


## Stav po překladu publikační dokumentace

- České překlady publikačního workflow a kontroly práv jsou doplněny a CI pro oba soubory prošlo.
- `docs/localization/cs-architecture.md` nyní popisuje skutečný stav generátoru a českých rout, nikoli pouze plánovanou implementaci.
- Poslední plně úspěšný CI běh: `49111281378`; zahrnuje architekturu českého rendereru, build, CMPA reprodukci a kontroly generovaných výstupů.
- Český paper, česká publikační routa, AI editorial pipeline a úplné překlady CMPA/dalších demonstrací zůstávají nedokončené.
