# R0 · 18 Entscheidungen vor dem Vergleich der sieben Programme

**Arbeitsfassung vom 22. Dezember 2026 für [#79](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/79)** · [Referenzszenario und Gegenfinanzierung](Rahmen.md) · [262 Positionen](positionen.csv) · [Konsolidiertes Register](../konsens/README.md)

## 1 · Was gilt für alle sieben Programme?

Das [Referenzmodell in R1](../../r1/README.md) verbindet ausgewählte Eingriffe mit den Konten von Haushalten, Betrieben und Staat. Die [Zuordnung zu Q01–Q18](../../r1/annahmen.csv) zeigt, welche Aussagen bereits als synthetische Rechnung geprüft werden und wo nur die Grenzen eines Vergleichs feststehen.

**Q01 · Gemeinsame Referenz.** Wir vergleichen dieselben Menschen und Betriebe im selben Monat mit und ohne das jeweilige Paket. Für den Wahlvergleich gilt der Wissensstand vom 22.02.2025. Der [Jahrespfad](pfad.csv) beginnt 2025, der Vergleich umfasst 2026 bis 2029. Die [Quellen](belege.csv) reichen bei Wachstum und Verbraucherpreisen bis zum Prognosejahr 2027. Die Fortführung beider Raten 2028 und 2029 ist eine Modellannahme. 2035 und 2045 erfordern eigene Pfade. Bei allen [sieben PDF-Fassungen](fassungen.csv) fehlt ein sicherer Nachweis der frühesten Veröffentlichung genau dieser Datei. Für einen historischen Vergleich kann eine rechtzeitig belegte einzelne Passage genügen.

**Q02 · Gegenfinanzierung.** Der erste Lauf zeigt die nach belegten Finanzierungszusagen verbleibende Lücke. Anschließend prüfen wir getrennt eine zusätzliche Steuer, eine Ausgabenkürzung und einen Kredit. Jede Variante braucht eine Angabe dazu, wer wann zahlt. Im [synthetischen Beispiel](Rahmen.md#2--derselbe-testfall-vier-finanzierungswege) belasten Steuer und Kürzung die beiden Haushalte zusammen mit jeweils 80 Einheiten. Die Aufteilung wechselt von 60 und 20 auf 0 und 80. Beim Kredit bleibt die Finanzierung des späteren Schuldendiensts offen. Die [Konten](konten.csv) trennen Bund, Länder, Kommunen und Sozialkassen.

**Entscheidungsvorschlag für die erste gemeinsame Rechnung.** Zuerst pro Forderung eine direkte Wirkung mit unveränderten Stunden, Mengen und Portfolios ermitteln. Die Regel bei fehlendem Termin testweise ab Januar 2026 anwenden und denselben Lauf ab Januar 2027 wiederholen. Explizite Termine und Übergänge haben Vorrang. Dann je Programm die Ansprüche zusammenführen, Doppelzählungen entfernen und die Finanzierung erneut prüfen. Ergebnisse getrennt je Gruppe, Zeitpunkt und Variante zeigen. Bei unterschiedlicher Abdeckung die gemeinsame Schnittmenge und ausgelassene Bestandteile offenlegen. Wenn eine offene Annahme das Vorzeichen verändern kann, bleibt die Richtung des Gesamteffekts offen.

## 2 · Wo müssen wir Annahmen treffen?

Jedes Blatt nennt die offene Entscheidung, die vorgeschlagene Regel, benötigte Daten, eine berechnete Gegenprobe und Bedingungen für eine Freigabe. Unter den einzelnen Fällen stehen die Programmangabe mit Seitenverweisen, der Modellvorschlag, der Zeitpunkt, die betroffenen Konten, Alternativen und die Messgröße. Die folgende Reihenfolge folgt den Abhängigkeiten der [Priorisierung](../konsens/README.md).

| Frage | Fälle | Entscheidend für die Rechnung |
|---|---:|---|
| [Q01 · Gemeinsamer Ausgangspfad](fragen/Q01.md) | alle | Belegdatum, Inkrafttreten, Beginn und volle Wirkung unterscheiden. [Vier Indexvarianten](fortschreibung.csv) zeigen den Einfluss der Referenz. |
| [Q02 · Öffentliche Haushalte](fragen/Q02.md) | 12 | Wann fließt zusätzliches Geld? Startkapital, Kredit, Zuschuss, interne Umbuchung und tatsächliche Ausgabe unterscheiden. |
| [Q03 · Währungsordnung](fragen/Q03.md) | 2 | Vertragswährung und Wechselkurs getrennt festlegen. Ohne Umtauschmöglichkeit bleibt ein einheitlicher Eurovergleich offen. |
| [Q04 · Aufenthalt und Rückkehr](fragen/Q04.md) | 15 | Auch bei der AfD-Forderung zur Remigration freiwillige Rückkehr, Verfahren, Rechtsmittel, Vollzug und tatsächlichen Wegzug je Person trennen. |
| [Q13 · Prüfung und Rechtsänderung](fragen/Q13.md) | 1 | Bei der Zustimmungslösung zwischen Prüfung, Beschluss und tatsächlicher Geltung unterscheiden. |
| [Q18 · Zugang zur Existenzsicherung](fragen/Q18.md) | 5 | Welche Beitragsmonate zählen? Nach Leistungsende Anschlussanspruch, Bezugslücke und Wohnsitz getrennt verfolgen. |
| [Q05 · Rentenniveau](fragen/Q05.md) | 6 | Standardrente, letztes Netto und durchschnittliches Lebensnetto als verschiedene Bezugsgrößen führen. |
| [Q06 · Rentenstufen und Steuer](fragen/Q06.md) | 4 | In welcher Reihenfolge greifen Zuschlag, Untergrenze und Steuer? Welche weiteren Einkünfte zählen? |
| [Q15 · Renteneintritt und Weiterarbeit](fragen/Q15.md) | 9 | Versicherungszeiten, individuelle Wahl des Beginns sowie Freigrenze oder Freibetrag bei Weiterarbeit klären. |
| [Q16 · Versichertenkreis und Rentenkasse](fragen/Q16.md) | 7 | Neue Beiträge, alte Verpflichtungen, Fondsüberweisungen und künftig erworbene Rechte gemeinsam fortschreiben. |
| [Q07 · Vermögen und Erbschaften](fragen/Q07.md) | 14 | Vermögenseinheit, Bewertung der Spitze, Bemessungsgrundlage, Tarif und Stundung festlegen. |
| [Q08 · Einkommensteuer](fragen/Q08.md) | 9 | Wie verlaufen Tarifzonen? Wer wird gemeinsam veranlagt und wer nutzt ein Wahlrecht? |
| [Q17 · Arbeit und Kapitalerträge](fragen/Q17.md) | 4 | Realisierung, Verlustverrechnung und Anrechnung bereits gezahlter Steuer bestimmen. |
| [Q09 · Grundsicherung und Wohngeld](fragen/Q09.md) | 5 | Anrechnung, effektiven Entzug, tatsächliche Inanspruchnahme und Sanktionen getrennt abbilden. |
| [Q10 · Lohnuntergrenze](fragen/Q10.md) | 6 | Erfasste Stunden, Ausnahmen, Bindung und Einhaltung gegenüber dem gemeinsamen Lohnpfad bestimmen. |
| [Q11 · Leistungen je Geburt](fragen/Q11.md) | 4 | Welches Konto zählt? Erstattung, Gutschrift und gleichzeitig genutzte Elternmonate abgleichen. |
| [Q12 · CO₂-Erlöse und Strompreise](fragen/Q12.md) | 3 | Wie viel bleibt nach bestehenden Bindungen für Stromsteuer, Netzentgelte und Rückverteilung? Mit Q02 abstimmen. |
| [Q14 · Wohnungsbestand](fragen/Q14.md) | 2 | Einzelgesellschaft und Konzern vergleichen. Eigentumswechsel, Entschädigung, Miete und Neubau separat messen. |

## 3 · Welche Aussagen tragen die Belege?

- **Text und Herkunft.** Q01 gilt für alle 10.309 Positionen. Die übrigen 17 Fragen betreffen 262 ausgewählte P1-Positionen. Sechs davon haben je zwei Bezüge. Die 268 Zuordnungen gehen in 108 Fälle ein. Diese bündeln gemeinsam auszulegende Regeln, auch über Parteien hinweg. Ein Wiederholungsbeleg oder ein zweiter Fragebezug erzeugt keinen weiteren Geldfluss. 28 weitere P2-Positionen liefern Kontext und behalten ihre Priorität.
- **Annahmen.** In 192 der 262 Registerzeilen ist das Zeitfeld offen, in 256 das Finanzierungsfeld. Diese Zählung beschreibt den bisherigen Erfassungsstand. Manche Zeilen enthalten beispielsweise eine Bedingung ohne eigenen Finanzbedarf. Die [Einzeltabelle](positionen.csv) bewahrt die ursprünglichen Felder neben den vorgeschlagenen Zeit- und Buchungsregeln. Ein Fragezeichen steht für eine unbekannte Angabe.
- **Prüfstand.** Die Arbeitsvorschläge der KI und die [18 synthetischen Gegenproben](proben.csv) machen Folgen alternativer Annahmen sichtbar. Nur die jeweiligen Ausschnitte sind in [Python](proben.py) umgesetzt. Die 108 Auslegungsfälle brauchen eine unabhängige fachliche Prüfung am Original. Für eine Hochrechnung fehlen unter anderem repräsentative Mikrodaten, vollständige Rechts- und Haushaltsstände sowie empirisch geprüfte Verhaltensreaktionen. Keine der 262 Positionen ist hier zur Parteibewertung freigegeben.

## 4 · Nachvollziehen und weiterarbeiten

[Entscheidungen](entscheidungen.csv), [Fallzuordnungen](auslegungen.csv), [Testeingaben und Sollwerte](proben.csv), [Belege](belege.csv) und [Jahrespfad](pfad.csv) sind die bearbeiteten Eingaben. Das [Prüfskript](pruefen.py) verbindet sie über die Kennungen mit dem [Register](../konsens/register.csv) und den [Fragen](../konsens/fragen.csv). Die Tabellen nutzen Semikolon als Trennzeichen und Punkt als Dezimalzeichen.

```sh
python3 forschung/programmauftrag/r0/p1/pruefen.py
python3 -m unittest discover -s forschung -p test_p1.py
```

Der erste Befehl prüft die vollständige Zuordnung, die Rechenbeispiele und die abgeleiteten Dateien. Mit `--schreiben` werden die 18 Frageblätter sowie Positionen, Fassungen, Indexvarianten und Konten neu erstellt. Mit `--lokal` kommt bei vorhandenem Textarchiv die interaktive Ansicht in `output/forschung/programmauftrag-2025/r0/p1/index.html` hinzu. Sie enthält Originalstellen, ist ohne Server lesbar und bleibt lokal.

**Übergabe an [#80](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/80).** Für jeden Teilvergleich zuerst die betroffenen Referenzregeln, Datenstände und Haushaltskonten mit Geltungszeitraum festlegen. Für die fachliche Entscheidung je Fall die bestätigte Lesart, verbleibende Varianten und den Beleg festhalten. Die übrigen Fragen Q19 bis Q32 bleiben im [Prüfplan](../konsens/fragen.csv).
