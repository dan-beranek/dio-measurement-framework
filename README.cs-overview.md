# Metodika měření DIO (DIO-MF)

**Multimetrická metodika pro pozorování, popis, porovnávání a výzkum konfigurací metrik odvozených z pozorování reprezentací digitální identity.**

DIO Measurement Methodology (DIO-MF) je výzkumný a analytický rámec pro studium toho, jak je digitální identita reprezentována ve strukturální, narativní a vztahové vrstvě. Předmětem pozorování není pouze výsledek metriky, ale také konfigurace, která za ním stojí, a vztahy mezi konfiguracemi napříč metrikami.

Metodika zachovává pozorování na úrovni jednotlivých prvků, jejich rozložení, vztahy a provenienci. Podporuje empirický výzkum a hypotézy optimalizace podložené důkazy, aniž by pozorování převáděla na jediné kompozitní skóre nebo předepisovala univerzální ideální konfiguraci.

- **Web projektu:** https://method.danielberanek.cz/
- **Katalog metrik:** https://method.danielberanek.cz/metrics/
- **Analytické metody:** https://method.danielberanek.cz/methods/
- **Publikace:** https://method.danielberanek.cz/publications/
- **Zdrojový repozitář:** https://github.com/dan-beranek/dio-measurement-framework

> Metrická hodnota je agregovaný popis. Konfigurace metriky je předmětem pozorování. Vztahy mezi konfiguracemi napříč metrikami jsou předmětem výzkumu.

## Metodické východisko

Agregovaná hodnota může shrnout pozorování, sama však nevysvětluje, které prvky, rozložení, vztahy nebo podmínky zdrojů k ní vedly. Výsledek metriky je proto nutné interpretovat společně s podkladovými prvky, parametry, kontextem a proveniencí.

DIO-MF rozlišuje dvě komplementární orientace:

- **Výzkum:** identifikovat a interpretovat prvky, vztahy a konfigurace, které se vyskytují, opakují nebo se jeví jako nosné.
- **Optimalizace:** na základě pozorovaných mezer či nedostatečně zastoupených prvků formulovat hypotézy o možných doplněních nebo zásazích a následně je ověřovat dalšími pozorováními.

Optimalizace je založena na hypotézách. Hodnota metriky automaticky nepředepisuje zásah a pozorovaná mezera sama o sobě nedokazuje, že její zaplnění povede ke zlepšení.

## Analýza vzorců napříč metrikami

**Cross-Metric Pattern Analysis (CMPA)** zkoumá opakující se nebo vzájemně působící konfigurace napříč výstupy metrik. Může se zaměřit na společný výskyt prvků, opakující se kombinace, asociace, shluky, odchylky, spojovací prvky a časové vzorce.

CMPA je samostatná analytická vrstva – nikoli další metrika, žebříček nebo kompozitní skóre.

## Tři vrstvy reprezentace identity

- **Strukturální:** explicitní složky, například názvy, identifikátory, atributy, klasifikace a faktická tvrzení.
- **Narativní:** popisy, biografie, shrnutí, tematické asociace a opakující se sémantická témata.
- **Vztahová:** propojení mezi entitami, zdroji, koncepty, reprezentacemi a prvky identity.

Vrstvy nejsou vzájemně oddělené kategorie. Jedna metrika může pozorovat jedinou vrstvu i vztahy napříč nimi.

## Katalog metrik a metod

Aktuální katalog obsahuje **12 metrických specifikací** a samostatný katalog **12 analytických a výpočetních metod**. Metody zahrnují vektorové porovnávání, teorii informace, analýzu a učení nad grafy, informační vyhledávání, shlukování, statistické asociace, analýzu vnitřních reprezentací modelů a analýzu robustnosti.

Metrika vymezuje pozorovanou vlastnost; metoda je analytický nebo výpočetní postup, který může podporovat jednu či více metrik. Zařazení metriky do katalogu neznamená její empirickou validaci, standardizaci, prediktivní validitu ani provozní připravenost. Stav je deklarován samostatně u každé metriky.

## Interpretace a omezení

DIO-MF není univerzální skóre identity, žebříček, škála vyspělosti ani automatický doporučovací systém. Vysoká hodnota nemusí být vždy žádoucí. Asociace neprokazuje kauzalitu a podobnost neprokazuje faktickou shodu ani správnost.

Pozorování mají zachovávat rozsah, zdroje, kontext, čas, verze metod, parametry a omezení. Srovnání vyžaduje kompatibilní podmínky; rozdíly ve zdrojích, vzorkování, jazyce, modelu nebo čase musí zůstat viditelné.

Český úplný text lze sestavit do HTML druhým krokem buildu. Samostatný PDF a LaTeX export vytváří workflow `.github/workflows/build-preprint.yml` jako GitHub Actions artefakt; soubory se automaticky necommitují ani nenasazují.\n\n## Stav české lokalizace

Tento soubor je stručný český přehled repozitáře. Úplný překlad hlavního README je v souboru [README.cs.md](README.cs.md); tento přehled jej nenahrazuje a není ani důkazem, že je lokalizován celý web. Stav jednotlivých částí a jejich pokrytí eviduje [lokalizační stav](docs/localization/cs-status.md). Preferovanou terminologii stanovuje [český glosář](docs/localization/cs-glossary.md).

## Vývoj a reprodukovatelnost

Projekt používá JSON-first architekturu. Kanonická data a JSON Schema jsou zdrojem strukturovaných katalogů a strojově čitelných výstupů; generované soubory v `build/` nejsou samostatným zdrojem pravdy.

V CI se používá Python 3.12. Základní příkazy:

```sh
python -m pip install -r requirements.txt
python scripts/build.py --validate-only
python scripts/check_rights_review.py --validate-only
python -m unittest discover -s tests -v
python scripts/build.py
```

Reprodukovatelnost buildu nebo syntetické demonstrace sama o sobě nedokládá empirickou validitu metodiky.

## Publikace a licence

Projekt odděluje webovou prezentaci, zdrojový software a odborný paper. Licence vztahující se na odborný rukopis se automaticky nevztahuje na software ani build tooling. Tato lokalizační práce nemění licenční stav repozitáře ani nevytváří nový release, Zenodo záznam nebo DOI. Anglický preprint DIO-MF 0.1.0 již má samostatný PDF-only záznam v Zenodo: [10.5281/zenodo.25141904](https://doi.org/10.5281/zenodo.25141904).

---

**Stav projektu:** metodický návrh, verze 0.1.0. Jednotlivé metriky a metody zůstávají podřízeny svému deklarovanému stavu specifikace a validace.
