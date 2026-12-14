# Syntetická demonstrace CMPA DIO-MF v1.0.1

Jde o pevně definovanou a reprodukovatelnou demonstraci protokolu. Všechna data jsou syntetická. Verze 1.0.1 opravuje oddělení mezi platností přiřazení reprezentace k referentu a intervaly platnosti tvrzení obsažených v reprezentaci. Verze 1.0.0 zůstává beze změny jako předchozí archiv.

**Adresář v repozitáři:** [DIO-MF CMPA Demonstration 1.0.1](https://github.com/dan-beranek/dio-measurement-framework/tree/archive%2Fcmpa-case-002-v1.0.0-revision-5/demonstrations/cmpa-case-002/v1.0.1/)

## Spuštění reprodukce

Z tohoto adresáře spusťte:

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.1.py
```

Příkaz načte všechny tři testovací případy a commitnutý referenční JSON s očekávanými výstupy. Znovu vytvoří výstupy metrik a osm strukturovaných diagnostických záznamů pro každý scénář, poté porovná úplná uspořádaná pole diagnostických záznamů včetně referencí na důkazy. Spustí také regresní test časového oddělení identity pro pozitivní, negativní a případ chybějícího mapování. Je potřeba pouze standardní knihovna Pythonu.

Volitelný příkaz pro správce `python reproduce_DIO-MF-CMPA-Case-002-v1.0.1.py --write-expected` záměrně znovu generuje soubor očekávaných výstupů po vědomé změně protokolu nebo testovacích dat. Nejde o příkaz pro běžné ověřování.

## Regresní test časového oddělení identity

Ve všech třech testovacích případech platí:

- `ASG-A-OLD` zůstává potvrzené a přiřazené k `REF-A` prostřednictvím nezávislého kotevního důkazu;
- záznam přiřazení neobsahuje `valid_from` ani `valid_to`, protože testovací případ nestanovuje časově omezené přiřazení;
- strukturální a narativní tvrzení o North Research Institute si zachovávají vlastní interval od 1. 1. 2022 do 31. 12. 2024;
- deklarovaný dotaz na aktuální afiliaci se vyhodnocuje k 1. 2. 2025, tedy po skončení platnosti těchto tvrzení;
- `REP-A-CURRENT` poskytuje aktuální tvrzení o afiliaci k South University pro tentýž referent, zatímco tvrzení s ukončenou platností o North Research Institute v `REP-A-OLD` není považováno za aktuální důkaz.

Časové razítko `recorded_at` v záznamu přiřazení je 2025-02-02T10:00:00Z, tedy jeden den po kontextu dotazu. Jde o metadata retrospektivního posouzení; testovací případ netvrdí, že tento záznam byl systému vyhledávání dostupný dne 1. 2. 2025. Regresní test zachovává oddělení platnosti tvrzení, platnosti přiřazení, kontextu pozorování a času záznamu.

## Diagnostika DE–ERQ

Kandidát DE s nejvyšší pravděpodobností odpovídá reprezentaci na prvním místě pořadí ERQ; pořadí se tedy shodují. Nesoulad se týká vztahu mezi kandidátem preferovaným systémem a následně adjudikovanou relevancí této reprezentace pro dotaz. Entropie DE popisuje rozdělení kandidátů a sama diagnózu relevance neurčuje. V testovacím případu s chybějícím mapováním zůstává diagnóza relevance nejvýše postaveného kandidáta nevyřešená, protože chybí dopředné mapování kandidáta na reprezentaci, přestože opačný ukazatel zůstává.

## Opětovné sestavení artefaktů balíčku

Pro záměrné přegenerování očekávaného výstupu a následné sestavení manifestu a ZIP balíčku spusťte:

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.1.py --write-expected
python reproduce_DIO-MF-CMPA-Case-002-v1.0.1.py
python build_DIO-MF-CMPA-Demonstration-v1.0.1.py
```

Builder vytvoří SHA-256 manifest datových souborů a deterministický ZIP. Manifest ze seznamu hashů vylučuje sebe sama a ZIP; ZIP obsahuje datové soubory a manifest. Pořadí položek ZIP a časová razítka jsou pevně stanovena, aby opakovaná sestavení byla deterministická.

## Rozsah a omezení

Balíček je syntetickou demonstrací protokolu. Neposkytuje empirickou validaci dvanácti metrik, kalibraci pravděpodobností, reliabilitu mezi analytiky, prediktivní validitu, kauzální účinky ani důkaz převahy CMPA nad expertní kontrolou. Demonstruje explicitní typované propojení, diagnostiku citlivou na důkazy a výše popsané časové oddělení.
