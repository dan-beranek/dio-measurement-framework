# Kontrola práv a licencování

## Účel

DIO-MF používá v publikačním workflow záměrný kontrolní bod pro práva a licencování. Tento kontrolní bod chrání právní a publikační podmínky, za nichž je projekt vydáván. Není frontou pro schvalování každé obsahové změny a nesmí přerušovat běžný vývoj.

Základní princip:

> Kontrolujte práva a rozsah publikace, nikoli každou revizi materiálu, který je již tímto rozsahem pokryt.

Repozitář nevyhlašuje jednu globální licenci. Každá kategorie artefaktů má vlastní právní základ a licenční rozhodnutí; rozhodnutí pro jednu kategorii se automaticky nevztahuje na jinou. Zejména licencování metadatového záznamu CodeMeta nelicencuje zdrojový kód softwaru.

## Co kontrola pokrývá

Kontrola je uspořádána podle stabilních kategorií, nikoli podle jednotlivých revizí souborů:

- **Specifikace metodiky:** kanonické JSON, záznamy metrik a metod, schémata a generované katalogy.
- **Dokumentace a výzkumné texty:** README, výzkumná dokumentace, poznámky k vydání a publikační pokyny.
- **Software a build systém:** generátor, testy, CI a workflow GitHub Pages, závislosti, konfigurace repozitáře, automatizace vydání a autorsky vytvořená prezentace frontendu. Tato kategorie má nyní stav `no-license-asserted`; z licencí přidělených dokumentaci nebo metadatům se neodvozuje žádná licence platná pro celý projekt.
- **Nástroje pro sestavení preprintu:** samostatné workflow pro vykreslení PDF a jeho externí toolchain. Tato kategorie je zahrnuta do kontroly vydání zdrojového repozitáře a depositu preprintu v Zenodo, ale je vyloučena z rozsahu generovaných GitHub Pages.
- **Publikační metadata:** citační metadata, archivní metadata repozitáře a deklarace vlastní domény.
- **Metadata popisující software:** kořenový záznam `codemeta.json`, který popisuje zdrojový repozitář výzkumného softwaru. CC BY 4.0 se vztahuje pouze na jeho původní chránitelný popis a výběr/uspořádání, nikoli na samotný software. Záznam je zahrnut do kontroly verzovaného softwarového vydání, ale vyloučen z rozsahu metadat odborného preprintu/PDF. Vlastnost CodeMeta `license` je záměrně vynechána, protože popisuje licenci softwaru, která zůstává samostatným rozhodnutím.
- **Archivované počáteční návrhy:** historické návrhy architektury, modelu pozorování, katalogu metrik a CMPA. Jsou zahrnuty do verzovaného vydání zdrojového repozitáře, nikoli však do generovaného frontendu nebo rozsahu preprintu.

Každý publikační cíl deklaruje, které kategorie zahrnuje. Aktuálními cíli jsou GitHub Pages, verzované vydání GitHub Release a samostatný deposit preprintu v Zenodo. Schválení jednoho cíle neschvaluje jiný. Toolchain pro samotné vykreslení PDF má samostatně vymezený rozsah, aby závislosti používané výhradně v workflow preprintu neblokovaly publikační cíl Pages.

## Změny pokryté stávající kontrolou

Schválený profil práv nadále pokrývá běžné revize v rámci deklarované kategorie. Tyto změny samy o sobě nevyžadují novou kontrolu práv:

- nový nebo upravený původní text, definice, záznamy metrik, metody, schémata a výzkumné popisy;
- změny generovaného HTML, CSS, navigace, šablon a dalších autorsky vytvořených assetů frontendu;
- refaktoring, testy, build skripty, konfigurace repozitáře a běžná údržba workflow;
- změny generovaných výstupů vyplývající z výše uvedeného;
- doplnění nebo aktualizace běžných citací a odkazů, pokud je externí materiál pouze odkazován, nikoli reprodukován.

Zejména změna veřejného CSS nebo assetů frontendu není spouštěčem právní kontroly. Rozdíl v obsahu nebo implementaci není důkazem, že se změnila podkladová práva, licence, stav důvěrnosti nebo oprávnění k publikaci.

## Výslovné spouštěče opakované kontroly

Nová kontrola je nutná, pokud se může podstatně změnit právní základ nebo oprávnění k publikaci. Spouštěče jsou záměrně úzce vymezené a musí být deklarovány, pokud nastane některá z těchto situací:

- do repozitáře nebo veřejného výstupu je přidán externě vytvořený text, obrázky, datové sady, kód nebo jiný materiál třetí strany;
- do buildu nebo veřejného runtime je přidána nová externí závislost či komponenta, případně se podstatně změní licence nebo podmínky použití existující komponenty;
- je zapojen nový přispěvatel, spoluautor, nositel práv nebo jiná strana, která má k materiálu práva;
- změní se licenční rozhodnutí, právní základ nebo oprávnění;
- jsou přidány důvěrné, omezené nebo jinak neveřejné informace;
- změní se publikační cíl nebo soubor materiálů zahrnutých do daného cíle.

Samotná citace, odkaz nebo bibliografická reference nepředstavují importovaný materiál třetí strany. Spouštěč se týká materiálu, který je kopírován, začleněn, zabalen, distribuován nebo jinak zahrnut do publikovaného díla.

Když nastane spouštěč, nastavte u příslušného assetu `review.review_trigger` na odpovídající hodnotu a stav kontroly na `pending` nebo `hold`. Pokud je to relevantní, přidejte materiál, závislost nebo nositele práv do inventáře `review.external_materials` daného assetu, včetně zdroje, způsobu použití, licence a distribučního režimu. Důvod zaznamenejte do poznámek ke kontrole. Inventář je součástí profilu práv, takže přidání nebo změna položky automaticky změní digest profilu. Příslušný publikační cíl zůstane ve stavu HOLD, dokud nebude spouštěč přezkoumán, vyřešen a schválení profilu aktualizováno.

Šablona PR poskytuje jednoduché prohlášení, které rozlišuje běžné změny od změn vyvolávajících některý z těchto spouštěčů. Proces se opírá o výslovné prohlášení o provenienci; nepokouší se odvozovat právní riziko z libovolných textových diffů nebo změn CSS.

## Stabilní profily práv a fingerprinty

Strojově čitelný záznam používá `review_model: rights-profile-v2`.

Udržují se dva druhy fingerprintů:

1. **Digesty snímku obsahu** — SHA-256 aktuálních souborů v kategorii a aktuálního obsahu zahrnutého do publikačního cíle. Jsou informativní a slouží pouze k auditu. Zaznamenávají, co repozitář obsahuje v určitém okamžiku, a při běžné autorské změně neruší schválení.
2. **Digesty profilů práv** — SHA-256 deklarovaných cest a právních podmínek kategorie: důvěrnost, stav práv třetích stran, právní základ, licenční rozhodnutí, identifikátor licence a poznámky a výslovný spouštěč opakované kontroly. Jde o fingerprint schválení.

Profil práv každé kategorie zahrnuje vlastní výslovný inventář `external_materials`. Pokud kategorie neobsahuje materiál třetích stran ani externí závislosti, použijte prázdné pole. Zdroj, který je pouze citován nebo na nějž je pouze odkazováno, není importovanou komponentou; materiál reprodukovaný, zabalený nebo načítaný za běhu se zaznamenává včetně příslušných podmínek.

Schvalovací digest publikačního cíle se odvozuje od identity cíle, jeho deklarovaného účelu, zahrnutých ID kategorií a digestů jejich profilů práv. Neodvozuje se od každého bajtu veřejného webu.

Z toho plyne, že úprava CSS, nový původní odstavec, revidovaná rovnice metriky nebo změna generovaného HTML aktualizují snímek obsahu, ale ponechávají schválený profil práv beze změny. Změna kontrolovaných právních podmínek, výslovný spouštěč opakované kontroly nebo změna zahrnutých kategorií publikačního cíle změní příslušný profil a vrátí cíl do stavu HOLD.

Oba typy fingerprintů zobrazíte příkazem:

    python scripts/check_rights_review.py --print-digests

Manifest a schéma ověříte příkazem:

    python scripts/check_rights_review.py --validate-only

Po dokončení kontroly vyvolané spouštěčem nastavte spouštěč zpět na `none`, stav kontroly na `approved`, potvrďte důvěrnost a práva třetích stran, zaznamenejte kontrolující osobu a časové razítko, aktualizujte `approved_content_digest` na aktuální snímek obsahu pro účely auditu a `approved_scope_digest` na aktuální digest profilu práv. Publikační brána porovnává pouze digest rozsahu.

Publikační cíl se schvaluje samostatně. Po kontrole jeho účelu a zahrnutých profilů práv nastavte jeho stav na `approved`, zaznamenejte kontrolující osobu a časové razítko, aktualizujte `approved_content_digest` na aktuální snímek obsahu cíle pro účely auditu a `approved_scope_digest` na aktuální digest profilu publikačního cíle.

## Chování při publikaci

- CI ověřuje manifest a sestavuje projekt bez ohledu na to, zda je publikační cíl ve stavu pending.
- GitHub Pages se sestavují při běžných změnách. Nasazení se přeskočí pouze tehdy, pokud je cíl nebo některý z jeho požadovaných profilů práv ve stavu pending, hold nebo nekonzistentní.
- Vytvoření GitHub Release se zastaví, pokud kontrola cíle vydání a všechny zahrnuté profily práv nejsou schváleny.
- Workflow pro preprint v Zenodo je ruční; před nahráním nebo publikováním depositu spusťte kontrolu cíle Zenodo a poté v Zenodo výslovně vyberte schválenou licenci. Nespoléhejte na výchozí výběr licence v Zenodo.

Čekající publikační rozhodnutí nesmí způsobit selhání běžného vývoje nebo validace pull requestu. Publikační brána a vývojová testovací sada jsou oddělené kontroly.

## Důležité omezení rozsahu

GitHub repozitář je veřejný. Tato kontrolní brána řídí formální publikační akce prováděné workflow repozitáře; nezneveřejňuje repozitář, neskrývá soubory již zapsané do jeho veřejné historie ani neodvolává kopie a práva již udělená jiným osobám. Obsah, který musí zůstat důvěrný nebo představuje obchodní tajemství, nesmí být do tohoto veřejného repozitáře commitován.

## Záznam kontroly

Strojově čitelným záznamem kontroly je `rights-review.json`; jeho struktura se ověřuje pomocí `schemas/rights-review.schema.json`. Proces je určen k opakovanému použití v publikačních pipeline DIO/ODI tak, aby práva a publikační rozhodnutí zůstala výslovná a dohledatelná, aniž by se nová kontrola vyžadovala při každé běžné revizi.
