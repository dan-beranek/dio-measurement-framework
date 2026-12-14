# Navrhovaný model licencování a skupin assetů

**Stav: návrh k autorskému posouzení.** Tento dokument neuděluje licenci, neschvaluje profil Rights Review ani nemění žádný publikační cíl. Autoritativní zůstává strojově čitelná publikační brána.

## 1. Návrhové principy

DIO-MF by měl používat malý počet stabilních profilů práv založených na typu a účelu materiálu, nikoli samostatný profil pro každou verzi nebo každý soubor. Verzované kopie stejného typu objektu by měly podléhat stejnému pravidlu.

Samotná přípona souboru nestačí k určení licence. Zejména:

- rukopis, odpověď na red-team review a redakční prompt jsou autorské texty, mají však odlišné publikační role;
- JSON fixture je syntetický výzkumný datový soubor, zatímco reprodukční skript v Pythonu je software;
- ZIP balíček demonstrace je kontejner kombinující dokumentaci, data, hashe a kód. Neměl by být považován za nový, homogenní autorskoprávní objekt;
- faktické identifikátory, vzorce, metody, postupy a syntetická pozorování se nestávají výlučně chránitelnými pouze tím, že je přiřazena licence k jejich původnímu vyjádření, výběru nebo uspořádání.

Stávající politika **bez licence pro celý projekt** by měla zůstat zachována.

## 2. Současná mezera v pokrytí

Výchozí audit na commitu \`7440a8ab19cea52dec60bdd7c8813e438b270b7e\` ve větvi \`main\` zahrnoval 116 sledovaných souborů. Stávající profily pokrývají kanonická data a schémata rámce, základní dokumentaci, software a build systém, publikační metadata, CodeMeta, archivované návrhy a nástroje pro sestavení PDF.

Následujících 48 souborů není v současnosti přiřazeno k žádnému profilu assetů:

| Rodina souborů | Počet | Příklady |
|---|---:|---|
| Verzované balíčky demonstrace CMPA | 40 | \`demonstrations/cmpa-case-002/v1.0.0/\` až \`v1.0.3/\` |
| Rukopisy preprintu a odpovědi na red-team review | 4 | \`publications/*Revision-*.md\` |
| Redakční prompty | 2 | \`prompts/*.md\` |
| Šablona pro příspěvky do repozitáře | 1 | \`.github/PULL_REQUEST_TEMPLATE.md\` |
| Záznam správy práv | 1 | \`rights-review.json\` |
| **Celkem** | **48** | |

Čtyřicet souborů demonstrací se napříč verzemi opakuje jako stejné typy objektů. Měly by být seskupeny podle typu, nikoli pro každou verzi samostatně licenčně posuzovány.

## 3. Navrhované stabilní skupiny assetů

| Navrhovaná skupina | Vzory cest / rodina objektů | Doporučené zacházení | Publikační role |
|---|---|---|---|
| **Odborné a redakční texty** | \`publications/DIO-MF-Preprint-Draft-*.md\`; \`publications/DIO-MF-Preprint-Red-Team-Response-*.md\`; historické snímky rukopisů a odpovědí v \`demonstrations/**/\`; \`prompts/*.md\` | **CC BY 4.0** pro původní autorské vyjádření a případná použitelná databázová práva. Tím se netvrdí výlučnost nad myšlenkami, metodami review, redakčními postupy ani fakty. | Zenodo preprint: pouze finální rukopis. GitHub Release: všechny zachované revize, odpovědi a prompty. |
| **Syntetická demonstrační data** | \`demonstrations/**/DIO-MF-CMPA-Case-*.json\`; \`demonstrations/**/DIO-MF-CMPA-Expected-Diagnostics-*.json\`; \`demonstrations/**/DIO-MF-CMPA-Demonstration-SHA256-*.json\` | **CC BY 4.0** pro autorské schéma, výběr, uspořádání a případná použitelná databázová práva. U syntetických faktů, hodnot, identifikátorů a vzorců se netvrdí výlučné vlastnictví. | GitHub Release; případně Zenodo jako doplňková data pro reprodukovatelnost. |
| **Dokumentace demonstrací** | \`demonstrations/**/README-DIO-MF-CMPA-Demonstration-*.md\` | **CC BY 4.0**, na stejném omezeném základě autorského vyjádření jako u výzkumné dokumentace. | GitHub Release; případně Zenodo společně s balíčkem demonstrace. |
| **Software a build systém** | Stávající \`scripts/**\`, \`tests/**\`, CI/release workflow a také \`demonstrations/**/build_*.py\` a \`demonstrations/**/reproduce_*.py\` | Jednotné rozhodnutí o licenci zdrojového kódu pro veškerý původní kód. Zachovat stav **bez deklarované licence**, dokud autor nerozhodne. Doporučený permisivní výchozí návrh: **MIT**; o **Apache-2.0** uvažovat pouze tehdy, pokud je žádoucí výslovné patentové oprávnění. | GitHub Release; vybrané skripty mohou být zahrnuty do Zenodo jako doplňkový reprodukovatelnostní materiál. |
| **Kompozitní archivy demonstrací** | \`demonstrations/**/DIO-MF-CMPA-Demonstration-v*.zip\` | **Žádná samostatná plošná licence.** Každý archiv je kontejnerem komponent s výše uvedenými licencemi. Budoucí znovu sestavené ZIP balíčky mají obsahovat strojově čitelný licenční manifest pro jednotlivé soubory. | GitHub Release; případně Zenodo jako reprodukovatelnostní balíček. |
| **Správa repozitáře** | \`.github/PULL_REQUEST_TEMPLATE.md\`; \`rights-review.json\` | **CC BY 4.0** pro původní vysvětlující formulace a chránitelné výběry/uspořádání; faktické stavy review, identifikátory, časová razítka a rozhodnutí se neuplatňují jako výlučné vlastnictví. | Pouze GitHub Release; není součástí odborného preprintu. |

### Stávající skupiny, které mají zůstat zachovány

| Existující profil | Současné rozhodnutí | Doporučení |
|---|---|---|
| \`framework-specification\` | Schváleno, CC BY 4.0 | Zachovat. Již pokrývá kanonický JSON a schémata. |
| \`documentation-and-research-text\` | Schváleno, CC BY 4.0 | Zachovat. Již pokrývá README, dokumentaci, poznámky k vydáním a changelog. |
| \`software-and-build-system\` | Schválený profil, bez deklarované licence | Zachovat stav bez licence, dokud nebude rozhodnuto o zdrojovém kódu. Licenci nelze odvozovat z dokumentace ani CodeMeta. |
| \`publication-metadata\` | Schváleno, bez deklarované licence | Zachovat. Pokrývá faktická citační a archivní metadata. |
| \`software-description-metadata\` | Schváleno, CC BY 4.0 | Vztahuje se pouze na původní chránitelné vyjádření a výběr/uspořádání v \`codemeta.json\`; nelicencuje podkladový software. |
| \`archived-initial-drafts\` | Schváleno, CC BY 4.0 | Zachovat. |
| \`preprint-build-tooling\` | Čeká na schválení; aktivní spouštěč \`new_external_dependency\` | Dokončit kontrolu externího toolchainu, než bude možné schválit kterýkoli z formálních publikačních cílů. |

## 4. Doporučení k licenci kódu

Pro původní software má existovat jedno záměrné rozhodnutí, nikoli náhodná směs výchozích licencí podle adresářů.

Moje doporučení:

1. Zachovat stav **bez deklarované licence**, dokud autor výslovně nerozhodne.
2. Pokud je cílem jednoduché opětovné použití validátorů, generátorů, testů a reprodukčních skriptů, zvolit pro původní kód **MIT**.
3. Zvolit **Apache-2.0** pouze tehdy, pokud jsou výslovné patentové oprávnění a další podmínky pro přispěvatele považovány za přínosné.
4. Nástroje a knihovny třetích stran ponechat pod jejich vlastními upstream licencemi. Nekopírovat ani nepřibalovat jejich zdrojový kód pod projektovou licencí.

Má jít o jeden profil práv, nikoli o samostatné licence pro jednotlivé složky: rozšířit stávající profil \`software-and-build-system\` tak, aby zahrnoval demonstrační Python skripty. Rozhodnutí má konzistentně pokrývat \`scripts/\`, \`tests/\`, build workflow a demonstrační soubory \`build_*.py\` / \`reproduce_*.py\`. Nelze je odvozovat z CC BY 4.0 aplikované na prózu, data nebo metadata CodeMeta.

## 5. PDF a preprint v Zenodo

Navrhovanou licencí pro odborný text a jeho PDF/LaTeX reprezentace je **CC BY 4.0**, pod podmínkou dokončení kontroly práv rukopisu a potvrzení, že nejsou reprodukovány žádné neevidované materiály třetích stran.

Soubory fontů Libertinus se instalují z upstream vydání a mohou být do PDF vloženy jako podmnožiny podle licence daného fontu. Licence fontu se automaticky nestává licencí odborného dokumentu. Build toolchain a jeho závislosti zůstávají samostatně evidovány v profilu \`preprint-build-tooling\`.

Cíl Zenodo preprintu má vyžadovat:

- profil finálního odborného rukopisu;
- stávající profily specifikace rámce a dokumentace, které již spadají do jeho rozsahu;
- profil nástrojů pro sestavení preprintu;
- profil publikačních metadat.

Pokud bude ZIP demonstrace CMPA v1.0.3 přiložen jako doplňkový soubor, měl by cíl navíc vyžadovat profily dat, dokumentace, softwaru a kompozitního archivu. Pokud přiložen nebude, může rukopis nadále odkazovat na artefakt repozitáře připnutý ke konkrétnímu commitu; dlouhodobá reprodukovatelnost je však silnější, pokud je přesný demonstrační balíček uchován společně s preprintem.

Zenodo archiv zdrojového repozitáře je samostatný softwarový záznam a musí používat rozhodnutí o licenci zdrojového kódu, nikoli rozhodnutí CC BY 4.0 pro preprint. Zenodo vyžaduje informaci o licenci a u běžných otevřených depositů standardně volí CC BY 4.0.

Manuální rozhraní pro deposit v Zenodo výslovně umožňuje deklarovat více licencí pro jeden záznam (například CC BY 4.0 a MIT). Dokumentované rozhraní je prezentuje jako seznam licencí na úrovni záznamu; veřejná dokumentace nepopisuje mechanismus, který by vybranou licenci přiřazoval ke každému jednotlivému souboru. REST API je omezenější: jeho pole \`metadata.license\` je jediný řetězec a dokumentace uvádí, že tato licence se vztahuje na každý soubor v depositu. Integrace GitHub/GitLab obdobně určuje jednu licenci pro softwarové vydání v tomto pořadí priority: \`.zenodo.json\`, \`CITATION.cff\`, licence repozitáře a nakonec výchozí licence Zenodo. Oba příklady metadatových souborů používají jedinou hodnotu \`license\`. Manuální rozhraní tedy umožňuje deklarovat množinu licencí v depositu se smíšenými licencemi, ale mapování souborů na licence musí zůstat explicitní přímo v uloženém balíčku, například prostřednictvím metadat REUSE a strojově čitelného manifestu pro jednotlivé soubory. Seznam licencí na úrovni záznamu nelze interpretovat jako přiřazení licencí jednotlivým souborům.

Z toho vyplývá:

- nikdy nespoléhat na výběr výchozí licence v Zenodo; vynechaný zdroj licence může vést k tomu, že se na otevřený deposit použije CC BY 4.0;
- u manuálně vkládaného archivu se smíšenými licencemi deklarovat v rozhraní všechny použitelné licence a do balíčku přidat mapování pro jednotlivé soubory (anotace REUSE, odpovídající texty licencí a strojově čitelný manifest);
- před jakýmkoli produkčním depositem ověřit metadata záznamu s více licencemi v Zenodo Sandbox; tato kontrola rozhraní nenahrazuje mapování souborů v archivu;
- nepředpokládat, že REST API nebo integrace GitHub/GitLab dokážou reprezentovat archiv se smíšenými licencemi: tyto cesty používat pouze pro deposity, u nichž se jedna licence záměrně vztahuje na všechny soubory, případně výstup rozdělit do samostatných záznamů s jedinou licencí;
- ponechat automatickou integraci repozitáře se Zenodo vypnutou, dokud nebude licenční zacházení s každým objektem v archivovaném snímku výslovné a zkontrolované;
- nevytvářet deposit archivu GitHub repozitáře v Zenodo, dokud nebude mít každý zahrnutý objekt zdrojového kódu výslovné a posouzené licenční zacházení.

Viz oficiální [pokyny Zenodo pro deposity s více licencemi](https://help.zenodo.org/docs/deposit/describe-records/licenses/), [pole licence v REST API](https://developers.zenodo.org/), [pokyny Zenodo pro licencování integrace GitHub/GitLab](https://support.zenodo.org/help/en-gb/24-github-integration/149-how-to-specify-a-license-for-a-software-record-on-github) a [metadata softwaru pro GitHub](https://help.zenodo.org/docs/vcs/describe-software/zenodo-json/).

## 6. Mapa implementace do manifestu Rights Review

Následující navrhované skupiny cest mají seskupovat stejné typy objektů napříč všemi verzemi:

- Rukopisy a redakční záznamy: \`publications/**\` a historické snímky rukopisů/odpovědí v \`demonstrations/**\`.
- Data demonstrací: \`demonstrations/**/DIO-MF-CMPA-Case-*.json\`, \`demonstrations/**/DIO-MF-CMPA-Expected-Diagnostics-*.json\` a \`demonstrations/**/DIO-MF-CMPA-Demonstration-SHA256-*.json\`.
- Dokumentace demonstrací: \`demonstrations/**/README-DIO-MF-CMPA-Demonstration-*.md\`.
- Software demonstrací: rozšířit stávající profil \`software-and-build-system\` o verzované soubory \`build_*.py\` a \`reproduce_*.py\`; nevytvářet pro tuto složku samostatné licenční rozhodnutí.
- Kompozitní archivy: verzované ZIP soubory demonstrací s licenčními manifesty na úrovni komponent.
- Redakční prompty: \`prompts/*.md\`.
- Materiály správy repozitáře: \`.github/PULL_REQUEST_TEMPLATE.md\` a \`rights-review.json\`.

Výsledný manifest má každému sledovanému souboru přiřadit právě jeden profil assetů. Soubory odpovědí v nejstarších historických snímcích demonstrací používají kratší prefix \`DIO-MF-Red-Team-Response-Revision-*.md\`; tento vzor je nutné zahrnout explicitně. Je třeba se vyhnout překrývajícím se širokým globům. Pokud ZIP obsahuje několik typů objektů, jeho záznam na úrovni balíčku má popisovat složení, nikoli přepisovat pravidla pro jednotlivé komponenty.

Pro vynucování pravidel a srozumitelnost pro čtenáře použít namísto zastaralého DEP5 současný model [**REUSE Specification 3.3**](https://reuse.software/spec/):

- publikovat vybrané texty licencí SPDX v adresáři \`LICENSES/\`;
- používat kořenový soubor \`REUSE.toml\` pro anotace skupin cest tam, kde je nežádoucí přidávat hlavičku do každého souboru (zejména JSON fixtures a historické snímky);
- konzistentně používat SPDX identifikátory, například \`CC-BY-4.0\`, \`MIT\` a \`Apache-2.0\`;
- každý ZIP považovat za kompozitní archiv, jehož manifest uvádí licenční informace na úrovni komponent.

REUSE 3.3 podporuje anotace \`REUSE.toml\` založené na glob vzorech, zatímco DEP5 je ve specifikaci REUSE označen jako zastaralý. Zdroj pravdy pro právní review DIO-MF však musí zůstat \`rights-review.json\`: \`REUSE.toml\` se má generovat ze schválených profilů assetů, nebo se má přidat CI test prokazující shodu obou inventářů. Pro skupinu, která zůstává ve stavu \`no-license-asserted\`, se nesmí vymýšlet identifikátor licence; volba licence kódu musí zůstat explicitní a nevyřešená, dokud autor nerozhodne. Plnou shodu s REUSE je vhodné zapnout až poté, co má každý zahrnutý soubor platné a záměrné licenční prohlášení.

## 7. Požadované zlepšení kontroly

Přidat CI kontrolu, která vypíše sledované soubory repozitáře a ověří, že každý soubor spadající do rozsahu vydání je přiřazen právě k jednomu profilu assetů Rights Review. Kontrola má hlásit:

- nezařazené soubory;
- soubory odpovídající více než jednomu profilu;
- cesty profilů, které neodpovídají žádnému souboru.

Současný validátor Rights Review kontroluje vnitřní konzistenci deklarovaných profilů a cílů, nevynucuje však úplné pokrytí souborů. Tato kontrola je nutná, než lze považovat cíl GitHub Release za dokončený.

## 8. Rozhodnutí nutná před schválením

- Potvrdit CC BY 4.0 pro odborné/redakční texty a syntetická demonstrační data.
- Rozhodnout, zda původní zdrojový kód zůstane bez deklarované licence, nebo přejde na MIT / Apache-2.0.
- Potvrdit, zda bude ZIP demonstrace CMPA v1.0.3 zahrnut do depositu preprintu v Zenodo.
- Potvrdit CC BY 4.0 pro PDF jako primární licenci dokumentu.
- Po těchto rozhodnutích implementovat skupiny assetů v \`rights-review.json\`, zaznamenat schválení externího toolchainu a samostatně schválit cíle \`github-release\` a \`zenodo-preprint\`.

Dokud tato rozhodnutí a kontroly nebudou dokončeny, musí oba formální publikační cíle zůstat ve stavu **pending**.
