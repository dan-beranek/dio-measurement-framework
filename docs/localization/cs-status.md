# Česká lokalizace DIO-MF – aktuální stav

**Pracovní větev:** `localization/czech-edition`  
**Výchozí větev:** `main`  
**Kontrola:** 13. 12. 2026  
**Stav:** český zdrojový web a publikační routy jsou implementovány a ověřovány v CI; nasazení záměrně neproběhlo.

## Pokrytí

| Oblast | Stav | Poznámka |
|---|---|---|
| Lokalizační architektura | hotovo pro aktuální rozsah | Oddělené `locales/cs/` soubory navázané na stabilní ID; anglická kanonická data zůstávají beze změny. |
| Úvodní texty a metodický princip | hotovo | `locales/cs/framework.json`; princip a základní texty se vykreslují na českém webu. |
| Metrické specifikace | 12/12 | `locales/cs/metric-specifications.json`; přeloženy textové části všech specifikací, zachovány ID, slugy, stavy, pořadí, vztahy, typy rovnic, LaTeX a symboly. |
| Metody | 12/12 | `locales/cs/methods.json`; názvy, kategorie, popisy a upozornění přeloženy, vzorce a vazby `used_by` zachovány. |
| Český web | 18 HTML rout | Přehled, katalog metrik, 12 detailů metrik, metody, rozcestník publikací, strukturovaný přehled a úplný text. |
| Publikační metadata | hotovo pro českou variantu 0.1.0 | Tři české publikační routy odpovídají anglickému záznamu 0.1.0; nejde o novou verzi ani nové DOI. |
| Paper Revision 10 | úplný český zdrojový překlad | `publications/DIO-MF-Preprint-Draft-0.1.0-Revision-10.cs.md`; všech 11 číslovaných kapitol, abstrakt, literatura, příloha a poznámka k verzi. |
| Rovnice a odkazy | strukturálně ověřeno | 12 kanonických rovnic porovnáno s JSON specifikacemi; 9 DOI zachováno; počet tabulek a blokových rovnic odpovídá originálu. |
| CMPA a demonstrace | částečně | Český překlad README demonstrace CMPA 1.0.3 existuje v `docs/localization/cmpa-case-002-v1.0.3.cs.md`; celý protokol CMPA je přeložen v paperu. Obecná dokumentace CMPA a další demonstrace čekají na překlad. |
| README a dokumentace | částečně | `README.cs.md` je český přehled, nikoli úplný překlad README. Přeloženy jsou publikační workflow a kontrola práv. Další dokumentace čeká na překlad. |
| Jazykové SEO | hotovo pro generované routy | `lang=cs`, self-canonical, obousměrné `hreflang`, `inLanguage=cs`, sitemap s jazykovými alternativami a české `llms.txt` / `llms-full.txt`. |
| ARD, ai-catalog, CodeMeta a úplná metadata | čeká na review | Strojové identifikátory a význam se nemění; samostatná kontrola jazykových metadat ještě není dokončena. |
| České PDF/LaTeX | nedokončeno | Zatím nebyl vytvořen ani ověřen český PDF export. Vyžaduje samostatnou kontrolu fontů, diakritiky, sazby a rovnic. |

## Publikační routy

- `/cs/publications/` – český rozcestník;
- `/cs/publications/dio-measurement-framework/0.1.0/` – strukturovaný přehled;
- `/cs/publications/dio-measurement-framework/0.1.0/full-text/` – úplný český text rukopisu.

Renderer je v `scripts/build_czech_publication.py`. Standardní build je dvoukrokový:

```sh
python scripts/build.py
python scripts/build_czech_publication.py
```

Oba kroky jsou zapojeny do CI a do workflow GitHub Pages. Publikační jazyková varianta zachovává verzi 0.1.0, původní DOI, identifikátory a kanonický anglický záznam.

## Metodologická a překladová omezení

- Zařazení metriky do katalogu neznamená empirickou validaci.
- CMPA je analytická vrstva, nikoli další metrika, žebříček nebo kompozitní index.
- Syntetická reprodukovatelnost demonstrace CMPA neprokazuje empirickou validitu ani převahu nad expertní kontrolou.
- Překlad nesmí rozšiřovat sílu tvrzení originálu ani měnit stav zralosti metrik.
- Neexistující nebo nepřeložený obsah se nenahrazuje anglickým textem vydávaným za češtinu.
- Terminologie paperu a katalogu musí zůstat jednotná; názvy metrik jsou harmonizovány s `locales/cs/metric-specifications.json`.

## CI a větev

Poslední plně úspěšný CI běh pro obsah českého paperu a publikační renderer: [49113568841](https://github.com/dan-beranek/dio-measurement-framework/actions/runs/49113568841). Ověřil unit testy, generování českých publikačních rout, zachování kanonických rovnic a DOI, CMPA demonstraci, exportní kontroly a frontend build.

Větev `localization/czech-edition` je při posledním porovnání **75 commitů napřed a 0 pozadu** vůči `main`. PR není otevřen.

## Co zůstává

1. Dokončit překlad dalších dokumentů, plného README a AI editorial pipeline.
2. Přeložit obecnou dokumentaci CMPA a další verze demonstrací.
3. Provést úplné review ARD, ai-catalog, JSON-LD, CodeMeta a dalších strojových metadat.
4. Rozhodnout, zda je pro českou verzi potřeba PDF/LaTeX; pokud ano, vytvořit pracovní export a provést typografické QA.
5. Provést závěrečné jazykové a odborné review celého českého webu a paperu před případným PR.

## Publikační a provozní stav

Nic nebylo nasazeno. Nebyl otevřen ani sloučen PR, nebyl vytvořen GitHub Release, Zenodo deposit ani nové DOI. Licence softwaru nebyla změněna. Nasazení zůstává pod samostatným rights-review gate.
