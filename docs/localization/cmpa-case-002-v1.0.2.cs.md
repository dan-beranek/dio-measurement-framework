# Syntetická demonstrace CMPA DIO-MF v1.0.2

Jde o pevně definovanou a reprodukovatelnou demonstraci protokolu. Všechna data jsou syntetická. Verze 1.0.2 odstraňuje nepodložené časové meze na úrovni přiřazení ze všech čtyř přiřazení A v každém testovacím případu: ze starého profilu, obou kopií odvozených z linie původu zdroje a aktuálního profilu. Intervaly platnosti na úrovni tvrzení zůstávají zachovány přímo u samotných tvrzení.

**Cesta v repozitáři:** `demonstrations/cmpa-case-002/v1.0.2/`

## Spuštění reprodukce

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.2.py
```

Příkaz načte všechny tři testovací případy a commitnutý referenční JSON s očekávanými výstupy. Znovu vytvoří výstupy metrik a osm strukturovaných diagnostických záznamů pro každý scénář, porovná úplná uspořádaná pole diagnostických záznamů a spustí regresní test časového oddělení identity nad pozitivním, negativním a případem chybějícího mapování. Je potřeba pouze standardní knihovna Pythonu.

Volitelný příkaz pro správce `python reproduce_DIO-MF-CMPA-Case-002-v1.0.2.py --write-expected` záměrně znovu generuje soubor očekávaných výstupů po vědomé změně protokolu nebo testovacího případu. Nejde o příkaz pro běžné ověřování.

## Oddělení času přiřazení a tvrzení

U přiřazení `ASG-A-OLD`, `ASG-A-COPY-1`, `ASG-A-COPY-2` a `ASG-A-CURRENT` testovací případy netvrdí `valid_from` ani `valid_to` na úrovni přiřazení. Dostupné důkazy samostatně neprokazují časově ohraničené mapování reprezentace na referent:

- staré a aktuální přiřazení A vycházejí z nezávislého syntetického kotevního důkazu identity;
- obě kopie zůstávají kandidátními přiřazeními, jejichž podkladem je pouze odvození z linie původu zdroje;
- historické intervaly North Research Institute a aktuální intervaly South University zůstávají u příslušných záznamů tvrzení.

Dotaz se vyhodnocuje k 1. 2. 2025. Platnost starých tvrzení o afiliaci k North Research Institute do té doby skončila, zatímco tvrzení o South University v `REP-A-CURRENT` jsou platná. Hodnoty `recorded_at` v záznamech přiřazení (2025-02-02T10:00:00Z) jsou pozdější metadata retrospektivního posouzení, nikoli informace předané systému vyhledávání v okamžiku dotazu.

## Diagnostika DE–ERQ

Kandidát DE s nejvyšší pravděpodobností odpovídá reprezentaci na prvním místě pořadí ERQ; pořadí se tedy shodují. Nesoulad se týká vztahu mezi kandidátem preferovaným systémem a adjudikovanou relevancí této reprezentace pro dotaz. Entropie DE popisuje rozdělení kandidátů a sama diagnózu relevance neurčuje. V testovacím případu s chybějícím mapováním zůstává diagnóza relevance nejvýše postaveného kandidáta nevyřešená, protože chybí dopředné mapování kandidáta na reprezentaci, přestože opačný ukazatel zůstává.

## Rozsah a omezení

Balíček je syntetickou demonstrací protokolu. Neposkytuje empirickou validaci dvanácti metrik, kalibraci pravděpodobností, reliabilitu mezi analytiky, prediktivní validitu, kauzální účinky ani důkaz převahy CMPA nad expertní kontrolou. Demonstruje explicitní typované propojení, diagnostiku citlivou na důkazy a výše popsané časové oddělení.
