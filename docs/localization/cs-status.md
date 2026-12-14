# Česká lokalizace DIO-MF – aktuální stav

**Pracovní větev:** `localization/czech-edition`  
**Výchozí větev:** `main`  
**Kontrola:** 14. 12. 2026  
**Stav:** česká lokalizace je sloučena do `main` a nasazena přes GitHub Pages dne 14. 12. 2026.

## Pokrytí

| Oblast | Stav | Poznámka |
|---|---|---|
| Lokalizační architektura | hotovo pro aktuální rozsah | Oddělené `locales/cs/` soubory navázané na stabilní ID; anglická kanonická data zůstávají beze změny. |
| Úvodní texty a metodický princip | hotovo | `locales/cs/framework.json`; princip a základní texty se vykreslují na českém webu. |
| Metrické specifikace | 12/12 | `locales/cs/metric-specifications.json`; přeloženy textové části všech specifikací, zachovány ID, slugy, stavy, pořadí, vztahy, typy rovnic, LaTeX a symboly. |
| Metody | 12/12 | `locales/cs/methods.json`; názvy, kategorie, popisy a upozornění přeloženy, vzorce a vazby `used_by` zachovány. |
| Český web | 18 HTML rout | Přehled, katalog metrik, 12 detailů metrik, metody, rozcestník publikací, strukturovaný přehled a úplný text. |
| Publikační metadata | hotovo pro českou variantu 0.1.0 | Tři české publikační routy odpovídají anglickému záznamu 0.1.0; strukturovaný přehled zobrazuje všech devět kanonických bibliografických záznamů. Anglický preprint má PDF-only Zenodo DOI `10.5281/zenodo.25141904`; lokalizace nepřiděluje nový DOI. |
| Paper Revision 10 | úplný český zdrojový překlad | `publications/DIO-MF-Preprint-Draft-0.1.0-Revision-10.cs.md`; všech 11 číslovaných kapitol, abstrakt, literatura, příloha a poznámka k verzi. |
| Rovnice a odkazy | ověřeno | Všech 10 kanonických nenulových LaTeX výrazů porovnáno přesně s JSON specifikacemi; explicitní `null` pro GAS a ABI zachováno; 8 DOI a jeden bibliografický URL odkaz, počet tabulek a blokových rovnic odpovídá originálu. |
| České PDF a LaTeX | CI ověřeno | XeLaTeX vytvořil české PDF i samostatný `.tex`; kontrola ověřila české metadata, fonty, diakritiku, front matter, obsah a přítomnost metrik. Artefakt: [workflow 49116805470](https://github.com/dan-beranek/dio-measurement-framework/actions/runs/49116805470). |
| CMPA a demonstrace | 4/4 průvodce | Česká dokumentace verzí demonstrace 1.0.0–1.0.3 je v `docs/localization/`; protokol CMPA je přeložen v paperu. JSON fixtures a reprodukční skripty zůstávají strojovými artefakty beze změny. |
| README a dokumentace | hotovo pro hlavní dokumenty | `README.cs.md` je úplný překlad README; `README.cs-overview.md` zachovává stručný přehled. Přeloženy jsou publishing, Rights Review, návrh skupin assetů a AI editorial pipeline. |
| Jazykové SEO | hotovo pro generované routy | `lang=cs`, self-canonical, obousměrné `hreflang`, `inLanguage=cs`, sitemap s jazykovými alternativami a české `llms.txt` / `llms-full.txt`. |
| Strojová metadata | částečně zkontrolováno | JSON-LD používá jazyk stránky, sitemap obsahuje obousměrné jazykové alternativy a české `llms.txt` / `llms-full.txt` odkazují na publikaci. `codemeta.json`, `CITATION.cff` a `.zenodo.json` zůstávají kanonickými metadaty zdrojového repozitáře; jejich strojové hodnoty se nepřekládají. V repozitáři není zdroj `ard.json` ani `ai-catalog.json`, proto pro ně nebyla vytvořena fiktivní lokalizace. |

## Publikační routy

- `/cs/publications/` – český rozcestník;
- `/cs/publications/dio-measurement-framework/0.1.0/` – strukturovaný přehled;
- `/cs/publications/dio-measurement-framework/0.1.0/full-text/` – úplný český text rukopisu.

Renderer je v `scripts/build_czech_publication.py`. Standardní webový build je dvoukrokový:

```sh
python scripts/build.py
python scripts/build_czech_publication.py
```

Druhý krok doplní tři české publikační routy, navigaci, jazykové alternativy v anglických publikačních stránkách, českou sitemap a odkazy v českých `llms.txt` / `llms-full.txt`. Zároveň připraví `build/cs-full-text.md` a jeho zdroj pro PDF/LaTeX export.

## PDF a LaTeX

Workflow `.github/workflows/build-preprint.yml` nyní sestavuje vedle anglického exportu také:

- `DIO-MF-v0.1.0-Czech-Full-Text.pdf`;
- `DIO-MF-v0.1.0-Czech-Full-Text.tex`;
- připravený český zdroj `cs-full-text-source.md` a normalizovaný `cs-full-text.md`.

Český export používá `lang=cs`, `pdflang={cs}`, Libertinus fonty, český front-matter filtr a české PDF metadata. Kontrola ověřuje jazyk úvodní strany, obsah, začátek textu, font, metadata, identifikátory metrik a poznámku o reprodukovatelnosti. Artefakt je uložen v [GitHub Actions běhu 49116805470](https://github.com/dan-beranek/dio-measurement-framework/actions/runs/49116805470). PDF ani LaTeX nejsou commitnuté do repozitáře ani nasazené na web. Anglický PDF preprint je samostatně archivován v Zenodo pod DOI `10.5281/zenodo.25141904`; český export není samostatným depositem.

## Metodologická a překladová omezení

- Zařazení metriky do katalogu neznamená empirickou validaci.
- CMPA je analytická vrstva, nikoli další metrika, žebříček nebo kompozitní index.
- Syntetická reprodukovatelnost demonstrace CMPA neprokazuje empirickou validitu ani převahu nad expertní kontrolou.
- Překlad nesmí rozšiřovat sílu tvrzení originálu ani měnit stav zralosti metrik.
- Neexistující nebo nepřeložený obsah se nenahrazuje anglickým textem vydávaným za češtinu.
- Terminologie paperu a katalogu musí zůstat jednotná; názvy metrik jsou harmonizovány s `locales/cs/metric-specifications.json`.

## CI a větev

- [CI běh 49210401075](https://github.com/dan-beranek/dio-measurement-framework/actions/runs/49210401075) – úspěšný; ověřil JSON, lokalizační kontrakty, unit testy, české publikační routy, sitemap, discovery výstupy a frontend build.
- [PDF/LaTeX běh 49210400974](https://github.com/dan-beranek/dio-measurement-framework/actions/runs/49210400974) – úspěšný; anglický i český PDF/LaTeX export prošly kontrolami a artefakt byl nahrán.
- [GitHub Pages běh 49210962707](https://github.com/dan-beranek/dio-measurement-framework/actions/runs/49210962707) – úspěšný; Rights Review, build i deploy dokončeny.

[Pull request #47](https://github.com/dan-beranek/dio-measurement-framework/pull/47) byl sloučen 14. 12. 2026 squash merge do `main`. Merge commit: `a5be58c207dddd28eca1d1eb3d6a6491d237ec9b`.

## Co zůstává

1. Vizuální screenshotová kontrola webu v běžném prohlížeči nebyla v automatizovaném prostředí dostupná: Chromium navigaci blokoval správce prostředí. Byl ověřen vygenerovaný HTML artefakt, jazykové a canonical metadata, interní odkazy a CSS; nasazení GitHub Pages skončilo úspěšně. Český PDF byl navíc vyrenderován a vizuálně zkontrolován.
2. Potvrdit, zda ARD a ai-catalog patří do tohoto repozitáře, nebo do samostatné webové vrstvy. V tomto repozitáři nejsou jejich zdrojové soubory.
3. Historické rukopisy Revision 5–7 a red-team odpovědi uvnitř neměnných demonstračních archivů zůstávají v původní angličtině. Aktivní Revision 10 i všechny čtyři README demonstračních verzí jsou přeloženy; historické snapshoty se nemění, aby se zachovala jejich archivní integrita. Jejich překlad by byl samostatným odvozeným artefaktem, nikoli součástí aktuální lokalizace.

## Publikační a provozní stav

Česká lokalizace byla sloučena PR #47 a nasazena prostřednictvím GitHub Pages. Deployment `49210962707` je úspěšný; cílový web je [method.danielberanek.cz](https://method.danielberanek.cz/). Tato práce nevytvořila GitHub Release, nový Zenodo deposit ani nové DOI. Již publikovaný PDF-only záznam preprintu `10.5281/zenodo.25141904` zůstává nezměněn. Licence softwaru nebyla změněna.
