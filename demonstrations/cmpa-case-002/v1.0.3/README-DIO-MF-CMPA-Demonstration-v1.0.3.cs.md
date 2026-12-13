# Syntetická demonstrace CMPA DIO-MF v1.0.3

Jde o pevně definovanou a reprodukovatelnou demonstraci protokolu. Všechna data jsou syntetická. Verze 1.0.3 odstraňuje nepodložené časové meze na úrovni přiřazení ze všech čtyř přiřazení A v každém scénáři: ze starého profilu, obou kopií odvozených z provenience zdroje a aktuálního profilu. Intervaly platnosti na úrovni tvrzení zůstávají zachovány přímo u příslušných tvrzení.

**Cesta v repozitáři:** `demonstrations/cmpa-case-002/v1.0.3/`

## Spuštění reprodukce

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.3.py
```

Příkaz načte všechny tři testovací případy (fixtures) a verzovaný referenční JSON s očekávanými výstupy. Znovu vytvoří výstupy metrik a osm strukturovaných diagnostických záznamů pro každý scénář, porovná úplná uspořádaná pole diagnostických záznamů a spustí regresní test časového oddělení identity nad pozitivním, negativním a případem chybějícího mapování. Nejsou potřeba žádné externí balíčky; postačuje standardní knihovna Pythonu.

Volitelný příkaz pro správce `python reproduce_DIO-MF-CMPA-Case-002-v1.0.3.py --write-expected` záměrně znovu vytvoří soubor očekávaných výstupů po vědomé změně protokolu nebo testovacích dat. Nejde o příkaz pro běžné ověřování.

## Oddělení času přiřazení a tvrzení

U přiřazení `ASG-A-OLD`, `ASG-A-COPY-1`, `ASG-A-COPY-2` a `ASG-A-CURRENT` testovací případy netvrdí hodnotu `valid_from` ani `valid_to` na úrovni přiřazení. Dostupné důkazy samostatně neprokazují časově ohraničené mapování reprezentace na referent:

- staré a aktuální přiřazení A vycházejí z nezávislé syntetické identity;
- obě kopie zůstávají kandidátními přiřazeními, jejichž podkladem je pouze odvození z provenience zdroje;
- historické intervaly North Research Institute a aktuální intervaly South University zůstávají u příslušných záznamů tvrzení.

Dotaz se vyhodnocuje k datu 1. 2. 2025. Platnost starých tvrzení o afiliaci k North Research Institute do té doby skončila, zatímco tvrzení o South University v `REP-A-CURRENT` jsou platná. U obou tvrzení o afiliaci B zůstává `valid_from: 2022-01-01` a není uvedeno `valid_to`; toto datum popisuje tvrzenou afiliaci, nikoli začátek přiřazení identity B. Nezávislá identita B podporuje pouze rozlišení referentu. Proto ve všech třech scénářích chybí `valid_from` a `valid_to` přiřazení `ASG-B-CURRENT`. Hodnoty `recorded_at` v záznamech přiřazení (2025-02-02T10:00:00Z) jsou metadata retrospektivního posouzení zaznamenaná později, nikoli informace dostupné systému vyhledávání v okamžiku dotazu.

## Diagnostika DE–ERQ

Kandidát DE s nejvyšší pravděpodobností odpovídá reprezentaci na prvním místě pořadí ERQ; pořadí se tedy shodují. Nesoulad se týká vztahu mezi kandidátem preferovaným systémem a relevancí této reprezentace pro dotaz podle následného posouzení. Entropie DE popisuje rozložení kandidátů a sama neurčuje diagnózu relevance. V testovacím případu s chybějícím mapováním zůstává diagnostika relevance nejvýše postaveného kandidáta nevyřešená, protože chybí přímé mapování kandidáta na reprezentaci, přestože opačný odkaz existuje.

## Rozsah a omezení

Balíček představuje syntetickou demonstraci protokolu. Neposkytuje empirickou validaci dvanácti metrik, kalibrace pravděpodobností, shody mezi analytiky, prediktivní validity, kauzálních účinků ani převahy CMPA nad expertní kontrolou. Demonstruje explicitní typované vazby, diagnostiku citlivou na důkazy a výše popsané časové oddělení.
