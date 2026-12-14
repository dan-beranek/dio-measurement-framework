# Publikační a DOI workflow DIO-MF

DIO-MF používá publikační model „web-first“ se dvěma komplementárními HTML pohledy pro každou vydanou verzi. **Strukturovaný přehled** se generuje z kanonického JSON a slouží k rychlé orientaci a kontrole specifikací metrik. **Plný text rukopisu** je redakčně připravený odborný text, který se vykresluje samostatně ze svého zdrojového Markdownu. PDF a LaTeX jsou exporty téhož zdroje plného textu.

Každá formální publikace prochází kontrolou práv a licencování (Rights and Licensing Review). Web, vydání zdrojového repozitáře a deposit v Zenodo představují samostatné publikační cíle.

## 0. Kontrola práv a licencování

Před publikováním webu nebo samostatného záznamu zdrojového repozitáře či preprintu zkontrolujte `rights-review.json` a postupujte podle `docs/rights-and-licensing.md`.

Kontrola zaznamenává vědomé rozhodnutí pro každou skupinu obsahu a každý publikační cíl. Běžné změny v rámci schváleného profilu práv — včetně nově napsaného textu, metrik, metod, HTML a CSS — nevyžadují novou kontrolu. Nová kontrola je nutná pouze tehdy, když nastane výslovný spouštěč revize práv nebo se změní rozsah publikace.

Pro generovaný web spusťte:

    python scripts/check_rights_review.py --target github-pages --require-approved

Pro samostatný deposit preprintu do Zenodo spusťte:

    python scripts/check_rights_review.py --target zenodo-preprint --require-approved

## 1. Web-first preprinty

Každá vydaná verze zpřístupňuje dvě komplementární stránky:

- **Strukturovaný přehled:** `https://method.danielberanek.cz/publications/{slug}/{version}/`
- **Plný text rukopisu:** `https://method.danielberanek.cz/publications/{slug}/{version}/full-text/`

Katalog Publications odkazuje na oba pohledy. Strukturovaný přehled se generuje z kanonických záznamů frameworku, metrik, metod a referencí. Poskytuje kompaktní a navigovatelný popis metodiky a jejích kontrolovatelných specifikací. Plný text rukopisu se udržuje jako redakční Markdown a obsahuje úplnou argumentaci, metodickou diskusi, příklady, reference a přílohy.

Registrem publikací je `data/publications.json`; každý záznam odkazuje na manifest v adresáři `data/`. Manifest identifikuje oba pohledy a zdrojový soubor plného textu. Obě stránky sdílejí jednu verzi publikace, datum vydání a odbornou identitu, jejich rozdílné role a zdroje jsou však výslovně uvedeny.

Build vytváří náhledy ke kontrole v obou formátech pod `build/previews/publications/`. Stránky se kopírují do veřejného webu pouze tehdy, když jsou `document_status` i `release_status` výslovně nastaveny na `released`. Nevydané záznamy zůstávají v katalogu Publications viditelné se svým aktuálním stavem, ale nezpřístupňují veřejné URL článků.

Chcete-li přidat další záznam publikace, vytvořte jeho manifest v `data/` a zaregistrujte jej v `data/publications.json`. Registr odmítá duplicitní ID, duplicitní manifesty, duplicitní publikační cesty a nejednoznačný primární záznam.

## 2. Volitelný export PDF

Build zachovává přesnou kopii registrovaného rukopisu jako `build/full-text-source.md`. Vytváří také `build/full-text.md`, deterministicky připravenou prezentační verzi, která převádí vložené TeX výrazy uložené v code spans na matematické delimitery. Tento připravený Markdown je totožným vstupem pro vykreslení plného textu do HTML, generování PDF pomocí Pandoc i samostatný export LaTeXu. Workflow **Build DIO-MF full-text PDF and LaTeX** se spouští při pushi do větví `publication/**`, při pull requestech směřujících do `main` nebo ručně. Používá Pandoc a XeLaTeX k vytvoření PDF a Pandoc k exportu odpovídajícího zdroje `.tex`.

PDF, soubor `.tex`, přesný redakční zdroj a připravený Markdown se shromažďují jako build artifact GitHub Actions ke kontrole. Automaticky se nekopírují na veřejný web ani nevkládají do Zenodo. Veřejné HTML plného textu zůstává dostupné nezávisle na PDF ke stažení.

## 3. Verzionovaný zdrojový repozitář

**Artefakt:** snímek GitHub repozitáře včetně kanonických JSON, schémat, build nástrojů, generovaného Markdownu a zdrojů frontendu.

**Publikační postup:**

Před vydáním udržujte kořenový soubor `codemeta.json` jako popis zdrojového repozitáře výzkumného softwaru ve formátu CodeMeta 4.0 JSON-LD. Nejde o metadata odborného preprintu ani PDF. Vlastnost `softwareVersion` přidávejte nebo aktualizujte až po ustálení odpovídajícího zdrojového tagu; nepřebírejte číslo verze preprintu. Vlastnost `license` ponechte vynechanou, dokud nebude dokončeno rozhodnutí o licenci pro opětovné použití softwaru. Záznam CodeMeta má schválený profil CC BY 4.0 omezený na jeho původní chránitelný popis a výběr/uspořádání; tím se nelicencuje samotný software. Tento záznam vyžaduje pouze publikační cíl `github-release`.

1. Dokončete metadata repozitáře v `.zenodo.json`. Název, popis, údaje o tvůrci a klíčová slova musí odpovídat zavedenému metadatovému standardu DIO/ODI. Klíčová slova se vybírají prostřednictvím registru Referenčního modelu, nikoli ad hoc.
2. Dokončete a schvalte kontrolu práv pro cíl `github-release`.
3. Povolte repozitář v integraci Zenodo s GitHubem.
4. Spusťte workflow GitHub Actions **Publish versioned source repository release** se zamýšleným tagem (například `v0.2.0`). Workflow před vytvořením vydání ověřuje schválení kontroly.
5. Zenodo archivuje označený snímek zdrojového repozitáře a přidělí mu DOI softwarového záznamu. První archivace zároveň vytvoří koncepční DOI pro řadu vydání repozitáře.

Vydání zdrojového repozitáře **nevyžaduje DOI preprintu**.

## 4. Samostatný deposit preprintu do Zenodo

**Artefakt:** záznam v Zenodo pro web-first preprint a jeho doplňující zdrojové materiály. PDF lze připojit jako volitelný praktický formát.

**Publikační postup:**

1. Vydat odpovídající webový preprint a zkontrolovat vykreslené HTML.
2. Exportovat PDF pouze tehdy, když je dokument ke stažení užitečný.
3. Dokončit a schválit kontrolu práv pro cíl `zenodo-preprint` a spustit výše uvedený kontrolní příkaz.
4. Vytvořit a publikovat samostatný deposit v Zenodo a vybrat licenci zaznamenanou ve schválené kontrole.
5. Zenodo přidělí preprintu vlastní publikační DOI a koncepční DOI. DOI doplňte do manifestu publikace a znovu sestavte web, aby webový záznam identifikátor zobrazoval.

Deposit v Zenodo **nevyžaduje GitHub Release**. Build ani workflow pro export PDF jej nevytvářejí automaticky.

## Doporučené pořadí

Pokud má paper citovat archivovanou verzi softwaru, vydejte nejprve snímek zdrojového repozitáře, zaznamenejte jeho DOI v metadatech softwaru/reference paperu, poté vydejte webový preprint a vytvořte jeho záznam v Zenodo. Jde o doporučené pořadí citování, nikoli o technickou závislost.

Neexistuje žádná kruhová závislost DOI:

- GitHub Release → DOI snímku softwaru v Zenodo.
- Web-first preprint → volitelné DOI preprintu v Zenodo.
- Volitelný export PDF → stáhnutelná reprezentace téhož obsahu preprintu.

Každý záznam může po vzniku obou odkazovat na druhý nebo jej uvádět jako související. Žádné z DOI není podmínkou pro vytvoření druhého.

## Aktuální stav

Web-first preprint DIO-MF v0.1.0 byl vydán 12. 12. 2026 se dvěma propojenými pohledy: [strukturovaným přehledem](https://method.danielberanek.cz/publications/dio-measurement-framework/0.1.0/) a [úplným textem rukopisu](https://method.danielberanek.cz/publications/dio-measurement-framework/0.1.0/full-text/). První pohled se generuje z kanonického JSON; druhý se vykresluje z redakčního Markdownu Revision 10. Exporty PDF a samostatného LaTeXu se generují odděleně z téhož zdroje plného textu.

Samostatný PDF-only deposit preprintu v Zenodo byl následně publikován **13. 12. 2026** pod DOI [10.5281/zenodo.25141904](https://doi.org/10.5281/zenodo.25141904). Záznam se vztahuje k odbornému preprintu a jeho PDF plnému textu a používá licenci CC BY 4.0 pro odborný text a jeho plnotextové reprezentace.

Zdrojový repozitář byl již dříve vydán jako softwarová verze `v0.1.0`. GitHub Release s názvem [DIO Measurement Framework v0.1.0](https://github.com/dan-beranek/dio-measurement-framework/releases/tag/v0.1.0) byl publikován 8. 12. 2026. Jeho tag ukazuje na commit `03f20fe5c7134b239a028db68aa83cc9f251b4b9`, předchází současné kontrole práv rights-profile-v2 a neobsahuje připojené assety GitHub Release. Odpovídající softwarový archiv byl také vložen do Zenodo, ale autor následně tento záznam Zenodo smazal při řešení licencování softwaru. Dotazy na Zenodo API provedené 12. 12. 2026 nenalezly aktuálně dostupný záznam. Tuto absenci nelze vykládat jako důkaz, že dřívější deposit neexistoval; žádný aktuálně aktivní softwarový záznam Zenodo ani DOI nebyl pro citování ověřen.

Další verzované vydání zdrojového repozitáře je proto plánováno jako `v0.2.0`, nikoli jako opětovné použití `v0.1.0`. Workflow má nyní výchozí hodnotu `v0.2.0`. Cíl `github-release` zůstává ve stavu pending, dokud nebude výslovně zkontrolován a schválen profil nástrojů pro sestavení preprintu i samotný publikační cíl.

Web-first metodický preprint má samostatnou verzovací a publikační větev. Jeho aktuální publikační verze je `0.1.0`; toto číslo identifikuje odborný preprint a jeho HTML/PDF reprezentace, nikoli softwarový repozitář. Záznam Zenodo `10.5281/zenodo.25141904` je archivním záznamem téhož odborného díla, nikoli samostatnou verzí paperu. Zachovává osm bibliografických identifikátorů s relací `cites`, existující odkaz `isDerivedFrom` na Referenční model v0.9.0, odkaz `isDocumentedBy` na domovskou stránku projektu a odkaz `isSupplementedBy` na zdrojový repozitář. Dvě verzované webové reprezentace jsou navíc registrovány: HTML úplného textu jako `isIdenticalTo` a strukturovaný přehled jako `isSupplementedBy`. Budoucí softwarové vydání, například `v0.2.0`, číslo verze preprintu nemění. Cíl `zenodo-preprint` je pro verzi 0.1.0 dokončen. Archiv zdrojového repozitáře `github-release` zůstává samostatným cílem ve stavu pending.
