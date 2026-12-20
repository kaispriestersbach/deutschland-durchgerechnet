# H1 · Können andere dieselben Modellantworten herleiten?

[Auftrag #46](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/46) · [Ergebnisfreier Arbeitsauftrag](auftrag.json) · [Interner Bestand](manifest.json) · [Gegenrechnung](gegenprobe.py) · [Prüfung](pruefen.py) · [Tests](../test_h1.py)

**H1.1 vom 20.12.2026. Nur interne Vorbereitung.** Die technische Wiederholung stimmt mit dem eingefrorenen [Vergleich G5–G7](../kopplung.md) überein. Ein anderer Rechenweg zeigt zwei mögliche Centwerte für denselben Konsumimpuls. Ein zusätzlicher Test kehrt die Richtung eines Unterschieds bei Wartezeiten um. Beides erfordert eine Erklärung im Prüfbericht. Ein zweites Team hat noch keine Prüfung dokumentiert. Übergabe, unabhängige Abnahme, Modellgewichte und politische Wirkungsfreigabe bleiben offen.

## Zuerst den Prüfauftrag trennen

Wer unabhängig nachrechnen soll, benötigt nur [auftrag.json](auftrag.json). Die übrigen H1-Dateien, dieses Dokument, das Repository und die Berichte enthalten Ergebnisse oder Hinweise darauf. Der Auftrag enthält die beiden Regeln je Arm, Finanzierung, Jahresfolgen, identische Schocks je Paar, Einheiten, Vergleichsziele, Losfolge und ein leeres Formular. Er lässt sich ohne Ausführung der Modelle bytegleich ausgeben.

```sh
python3 -B pilot/h1/pruefen.py --auftrag --json
```

Der SHA-256-Wert des unveränderten Auftrags ist `b8547e9c0e52cfb2bdad1f51d6ffb4f8a00db49335be8d4ba5ef5c45d0e883b3`. Die prüfende Stelle hinterlegt eine separate Kopie des Formulars. Der Originalauftrag bleibt unverändert.

1. **Vor Übergabe** dokumentiert die Projektleitung Zweck, Rollen, getrennte Zuständigkeit für Hinterlegung und Vergleich, Interessenbindungen, Finanzierung und zulässige Nutzung. Das zweite Team soll an Entwicklung, Parameterauswahl und Ergebnisprüfung bisher unbeteiligt gewesen sein. Vorwissen offenlegen. Wer bereits Resultate kennt, kann eine technische Reproduktion leisten, aber keine blinde Nachrechnung dieser Resultate.
2. **Datenrechte** für den Kunstauftrag und den benannten Empfängerkreis vor Weitergabe bestätigen. Die Aufgabe erfordert keine realen Einzelfälle, externen Datenbanken, Originalpublikationen oder Anmeldedaten. Es besteht keine unterstellte Erlaubnis zur Weitergabe des privaten Repositories, von Prüfwerten oder Quellenauszügen. Die [E1-Sperren](../e1/README.md) gelten fort. Hier wurde nichts übermittelt.
3. **Vorbelegung** beschränkt sich auf Design und Eingaben. Das zweite Team legt vor Einsicht in Ergebnisse den eigenen Ansatz, Abbruchregeln, Lösungsauswahl bei mehreren Fixpunkten, Rechenpräzision und Ausgabeschema mit Datum und Hash in einer unabhängigen Hinterlegung fest. Mindestens die Referenz und eine alternative Struktur vollständig berechnen. Abweichungen vom Auftrag separat ausweisen. Die interne Vorgabe entstand nach Kenntnis der G-Ergebnisse und ist keine historische Präregistrierung.
4. **Vor Öffnung** werden eigene Skripte, Eingaben, Laufumgebung, beide Armergebnisse und alle Abbrüche unveränderlich hinterlegt. Zeitpunkt, Prüfsummen und Zuständigkeit getrennt bestätigen. Erst anschließend die interne Rechnung öffnen. Der Hash allein belegt weder Datum noch Unabhängigkeit.
5. **Vergleich** je Größe, Paar, Modell und Zeitpunkt durchführen. Zuerst Einheiten, Grundgesamtheit, Startzustand, Finanzierung und Schocks abgleichen, dann Niveaus, Differenzen und Strukturabstände. Jede Abweichung im definierten Ausgaberaster protokollieren. Abweichende Annahmen einzeln oder bei Abhängigkeit als Paket gegenprüfen. Bei ungeklärtem Dissens beide Ergebnisse erhalten, keine Auswahl nach Nähe zum eigenen Wert. Erneute Bearbeitung mit neuer Fassung und Änderungsgrund. Ein externes Votum benennt Befund, Reichweite, Gegenargumente und ausgeschlossene Größen.

## Welche Ergebnisse überhaupt vergleichbar sind

| Ziel und Einheit | Intern gemeinsam zeigen | Abgrenzung und zwei zu prüfende Einflüsse |
|---|---|---|
| G5 Konsum und Lohn, nominale Cent pro Jahr | Reform minus Basis, statisch, Festpreis, Engpass, Konsumneigung 40 und 80 % | Konsumneigung und reale Zusatzkapazität. Keine Addition der ersten Runde. |
| G5 realer Stundenlohn in Cent von 2025 | Dieselben fünf Varianten | Inlandskapazität und Preise des Importkorbs. Jahreslohn und Stundenkaufkraft haben verschiedene Nenner. |
| G5 Schuld Ende des Jahres, nominale Cent | Dieselben fünf Varianten | Zusätzliche Lohnsteuer auf den Mehrlohn und Zins auf den Anfangsbestand. |
| G6 Transfer, erste Importe und Zinskosten, nominale Jahrescent | Einfache Finanzierung und Reaktionen von Partnern, Investoren oder beiden | Konsumimportanteil und Zinspfad. Der Zinsvergleich mit G5 ist ohne Steuerrückfluss deckungsgleich. |
| G6 Exportstücke und Investitionen des Beispielbetriebs in Cent von 2025 | Basisniveau und Reformdifferenz je Struktur | Gesamtkontingent und Aufteilung. Die Veränderung beider Arme verschwindet in der Differenz. |
| G7 zugeteilt, offen, örtliche Minuten je Kind und Verbundminuten je Woche | Alle 13 Monatsstände, Warteschlange, festes Los und Agenten, zehn oder drei Tauschmöglichkeiten | Kapazitätsvorlauf und verdrängte Stellen. Stichtage niemals als Monatsmengen addieren. |
| G7 Wartemonate bis T+12 und rechtszensierte Fälle | Dieselben Regeln getrennt für zehn direkt Zugangsberechtigte, zehn mit Diensttausch und alle 20 | Losrang und Tauschkapazität. Keine Fortsetzung ab Februar 2027. |

Für G5 und G6 sind beide W2-Pfade 2025–2045 enthalten. Die Beispiele benutzen verschiedene Betriebe. G7 ist ein eigener, über die Kürzung eines Alternativangebots finanzierter Kapazitätsfall. Seine Beobachtungszeit endet vor dem Bruch 2030. Die genannten Einflussgrößen sind Prüfkandidaten. Eine empirische Rangfolge ist offen. Übergreifende Wirkung, BIP und Gewichte bleiben leer. Für eine Gewichtung wären unabhängige zeitlich vorgelagerte Vorhersagen für dasselbe Ziel, dieselbe Population und denselben Horizont mit vorab definiertem Bewertungsmaß erforderlich. [H2 im Entwicklungsplan](../../konzept/Entwicklungsplan.md) beschreibt die nächste Stufe.

## Was die interne Gegenrechnung findet

**G5.** Statt der Originaliteration durchsucht H1 ganze Cent um die stetige Lösung. Sei q die Konsumneigung, T der Transfer in Cent und p der Produktivitätsindex mit Werten 98 oder 100. Ohne Mengenlimit ergibt sich C = qT / (1 − 28q/p). Bei einem Engpass gilt zusätzlich die Obergrenze q × (T + 700000/p). Alle exakten Centlösungen bleiben im Bericht. Die kleinste dient dem Vergleich mit dem ursprünglichen Start bei null. Diese Wahl stimmt in den geprüften Fällen überein. Sie ist keine allgemeine Eindeutigkeitsaussage.

Beim konstanten Festpreispfad ab 2026 sind **721,15 € und 721,16 €** exakte Lösungen. Beide enthalten 144,23 € zusätzliche Importe und 57,69 € zusätzliche Steuer. Der zusätzliche Lohn beträgt 288,46 € oder 288,47 €. Beide Male fließen 28,85 € an die Sozialkasse. 60 % des zusätzlichen verfügbaren Einkommens führen nach Cent-Rundung wieder zum jeweiligen Konsumwert. Schon 2025 sind bei Festpreis, Engpass und hoher Quote rein rechnerisch null oder ein Cent möglich. Gleiche Arme und Initialisierung mit null liefern dort zwingend die Nulldifferenz. Der zweite Wert bezeichnet keinen vorzeitigen Politikeffekt.

**Warum fünf Cent je Richtung ausreichen.** Die Rundung der Importe verschiebt die Inlandsmenge um höchstens ½ Cent. Daraus entstehen im Lohn höchstens 25/98 Cent. Die Rundung beider Arm-Löhne addiert im Differenzbetrag höchstens einen Cent. Die gerundeten Steuer- und Beitragsdifferenzen kosten jeweils höchstens einen weiteren Cent. Bei q ≤ 0,8 ist der Fehler eines vollständigen Rücklaufs inklusive abschließender Konsumrundung höchstens

```text
E = 0,5 + 0,8 × (0,7 × (1 + 25/98) + 2) = 981/350 Cent.
L = 0,8 × 0,8 × 0,7 × 50/98 = 8/35.
```

L begrenzt die Steigung des stetigen Rücklaufs. Das Mengenlimit kann sie nur verringern. Die Entfernung einer exakten Centlösung von der stetigen Lösung ist daher höchstens E / (1 − L) = 109/30 Cent. Selbst mit einem Cent verbleibendem Residuum und einem halben Cent auf die gerundete Suchmitte bleibt der Abstand unter 5,43 Cent. Zwei ganzzahlige Centwerte können dann höchstens fünf Schritte auseinanderliegen. Dieser Nachweis gilt für das vorliegende Raster, ohne Zinsrückwirkung auf den Konsum.

**G6.** Die Gegenprobe berechnet die jährlichen Zinsen per Dezimalrechnung, die Betriebskontingente direkt über die Anteile. Beim Bruch 2030 gehen die Exportstücke des Betriebes in der Partnerreaktion von 450 auf 360 zurück. Der Abstand zur Referenz im Basisniveau ist −90. Die Reformdifferenz bleibt null, weil die Hürde beide Arme trifft.

**G7.** Zwei Schnitte durch die zulässige Rangfolge bestimmen die Zugänge bei Monat 0 und 4. Noch Wartende tragen zwölf Monate zur beschränkten Summe bei. Beim Los 37 und zehn Tauschmöglichkeiten warten die beiden Gruppen im Agentenlauf zusammengerechnet 52 und 60 Monate. Die Differenz Diensttausch minus direkt ist +8. Im separaten H1-Stresstest mit umgekehrtem Losrang ergibt sich 48 − 64 = −16. Für dieselben zehn Personen je Gruppe wechselt die Richtung, weil sich die Priorität der frühen Zugänge ändert. Die Summe von 112 Monaten bleibt gleich. Diese zusätzliche Rangfolge gehört nicht zur eingefrorenen Originalausgabe. Sie ist keine Schätzung einer Wahrscheinlichkeit.

G5 und G6 zeigen in den untersuchten Reformdifferenzen keinen strikten Vorzeichenwechsel zwischen Referenz und Alternative. Bewegungen von oder nach null sind separat gezählt. Insbesondere führt der Engpass bei konstantem Außenpfad von null zu −59 Cent realem Stundenlohn. Unterschiedliche Zielgrößen oder gegenläufige Gruppenreaktionen allein gelten nicht als Vorzeichenwechsel derselben Größe.

## Reproduktion des internen Bestands

```sh
python3 -B pilot/h1/pruefen.py --json
python3 -B pilot/h1/pruefen.py --wiederholen --json
python3 -B -m unittest discover -s pilot -p test_h1.py
```

Der erste Lauf prüft die Hashes der 92 Dateien aus [Quellstand a9554f5](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/a9554f5a793b296fb37b84def651aa363c3e1fc5) und führt die interne Gegenrechnung aus. Die Liste enthält auch die von G7 über F5 geprüften Abhängigkeiten und zugehörige Dokumentation. H1 selbst ist eine spätere Prüfschicht. Der zweite Lauf kopiert ausschließlich die verifizierten Dateien in ein leeres temporäres Verzeichnis und startet dort [den gemeinsamen Vergleich](../kopplung.py) und G7 mit Python ab 3.9 und Standardbibliothek. Er vergleicht Jahres- und Monatswerte, Gruppenresultate und kanonische Ausgabehashes. Geänderte Dateien, unerwartete Buchungen oder abweichende Ergebnisse sperren die Wiederholung. Eine neuere Version benötigt eine eigene Bestandsliste. Der frische Prozess trennt Dateistände und ist keine geschützte Forschungsumgebung.
