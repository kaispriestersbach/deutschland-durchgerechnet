# Wann müssen wir mit der Beobachtung beginnen?

[Einführung 2015](lohn2015.md) · [Zwei Stufen 2022](lohn2022.md) · [Kita in Bad Laasphe](betreuung.md) · [Kalender](pruefen.py) · [Gegenproben](../../test_vorlauf.py)

**Ergänzung vom 20.12.2026 zu [#21](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/21), [#43](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/43) und [#1](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/1).** Bereits eine Ankündigung kann Lohnvereinbarungen oder die Anmeldung eines Kindes beeinflussen. Wer die Ausgangsgruppe erst danach bildet, könnte einen Teil der Reaktion übersehen. Wir prüfen die Folgen alternativer Zeitpunkte für die Datenauswahl. Ob Menschen tatsächlich früher reagierten, bleibt offen.

## Wie sich das Lohnfenster verschiebt

[Protokoll L1](../../../forschung/p04/lohn.md) verlangt den letzten vollen Monat B vor dem frühesten glaubwürdigen öffentlichen Hinweis auf die konkrete Änderung. Je Eintrag aus [F1](lohn2015.json) und [F6](lohn2022.json) stellt die Rechnung eine bedingte Frage. Welche Daten bräuchten wir, wenn dieser Hinweis schon genügte? Auch eine bloße Forderung wird so als Grenzfall geprüft. Ihre Aufnahme bestätigt weder eine Einigung noch die Glaubwürdigkeit des Termins. Die Auswahl der Quellen ist gezielt und nicht vollständig. Ein späterer Hinweis verschiebt eine bereits belegte Grenze nie nach hinten.

| Prüfstand | B | Vollständige zwölf Verdienstmonate | Scheinvergleich | Abstand B bis Beginn |
|---|---|---|---|---|
| [F1.1](../../f1/plan.json) | Oktober 2013 | November 2012 bis Oktober 2013 | November 2012 bis April 2013 | 15 Monate |
| [F6.1](../../f6/plan.json) | Mai 2020 | Juni 2019 bis Mai 2020 | Juni bis November 2019 | 26 Monate bis Juli und 29 bis Oktober 2022 |

- Für Oktober 2022 gilt dieselbe frühe Grenze wie für Juli. Ein noch früherer Hinweis auf eine der beiden Stufen verschiebt den Ausgangsmonat **beider** Stufen. Die Anspruchsgrenzen und die Zielmonate bleiben getrennt. Bei Kombination mehrerer Hinweise ist das früheste der jeweiligen Fenster maßgeblich.
- Der Scheinvergleich reicht von B−11 bis B−6. Das alternative Dreimonatsmittel beginnt in B−2. Das Programm meldet die gegenüber dem bisherigen Plan neu benötigten und wegfallenden Monate. Bei mehr als zwölf Monaten Vorverlegung tauscht sich das ganze Fenster aus.
- Bei jeder Verschiebung müssen die Personen und alle zugehörigen Jobs aus den damaligen Unterlagen neu zugeordnet werden. Die spätere Gruppe rückwirkend festzuhalten würde Personen ohne dort beobachtbare Beschäftigung ausschließen. Wie viele Personen wechseln, lässt sich mit veröffentlichten Tabellen nicht zählen.
- Die Zielmonate bleiben Januar 2016, Juli 2023 und Oktober 2023. Ein früherer Ausgangsmonat vergrößert den Abstand. Branchenwechsel, Abgänge und weitere Lohnänderungen sind dann über längere Zeiträume zu erfassen. Der Kalender löst keine dieser Zuordnungen.

## Wie ein unklarer Start den Kita-Vergleich verändert

Unter der Annahme des [Kreisvorschlags vom 15.11.2016](https://www.siegen-wittgenstein.de/Kreisverwaltung/Mitteilungen-R%C3%BCckfallebene/Pilotprojekt-L%C3%A4ngere-und-flexiblere-%C3%96ffnungszeiten-in-drei-Kitas-geplant.php?FID=2170.1110.1&ModID=255) als örtliches Signal reicht der Vorlauf vom 22. August bis zum 13. November 2016. Der [Kreisbericht](https://www.siegen-wittgenstein.de/Kreisverwaltung/Mitteilungen-R%C3%BCckfallebene/KitaPlus-L%C3%A4ngere-Offnungszeiten-gut-nachgefragt.php?FID=2170.1482.1&ModID=255) und die [Angabe der AWO](https://awo-siegen.de/familienzentrum-bad-laasphe) erlauben keine eindeutige Datierung der erstmaligen Verlängerung. Ein schon 2016 bestehendes Angebot könnte selbst die Ausgangswochen betreffen.

Die Rechnung unterstellt **ausschließlich für die Kalenderprobe**, dass der zugewiesene Starttag im August 2017 lag. Jeder der 31 Tage wird durch die [ursprüngliche Datumsfunktion](../../../forschung/p04/messung.py) geschickt. Die fünf resultierenden Wochen haben keine Wahrscheinlichkeitsgewichte. Der [Fallbericht](betreuung.md) erläutert, was den Vergleich sperrt. Die [datierten Belege](betreuung.json) enthalten keine erfundenen Zeitpunkte für undatierte Quellen.

Ein Gebiet mit einer eigenen Ankündigung am letzten Sonntag der Zielwoche scheidet noch für die ganze Woche aus. Erfolgt diese am folgenden Montag, könnte die erste Woche zeitlich passen, die vierwöchige Zusatzprüfung scheitert. `vergleichszeit` verlangt für eine zeitliche Eignung einen Beleg, dass bis einschließlich zum jeweiligen Ende weder Ankündigung noch Einführung stattgefunden haben. Eine einzelne spätere Meldung belegt das nicht. Die [übrigen Kriterien](../../../forschung/p04/betreuung.md) wie Personalverflechtungen, Bedarf und Vergleichbarkeit sind gesondert nachzuweisen. Das [A1-Muster](../../a1/plan.json) bleibt von diesem Fall getrennt.

## Reproduzieren

Im Projektstamm mit Python ab 3.9 und ohne Netz.

```sh
python3 -B pilot/pruefungen/vorlauf/pruefen.py --json
python3 -B -m unittest pilot.test_vorlauf
```

Der Bericht enthält die Fundstellen und je Kennung das zugehörige Lohnfenster. Für K1 stehen der technische Musterfall und die bedingten Wochen in getrennten Feldern. Die Prüfsummen binden die extrahierten Angaben und die bisherigen Pläne. Änderungen der Originalseiten erkennt der Offline-Lauf nicht. Erst nach fachlicher Quellenprüfung, belegtem Zugriff auf passende Vorperioden und Festlegung des Vergleichs kann ein neuer Plan versioniert werden. Keine historische Prognose, Festlegung von Toleranzen oder Freigabe.

## Welche Ergebnisse müssten vorab verborgen bleiben?

Bei beiden Annahmen zum Ankündigungszeitpunkt in Bad Laasphe liefert `zurückzuhalten` dieselben 56 Tage vom 05.02. bis einschließlich 01.04.2018. Die Liste vereinigt alle fünf möglichen vierwöchigen Prüfzeiträume beim **angenommenen Startmonat August 2017**. Für diesen Entwurf müssten Tagesberichte der Ausgangskinder in allen betroffenen Gebieten einschließlich verbundener Nachbarorte bis zur Entscheidung über den Kalender getrennt bleiben. Das verhindert, dass die spätere Auswahl einer günstigen Woche den Vergleich verzerrt. Falls ein anderer Startmonat belegt wird, müssen Umfang und bereits bekannte Beobachtungen erneut geprüft werden. Derzeit liegen keine zurückgehaltenen Daten vor.

Die Zeitrechnung `k1_mustertag` zeigt auch, warum längere Öffnungszeiten allein wenig über das Ergebnis sagen. Der Rahmen des Kreisberichts wächst um 210 Minuten am Tag. Die Überschneidung mit dem Bedarf von 8 bis 15 Uhr aus A1 wächst um **null** Minuten. Ob ein bestimmtes Kind tatsächlich einen Platz und eine Betreuung hatte, ist unbekannt.
