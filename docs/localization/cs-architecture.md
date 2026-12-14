# Architektura české lokalizace

## Cíl

DIO-MF má dvě paralelní jazykové reprezentace téhož metodického projektu:

- angličtina: stávající kořenové URL a stávající kanonické záznamy;
- čeština: prefix `/cs/`, vlastní jazykové texty a odpovídající metadata.

Česká lokalizace nesmí měnit význam kanonických dat ani přepisovat anglické texty.

## Model dat

Lidsky čitelné texty se ukládají do oddělených lokalizačních souborů navázaných na stabilní ID. Tento model zachovává JSON-first architekturu a umožňuje lokalizovat bez změny kanonických schémat metod a metrik.

Lokalizační klíče jsou stabilní identifikátory záznamů, nikoli přeložené názvy. Chybějící překlad se vykazuje jako chybějící; anglický text se nesmí tiše vydávat za češtinu.

- `locales/cs/framework.json` – úvodní texty, princip, vrstvy a architektura;
- `locales/cs/metric-specifications.json` – všech 12 lokalizovaných specifikací;
- `locales/cs/methods.json` – všech 12 lokalizovaných metod;
- `publications/DIO-MF-Preprint-Draft-0.1.0-Revision-10.cs.md` – úplný český rukopis Revision 10.

Kanonické identifikátory, URI, DOI, JSON klíče, názvy schémat, strojové hodnoty a vzorce zůstávají beze změny.

## URL a metadata

Každá česká stránka má URL pod `/cs/`. Při generování HTML platí:

- `<html lang="cs">` pro české stránky a `lang="en"` pro anglické;
- self-referencing canonical na konkrétní jazykové URL;
- obousměrné `hreflang="cs"` a `hreflang="en"` mezi skutečně existujícími ekvivalenty;
- jazyk strukturovaných dat `inLanguage` odpovídá jazyku stránky;
- interní odkazy zůstávají v rámci zvoleného jazyka;
- sitemap obsahuje jen skutečně vygenerované routy a jazykové alternativy.

Nepřekládají se identifikátory, URI, DOI, JSON klíče, názvy schémat, názvy souborů vyžadované toolingem ani strojové hodnoty.

## Jazykový přepínač a navigace

Přepínač vede na ekvivalentní stránku, pokud existuje. Pokud český ekvivalent ještě neexistuje, nabídne odpovídající přehled a nesmí odkazovat na neexistující URL. Odkaz deklaruje jazyk cíle.

Česká projektová navigace obsahuje přehled, metriky, metody, publikace a GitHub. Hlavní navigace DIO/ODI používá lokalizované popisky; externí URL zůstávají kanonické.

## Publikační architektura

Anglický publikační registr a manifest zůstávají kanonickým zdrojem verze 0.1.0. Český rukopis je jazykovou variantou stejného odborného výstupu, nikoli novou verzí paperu ani novým DOI.

`scripts/build_czech_publication.py` vytváří tři české publikační routy:

- `/cs/publications/` – český rozcestník;
- `/cs/publications/dio-measurement-framework/0.1.0/` – strukturovaný přehled;
- `/cs/publications/dio-measurement-framework/0.1.0/full-text/` – úplný český rukopis.

Strukturovaný přehled používá česká lokalizační data pro katalog metrik a metod. Úplný text se vykresluje z českého zdrojového Markdownu. Obě verze zachovávají identifikátory, DOI, bibliografické odkazy a kanonické rovnice. České PDF a samostatný LaTeX zdroj se generují ve workflow `.github/workflows/build-preprint.yml`; XeLaTeX výstup používá `lang=cs`, český front-matter filtr a česká PDF metadata.

## Strojově čitelné artefakty

ARD, ai-catalog, JSON-LD, CodeMeta a další exporty zůstávají kanonicky identifikovány stejně. Lokalizované `name` a `description` lze doplnit jazykově označenými alternativami, pokud to formát dovoluje. `llms.txt` a `llms-full.txt` mají samostatné české varianty. Publikační routy jsou doplněny do českých LLM discovery souborů a sitemap.

## Build a CI

`scripts/build.py` generuje anglický web do `build/site/` a základní český strom do `build/site/cs/`: přehled, katalog metrik, 12 detailů metrik a katalog metod.

Po hlavním buildu se spouští:

```sh
python scripts/build.py
python scripts/build_czech_publication.py
```

Druhý krok doplní tři české publikační routy, navigaci, jazykové alternativy v anglických publikačních stránkách, českou sitemap a odkazy v českých `llms.txt` / `llms-full.txt`.

CI ověřuje lokalizační kontrakty, publikační routy, `lang`, canonical, `hreflang`, `inLanguage`, obsah úplného rukopisu, rovnice, DOI a sitemap. Workflow GitHub Pages používá stejné dva build kroky, ale nasazení zůstává pod samostatnou kontrolou práv a schválení.

## Stav a hranice

Český zdrojový rukopis, HTML renderer a PDF/LaTeX export jsou implementovány a ověřeny v CI. PDF a LaTeX jsou dostupné jako artefakt workflow, nikoli jako nasazené soubory webu. Česká edice zatím není nasazena. Tato lokalizační větev nevytváří nový release, deposit ani DOI. Anglický PDF-only preprint již má DOI `10.5281/zenodo.25141904`; česká verze se na něj odkazuje jako na archiv stejného odborného díla. Nebyla změněna licence softwaru. ARD/ai-catalog a další strojová metadata vyžadují samostatné úplné review.
