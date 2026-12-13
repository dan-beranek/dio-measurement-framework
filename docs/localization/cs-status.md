# Česká lokalizace DIO-MF – stav

**Pracovní větev:** `localization/czech-edition`  
**Výchozí větev:** `main`  
**Kontrola:** 13. 12. 2026, 08:xx CET  
**Stav:** rozpracováno; český web není implementován ani ověřen.

## Aktuální pokrytí

| Oblast | Stav | Důkaz / zbývající práce |
|---|---|---|
| Lokalizační architektura | návrh hotov, implementace čeká | `docs/localization/cs-architecture.md`; napojit generátor `scripts/build.py` a vytvořit skutečné routy `/cs/`. |
| Glosář | pracovní verze hotova | `docs/localization/cs-glossary.md`; doplňovat při překladu katalogů a paperu. |
| Framework / úvodní texty | překladová data připravena | `locales/cs/framework.json`; zatím nejsou vykreslována na webu. |
| Metody (12) | překladová data připravena | `locales/cs/methods.json`; ověřit úplnost vůči kanonickému `data/methods.json` a napojit renderer. |
| Metriky (12) | nepřeloženo | Přeložit lidsky čitelné texty všech 12 záznamů v `data/metrics/`; zachovat ID, klíče, rovnice a stavy. |
| CMPA a demonstrace | nepřeloženo | Přeložit dokumentaci, popisky a interpretační texty; syntetické příklady jasně označit. |
| README a dokumentace | nepřeloženo | Překlad README, vývojářské a uživatelské dokumentace. |
| Web, navigace a přepínač | neimplementováno | Locale-aware rendering, paralelní routy, ekvivalentní přepínání jazyků. |
| Jazykové SEO | neimplementováno | Ověřit `lang`, self-canonical, obousměrné `hreflang`, sitemap a interní odkazy ve vygenerovaném HTML. |
| Paper 0.1.0 – celý text | nepřeloženo | Zdroj: `publications/DIO-MF-Preprint-Draft-0.1.0-Revision-10.md`; přeložit celý dokument včetně příloh a referencí, kde je překlad vhodný. |
| Český PDF/LaTeX | nepřipraveno | Až po překladu paperu; ověřit české fonty, diakritiku, odkazy a sazbu. |
| ARD, ai-catalog, JSON-LD, CodeMeta, llms | nepřezkoumáno | Lokalizovat pouze prezentační texty, zachovat kanonické identifikátory a význam. |
| QA a CI | neprovedeno pro češtinu | Spustit validaci JSON, unit testy, celý build a testy výstupních českých stránek. |

## Rozhodovací log

1. Čeština bude paralelně pod `/cs/`; stávající anglické URL zůstanou beze změny.
2. Stabilní ID, URI, DOI, JSON klíče, názvy schémat, symboly, vzorce a strojové hodnoty se nepřekládají.
3. Každá jazyková stránka musí mít vlastní canonical a obousměrné `hreflang` pouze vůči skutečně existujícím ekvivalentům.
4. Chybějící překlad se vykáže jako chybějící; anglický text se nesmí vydávat za český.
5. Zahrnutí metriky do katalogu neznamená její empirickou validaci.
6. CMPA je analytická vrstva, nikoli metrika, žebříček ani kompozitní index.
7. Reprodukovatelnost syntetické demonstrace neprokazuje empirickou validitu.
8. Žádný deploy, GitHub Release, Zenodo deposit ani DOI. Licence softwaru se nemění.

## Kontrola větve

Větev je 7 commitů před `main` a není pozadu. Změny dosud tvoří architektonický návrh, glosář, stavový dokument a dvě lokalizační datové sady; nejde o hotovou českou verzi webu.

## Build a QA

V této aktualizaci nebylo možné doložit běh lokálního buildu ani CI pro český renderer, protože český renderer a routy zatím nejsou implementovány. Žádný úspěšný QA výsledek se proto neprohlašuje.
