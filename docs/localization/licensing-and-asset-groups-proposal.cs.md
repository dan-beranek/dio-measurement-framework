# Návrh: skupiny assetů a licenční profily

**Stav:** návrh pro implementaci; tento dokument sám o sobě nemění licenci, autorská práva ani publikační oprávnění žádného assetu.

## 1. Účel

Repozitář obsahuje několik typů materiálů s odlišným právním základem a odlišnými zamýšlenými způsoby použití. Jediná licence aplikovaná na celý repozitář by mohla vytvářet falešný dojem, že všechny soubory mají stejný právní status a že autor může udělit stejná oprávnění ke všem jejich částem.

Tento návrh zavádí explicitní **skupiny assetů** a **licenční profily**. Cílem je oddělit:
- původ a vlastnictví;
- autorskoprávní status;
- právní základ pro užití a redistribuci;
- rozsah konkrétního publikačního cíle;
- stav kontroly a schválení.

Návrh je administrativní a publikační mechanismus. Není automatickým právním posudkem a sám o sobě nevytváří licenci ani oprávnění.

## 2. Základní principy

1. **Licence není vlastnictví.** Licence vymezuje oprávnění k užití; neprokazuje, kdo vlastní autorská práva.
2. **Původ není oprávnění.** Znalost zdroje nebo autora materiálu sama o sobě nedokládá právo jej dále šířit.
3. **Právní základ musí být doložen.** Každá skupina assetů musí uvádět, proč je možné s jejími soubory zamýšleným způsobem nakládat.
4. **Rozsah je specifický pro cíl.** Oprávnění pro GitHub Pages nemusí automaticky zahrnovat GitHub Release, Zenodo deposit nebo distribuci samostatného PDF.
5. **Nejistota se nesmí skrývat.** Neznámý, neověřený nebo sporný stav se zaznamená explicitně; nesmí se nahradit předpokladem, že je vše volně šiřitelné.
6. **Kontrola musí být přiměřená změně.** Běžné úpravy uvnitř již schváleného profilu nemají vyvolávat opakované právní schvalování. Nová kontrola je nutná při podstatné změně právního základu, zdrojů, oprávnění nebo publikačního rozsahu.
7. **Strojové záznamy nenahrazují právní posouzení.** JSON manifest může zpřístupnit stav a podklady, ale sám nerozhoduje o právní otázce.

## 3. Navrhovaný model

### 3.1 Skupina assetů

Skupina assetů sdružuje soubory, které sdílejí relevantní vlastnosti z hlediska původu, právního základu a zamýšleného použití. Příklady:

- autorský metodologický text;
- kanonická data a specifikace vytvořené autorem;
- zdrojový kód a build nástroje;
- externí knihovny a závislosti;
- obrázky, loga, ikony a další mediální assety;
- generované výstupy;
- uživatelské nebo klientské materiály;
- archivní a historické materiály.

Skupina není pouze adresář. Jeden adresář může obsahovat více právních kategorií a jedna skupina může zahrnovat soubory z různých adresářů. Přiřazení proto musí být explicitní a ověřitelné.

### 3.2 Licenční profil

Licenční profil popisuje právní základ skupiny a podmínky, za nichž lze její assety používat nebo publikovat. Měl by obsahovat:

- stabilní identifikátor profilu;
- identifikátor skupiny assetů;
- kategorii právního statusu;
- autora nebo původce, pokud je znám;
- licenční identifikátor a URL, pokud se licence skutečně vztahuje;
- důkazy o oprávnění nebo právním základu;
- povolené publikační cíle a jejich rozsah;
- výslovná omezení a výjimky;
- stav kontroly, schvalovatele a čas kontroly;
- digest souborů nebo manifestu, k němuž se kontrola vztahuje.

### 3.3 Publikační cíl

Publikační cíl je konkrétní způsob distribuce nebo zpřístupnění. Minimální sada:

| Cíl | Příklad |
|---|---|
| \`github_pages\` | Veřejné HTML stránky projektu |
| \`github_repository\` | Soubory ve veřejném zdrojovém repozitáři |
| \`github_release\` | Verzovaný archiv zdrojového kódu a dat |
| \`zenodo_source_archive\` | Archiv zdrojového repozitáře v Zenodo |
| \`zenodo_preprint\` | Samostatný záznam metodologického preprintu |
| \`pdf_distribution\` | Samostatné PDF mimo běžnou webovou prezentaci |
| \`third_party_distribution\` | Předání materiálu dalšímu vydavateli nebo platformě |

Schválení jednoho cíle nesmí být automaticky interpretováno jako schválení všech ostatních.

## 4. Kategorie právního statusu

Doporučené kategorie:

| Kategorie | Význam | Co z ní nevyplývá |
|---|---|---|
| \`author_owned\` | Autorský materiál vytvořený autorem; vlastnictví nebo kontrola práv je doložena | Automaticky nevyplývá konkrétní licence ani schválení každého publikačního cíle |
| \`third_party_licensed\` | Materiál třetí strany používaný na základě identifikované licence | Nevyplývá, že licence dovoluje každý způsob redistribuce nebo sublicencování |
| \`third_party_permission\` | Materiál třetí strany používaný na základě individuálního souhlasu | Nevyplývá oprávnění nad rámec výslovného souhlasu |
| \`public_domain\` | Materiál je doloženě ve veřejné doméně nebo není chráněn příslušným právem | Nevyplývá, že neexistují ochranné známky, osobnostní práva, databázová práva nebo jiné překážky |
| \`generated_by_project\` | Výstup vytvořený nástroji projektu | Nevyplývá, že všechny vstupy, modely nebo zdroje použité při generování jsou volně šiřitelné |
| \`mixed_rights\` | Skupina obsahuje více právních kategorií a musí být dále rozdělena nebo omezena | Nevyplývá jednotná licence pro celou skupinu |
| \`unknown\` | Právní základ není dostatečně zjištěn | Nesmí být interpretováno jako povolení k redistribuci |

Pokud skupina obsahuje materiály s odlišným právním základem, měla by být rozdělena na menší skupiny. Stav \`mixed_rights\` je přechodné upozornění, nikoli pohodlná náhrada přesného zařazení.

## 5. Rozlišení licencí a právních oprávnění

### 5.1 Autorský text a metodologický obsah

Autorský text, definice, vysvětlení, metodologické argumenty, diagramy a další tvůrčí obsah mohou být chráněny autorským právem. Autor může udělit licenci k materiálu, k němuž má příslušná práva, nemůže však licencovat cizí obsah, který do textu začlenil bez potřebného oprávnění.

### 5.2 Software a zdrojový kód

Software a zdrojový kód mohou vyžadovat odlišnou licenci než odborný text. Licence MIT například řeší oprávnění k užití, kopírování, úpravám, slučování, publikování, distribuci, sublicencování a prodeji kopií softwaru při zachování stanovených oznámení. Není automaticky vhodnou licencí pro metodologický paper, datový korpus, obrázky nebo obsah webových stránek.

### 5.3 Datové soubory a databáze

Datové záznamy, výběr a uspořádání databáze mohou podléhat různým právním režimům. Je nutné rozlišovat autorskoprávní ochranu jednotlivých textových nebo tvůrčích prvků od případných práv pořizovatele databáze. Licence pro data musí být zvolena podle skutečného právního základu a zamýšleného použití.

### 5.4 Externí závislosti a materiály třetích stran

Licence projektu nemění licenci knihovny, fontu, obrázku, ikony, datového souboru nebo jiné komponenty třetí strany. Tyto materiály musí být identifikovány a musí se zachovat jejich vlastní licenční podmínky. Pokud podmínky neumožňují zamýšlenou distribuci, je třeba asset nahradit, odstranit nebo získat odpovídající souhlas.

### 5.5 Generované výstupy a obsah vytvořený AI

Právní status výstupu může záviset na vstupních materiálech, podmínkách nástroje, lidském tvůrčím přínosu a příslušném právu. Označení \`generated_by_project\` není samo o sobě důkazem, že je výstup volně šiřitelný. U výstupů s podporou AI se musí zachovat původ, verze nástroje, relevantní vstupy a lidská kontrola, pokud jsou pro právní nebo publikační posouzení podstatné.

## 6. Licenční profily a příklady

Následující příklady jsou návrhové vzory, nikoli automatická rozhodnutí o licenci pro současný obsah repozitáře.

| Skupina | Možný právní základ | Potřebné důkazy a omezení |
|---|---|---|
| Autorský metodologický text | Licence zvolená autorem pro konkrétní publikační rozsah | Ověření autorství, vyloučení neautorizovaného obsahu třetích stran a explicitní schválení cíle |
| Kanonické záznamy metrik a metod | Samostatný profil pro data nebo databázový obsah | Ověření původu záznamů, externích převzatých definic a práv k databázovému uspořádání |
| Zdrojový kód a build nástroje | Licence pro software, pokud ji autor zvolí | Kontrola závislostí, vložených assetů a kompatibility licencí |
| Externí knihovny a závislosti | Licence každé závislosti | Zachování licenčních souborů a oznámení, kompatibilita a podmínky redistribuce |
| Fonty a grafické assety | Licence nebo individuální souhlas poskytovatele | Identifikace konkrétní verze, podmínek vložení a distribuce |
| Generované HTML a PDF | Odvozený výstup s právním základem podle zahrnutých komponent | Ověření, že publikace nešíří nepovolený materiál třetích stran |
| Historické a archivní materiály | Původní právní základ, pokud je znám; jinak omezený nebo nepublikační režim | Zachovat historický kontext a nevyvozovat oprávnění z pouhé přítomnosti v repozitáři |

### 6.1 Creative Commons BY 4.0

CC BY 4.0 může být vhodnou licencí pro autorský odborný text nebo jiný obsah, pokud autor skutečně kontroluje práva k celému licencovanému materiálu a chce umožnit jeho sdílení a adaptaci za podmínky uvedení autorství, odkazu na licenci a označení změn. Licence se nevztahuje automaticky na software ani na materiály třetích stran, které autor nemůže licencovat.

### 6.2 MIT

MIT může být vhodná pro software a zdrojový kód, pokud autor chce umožnit široké použití, kopírování, úpravy a distribuci při zachování licenčního oznámení a oznámení o autorských právech. Není náhradou za licenci odborného textu nebo databáze.

### 6.3 CC0 a veřejná doména

CC0 je nástroj pro vzdání se práv nebo poskytnutí oprávnění v maximálním rozsahu, který právní řád dovoluje. Nemá se používat jen proto, že materiál vypadá jako data nebo že autor chce usnadnit interoperabilitu. Nejprve je nutné určit, která práva autor skutečně může ovlivnit, a zvážit i práva třetích stran a databázová práva.

### 6.4 Bez licence

Absence licence neznamená, že je obsah volně použitelný. Znamená, že nebyla udělena dodatečná veřejná oprávnění nad rámec toho, co umožňuje příslušné právo. Autor může materiál nadále publikovat, citovat a archivovat v rámci oprávnění, která má k dispozici; čtenář však nesmí předpokládat, že získal právo materiál dále šířit nebo upravovat.

## 7. Navrhovaný manifest

Manifest skupin assetů a licenčních profilů má být strojově čitelný, verzovaný a validovatelný proti JSON Schema. Minimální konceptuální struktura:

```json
{
  "schema_version": "1.0.0",
  "asset_groups": [
    {
      "id": "author-methodological-text",
      "description": "Autorský metodologický text DIO-MF.",
      "paths": [
        "publications/",
        "docs/"
      ],
      "rights_profile_id": "author-text-profile"
    }
  ],
  "rights_profiles": [
    {
      "id": "author-text-profile",
      "status": "author_owned",
      "license": null,
      "evidence_refs": [],
      "publication_scopes": {
        "github_pages": "pending",
        "github_repository": "pending",
        "github_release": "pending",
        "zenodo_source_archive": "pending",
        "zenodo_preprint": "pending",
        "pdf_distribution": "pending"
      },
      "review": {
        "status": "not_reviewed",
        "reviewed_at": null,
        "reviewer": null,
        "asset_digest": null
      }
    }
  ]
}
```

Jde o ilustrativní návrh struktury, nikoli o aktuální schválený manifest. Pole `license` zůstává `null`, dokud není licence skutečně vybrána a schválena. Hodnota `pending` není povolením k publikaci.

### 7.1 Pravidla validace

Validátor by měl ověřit, že:

- každý identifikátor skupiny a profilu je jedinečný;
- každá skupina odkazuje na existující profil;
- každá cesta je explicitní a má stanovenou politiku zahrnutí;
- každý publikační cíl má vlastní stav;
- stav `approved` vyžaduje odpovídající důkazy, schvalovatele, čas kontroly a digest;
- profil `unknown` nebo `mixed_rights` nemůže být automaticky považován za schválený pro distribuci;
- změna assetů nebo právního základu zneplatní předchozí schválení, pokud se změna týká kontrolovaného rozsahu;
- licence musí odpovídat kategorii materiálu a právnímu základu.

Validace schématu zajišťuje konzistenci záznamu. Neověřuje pravost souhlasu, vlastnictví práv ani právní dostatečnost licence.

## 8. Spouštěče nové kontroly

Nová kontrola práv je nutná, pokud nastane některá z těchto změn:

- přidání nového materiálu třetí strany;
- změna licence nebo právního základu;
- změna publikačního cíle nebo rozsahu distribuce;
- změna, která zahrne dříve vyloučený asset;
- změna závislosti, fontu, obrázku nebo jiné externí komponenty;
- změna, která podstatně upraví obsah, k němuž autor nemá jednoznačná práva;
- zjištění, že předchozí schválení vycházelo z neúplných nebo nesprávných podkladů;
- změna digestu kontrolovaných assetů, kterou nelze vysvětlit jako běžnou úpravu v rámci již schváleného profilu.

Následující změny samy o sobě novou právní kontrolu nevyžadují, pokud zůstávají uvnitř schváleného rozsahu a nemění právní základ:

- běžné opravy překlepů a stylistické úpravy autorského textu;
- úpravy CSS a prezentačního HTML;
- změny testů, validátorů a build skriptů;
- aktualizace vlastních záznamů metrik a metod;
- redakční revize vlastního rukopisu bez nového materiálu třetích stran.

## 9. Implementační plán

1. Inventarizovat assety podle původu, typu, autora a zamýšleného cíle.
2. Rozdělit smíšené adresáře a skupiny na jednoznačnější právní kategorie.
3. Definovat JSON Schema pro skupiny assetů a licenční profily.
4. Vytvořit manifest s explicitními stavy `pending`, `not_reviewed` a `approved`.
5. Navázat publikační workflow na kontrolu konkrétního cíle, nikoli na obecný příznak schválení repozitáře.
6. Přidat testy, které blokují publikaci při chybějícím nebo neplatném schválení.
7. Dokumentovat právní rozhodnutí a důkazy bez ukládání zbytečných osobních údajů nebo důvěrných dokumentů do veřejného repozitáře.

## 10. Co tento návrh neřeší

Tento návrh neurčuje konečnou licenci celého projektu ani jednotlivých skupin. Neprokazuje vlastnictví práv, neuděluje oprávnění k materiálům třetích stran, neřeší automaticky ochranné známky, osobnostní práva, databázová práva nebo smluvní omezení. Nejde o právní radu.

Konkrétní licenční rozhodnutí musí vycházet z inventáře skutečných souborů, jejich původu, relevantního práva a zamýšleného publikačního rozsahu. Do té doby zůstává nevyřešený právní stav explicitně nevyřešený.

## 11. Vztah k Rights Review

Tento návrh je podkladem pro cílený Rights Review a jeho strojově čitelnou implementaci. Nezavádí schvalovací proces pro každou změnu repozitáře. Kontrola se spouští při změně právního základu nebo publikačního rozsahu, nikoli při běžné údržbě v rámci již schváleného profilu.

Výsledný manifest má být zdrojem strojově čitelného stavu, zatímco dokumentace Rights Review popisuje lidské rozhodovací kroky, důkazní požadavky a hranice oprávnění. Oba artefakty se musí navzájem doplňovat a nesmějí vytvářet dojem, že technická validace JSON nahrazuje právní kontrolu.
