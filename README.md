# [![Deutschland durchgerechnet](assets/titel.svg)](https://kaispriestersbach.github.io/deutschland-durchgerechnet/)

[**Kai Spriestersbach**](https://github.com/kaispriestersbach) · Forscher hinter »Deutschland durchgerechnet«

**Aktuelle interne [Gesamtbilanz mit Steuerlauf 6](forschung/simulation/gesamt/lauf6/README.md)** · Sieben Programme, drei vollständige Umlagen und drei weitere Finanzierungswege. Wir vergleichen die Familienbudgets 2026 bis 2029, die Gewinner und Verlierer und den öffentlichen Finanzierungsbedarf.

**Eingefrorener Forschungsstand vom 23. Dezember 2026** · [Wissenschaftliche Gesamtbilanz](forschung/simulation/gesamt/README.md) · [PDF](forschung/simulation/gesamt/Gesamtbilanz.pdf) · [Tabellen und Reproduktion](forschung/simulation/gesamt/Reproduktion.md)

**Was kommt von einer Reform im Alltag an?** Wie viel Geld bleibt einer Familie am Monatsende? Wer gewinnt Zeit, wer gerät unter Druck?

Mit »Deutschland durchgerechnet« wollen wir die wirtschaftlichen und sozialen Folgen deutscher Wahlprogramme vergleichbar machen. Der öffentliche Szenariorechner soll zeigen, was sich für Haushalte, Unternehmen und Staat ändert und wie sicher sich das jeweils sagen lässt.

[**Startseite ↗**](https://kaispriestersbach.github.io/deutschland-durchgerechnet/) · [**Projektstand ↗**](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/72) · [**Demo starten ↗**](https://kaispriestersbach.github.io/deutschland-durchgerechnet/demo.html) · [**Forschungskonzept interaktiv lesen ↗**](https://kaispriestersbach.github.io/deutschland-durchgerechnet/konzept/Deutschland-durchgerechnet.html) · [**PDF (46 S.)**](konzept/Deutschland-durchgerechnet.pdf) · [**Mitforschen**](#mitforschen)

**Oberstes Ziel der aktuellen Phase ist die vollständige interne Simulation der sieben Programme.** Wir übersetzen die Entscheidungen in begründete Regeln, kalibrieren die Modelle, rechnen die Folgen gemeinsam durch und vergleichen die Ergebnisse. [Sozialversicherung und ifo-Vergleich für sieben Programme](forschung/simulation/steuer/versicherung/README.md) · [Einzelne Maßnahmen bei Linken, AfD und BSW](forschung/simulation/steuer/lesarten/README.md) · [Einkommensspitze und Vergleich mit dem ifo](forschung/simulation/steuer/ueberleitung/README.md) · [Erste Ergebnisse und lokale Ansicht](forschung/simulation/README.md) · [Arbeitsplan 0.4](konzept/Entwicklungsplan-0.4.md)

Die [Projektentscheidung](konzept/Projektentscheidung.md) hält externe Anfragen ausgesetzt. Für die internen Läufe verwenden wir verfügbare Daten. Ein Paper steht erst nach dieser Phase zur Entscheidung.

## 35 Stunden Kita. Reicht das?

In unserem Rechenbeispiel braucht eine Mutter von Montag bis Freitag jeweils von 8 bis 15 Uhr Betreuung für ihr Kind. Der Arbeitsweg ist schon eingerechnet. Zwei Kitas bieten ihr je 35 Stunden pro Woche an.

![Öffnet die Kita von 7 bis 14 Uhr, passen 30 der 35 Wochenstunden zum Bedarf. Von 8 bis 15 Uhr passen alle 35.](assets/betreuung.svg)

Die erste Kita öffnet schon um 7 Uhr. Das hilft der Mutter wenig, wenn sie erst um 15 Uhr am Tor sein kann. **Wer holt das Kind um 14 Uhr ab und überbrückt die fünf Stunden pro Woche?** Bei der zweiten Kita entfällt diese Frage.

Die Lücke lässt sich auf die Minute berechnen. Ob die Mutter mehr arbeitet, eine Verwandte seltener einspringt oder die Familie weniger Stress hat, müssen wir gesondert untersuchen.

[Kita-Öffnungszeiten selbst verändern](https://kaispriestersbach.github.io/deutschland-durchgerechnet/konzept/Deutschland-durchgerechnet.html#s6) · [Was bringt derselben Familie ein höherer Stundenlohn?](https://kaispriestersbach.github.io/deutschland-durchgerechnet/konzept/Deutschland-durchgerechnet.html#s5)

## Demo zur Bundestagswahl 2025

Wie viel Geld bleibt einem Haushalt, wenn er sich auch an der Finanzierung einer Reform beteiligt? Die Demo vergleicht **sieben Reformpakete für fünf Haushaltstypen** anhand ausgewählter Ergebnisse der [ZEW-Studie zur Bundestagswahl 2025](https://www.zew.de/publikationen/reformvorschlaege-der-parteien-zur-bundestagswahl-2025-finanzielle-auswirkungen).

1. [**Demo öffnen**](https://kaispriestersbach.github.io/deutschland-durchgerechnet/demo.html) und einen Haushalt mit seinem jährlichen Bruttoeinkommen auswählen.
2. Bei **0 % Ausgleich** zeigt die Demo die direkten Haushaltseffekte aus der Studie.
3. Den Regler auf **100 %** ziehen. Jetzt verteilt die Demo den staatlichen Saldo gleichmäßig auf alle Menschen, Kinder eingeschlossen. Bei welchen Paketen wechselt das Vorzeichen?

Der Pro-Kopf-Ausgleich ist ein eigenes Gedankenexperiment. Er stammt weder aus der Studie noch aus den Wahlprogrammen. Die Beispiele erlauben keine Hochrechnung auf ganz Deutschland.

## Stand der Forschung

**[Gesamtinventur der sieben Programme](forschung/inventur/README.md)** · [35 Themen je Partei](forschung/inventur/Felder.md) · [Prioritäten für die nächsten Modellläufe](konzept/Entwicklungsplan-0.4.1.md). Die gesonderte Vertiefung von #81 pausiert. Für den internen Vergleich kommt zuerst die Frage, wer die Kosten trägt.

Die zentrale Übersicht zum [**aktuellen Projektstand (Issue #72)**](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/72) zeigt Dir für jeden Meilenstein, welche Aufgaben noch offen sind und wovon sie abhängen. Über die Checkliste gelangst Du zu den einzelnen Issues und den zugehörigen Prüfunterlagen.

**Arbeitsstand 0.4 · [Sozialbeiträge bei Selbständigen und Kapitalerträgen](forschung/simulation/steuer/versicherung/README.md)**

Der sechste Steuerlauf vergleicht 71 Varianten und 27 weitere Gegenproben. Mit den neuen Versicherungsdaten und dem bisherigen Maßnahmenumfang steigt der mittlere absolute Abstand zum ifo von 333 auf 359 € je Kernfamilie und Jahr. Im obersten Zehntel sinkt er von 847 auf 620 €. Beziehen wir weitere Reformen der Renten- und Krankenversicherung ein, liegen die Abstände bei 462 und 2.360 €. Die [Zerlegung](forschung/simulation/steuer/versicherung/ergebnisse/wege.csv) trennt diese Schritte.

**Arbeitsstand 0.4 · [Sieben Programme mit Bandbreiten im Vergleich zum ifo](forschung/simulation/steuer/bandbreiten/README.md)**

Der fünfte Steuerlauf umfasst sieben Hauptrechnungen, 22 weitere Varianten und vier getrennte Gegenproben auf derselben Bevölkerung. Mit den neuen Regeln für Die Linke, AfD und BSW sinkt der mittlere absolute Abstand zum ifo von 402 auf 333 € je Kernfamilie und Jahr, im obersten Zehntel von 979 auf 847 €. Nur bei der Linken liegt der veröffentlichte Wert oben innerhalb der [Bandbreite](forschung/simulation/steuer/bandbreiten/ergebnisse/bandbreiten.csv). Insgesamt gilt das für keine der sieben Parteien.

**Arbeitsstand 0.4 · [Einkommensspitze in Steuerstatistik und EU-SILC](forschung/simulation/steuer/ueberleitung/README.md)**

Der [Vergleich einzelner Regeln für Die Linke, AfD und BSW](forschung/simulation/steuer/lesarten/README.md) hält die Bevölkerung des vierten Laufs fest. Die abweichende Tarifschwelle der Linken verringert den Abstand zum ifo insgesamt um 422 € im Jahr und vergrößert ihn im obersten Zehntel um 2.323 €. Bei der AfD wirkt im Nachbau vor allem der Steuersatz, beim BSW das Kindergeld. Die 32 Rechnungen zeigen auch, wie sich die Wirkungen überlagern.

Der [vierte Lauf](forschung/simulation/steuer/ueberleitung/ergebnisse/aenderung.csv) rechnet alle sieben Programme mit 20.097 synthetischen Profilen. Wir schreiben Löhne, Gewinne und Kapitalerträge getrennt fort und bilden für die Befragung gemeinsame Haushalte. Der mittlere absolute Abstand zum ifo sinkt im obersten Zehntel von 1.538 auf 979 € je Kernfamilie und Jahr. Über die sieben Gesamtwerte steigt er von 377 auf 402 €. Die [Gegenproben](forschung/simulation/steuer/ueberleitung/Methode.md) zeigen, wie empfindlich das Ergebnis auf die Zuordnung hoher Einkommen reagiert.

**Arbeitsstand 0.4 · [Gemeinsame Verteilung von Einkommen und Vermögen](forschung/simulation/steuer/spitze/README.md)**

Die [sieben Programme](forschung/simulation/steuer/spitze/ergebnisse/aenderung.csv) treffen im dritten Lauf auf dieselben 20.100 synthetischen Profile. Der mittlere absolute Abstand zum ifo sinkt über die sieben Jahresmittel von 425 auf 377 €. Im obersten Einkommenszehntel steigt er von 602 auf 1.538 €. Eine [Gegenrechnung](forschung/simulation/steuer/spitze/ergebnisse/befragung.csv) zeigt, wie viel von der Gewichtung hoher Einkommen nach Steuerstatistik oder EU-SILC abhängt.

**Arbeitsstand 0.4 · [Niedrige Familieneinkommen und Leistungsbezug](forschung/simulation/steuer/bezug/README.md)**

Die [neue Rechnung](forschung/simulation/steuer/bezug/ergebnisse/aenderung.csv) verwendet 8.239 synthetische Profile und 52 Vorgaben. Die Armutslücke der Minderjährigen kommt dem amtlichen Vergleichswert näher. Der mittlere absolute Abstand zum ifo über die sieben Programme steigt von 387 auf 425 € je Recheneinheit und Jahr. Die [Methode](forschung/simulation/steuer/bezug/Methode.md) trennt erfasste Empfängerzahlen von Annahmen über Berechtigte ohne Bezug.

**Arbeitsstand 0.4 · [Erste eigene Steuer- und Transferrechnung](forschung/simulation/steuer/README.md)**

Was ändert die Auslegung einer einzelnen Forderung? Bei der Linken steigt das mittlere Jahresnetto in unserer Rechnung um 421 € allein dadurch, dass der Grenzsteuersatz von 53 % erst ab 85.000 € gilt. Wir zeigen die [Abstände zum ifo](forschung/simulation/steuer/ergebnisse/vergleich.csv) für dieselben 5.243 gewichteten Profile, die Teilbeträge und den ungeklärten Rest. [Annahmen und Grenzen](forschung/simulation/steuer/Methode.md) gehören zu diesen Zwischenwerten.

**Arbeitsstand 0.4 · [Gemeinsame Szenarien 2026–2029](forschung/simulation/README.md)**

Welche Unterschiede bleiben bestehen, wenn dieselben Haushalte die Finanzierung mittragen? Die erste Rechnung koppelt sieben Bausteine und macht die offenen Bereiche je Programm sichtbar. Die [Jahresergebnisse](forschung/simulation/ergebnisse/jahre.csv) sind bedingte Zwischenwerte. Die vollständige Abbildung der Programme bleibt das Ziel.

Was spart ein Haushalt, wenn die Umsatzsteuer auf bestimmte Lebensmittel von sieben auf fünf Prozent sinkt? Bei einem Einkauf für 107 € sind es bei voller Weitergabe 2 €. Bleibt der Preis gleich, spart er nichts. Die [erste Fallstudie](forschung/machbarkeit/Studie.md) zeigt an drei künstlichen Haushalten auch, wer nach einer Umlage draufzahlt.

Der [Meilenstein zur Machbarkeit](https://github.com/kaispriestersbach/deutschland-durchgerechnet/milestone/11) liefert Testfälle. [Haushaltsdaten](forschung/machbarkeit/Bevoelkerung.md), [EVS-Ausgabenprofile](forschung/machbarkeit/evs2023/Profile.md) und [Preisstudien](forschung/machbarkeit/evs2023/Preisstudien.md) fließen in den Modellbau ein. Die [unabhängige Prüfung](forschung/p11/Auftrag-0.3.1.md) bleibt eine spätere Aufgabe.

**Konzept 0.3 · Phase −1** · Die [Auswertung der sieben Wahlprogramme](forschung/programmauftrag/README.md) verbindet 644 PDF-Seiten mit 35 Themen, Datenbedarf und Gegenproben. Der [Vergleich nach Themen](forschung/programmauftrag/themen.md) führt von der Fundstelle zur Aufgabe auf GitHub.

**[AI Peer Review zur Arbeitsfassung 0.3](forschung/ai-peer-review/0.3/README.md)** · Wer die Zusatzsteuer trägt, entscheidet in 11 von 84 künstlichen Haushaltsvergleichen darüber, ob ein Gewinn oder ein Verlust entsteht. Das [KI-Gutachten](forschung/ai-peer-review/0.3/Gutachten.md) zeigt auch, wie Annahmen zum Mindestlohn und fehlende Kita-Daten die Ergebnisse verändern. [PDF mit 9 Seiten](forschung/ai-peer-review/0.3/Peer-Review-0.3.pdf)

| Etappe | Was wir prüfen wollen |
| --- | --- |
| [Programmauftrag](https://github.com/kaispriestersbach/deutschland-durchgerechnet/milestone/10) · R0–R9 | Welche Unterschiede entscheiden über Verteilung, Finanzierung, Wirtschaft und gesellschaftliche Teilhabe? |
| [Methodenpilot](konzept/Phase-0.md) · 12 Wochen Grundlagen und 17 Pilotwochen | Tragen Daten und Studien die Aussagen zu Lohn, Wohngeld und Betreuung? |
| [Gesamtplan 0.3](konzept/Entwicklungsplan-0.3.md) · Umfang nach R9 | Welche Teilvergleiche halten einer unabhängigen Prüfung stand? Wo würde eine Lücke das Ergebnis verändern? |

Die [fünf Beispiele und 48 bisherigen Aufgaben](pilot/stand/README.md) dokumentieren den früheren Plan. Die Zeitangaben gelten nur für diesen Pilot und schließen seine unabhängige Prüfung ein.

## Mitforschen

Eine bessere Datenquelle, eine andere Erklärung oder ein Gegenbeispiel gefunden? Im [Arbeitsregister](forschung/README.md) stehen die vermuteten Zusammenhänge und die Tests, an denen sie scheitern können. Am hilfreichsten ist ein [Issue](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues) mit der betroffenen Aussage, einer Fundstelle und einem Vorschlag, wie sich der Einwand prüfen lässt.

Offen sind unter anderem die [getrennte Sichtung der Studien](forschung/p05/README.md), die [Messung sozialer Folgen](forschung/p07/README.md) und die [unabhängige Prüfung des Forschungsdesigns](forschung/p11/README.md). Die [Vorarbeiten zum Pilotversuch](pilot/README.md) zeigen, welche Rechnungen schon funktionieren und wo eine fachliche Entscheidung fehlt.

[Alle zwölf Forschungsaufträge](https://github.com/kaispriestersbach/deutschland-durchgerechnet/milestone/8) · [Meilensteine](https://github.com/kaispriestersbach/deutschland-durchgerechnet/milestones) · [48 Quellen](konzept/quellen.json)

<details>
<summary><strong>Lokale Dateien, Prüfungen und PDF-Export</strong></summary>

Für die Offline-Nutzung das [Projekt als ZIP herunterladen](https://github.com/kaispriestersbach/deutschland-durchgerechnet/archive/refs/heads/main.zip) und entpacken. Die [Startseite](index.html), die Demo und die Lesefassung lassen sich direkt im Browser öffnen.

- `python3 -B -m forschung.simulation.gesamt.lauf6.pruefen` prüft die [Gesamtbilanz mit Steuerlauf 6](forschung/simulation/gesamt/lauf6/README.md). `python3 -B -m forschung.simulation.gesamt.lauf6.ansicht` erstellt die lokale Ansicht aus den Ergebnistabellen in `output/forschung/simulation/gesamt/lauf6/index.html`.
- `python3 -B -m forschung.simulation.steuer.versicherung.pruefen --lokal` zeigt den [sechsten Steuerlauf](forschung/simulation/steuer/versicherung/README.md) in `output/forschung/simulation/steuer/versicherung/index.html`.
- `python3 -B -m forschung.simulation.steuer.bandbreiten.pruefen --lokal` zeigt den [fünften Steuerlauf](forschung/simulation/steuer/bandbreiten/README.md) in `output/forschung/simulation/steuer/bandbreiten/index.html`.
- `python3 -B -m forschung.simulation.steuer.lesarten.pruefen --lokal` zeigt die [Auslegungen strittiger Maßnahmen](forschung/simulation/steuer/lesarten/README.md) in `output/forschung/simulation/steuer/lesarten/index.html`.
- `python3 -B -m forschung.simulation.steuer.ueberleitung.pruefen --lokal` zeigt den [Abgleich von Steuerstatistik und EU-SILC](forschung/simulation/steuer/ueberleitung/README.md) in `output/forschung/simulation/steuer/ueberleitung/index.html`.
- `python3 -B -m forschung.simulation.steuer.spitze.pruefen --lokal` erzeugt die [Vergleiche zur Einkommensspitze](forschung/simulation/steuer/spitze/README.md) in `output/forschung/simulation/steuer/spitze/index.html`.
- `python3 -B -m forschung.simulation.steuer.bezug.pruefen --lokal` zeigt den [Vergleich beider Modellstände](forschung/simulation/steuer/bezug/README.md) mit der neuen Bevölkerung in `output/forschung/simulation/steuer/bezug/index.html`.
- `python3 -B -m forschung.simulation.steuer.pruefen --lokal` berechnet die [eigenen Steuern und Transfers](forschung/simulation/steuer/README.md) samt ifo-Vergleich und Folgerechnung. Die Ansicht liegt in `output/forschung/simulation/steuer/index.html`.
- `python3 -B -m forschung.simulation.pruefen --lokal` erzeugt die [interne Simulation](forschung/simulation/README.md) mit interaktiver Auswertung und sieben CSV-Dateien im Ordner `output/forschung/simulation`. Dazu genügt Python ab 3.9.
- [demo.html](demo.html) enthält die Wahldemo. Für den optionalen lokalen Quellenlink das [Originalgutachten des ZEW](https://www.zew.de/fileadmin/FTP/gutachten/Bundestagswahlprogramme_ZEW_2025.pdf) unter `quellen/ZEW-2025.pdf` ablegen.
- [konzept/Deutschland-durchgerechnet.html](konzept/Deutschland-durchgerechnet.html) enthält die interaktive Lesefassung. Auf den Seiten 5 und 6 lassen sich Arbeitsstunden und Kita-Öffnungszeiten verändern.

Das Prüfskript kontrolliert die Verweise und die Konsistenz des [Registers](forschung/register.json) mit Python ab 3.9. Die HTML-Erzeugung braucht zusätzlich Pandoc, der PDF-Export Node.js, das Paket Playwright und eine lokale Chrome-Installation. Im Projektstamm ausführen, um die Unterlagen zu prüfen und beide Lesefassungen neu zu erzeugen.

```sh
python3 forschung/pruefen.py
python3 konzept/werkzeuge/bauen.py
node konzept/werkzeuge/druck.cjs
```

Die drei Open-Graph-Bilder für geteilte Links lassen sich mit `node konzept/werkzeuge/vorschau.cjs` aus den Seitenmotiven neu erzeugen. Das Skript nutzt dieselbe Playwright- und Chrome-Installation wie der PDF-Export.

</details>
