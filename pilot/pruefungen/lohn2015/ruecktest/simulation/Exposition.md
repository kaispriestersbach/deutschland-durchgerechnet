# Was zwischen Ausgangsmonat und Reform geschah

[Erste sieben Ereignisse](Ereignisse.md) · [Frühere Quellen](vorereignisse.json) · [Rechnung](exposition.py) · [Tests](../../../../test_exposition2015.py)

Die Erweiterung ordnet sieben weitere Belege aus 2013 und 2014 ein. Damit umfasst die gemeinsame Chronik 14 Ereignisse. Neun der zitierten Dokumente tragen ein Datum bis Ende 2014. Fünf spätere Dokumente bleiben von der Prognose getrennt. Für **keines** der 14 Ereignisse sind Effektstärke, ursprüngliche Betroffenheit der vier Gruppen oder Unabhängigkeit der Bewertung belegt.

## Erweiterte Chronik

| Ereignistag | Entscheidung oder Veröffentlichung | Belegdatum | Prüfauftrag |
|---|---|---|---|
| 2013-05-02 | [EZB kündigt Senkung des Hauptrefinanzierungssatzes auf 0,50 % an](https://www.ecb.europa.eu/press/pr/date/2013/html/pr130502.en.html) | 2013-05-02 | Ab 8. Mai. Abhängigkeit von Bankkrediten und Zinsbindung bereits vor der Veränderung prüfen. |
| 2013-06-24 | [Gesetzentwurf der Bundesregierung zur Aufbauhilfe nach dem Hochwasser](https://dserver.bundestag.de/brd/2013/0524-13.pdf) | 2013-06-24 | Datum der Bundesratsdrucksache. Schäden im Mai und Juni sowie Wiederaufbau können gegenläufig wirken. Standort vor dem Hochwasser, Auftragsstruktur und tatsächlich betroffene Orte prüfen. |
| 2013-11-07 | [EZB kündigt Senkung des Hauptrefinanzierungssatzes auf 0,25 % an](https://www.ecb.europa.eu/press/pr/date/2013/html/pr131107.en.html) | 2013-11-07 | Ab 13. November. Refinanzierungstermine, Festzins und Währungsräume vergleichen. |
| 2014-06-05 | [EZB kündigt negativen Einlagesatz von −0,10 % an](https://www.ecb.europa.eu/press/pr/date/2014/html/pr140605.en.html) | 2014-06-05 | Ab 11. Juni. Bankbeziehungen und Abhängigkeit von kurzfristigem Kredit prüfen, gleichzeitige Senkung des Hauptrefinanzierungssatzes mitführen. |
| 2014-07-31 | [Veröffentlichung der EU-Regeln für Ausfuhren bestimmter Ausrüstung für die russische Ölindustrie](https://eur-lex.europa.eu/eli/reg/2014/833/oj/deu/pdf#page=3) | 2014-07-31 | Produkte aus Anhang II, Lieferziele, Vertragsdaten und Genehmigungen abgleichen. Genehmigungspflicht und tatsächlichen Lieferausfall getrennt ermitteln. |
| 2014-08-07 | [Russland untersagt die Einfuhr bestimmter EU-Produkte, darunter Obst und Gemüse](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32014R0932#page=1) | 2014-08-30 | Exportanteile, Saison und Verderblichkeit vor dem Ereignis bestimmen. EU-Hilfen, Umlenkung der Lieferungen und gemeinsame Lieferketten berücksichtigen. |
| 2014-09-04 | [EZB kündigt Senkung des Hauptrefinanzierungssatzes auf 0,05 % an](https://www.ecb.europa.eu/press/pr/date/2014/html/pr140904.en.html) | 2014-09-04 | Ab 10. September. Vorherige Zinsänderungen und Ankündigungen weiterer Maßnahmen bei der Abgrenzung berücksichtigen. |

Die vier geldpolitischen Termine gehören zu einem gemeinsamen Zinsverlauf. Sie können auch mit den späteren Ankäufen und Währungsänderungen zusammenhängen. Die Einfuhrbeschränkung und die EU-Unterstützung sind gemeinsam zu untersuchen. Die Datierung des Gesetzentwurfs zur Fluthilfe ist weder der Beginn des Hochwassers noch der Auszahlungszeitpunkt. Für die Vorprüfung Aufträge und betroffene Standorte bereits **vor** den Schäden bestimmen.

Diese erste Suche in EZB-Mitteilungen, EUR-Lex und parlamentarischen Drucksachen zu Zinsen, Handelsregeln und Wiederaufbau ergänzt die frühere Zeitlücke. Sie ist selektiv. Eine vollständige Prüfung muss je Vergleichsmarkt die lokalen Branchenregeln, regionale Ereignisse, Gegenmaßnahmen, angekündigte Vorläufe und alle Vorfenster des [Analyseplans](../README.md) einschließen. Ab Oktober 2012 sind auch Zeiträume ohne Treffer als geprüft oder ungesichtet zu kennzeichnen. Zurückgehaltene Zielwerte und spätere Modellfehler dürfen die Suche und die Marktentscheidung nicht steuern.

## Was bei fehlender Zuordnung noch begrenzbar ist

Die beiden Bögen enthalten je 56 Zeilen für vier Gruppen pro Ereignis. Eine Datei gilt für September 2013, die andere für Oktober 2013 als Ausgangsmonat B. Es darf keine nachträgliche Auswahl anhand der Zielergebnisse geben. Die Spalte `vorstand_strikt_vor` bezeichnet den frühesten von zwei Terminen, Beginn von B und Ereignistag. Die Daten zur Betroffenheit müssen davor liegen. Ein früheres Signal kann einen noch früheren Stand erfordern. Auch die zeitliche Verfügbarkeit der Fassung muss die Datenstelle belegen.

Für jede Gruppe Gewichte aus dem vorab definierten Bestand summieren. Bei Grundgewicht N, sicher betroffenem Gewicht J und unbekanntem Gewicht U liegt der Anteil in [J/N, (J+U)/N]. Gewichte in gemeinsamer ganzzahliger Skalierung je Gruppe angeben. Ungewichtet entspricht eine Person einer Einheit. N enthält auch Personen, die später gehen. `grenzen` erwartet einen geprüften Viererblock, die Basis, das Ereignisdatum und eine unabhängig begründete Obergrenze in Cent für die Veränderung pro exponierter Person oder `None`. Die leeren Auftragsbögen dienen der getrennten Erhebung und Gegenprüfung. Ihr Inhalt wird nicht automatisch als Evidenz eingelesen.

Für die Vorzeichen (+, −, −, +) ergibt sich das Minimum aus den unteren Enden beider positiven und den oberen Enden beider negativen Beiträge. Für das Maximum gilt die umgekehrte Zuordnung. Bei identischer Änderung aller Betroffenen zählt der größere Absolutbetrag. Bei frei unterschiedlichen Richtungen werden alle oberen Anteile addiert. Beide Regeln begrenzen die zusätzliche Störung des **Kontrasts**, getrennt von sonstigem Resttrend. Sie gelten für das Produkt der vier Intervallmengen. Abhängigkeiten können diese Menge einschränken.

| Ungeklärtes Gewicht je Gruppe in Prozentpunkten | Kontrast der Anteile | Bei gleicher Änderung | Bei verschiedenen Richtungen |
|---:|---:|---:|---:|
| 0 | 0,20 bis 0,20 | 10 € | 60 € |
| 10 | 0 bis 0,40 | 20 € | 80 € |
| 40 | −0,60 bis 1,00 | 50 € | 140 € |

Die drei Kunstbeispiele nehmen 60, 20, 30 und 10 % sicher Betroffene und höchstens 50 € Änderung an. Niemand darf diese Annahmen auf ein historisches Ereignis übertragen. Ohne Kanalgrenze bleiben beide Eurobeträge offen. Eine automatische Summierung über Ereignisse findet wegen möglicher Überschneidungen nicht statt.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.exposition --ausgabe output/forschung/teilhabe/ereignisse
python3 -B -m unittest pilot.test_exposition2015
```

Der Befehl erzeugt zwei unveränderte TSV-Vorlagen und einen Bericht mit Prüfsummen. Für die Bearbeitung Kopien in der zugelassenen Umgebung nutzen. Für eine unabhängige Zweitsichtung getrennte Kopien mit denselben leeren Nachweisfeldern ausgeben. Die ursprüngliche Chronik und der [frühere Schockversuch](Folgen.md) bleiben separat reproduzierbar.
