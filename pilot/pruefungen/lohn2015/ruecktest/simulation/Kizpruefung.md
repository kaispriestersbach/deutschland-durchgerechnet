# Kinderzuschlag 2015/16 · Warum das Vorzeichen kippt

[Erster Abgleich](Budgetabgleich.md) · [Prüfrechnung](kizpruefung.py) · [Tests](../../../../test_kizpruefung2015.py)

**Beim Schritt von 1.760 auf 1.770 € Monatsbrutto entscheidet eine Differenz von wenigen Euro im angerechneten Einkommen über den gesamten Zuschlag.** Die genaue Behandlung von Steuerabzug, Wohnanteil und Mehrbedarf ist deshalb für die Richtung entscheidend. Alle Zahlen betreffen konstruierte Haushalte. Wir haben die Hauptrechnung und die installierten Jahresmodelle unverändert gelassen.

## Der Fall 12741 → 12742

Alleinerziehend, ein vierjähriges Kind, 340 € Warmmiete einschließlich 90 € Heizkosten. Wir rechnen zwei getrennte Anträge bei konstantem Lohn für Juli 2016. EUROMOD verwendet DE_2016. Die letzte Spalte vergleicht die auf Cent gerundeten Budgets nach Warmmiete.

| Rechnung | Einkommensgrenze | KiZ bei 1.760 € | KiZ bei 1.770 € | Budgetänderung |
|---|---:|---:|---:|---:|
| Projekt | 970,02 € | 85,00 € | 0 € | −79,13 € |
| EUROMOD, ursprünglicher Westvergleich | 869,28 € | 0 € | 0 € | +5,47 € |
| Nur Wohnanteil angeglichen | 873,06 € | 0 € | 0 € | +5,47 € |
| Nur Mehrbedarf in der KiZ-Grenze angeglichen | 966,24 € | 82,63 € | 0 € | −77,15 € |
| Beide Bestandteile angeglichen | 970,02 € | 84,51 € | 81,78 € | +2,74 € |

1. Der Elternbedarf beträgt 404 € plus 145,44 € Mehrbedarf und 260,58 € Wohnanteil. Zum Betrag von 810,02 € kommen für die obere Grenze 160 € hinzu.
2. Bei 1.760 € zieht die Projektabrechnung 359,48 € Beiträge und 105,25 € Steuern ab. Nach 330 € Freibetrag bleiben 965,27 €. Der Überschuss von 155,25 € ergibt 15 volle Stufen und damit 160 € − 75 € = 85 €.
3. Bei 1.770 € ergeben 361,53 € Beiträge, 107,33 € Steuern und derselbe Freibetrag 971,14 €. Das sind 1,12 € über der Grenze. Schon der alleinige Austausch des Steuerpostens gegen 112,02 € aus EUROMOD ergäbe rechnerisch 966,45 €. Bei zusätzlichem Austausch der Beiträge ergeben sich 966,46 €. In beiden Fällen blieben bei der Projektstaffel 85 € KiZ. Das ist eine diagnostische Rechnung mit fremden Abzügen. Die tatsächliche monatliche Besteuerung bedarf separater Klärung.
4. EUROMOD mindert im untersuchten Baustein `bchot_de` den Zuschlag kontinuierlich um 50 % des Überschusses. Die deutsche Staffel zieht 5 € je volle 10 € ab. Bei 966,46 € und der gemeinsamen Grenze erklärt das den Abstand zwischen rund 81,78 und 85 €. Der rekonstruierte Einkommensbetrag verwendet auf Cent gerundete Summen. Die interne Variable `int_92_s` liegt in der Standardausgabe nicht vor.

**Weitere Fälle.** Bei 12736 ergibt das Projekt bei 935,82 € anrechenbarem Einkommen 100 € KiZ. Beide Korrekturen in EUROMOD ergeben 98,22 € statt ursprünglich null. Beim Paar 13535 → 13536 liegt die Projektgrenze bei 1.439,35 €. Das anrechenbare Einkommen steigt von 1.433,73 auf 1.439,52 €, der Zuschlag fällt von 85 auf null. Mit dem Steuerposten des externen Modells lägen schon beide Werte oberhalb der Grenze. Die Übereinstimmung der Wohnanteile allein klärt diesen Fall daher ebenfalls nicht.

## Rechtsstand und konkurrierende Annahmen

- **Grenzen und Staffel.** [§ 6a BKGG bis Juni 2016 im Fassungsvergleich](https://www.buzer.de/gesetz/1166/al0-55219.htm) und [ab Juli 2016 im Archiv der Deutschen Rentenversicherung](https://rvrecht.deutsche-rentenversicherung.de/SharedDocs/rvRecht/05_Normen_und_Vertraege/02_A-B/BKGG/0006a/0006a_2016_07_01.html) regeln die Bruttomindestbeträge von 600 bzw. 900 €, die Obergrenze einschließlich Zuschlag, die Bedarfsprüfung und den stufenweisen Entzug. Im September 2015 gelten hier 140 €, im Juli 2016 160 €. Die obere Grenze selbst ist eingeschlossen. Der [historische § 11b SGB II](https://rvrecht.deutsche-rentenversicherung.de/SharedDocs/rvRecht/05_Normen_und_Vertraege/01_Sozialgesetzbuch/02_SGB_II/0011b/0011b_2013_01_01.html) ergibt im Standardfall je Elternteil ab 1.500 € den Abzug von 100 + 180 + 50 €. Es gibt weder höhere belegte Kosten noch Sonderregeln, Unterhalt, anzurechnendes Vermögen oder weitere Einkünfte.
- **Mehrbedarf.** Der [damalige § 21 Abs. 3 SGB II](https://rvrecht.deutsche-rentenversicherung.de/SharedDocs/rvRecht/05_Normen_und_Vertraege/01_Sozialgesetzbuch/02_SGB_II/0021/0021_2011_04_01.html) ergibt beim allein betreuten vierjährigen Einzelkind 36 %. Die 12 % je Kind nach Nr. 2 ergäben keinen höheren Betrag. [Das Merkblatt der Familienkasse 2016, S. 5–7 und 13–14](https://forum.buhl.de/wcf/index.php?file-download%2F12252%2F=#page=6) führt den Mehrbedarf bei der Bemessungsgrenze und behandelt die Hilfebedürftigkeit separat.
- **Zwei Zugangswege.** Bei der Prüfung der Hilfebedürftigkeit nach § 6a Abs. 1 Nr. 4 können Mehrbedarfe außer Betracht bleiben, wenn niemand in der Bedarfsgemeinschaft Leistungen nach SGB II oder XII beantragt hat oder erhält, oder wenn alle für den betreffenden Zeitraum verzichten. Der Ausgangsfall mit voller Deckung setzt hier mindestens einen Antrag oder Bezug und keinen gemeinsamen Verzicht voraus. Die bisherige Angabe „kein Verzicht“ allein lässt den Antragsstatus offen. Nur für die Deckungsprüfung blenden wir alternativ den Mehrbedarf aus. Für **154 der 1.060** Alleinerziehenden-Fälle ergibt sich dann zusätzlicher rechnerischer KiZ. Dabei kann der volle Bedarf weiterhin ungedeckt sein. Das Merkblatt erwähnt auf S. 7 die Verzichtserklärung bei Geltendmachung. Die tatsächliche Antragspraxis und Leistungsauswahl werden damit nicht abgebildet.
- **Wohnkosten 2016.** [Bundestagsdrucksache 18/3893, Übersicht 4](https://dserver.bundestag.de/btd/18/038/1803893.pdf#page=8) ergibt für Unterkunft und Heizung 3.780 € allein, 5.688 € als Paar und 1.152 € für das Kind. Der jeweilige Elternbetrag geteilt durch Eltern- plus Kinderbetrag ergibt gerundet 76,64 bzw. 83,16 %. Das stimmt mit dem Merkblatt überein.
- **Wohnkosten 2015.** Die [Wiedergabe der Tabelle der Familienkasse 2015](https://www.gho.eu/Recht/Soziales/53-AKKS_Merkblaetter_Gesamt_Feb2016.pdf#page=56) nennt die im Projekt verwendeten 76,75 bzw. 83,25 %. Aus [Drucksache 17/11425, S. 7](https://dserver.bundestag.de/btd/17/114/1711425.pdf#page=7) ergeben sich mit 3.672, 5.568 und 1.116 € dagegen 76,69 bzw. 83,30 %. Auch das [IWU, Abschnitt 10.2.3](https://www.iwu.de/fileadmin/publikationen/wohnen/2015_IWU_KirchnerEtAl_Budgetlinienmodell-2015-Modellbeschreibung.pdf#page=44) nennt diese zweite Zahlenreihe. Bei dieser Variante ändern sich die Zuschläge in zwei Fällen um je 5 €. Der zehnte Bericht erschien bereits am 30.01.2015. Bei vorgezogener Anwendung seiner 2016er Wohnanteile ändern sich vier Beträge. In Fall 10905 genügen 53 Cent weniger an der Obergrenze für den Wegfall von 75 €. Der historische Umstellungszeitpunkt und die Verwaltungsvorschrift für September 2015 sind noch zu belegen.

## Getrennte EUROMOD-Gegenrechnungen

Wir verwenden nur die 3.180 Fälle mit Kind im [abgestimmten Raster](Budgetabgleich.md). 16 Läufe kombinieren zwei Jahre, je zwei Mietkonstellationen und vier Rechnungen. Jeder Fall erscheint viermal. Die 3.168 Zehn-Euro-Schritte vergleichen nur Nachbarlöhne innerhalb derselben Reihe. Als gegenläufig zählen zwei von null verschiedene Änderungen mit verschiedenen Vorzeichen.

| KiZ-Grenze im externen Modell | Andere Leistungswege als im Projekt | Gegenläufige Schritte | Mittlerer absoluter Budgetabstand |
|---|---:|---:|---:|
| Ausgangsrechnung | 97 | 39 | 15,61 € |
| Nur Wohnanteil | 95 | 40 | 15,54 € |
| Nur Mehrbedarf | 28 | 34 | 13,73 € |
| Beide Bestandteile | 32 | 36 | 13,73 € |

Bei Alleinerziehenden sinkt die Zahl abweichender Leistungswege von 87 auf 18 mit isolierter Mehrbedarfsänderung und steigt nach zusätzlicher Wohnangleichung auf 22. Die Zahl der Übereinstimmungen ist kein Kriterium für die richtige Rechtsauslegung.

**Isolation.** Im JRC-Modell J2.0+ bleiben die allgemeinen Mehrbedarfsparameter unverändert. Für jede feste Warmmiete der Alleinerziehenden verändern wir ausschließlich in der KiZ-Formel den Faktor für ein Kind. Wir addieren zum Wohnanteil rechnerisch 24 % des Regelbedarfs geteilt durch die Warmmiete. Multipliziert mit dieser Miete hebt das die Obergrenze um genau 95,76 bzw. 96,96 € an. Der Hilfsfaktor kann über eins liegen und ist keine gesetzliche Quote. Der Adapter kontrolliert jede externe Grenze auf Cent, jede Ausgangsrechnung gegen die frühere Falldatei und Steuer, Beiträge und Kindergeld über alle Varianten. Bei keinem der 2.120 Paarfälle ändert die isolierte Mehrbedarfsvariation das Ergebnis. Der frühere Kontrolllauf hatte auch eine außerhalb des KiZ verwendete Konstante geändert.

**Reichweite.** Die separate Prüfung berechnet Erwerbsfreibeträge, Obergrenze, Staffel und Bedarfsdeckung in Cent. Abzüge und potenzielles Wohngeld beruhen auf vorhandenen Modulen. Der isolierte Austausch der Steuerwerte belässt das Wohngeld unverändert. Die 3.180 übereinstimmenden Ausgangszuschläge sind eine interne Gegenprobe. Fachprüfung, reale Bescheide, zeitliche Verläufe und unabhängige Bestätigung bleiben offen.

## Reproduktion

Vorausgesetzt sind die [Installation](Euromod.md#reproduktion) und die unveränderte Datei `output/forschung/abc/b/faelle.csv` des ersten Abgleichs. Der optionale Modellpfad startet die 16 Läufe. Der zweite Aufruf liest nur die dadurch entstandenen 16 TSV-Dateien und die Referenz. In `vergleich.csv` sind Geldwerte in Cent, in `ergebnis.json` stehen die Bilanzen, fünf Einzelfälle und die Prüfsummen der externen Tabellen.

```sh
E="$PWD/output/forschung/fortsetzung/euromod"
Z="$PWD/output/forschung/vertiefung/kiz"
M=pilot.pruefungen.lohn2015.ruecktest.simulation.kizpruefung
mkdir -p "$Z"
HOME="$Z" DOTNET_ROOT="$E/dotnet-x64" DOTNET_CLI_HOME="$Z" PYTHONNET_RUNTIME=coreclr PYTHONPATH="$E/package:$PWD" \
  "$E/venv64/bin/python" -Bu -m "$M" --ausgabe "$Z" --modell "$E/EUROMOD_RELEASES_J2.0+" > "$Z/lauf.log" 2>&1
python3 -B -m "$M" --ausgabe "$Z"
python3 -B -m unittest pilot.test_kizpruefung2015
```
