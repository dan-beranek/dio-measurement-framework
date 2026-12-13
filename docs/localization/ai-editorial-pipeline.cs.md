# AI-asistovaná redakční pipeline DIO-MF

## Účel a hranice pravomocí

AI je redakční nástroj, nikoli autonomní autor, validátor výzkumu, kontrolor práv nebo vydavatel. Pipeline odděluje deterministickou extrakci důkazů od tvorby textu s podporou modelu a nezávislé kritické kontroly. Nevolá poskytovatele AI, nepublikuje stránku, nevytváří release, neukládá materiály do Zenodo ani nepřiděluje DOI.

Kanonické záznamy JSON zůstávají zdrojem pravdy pro metodologické definice, specifikace metrik a metod, reference, rovnice, stavy a publikační stav.

## Fáze

1. **Deterministické vytvoření důkazů.** Spusťte `python scripts/editorial_pipeline.py build-evidence`. Výstup v `build/evidence/` obsahuje validované kanonické záznamy, SHA-256 digesty zdrojů a schémat, stavy metrik a rovnice, hranice publikačního stavu, povolené třídy tvrzení a redakční omezení. Je reprodukovatelný a neobsahuje prózu generovanou modelem.
2. **AI redakční průchod.** Předejte balíček důkazů a `schemas/editorial-draft.schema.json` schválenému adaptéru poskytovatele. Požadujte podstatnou redakční úpravu rukopisu, nikoli mechanické spojení polí JSON. Vyžadujte strukturovaný redakční protokol změn a inventář tvrzení, jehož reference na zdroje lze dohledat v souborech balíčku důkazů. Model musí zachovat chráněné invarianty a nesmí si vymýšlet empirické výsledky, validaci, kauzalitu, velikosti vzorků, benchmarky, citace ani provozní připravenost. Hypotézy musí být označeny jako hypotézy. Model musí zachovat omezení a nevyřešené otázky specifikace.
3. **Automatizovaná validace návrhu.** Uložte výstup modelu jako dokument JSON odpovídající redakčnímu schématu a spusťte:
   ```sh
   python scripts/editorial_pipeline.py validate-draft \
     --evidence build/evidence/dio-mf-evidence.json \
     --draft editorial/draft.json
   ```
   Validátor kontroluje vazbu na balíček, přesný snímek chráněných invariantů, třídy tvrzení, reference na zdroje a přítomnost kanonického textu rovnic. Neprokazuje, že je text pravdivý nebo že citace věcně podporují tvrzení.
4. **Nezávislá kritická kontrola.** Kontrolor odlišný od jmenovaného autora hodnotí strukturu argumentace, metody, validitu konstruktů, operacionalizaci, interpretaci rovnic, hranice důkazů, opomenutí, přehnaná tvrzení a každé uvedené tvrzení. Kontrolor vytvoří samostatný artefakt JSON odpovídající `schemas/editorial-review.schema.json`. Každé tvrzení v návrhu musí obdržet podložené rozhodnutí; nevyřešené kritické nebo závažné nálezy blokují kladné hodnocení. Kontrola je navázána na přesné digesty důkazů a návrhu:
   ```sh
   python scripts/editorial_pipeline.py validate-review \
     --evidence build/evidence/dio-mf-evidence.json \
     --draft editorial/draft.json \
     --review reviews/critical-review.json
   ```
5. **Autorská revize a schválení.** Autor vyřeší nálezy a zkontroluje finální rukopis, mapu zdrojů, protokol změn a kontrolní posudek. AI ani nezávislý kontrolor nemohou schválit publikaci jménem autora. Explicitní souhlas autora zaznamenejte v procesu vydání, který je pod lidskou kontrolou.
6. **Publikační brány.** Teprve po autorském schválení lze publikační manifest záměrně převést do odpovídajících stavů připravenosti nebo vydání. Stávající Rights Review zůstává nezávislou branou specifickou pro každý cíl. Stávající procesy Pages, GitHub Release, PDF a Zenodo si zachovávají samostatné rozsahy. AI nesmí měnit stav vydání, schvalovat Rights Review, vytvářet GitHub Release, publikovat stránku, provádět deposit ani přidělovat DOI.

## Struktura artefaktů

- `build/evidence/dio-mf-evidence.json` — dočasný deterministický balíček důkazů; znovu jej generujte z kanonických zdrojů.
- `editorial/draft.json` — verzovaný návrh rukopisu vytvořený AI, protokol změn a inventář tvrzení; deterministický build jej nikdy nepřepisuje.
- `reviews/critical-review.json` — nezávislá kontrola navázaná na přesné hashe návrhu a důkazů.
- `manuscript/` — autorem schválený zdroj rukopisu, oddělený od generovaných důkazů a návrhů modelu.
- `build/site/` — generovaný veřejný web, naplňovaný pouze prostřednictvím stávajícího explicitního stavu vydání a bran Rights Review.

Do těchto artefaktů neukládejte tajné klíče poskytovatelů, surové přihlašovací údaje, skryté řetězce uvažování ani nepotřebná osobní nebo klientská data.

## Hranice integrace poskytovatele

Aktuální `api-integr-runner` je zamýšlen jako centrální vykonávací vrstva, jeho README však uvádí, že adaptér OpenAI a předávání úloh mezi repozitáři nejsou implementovány a že se čeká na nastavení `OPENAI_API_KEY`. Tento repozitář proto poskytuje pouze kontrakty vstupů a výstupů nezávislé na poskytovateli a lokální validátory. CI neprovádí žádná volání poskytovatelů.

Až bude runner připraven, měl by přijímat úzce vymezený požadavek na úlohu obsahující repozitář/ref, digest artefaktu s důkazy, požadovanou fázi, verzi výstupního schématu a omezené limity tokenů a rozpočtu. Měl by načíst artefakt důkazů z povoleného repozitáře/ref, zavolat výslovně povolený adaptér, validovat odpověď proti verzovanému schématu a vrátit artefakt návrhu spolu s metadaty využití. Přihlašovací údaje poskytovatele zůstávají pouze v úložišti tajných údajů runneru. Každé zpoplatněné spuštění musí zahájit samostatná explicitní akce operátora.

## Co je a není automatizováno

| Schopnost | Aktuální stav |
|---|---|
| Validace kanonických dat a deterministický build | Implementováno |
| Balíček důkazů s hashi zdrojů a schémat a chráněnými invarianty | Implementováno v této změně |
| Generování a redakce rukopisu pomocí AI | Nepřipojeno; vyžaduje nastavení poskytovatele |
| Smlouva pro redakční protokol změn a dohledatelnost tvrzení | Schéma a validace implementovány |
| Artefakt nezávislé kritické kontroly a audit tvrzení | Schéma a validace implementovány; kontrolor zůstává člověkem a nezávislou osobou |
| Sémantické posouzení pravdivosti tvrzení a podpory zdrojem | Vyžaduje lidskou kontrolu; validátor kontroluje dohledatelnost, nikoli pravdivost |
| Autorské schválení | Pouze člověk |
| Rights Review a přechod stavu vydání | Stávající nezávislé brány; pod lidskou kontrolou |
| Publikace, přidělení DOI a archivní deposit | Mimo AI pipeline; samostatné existující workflow |

## Bezpečnost a náklady

Tato pipeline nečte žádné přihlašovací údaje. Nepoužívá síťové připojení ani neprovádí zpoplatněné požadavky poskytovatele. Nepředávejte centrálnímu runneru libovolné příkazy workflow, kód, tajné údaje ani neomezené externí vstupy. Před povolením živých běhů definujte dobu uchovávání promptů a odpovědí poskytovatele.
