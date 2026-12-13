# Česká lokalizace DIO-MF – stav

**Pracovní větev:** `localization/czech-edition`  
**Výchozí větev:** `main`  
**Kontrola:** 13. 12. 2026, 13:17 CET  
**Stav:** rozpracováno; český web není implementován ani ověřen. Katalog metod je nyní kompletně lokalizován.

## Aktuální pokrytí

| Oblast | Stav | Důkaz / zbývající práce |
|---|---|---|
| Lokalizační architektura | návrh hotov, implementace čeká | `docs/localization/cs-architecture.md`; napojit generátor `scripts/build.py` a vytvořit skutečné routy `/cs/`. |
| Glosář | pracovní verze hotova | `docs/localization/cs-glossary.md`; doplňovat při překladu katalogů a paperu. |
| Framework / úvodní texty | překladová data připravena | `locales/cs/framework.json`; zatím nejsou vykreslována na webu. |
| Metody (12) | katalogový překlad hotov | `locales/cs/methods.json` obsahuje všech 12 kanonických ID, české názvy, kategorie, popisy a interpretační upozornění; vzorce a vazby na metriky jsou převzaty beze změny z kanonického zdroje. Renderer stále není napojen. |
| Metriky (12) | částečně přeloženy | `locales/cs/metrics.json` obsahuje české názvy, oblasti, souhrny, popisy jevů a výzkumné otázky všech 12 ID. Nejde o úplný překlad specifikací: chybí zejména legendy, vstupy, výpočty, výstupy, interpretační omezení, kontext a otevřené otázky. |
| CMPA a demonstrace | částečně | Přidán český překlad README demonstrace CMPA 1.0.3 (`demonstrations/cmpa-case-002/v1.0.3/README-DIO-MF-CMPA-Demonstration-v1.0.3.cs.md`). Strojová data, reprodukční skripty a očekávané diagnostiky zůstávají beze změny; další verze a obecná dokumentace CMPA čekají na překlad. |
| README a dokumentace | částečně | `README.cs.md` je český přehled, nikoli úplný překlad README a dokumentace. |
| Web, navigace a přepínač | neimplementováno | Locale-aware rendering, paralelní routy, ekvivalentní přepínání jazyků. |
| Jazykové SEO | neimplementováno | Ověřit `lang`, self-canonical, obousměrné `hreflang`, sitemap a interní odkazy ve vygenerovaném HTML. |
| Paper 0.1.0 – celý text | nepřeloženo | Zdroj: `publications/DIO-MF-Preprint-Draft-0.1.0-Revision-10.md`; přeložit celý dokument včetně příloh a referencí, kde je překlad vhodný. |
| Český PDF/LaTeX | nepřipraveno | Až po překladu paperu; ověřit české fonty, diakritiku, odkazy a sazbu. |
| ARD, ai-catalog, JSON-LD, CodeMeta, llms | nepřezkoumáno | Lokalizovat pouze prezentační texty, zachovat kanonické identifikátory a význam. |
| QA a CI | základní CI existuje, česká QA ne | Běh CI `49079956021` prošel všemi kroky, ale neobsahuje český renderer ani české výstupy. Nutné doplnit validační a integrační testy lokalizace. |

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

Porovnání `main...localization/czech-edition` při kontrole ukázalo větev 9 commitů napřed a 0 commitů pozadu. Základní CI záznam `49079956021` skončil úspěšně; jeho job `validate-build` dokončil všechny kroky včetně validace JSON, Rights Review, unit testů, CMPA demonstrací, publikačních výstupů a kontroly rovnic. Tyto výsledky nejsou důkazem české lokalizační úplnosti.

## Další nutné kroky

1. Přeložit zbývající lidsky čitelné položky všech 12 metrických specifikací a doplnit jejich úplné pokrytí.
2. Dokončit překlad CMPA, dalších verzí demonstrací a související dokumentace.
3. Implementovat český renderer a paralelní routy bez změny anglického výstupu.
4. Doplnit jazykové metadata, sitemap a testy skutečně vygenerovaného HTML.
5. Přeložit celý paper Revision 10; teprve poté sestavit a zkontrolovat pracovní české PDF/LaTeX.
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
