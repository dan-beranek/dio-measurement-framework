# Syntetická demonstrace CMPA DIO-MF v1.0.0

Tento balíček je pevně definovanou a reprodukovatelnou demonstrací protokolu. Všechna data jsou syntetická.

**Neměnný veřejný archiv:** [adresář demonstrace CMPA v1.0.0](https://github.com/dan-beranek/dio-measurement-framework/tree/14c145c12fe24b9ecf0be21e6b7e2db707956ff2/demonstrations/cmpa-case-002/v1.0.0/) (commit `14c145c12fe24b9ecf0be21e6b7e2db707956ff2`).

## Spuštění

Z adresáře obsahujícího testovací případy, očekávaný výstup a skript spusťte přesně tento příkaz:

```bash
python reproduce_DIO-MF-CMPA-Case-002-v1.0.0.py
```

Příkaz načte všechny tři JSON testovací případy a přiložený referenční soubor očekávaných výstupů (golden expected-output). Znovu vytvoří párovou matici SCI a agregace, normalizovanou DE, metriky pořadí ERQ a osm strukturovaných diagnostických záznamů pro každý scénář. Poté porovná úplné uspořádané diagnostické záznamy s referenčním výstupem, včetně každé položky `evidence_refs`, propojeného identifikátoru, ID pravidla, interpretace a pole vymezujícího, co z pozorování nelze vyvozovat. Při jakémkoli rozdílu skončí s nenulovým návratovým kódem. Je potřeba pouze standardní knihovna Pythonu.

Volitelný příkaz pro správce `python reproduce_DIO-MF-CMPA-Case-002-v1.0.0.py --write-expected` záměrně přepíše soubor očekávaných výstupů po změně protokolu. Nejde o ověřovací příkaz a neměl by se používat při běžné reprodukci.

## Nesoulad relevance nejvyššího kandidáta DE–ERQ

Rozdělení kandidátů DE je definováno nad hypotézami přiřazení. Každá hypotéza se explicitně propojuje s reprezentací prostřednictvím `assignment_hypothesis_id` a `representation_id`; ERQ následně řadí tuto reprezentaci. V tomto testovacím případu se kandidát DE s pravděpodobností 0,95 `ASG-B-CURRENT` mapuje na `REP-B-CURRENT` (pořadí ERQ 1, relevance 0). Kandidát s pravděpodobností 0,05 `ASG-A-CURRENT` se mapuje na `REP-A-CURRENT` (pořadí ERQ 2, relevance 1). Pravidlo DE–ERQ vydává stav `supported` v pozitivním i negativním důkazním stavu, ale `unresolved` v regresním případu chybějícího mapování.

Kandidát DE s nejvyšší pravděpodobností odpovídá reprezentaci na prvním místě v ERQ; pořadí se tedy shodují. Nesoulad se týká vztahu mezi kandidátem preferovaným systémem a posouzenou relevancí této reprezentace pro dotaz. Pravidlo vyhodnocuje jediného kandidáta s nejvyšší pravděpodobností, jeho explicitní mapování na reprezentaci, přítomnost reprezentace ve výsledcích ERQ a její adjudikované posouzení relevance. Entropie DE popisuje rozdělení kandidátů a sama diagnózu neurčuje; kandidát s nižší pravděpodobností, ale vyšší relevancí, je uveden pouze jako kontext.

## Regresní test chybějícího mapování

Třetí testovací případ zachovává stejné pravděpodobnosti kandidátů, normalizovanou DE, pořadí ERQ, posouzení relevance, hodnoty metrik a výsledek ERQ specifický pro dotaz jako pozitivní případ. Odstraňuje pouze hranu `ASG-B-CURRENT.representation_id` na straně kandidáta. Opačný ukazatel `REP-B-CURRENT.assignment_hypothesis_id` zůstává zachován, aby se ověřilo, že pravidlo neodvodí chybějící dopředné mapování z opačného odkazu. Očekávaná diagnóza relevance nejvyššího kandidáta je `unresolved`, nikoli `supported`.

## Kontrast dvojice důkazních stavů

- Pozitivní: `referent_merge = supported`; `ASG-B-CURRENT` je potvrzeno jako `REF-B` na základě nezávislého kotevního důkazu identity.
- Negativní: `referent_merge = unresolved`; kotevní důkaz chybí a druhý testovací případ výslovně zaznamenává `ASG-B-CURRENT` jako sporné a `HYP-B-UNRESOLVED`.
- Pozitivní a negativní případ: shluk vytvořený systémem rozpoznávání, embeddingy, výstupy metrik, seřazený seznam reprezentací, posouzení relevance, časová tvrzení a vztahy linií původu zůstávají stejné.
- Regresní případ chybějícího mapování: všechny hodnoty metrik a pořadí ERQ zůstávají totožné; chybí pouze deklarovaná hrana mapování kandidáta na reprezentaci. Skript ověřuje deklarované rozdíly stavů; netvrdí, že odstranění jediné položky důkazu mechanicky přepočítá posouzení.
- V obou důkazních stavech je detekována linie původu zdroje, časová změna A zůstává podpořena a nesoulad relevance nejvyššího kandidáta DE–ERQ zůstává podpořen.

Testovací případ stanovuje, že `REF-A` a `REF-B` označují dvě různé fiktivní osoby. V reálných datových souborech nejsou rozdílná ID referentů sama o sobě důkazem, že označují odlišné osoby.

## Soubory a integrita

Adresář demonstrace obsahuje pozitivní, negativní a případ chybějícího mapování, reprodukční skript, úplné referenční očekávané diagnostiky a tento README. Přiložený pracovní ZIP balíček navíc obsahuje návrh paperu Revision 5 a odpověď na red-team review. Manifest poskytuje SHA-256 digesty a délky v bajtech všech datových souborů kromě sebe sama a ZIP kontejneru. Ověřte přesné soubory podle tohoto manifestu.

Balíček neprokazuje empirickou validitu, převahu CMPA nad expertní kontrolou, reliabilitu mezi analytiky, kalibraci pravděpodobností ani provozní připravenost katalogu dvanácti metrik. Jde o spustitelný syntetický příklad chování deklarovaného protokolu, nikoli o empirickou validační studii.
