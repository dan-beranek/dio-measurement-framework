# Architektura české lokalizace

## Cíl

DIO-MF bude mít dvě paralelní jazykové reprezentace téhož metodického projektu:

- angličtina: stávající kořenové URL a stávající kanonické záznamy;
- čeština: prefix `/cs/`, vlastní jazykové texty a odpovídající metadata.

Česká lokalizace nesmí měnit význam kanonických dat ani přepisovat anglické texty.

## Doporučený model dat

Lidsky čitelné texty se mají ukládat jako locale-aware hodnoty, například `title.en` a `title.cs`, nebo v oddělených lokalizačních souborech navázaných na stabilní ID. Druhá možnost je vhodnější pro současný JSON-first model, protože dovoluje lokalizovat bez změny schémat kanonických metod a metrik.

Lokalizační klíče musí být stabilní identifikátory záznamů, nikoli přeložené názvy. Chybějící překlad se musí vykázat v coverage manifestu; nesmí se tiše vydávat anglický text za češtinu.

## URL a metadata

Každá česká stránka má URL pod `/cs/`. Při generování HTML musí platit:

- `<html lang="cs">` pro české stránky a `lang="en"` pro anglické;
- self-referencing canonical na konkrétní jazykové URL;
- obousměrné `hreflang="cs"` a `hreflang="en"` mezi skutečně existujícími ekvivalenty;
- `hreflang="x-default"` pouze na vhodné jazykové rozcestí nebo výchozí stránku;
- interní odkazy zůstávají v rámci zvoleného jazyka;
- sitemap obsahuje jen skutečně vygenerované routy a jazykové alternativy.

Nepřekládat identifikátory, URI, DOI, JSON klíče, názvy schémat, názvy souborů vyžadované toolingem ani strojové hodnoty.

## Jazykový přepínač

Přepínač má vést na ekvivalentní stránku, pokud existuje. Pokud překlad ekvivalentní stránky ještě neexistuje, nabídne český nebo anglický přehled a nesmí odkazovat na neexistující URL. Odkaz musí mít přístupný text a jasně deklarovaný jazyk cíle.

## Strojově čitelné artefakty

ARD, ai-catalog, JSON-LD, CodeMeta a další exporty zůstávají kanonicky identifikovány stejně. Lokalizované `name`/`description` lze doplnit jazykově označenými alternativami, pokud to daný formát dovoluje. `llms.txt` a `llms-full.txt` mohou mít samostatné české varianty. Žádná lokalizace nesmí měnit strojový význam nebo licenční rozsah.

## Build

`scripts/build.py` nyní generuje anglický web do `build/site/` a samostatný český strom do `build/site/cs/`. České routy zahrnují přehled, katalog metrik, všech 12 detailů metrik a katalog metod. Publikační stránka zatím nemá český ekvivalent a není do české navigace přidána.

České stránky se vykreslují výhradně z `locales/cs/`; chybějící překlad se nenahrazuje anglickým textem. Generátor přidává `lang=cs`, self-referencing canonical, obousměrné `hreflang` vůči existujícím anglickým ekvivalentům, české jazykové přepínače, lokalizované JSON exporty a české `llms.txt` / `llms-full.txt`. Sitemap obsahuje české routy a jazykové alternativy.

CI ověřuje existenci českých rout, jazykové atributy, canonical/hreflang a přítomnost českých URL v sitemap. Zatím není nasazeno. ARD, ai-catalog a CodeMeta vyžadují samostatné metadata review; česká publikační routa čeká na překlad paperu.