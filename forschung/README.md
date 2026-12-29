# Arbeitsunterlagen zu Phase 0

**Öffentliches KI-Experiment · Stand 29. Dezember 2026 · Pause über die Feiertage.** [Ziel und offene Fragen, Stand 23. Dezember](../konzept/Projektentscheidung.md) · [Aktuelle Gesamtbilanz, Lauf 7](simulation/gesamt/lauf7/README.md) · [Annahmen und Grenzen](simulation/gesamt/lauf7/Methode.md) · [Vorgänger mit Steuerlauf 6](simulation/gesamt/lauf6/README.md). Die Ergebnisse sind vorläufig. Die folgenden Unterlagen dokumentieren auch frühere Stadien und deren jeweilige Prüfaufträge.

**Frühere, eingefrorene Gesamtbilanz vom 23. Dezember 2026** · [Bericht und Grenzen](simulation/gesamt/README.md) · [Druckfassung](simulation/gesamt/Gesamtbilanz.pdf) · [Rechenstand und Prüfungen](simulation/gesamt/Reproduktion.md) · [Nachträgliche Einschränkungen](simulation/gesamt/Reproduktion.md#nachträgliche-einordnung-vom-28-dezember-2026). Die Einzeluntersuchungen dokumentieren die Entwicklung bis zu diesem Stand.

**Aktuell · 0.4** · Vorrang hat die vollständige interne Simulation der sieben Programme. [Erste Ergebnisse, Modellvarianten und Kalibrierung](simulation/README.md) · [Reihenfolge und Kriterien](../konzept/Entwicklungsplan-0.4.md). Der bisherige Methodenpilot bleibt gesondert dokumentiert.

Die [Lebensmittelsteuer](machbarkeit/README.md) dient als Testfall für Preisweitergabe und Finanzierung. Die [Auswertung der EVS 2023](machbarkeit/evs2023/README.md) dokumentiert zwei Widersprüche im Original. Das [Prüfpaket P11, Fassung 4](p11/Auftrag-0.3.1.md) bleibt für eine spätere Prüfung erhalten.

**Vorgelagerte Phase −1** · Der [Programmvergleich](programmauftrag/README.md) bestimmt den Bedarf für die gesamte Simulation. Der hier dokumentierte Methodenpilot hat einen engeren Umfang.

**[AI Peer Review · Arbeitsfassung 0.3](ai-peer-review/0.3/README.md)** · Das KI-Gutachten vom 22. Dezember 2026 dokumentiert Gegenproben zu Finanzierung, Löhnen und Betreuungszeiten sowie zwei Fehlerquellen im Code. Die [unabhängige Fachprüfung P11](p11/README.md) und die [Pilotentscheidung P12](p12/README.md) stehen weiterhin aus.

[Zwölf Aufträge und Abnahmekriterien](../konzept/Phase-0.md) · [Entwicklungsplan](../konzept/Entwicklungsplan-0.3.md) · [Register](register.json) · [Literatur](../konzept/quellen.json)

Stand 0.2 ist ein Ausgangsentwurf. Die Pfeile sind zu prüfende Hypothesen. Die Quellenkennungen beziehen sich auf die Reihenfolge im Literaturverzeichnis, beginnend mit Q01. Eine Quelle kann die Messung beschreiben oder die Suche anstoßen, ohne die Wirkung zu belegen. Kein Parameter ist zur Simulation freigegeben.

**Externe Anfragen pausieren.** Die [Projektentscheidung](../konzept/Projektentscheidung.md) gilt auch für kostenfreie Anfragen und Nachfragen.

## Arbeitsstand in Phase 0

**Der Pilot ist noch nicht fachlich freigegeben.** Die [Entscheidungsvorlage](p12/README.md) nennt die fünf getrennt zu beurteilenden Aussagen und die noch fehlenden Nachweise. Das [Prüfpaket](p11/Auftrag-0.3.1.md) hält fest, welche Fassung eine externe Fachperson prüfen soll. Ein Merge bestätigt keine wissenschaftliche Wirkung.

| Unterlagen | Befund | Nächster Schritt |
|---|---|---|
| [P01 · Auftrag und Unabhängigkeit](p01/README.md) · [zwei Streitfälle](p01/streitfaelle.md) | Programmauswahl und damaliger Informationsstand sind getrennt. Ein Nullbefund kann zu ungenau sein, um einen relevanten Effekt auszuschließen. | Vor einer Entscheidung Besetzung, Interessen und unabhängige Prüfung nachweisen. Für P04 und P08 die Annahmen im Auftrag verwenden. |
| [P02 · Modellwahl](p02/README.md) · [sieben Steckbriefe](p02/modelle.json) | Sechs künstliche Jobs treffen die erwarteten Minijobgrenzen. Ein rückwirkend aktualisierter Steuerparameter scheidet für den Wissensstand Juli 2024 aus. | P09 und P10 müssen bei jeder Regel Geltungszeitraum und Datum der Bekanntgabe prüfen. |
| [P03 · Daten und Lücken](p03/README.md) · [Katalog](p03/katalog.json) | Die Quellen decken verschiedene Einheiten und Zeiträume ab. Hauptjob und alle Jobs einer Person sind ebenso zu unterscheiden wie Betreuungsdauer und nutzbares Zeitfenster. | Für P07 die Varianten pro Kennzahl prüfen. Ohne gemeinsamen Nachweis und erlaubten Zugang nur getrennte Szenarien rechnen. |
| [P04 · Untersuchungsplan](p04/README.md) · [Lohn](p04/lohn.md) · [Betreuung](p04/betreuung.md) | Wir betrachten dieselben Ausgangspersonen nach zwölf Monaten und dieselben Kinder nach sechs Monaten. Unbekannte Verdienste bleiben offen. Bei fehlenden Tagesangaben zeigen wir Grenzen der möglichen Lücke. | P05 bis P07 prüfen Studien, Wirkungswege und Messbarkeit. Relevanzgrenzen und notwendige Fallzahlen sind noch offen. |
| [P05 · Studienauswahl](p05/README.md) · [Treffer je Karte](p05/zuordnung.json) | Von 500 Treffern bleiben 468 zur Sichtung. Die 14 vorläufigen Karten beantworten weder L1 noch K1 vollständig. | A und B sichten unabhängig mit [getrennten Voten](p05/volltext.md). Fehlende Fassungen beschaffen und Überschneidungen klären. |
| [P06 · Wirkungswege](p06/README.md) · [Diagramme und Gegenproben](p06/diagramme.md) | 48 Verbindungen trennen Mechanismen, Störfaktoren, Drittwirkungen und Gesamtvergleiche. Eine Gesamtwirkung darf nicht noch einmal über Teilpfade gebucht werden. | In P09 gemeinsame Personen und Zeiträume beider Eingriffe abgleichen. |
| [P07 · Lebenslagen](p07/README.md) · [58 Messblätter](p07/messblaetter.json) | Zwei Kinder können zusammen 105 Minuten zusätzliche Abdeckung erhalten, während eine Angehörige eine Stunde weniger betreut. | [Fallzahlen planen und Ausfälle prüfen](p07/planung.md). Vergleichbarkeit je Sprache, Gruppe und Erhebungsform belegen. |
| [P08 · Politische Umsetzung](p08/README.md) · [Varianten und Quellen](p08/umsetzung.json) | Für beide Fälle sind vollständige, verspätete und eingeschränkte Umsetzung sowie die spätere Koalitionsvereinbarung getrennt erfasst. | P09 übernimmt die Varianten einzeln. In P10 historische Rechtsstände und tatsächlichen Vollzug prüfen. |
| [P09 · Modellübergaben](p09/README.md) · [Vertrag](p09/vertrag.json) | Zwölf Kinder erhalten passende Fenster. Vier verlieren sie im Nachbarort. In der Rechenprobe bleibt der Staatsetat durch Umschichtung gleich. | Vor einer Kopplung mit Verhaltens- oder Makromodellen die zusätzlichen Annahmen anhand von P10 überprüfen. |
| [P10 · Validierungsplan](p10/README.md) · [Prüfmatrix](p10/matrix.json) | Rechentests haben exakte Sollwerte. Offene empirische Toleranzen sperren die Abnahme. Ein zukünftiger Vergleich mit dem Nominallohnindex ist separat geplant. | Vor der Abgabe Datenstand, Schwellen und Testzeitraum bestätigen. |
| [P11 · Gegenprüfung](p11/README.md) · [Prüfpaket](p11/paket.json) | Fünf technische Gegenproben sind reproduzierbar. Das unabhängige Urteil fehlt. | Eine unbeteiligte Fachperson erklärt Interessen und prüft das festgeschriebene Paket. |
| [P12 · Pilotentscheidung](p12/README.md) · [Matrix](p12/entscheidung.json) | Weiterarbeit an konstruierten Fällen ist möglich. Hochrechnung und ungesicherte Wirkungen bleiben gesperrt. | Nach externer Prüfung die Leitung je Aussage entscheiden lassen und den Aufwand nachkalkulieren. |

Mit `python3 forschung/p09/vergleich.py` lässt sich das [künstliche Szenarienpaar](p09/vergleich.py) als JSON ausgeben. Die Ausgabe enthält Basispfad, Reform und Differenz je Zielgröße mit Messmonat, Einheit, Modul und Vertragsprüfsumme. Die Marktproben sind separat ausgewiesen. Werte ohne Freigabe zur Makrokopplung bleiben leer.

**Beispiel für den Unterschied zwischen Umsetzung und Wirkung.** Im konstruierten Kita-Fall sind an drei von fünf Tagen die passenden Schichten besetzt. Die Lücke sinkt von 300 auf 120 Minuten. Ob ein Ausbau diesen Zeitgewinn für eine ganze Gruppe verursacht, hängt auch davon ab, was ohne ihn geschehen wäre. Die Protokolle erklären, wie sich das prüfen lässt.

### Arbeitsunterlagen prüfen

Im Projektstamm mit Python ab 3.9 ausführen. Die ersten beiden Befehle prüfen die Unterlagen offline und testen das Verhalten bei absichtlich fehlerhaften Eingaben. Der dritte zeigt die Quellen und Messlücken für K1. Der vierte rechnet die künstlichen Beispiele der beiden Untersuchungsprotokolle nach. Für andere Kennzahlen K1 durch die Kennung aus dem Register ersetzen.

```sh
python3 forschung/pruefen.py
python3 -m unittest discover -s forschung
python3 forschung/p03/pruefen.py --indikator K1
python3 forschung/p04/messung.py
```

Die [GETTSIM-Probe mit Python 3.12](p02/README.md#probe-wiederholen) hat eine eigene Umgebung. Die Strukturprüfung installiert keine Pakete und führt die Probe nicht aus. Eine unabhängige Fachprüfung und ein genehmigter Zugang zu Mikrodaten stehen aus.

## Mindestlohn

Die beiden folgenden Kurzfassungen zeigen die ursprüngliche Idee. Für Zeitfolge, Zuordnung und Gegenproben gelten die [ausführlichen Diagramme](p06/diagramme.md). Für K1 zählen nur die tatsächlichen Ausfallfenster der Zielwoche. K4 ist eine Jahresgröße.

```mermaid
flowchart LR
  A[Lohnregel] --> L2[Bezahlte Zeit L2]
  A --> L3[Arbeitsdruck L3]
  A --> L4[Erwerbsstatus L4]
  A --> R[Stundenlohn]
  R --> L1[Brutto L1]
  L2 --> L1
  L4 --> L1
  L1 --> S2[Budget S2]
  S2 --> S1[Zufriedenheit S1]
  L3 --> S3[Belastung S3]
  B[Branchentrend vor der Reform] -.-> L2
  B -.-> L3
```

Der Bruttobetrag eines vollständig erfassten Jobs lässt sich rechnen. Die künftige Stundenzahl ist dafür eine Eingabe. Erst ein eigener Wirkungsnachweis erlaubt dem Modell, die Stunden als Reaktion auf die Regel zu verändern. Die Gruppe für L1 wird vor der Reform definiert. Bei fehlendem Folgestatus weder null einsetzen noch stillschweigend nur Erwerbstätige vergleichen.

## Betreuung

```mermaid
flowchart LR
  A[Kitaangebot] --> K1[Zeitlücke K1]
  Ausfall[Ausfall der Zielwoche] --> K1
  K1 --> K2[Informelle Hilfe K2]
  K1 --> L2[Bezahlte Zeit L2]
  A --> K3[Entwicklung des Kindes K3]
  A --> S1[Zufriedenheit der Eltern S1]
  B[Personal vor Ausbau] -.-> K4
  B -.-> A
```

Für den Gesamteffekt auf S1 dürfen Teilpfade über Arbeitszeit und Einkommen keine zweite Buchung erzeugen. Das Diagramm zeigt eine Auswahl. Die gestrichelten Pfeile markieren mögliche Störgrößen. Die Zeitfolge aus P06 muss für jede spätere Anwendung anhand realer Daten überprüft werden.

## Welche Unterlagen das Team anlegt

Die folgenden Vorlagen pro Vorgang kopieren. Noch nicht geprüfte Felder ausdrücklich als offen markieren. Vor dem Zugriff auf Prüfergebnisse die Fassung mit Commit und Datum fixieren. Ein nachträglich verändertes Ziel bekommt eine neue Fassung.

| Dokument | Pflichtangaben |
|---|---|
| Suche | Frage, Datenbank, Abfrage im Wortlaut, Datum, Filter, Treffer, Duplikate, geprüfte Volltexte, Ausschlussgründe, Prüfer und Dissens |
| Datenblatt | Kennung, Variablenname, Welle, Veröffentlichung, Rechte, Population, Gewicht, Einheit, Messfehler, Ausfallcode, Kosten, Ansprechpartner, Ausgabeprüfung und Alternative |
| Evidenzkarte | Eingriff, Zielgröße, Vergleichsgruppe, Zeitfenster, Design, Effektschätzer und Unsicherheit, Plausibilitätsprüfungen, Fallzahl, Überschneidungen, Finanzierung, Übertragbarkeit, abweichendes Votum |
| Wirkungsweg | Quelle, Ziel, Mechanismus, zeitliche Reihenfolge, Alternativerklärung, Gesamteffekt oder Teilpfad, Test und verantwortliches Modul |
| Entscheidung | Lauf und Version, Beleg, erlaubter Kontext, offene Einwände, zuständige und unabhängige Person, Ausschluss, Datum, Wiederholungsprüfung |

## Entwurf der Prüfmatrix

| Test | Referenz | Grenze | Wenn der Test scheitert |
|---|---|---|---|
| Lohnrechnung L1 bei festen Stunden | 100 h × 13,50 € gegen 90 h × 15 € | Differenz exakt 0 Cent | Regel sperren |
| Zeitfenster K1 | Bedarf 8–15 Uhr, Angebot 7–14 Uhr an fünf Tagen | 300 fehlende Minuten | Zeitrechnung sperren |
| Kapazität | 20 Zusagen, 12 besetzbar, 4 Verluste im Nachbarort | Höchstens 8 zusätzliche Plätze im Verbund | Bilanz und räumliche Abgrenzung prüfen |
| Historischer Wahlvergleich | Informationsschluss 22.02.2025 | Keine spätere Quelle als damalige Eingabe | Lauf zurückweisen und Wissensstand korrigieren |
| Prognose von L1 | Unbenutzte Periode gegen einfache Fortschreibung | Vorab Mindestverbesserung in Euro und zulässige Gruppenfehler anhand Messpräzision bestimmen | Keine Freigabe mit offener Grenze |
| Übertragung von S1 | Zielpopulation gegen Studiengruppe | Vergleichbares Instrument, Eingriff und ausreichende Überlappung belegt | Nur historischen Befund ausweisen |

Die ersten drei Zeilen sind konstruierte Rechenproben. Sie prüfen keine realen Verhaltensänderungen. Die späteren Zeilen verlangen neue Nachweise. Eine bestandene Strukturprüfung mit `python3 forschung/pruefen.py` ersetzt diese Arbeit nicht.
