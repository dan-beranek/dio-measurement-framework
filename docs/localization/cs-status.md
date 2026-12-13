# Česká lokalizace DIO-MF – stav

**Pracovní větev:** `localization/czech-edition`  
**Výchozí větev:** `main`  
**Stav:** zahájení lokalizace; česká webová varianta zatím není produkčně implementována ani buildově ověřena.

## Pokrytí

| Oblast | Stav | Poznámka |
|---|---|---|
| Glosář | hotovo – pracovní verze | `docs/localization/cs-glossary.md` |
| Rozhodovací log | hotovo – počáteční rozhodnutí | níže |
| Překlad README | čeká | Nutný úplný překlad se zachováním všech technických odkazů. |
| Bilingvní generátor webu | nepřeloženo | Aktuální generátor vytváří pouze anglické výstupy; je nutná implementace locale-aware renderingu. |
| Navigace a jazykový přepínač | nepřeloženo | Zatím bez /cs/ rout. |
| Lang, canonical, hreflang | nepřeloženo | Nutná kontrola výstupního HTML, ne pouze zdrojových šablon. |
| Sitemap | nepřeloženo | Musí obsahovat obě jazykové varianty s odpovídajícími vazbami. |
| Úvodní metodický obsah | částečně přeloženo | Základní framework, abstrakt, princip, orientace, vrstvy, závazky a sedm koncepčních částí jsou v `locales/cs/framework.json`; zatím nejsou napojeny na renderer. |  |
| 12 metrických specifikací | nepřeloženo | Překládat lidsky čitelné hodnoty, nikoli ID a JSON klíče. |
| 12 analytických/výpočetních metod | překladová data připravena | Všech 12 záznamů je přeloženo v `locales/cs/methods.json`; vzorce a strojová ID zůstávají v kanonickém souboru. Zatím nejsou napojeny na renderer. | Vzorce a identifikátory zachovat. |
| CMPA a demonstrace | nepřeloženo | Zachovat syntetický charakter ukázek a jejich limity. |
| Paper 0.1.0 – úplný text | nepřeloženo | Zdroj: `publications/DIO-MF-Preprint-Draft-0.1.0-Revision-10.md`. |
| Český PDF/LaTeX | nepřipraveno | Až po překladu a ověření sazby. |
| ARD, ai-catalog, JSON-LD, CodeMeta, llms | nepřezkoumáno | Lokalizovat jen prezentační popisy; identifikátory a význam zachovat. |
| QA a testy | neprovedeno |  |

## Rozhodovací log

1. **Paralelní URL:** čeština bude pod `/cs/`; angličtina zůstává na dosavadních kanonických URL.
2. **Identita:** stabilní ID, URI, DOI, JSON klíče, názvy schémat, symboly a kódové identifikátory se nepřekládají.
3. **SEO:** každá jazyková stránka má vlastní canonical a obousměrné `hreflang` odkazy; jazykové varianty se nesmějí canonicalizovat jedna na druhou.
4. **Obsah:** lokalizované texty mají zachovat interpretační omezení a nejistoty originálu; nepřidávat empirická tvrzení.
5. **Licencování:** český překlad paperu zůstává součástí autorského textu; CC BY 4.0 se nevztahuje na software ani build tooling.
6. **Publikace:** žádný deploy, GitHub Release, Zenodo deposit ani DOI v rámci této lokalizace.

## Metodické invarianty

- Katalog obsahuje 12 metrických specifikací a 12 metod; samotné zařazení není empirickou validací.
- CMPA je analytická vrstva, nikoli metrika nebo kompozitní index.
- Pozorování musí zachovávat konfigurace, distribuce, vztahy a provenienci; agregovaná hodnota není jejich náhradou.
- Reprodukovatelnost syntetické demonstrace není empirickou validací metodiky.

## Build a QA

Dosud nebyl spuštěn žádný build z této lokalizační větve. Úspěch CI nelze deklarovat, dokud nebude přidán český rendering a testy jeho výstupu.
