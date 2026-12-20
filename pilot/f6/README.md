# F6 · Was lässt sich aus den beiden Mindestlohnschritten 2022 lernen?

[Auftrag #43](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/43) · [Prüfplan](plan.json) · [Separate Folgewerte und Studien](pruefwerte.json) · [Rechnung](pruefen.py) · [Gegenproben](../test_f6.py)

**F6.1 vom 20.12.2026 · Technische Vorbereitung des historischen Rücktests.** Die isolierte Wirkung des Julischritts nach zwölf Monaten bleibt gesperrt. Alle Löhne im nahen Vergleichsband liegen unter der Oktobergrenze. Auch für den Gesamtpfad und den zusätzlichen Oktoberschritt fehlt ein belastbarer Vergleich. [E4](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/20) enthält technische Beispiele. Es fehlen eine freigegebene historische Datenfassung, unabhängige Prüfung und Entscheidung. Hier werden ausschließlich erfundene Verläufe und bereits veröffentlichte Tabellen nachgerechnet.

## Was jeweils bekannt war

| Zeitpunkt | Mindestlohn je Stunde | Grenze des entgeltgeringfügigen Jobs pro Monat | Obergrenze des Übergangsbereichs |
|---|---:|---:|---:|
| Januar 2022 | 9,82 € | 450 € | 1.300 € |
| Juli 2022 | 10,45 € | 450 € | 1.300 € |
| Oktober 2022 | 12,00 € | 520 € | 1.600 € |
| Januar bis Oktober 2023 | 12,00 € | 520 € | 2.000 € |

Der [Beschluss der Mindestlohnkommission vom 30.06.2020](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Bericht/beschluss2020.pdf?__blob=publicationFile&v=3) und die [dritte Anpassungsverordnung](https://www.bgbl.de/xaver/bgbl/start.xav?start=%2F%2F%2A%5B%40attr_id%3D%27bgbl120s2356.pdf%27%5D&startbk=Bundesanzeiger_BGBl) enthalten schon die Januar- und Julistufe. Die [gesetzliche Erhöhung im Oktober](https://www.bmas.de/DE/Service/Gesetze-und-Gesetzesvorhaben/mindestlohnerhoehungsgesetz.html) wurde am 30.06.2022 verkündet. Sie war zum äußersten Juli-Informationsschluss bereits bekannt. Die [Mitteilung vom Februar 2022](https://www.bmas.de/DE/Service/Presse/Pressemitteilungen/2022/gesetzlicher-mindestlohn-steigt-auf-12-euro.html) dokumentiert auch die Änderung des Übergangsbereichs. Dessen [erneute Ausweitung 2023](https://rvrecht.deutsche-rentenversicherung.de/SharedDocs/rvRecht/01_GRA_SGB/06_SGB_VI/pp_0151_175/gra_sgb006_p_0168.html?nn=1504346) ist ein weiterer Einfluss auf beide Zielmonate. Später bekannt gewordene Regeln gehören nur zur nachträglichen Prüfung.

**Minijobprobe.** Ab Oktober ergibt der [neue § 8 Abs. 1a SGB IV](https://media.offenegesetze.de/bgbl1/2022/bgbl1_2022_22.pdf#page=15) aus 12 € × 130 / 3 auf volle Euro aufgerundet 520 €. Bei einem regelmäßigen Job ohne weitere Bezüge entsprechen im Juli höchstens 2.583 volle Minuten zu 10,45 € der 450-Euro-Grenze. Im Oktober sind es 2.600 Minuten zu 12 €. Ein regelmäßiges Entgelt von 480 € wechselt die Seite der Grenze. Daraus allein folgt kein individueller Versicherungsstatus. Mehrfachbeschäftigung, unvorhersehbare Überschreitungen und [Bestandsschutz für bestimmte zuvor Versicherungspflichtige bis Ende 2023](https://www.minijob-zentrale.de/SharedDocs/Downloads/DE/Rundschreiben/Rundschreiben_Uebergangsbereich.pdf?__blob=publicationFile&v=5#page=14) sind gesondert zu prüfen. Kurzfristige Beschäftigung liegt außerhalb der Probe.

## Die Ausgangsgruppen bleiben fest

Für beide [P10-Prüfungen](../../forschung/p10/README.md) verwenden wir **Mai 2020 als Kandidaten für B**, den letzten vollen Monat vor dem Kommissionsbeschluss. Zuvor veröffentlichte Signale für beide Stufen müssen noch recherchiert und fachlich bewertet werden. Der lange Abstand und die Pandemie gefährden den Vergleich. Zwölf Vorperioden ab Juni 2019, Scheintermin November 2019. Bei früherer glaubwürdiger Ankündigung B und Vorfenster in einer neuen Fassung vorziehen.

| Prüfung | Äußerste Wissensgrenze | Ausgangsgruppe in B | Ziel gemäß [L1](../../forschung/p04/lohn.md) |
|---|---|---|---|
| L22J | 30.06.2022 | Unter 10,45 € | Juli 2023 einschließlich Oktoberpfad |
| L22O | 30.09.2022 | Unter 12,00 € | Oktober 2023 nach dem Julischritt |

Betroffen ist je Stufe eine Person mit mindestens einem abgedeckten Job unter der jeweiligen Grenze. Bei mehreren Jobs den niedrigsten maßgeblichen Satz, die vorab bestimmte Beschäftigungsform, Region und Branche verwenden. Beschäftigte einmal zählen. Praktika, Ausbildung, Alter und Berufsabschluss, anfängliche Sonderregel nach Langzeitarbeitslosigkeit sowie verbindliche Branchenlöhne zum damaligen Stand prüfen. Ungeklärte Ansprüche sperren die Kontrollzuordnung. Spätere Änderungen, Zugänge und Verstöße getrennt dokumentieren. Alle abhängigen Jobs je Ausgangsperson im Zielmonat summieren. Nachweislich kein Verdienst ergibt null. Ein unbekannter Verbleib bleibt offen.

**Fehlender Datenstand.** Vor dem ersten echten Lauf müssen Anbieter, Version, Erhebungs- und Verdienstmonate, damalige Verfügbarkeit, Personenschlüssel über Betriebe, mehrere Jobs, Korrekturen und Rechte je Abzug belegt werden. Eine 2022 beginnende monatliche Verdiensterhebung liefert den erforderlichen Vorlauf nicht. Spätere Revisionen und Zielmonate separat verwahren. Die Prüfsummen im Programm binden die technischen Unterlagen. Sie ersetzen weder den historischen Datenabzug noch eine Vorregistrierung.

### Wann der Vergleich scheitert

Die Rechnung prüft jeden ganzzahligen Centwert der rechts offenen P04-Bänder bei fortbestehendem Anspruch und unverändertem Lohn. Die Anzahlen sind mögliche Lohnwerte, keine Menschen.

| Band für Juli | Cent je Stunde | Davon unter 12 Euro | Entscheidung bei T+12 |
|---|---:|---:|---|
| 100 bis unter 110 % | 1.045–1.149 | 105 von 105 | gesperrt |
| 100 bis unter 105 % | 1.045–1.097 | 53 von 53 | gesperrt |
| 110 bis unter 120 % | 1.150–1.253 | 50 von 104 | gemischtes Band gesperrt |

Für den Juli-Einzelschritt wäre eine unabhängige Variation der ersten Stufe bei gleichem Folgepfad erforderlich. Für die zusätzliche Oktoberwirkung müsste die Gegenwelt Juli enthalten und Oktober auslassen. Den Effekt der Minijobregel dabei separat bestimmen oder den gemeinsamen Eingriff ausdrücklich benennen. Für den Gesamtpfad eine von beiden Stufen unbeeinflusste Gruppe nachweisen. Die höheren Oktoberbänder können durch Nachzieheffekte betroffen sein. Ein nachträglicher Ausschluss missliebiger Kontrollen würde die vorab bestimmte Vergleichsfrage ändern.

## Technische Verlaufsprüfung

21 Kunstpersonen in drei getrennten Ausgangsformen, je ein abgedeckter Job bei gleicher Branche und Region. A bis G verdienen in B je 10,00, 10,20, 10,80, 11,50, 12,20, 13,00 und 13,80 Euro je Stunde. Pro Form zählen A und B zur Juligruppe, A bis D zur Oktobergruppe. Erst nach dieser Einteilung öffnet der Prüfer die vorgegebenen Stunden für beide Start- und Zielmonate. Der Stundensatz steigt im Beispiel mindestens auf den jeweiligen gesetzlichen Wert. Die Stunden sind Annahmen.

**Änderung von B bis T+12 in erfundenen Fällen.** Die Gruppen überlappen. Zeilen dürfen nicht addiert werden. Der Stundenlohnvergleich umfasst nur weiter Beschäftigte, einschließlich Wechslern. Monatsbrutto und bezahlte Zeit schließen belegte Abgänge ein.

| Gruppe | Form in B | Monatsbrutto je Person | Bezahlte Stunden | Stundenlohn weiter Beschäftigter | Im Ausgangsbetrieb / beschäftigt / ursprünglich |
|---|---|---:|---:|---:|---:|
| Juli | Minijob | −143,20 € | −17 | +2,00 € | 1 / 1 / 2 |
| Juli | Teilzeit | +159,00 € | −1 | +1,90 € | 1 / 2 / 2 |
| Juli | Vollzeit | +304,00 € | 0 | +1,90 € | 2 / 2 / 2 |
| Oktober | Minijob | −64,00 € | −9 | +1,23 € | 3 / 3 / 4 |
| Oktober | Teilzeit | +111,75 € | −1 | +1,375 € | 3 / 4 / 4 |
| Oktober | Vollzeit | +220,00 € | 0 | +1,375 € | 4 / 4 / 4 |

- **Abgang und Wechsel.** Im Juli-Minijobbeispiel beträgt das Ausgangsmittel (320 + 326,40) / 2 = 323,20 €. Nach dem Abgang von B verbleiben 360 / 2 = 180 €. Bei konstanter Zeit ergäben sich 384 €. Fehlt der Nachweis über B, bleibt der Gruppenwert offen. A in Teilzeit wechselt den Betrieb und bleibt im Nenner.
- **Vortrend.** Bei stabilen Löhnen ist der Unterschied der Änderungen in zwölf Vorperioden null. In einer getrennten Störprobe je Stufe wächst der relative Lohn um einen Cent pro Monat. Der Scheintermin mit der damaligen Ausgangszuordnung zeigt schon fünf Cent Unterschied pro Stunde, bis B sind es elf. Bei gleichbleibenden Stunden ergibt das im Placebo 1,60, 4,50 und 8,00 € je Monat.
- **Gegenwelt.** In der Oktober-Teilzeitprobe verschwindet der Kontrast bei einer unbehandelten relativen Veränderung von +111,75 €. Steigt der Satz der nahen Vergleichsperson E ebenfalls um 20 Cent, sinkt der Kontrast im Hauptband auf 102,75 €, im engen Band auf 93,75 € und bleibt im fernen Band bei 111,75 €. Das sind Rechenproben ohne empirische Plausibilitätsgrenzen.
- **Neusortierung.** Würde A schon im Juli auf 12 € steigen, verlöre eine Neueinteilung im Juli diese Person für die Oktobergruppe. Der Test hält A in der Gruppe. Fehlende Vergleichszellen, offene Ausfallgrenzen, fehlende Relevanzschwellen und unzureichende unabhängige Regionen sperren jede Inferenz.

## Was Q35 und Q36 tatsächlich vergleichen

**Q35** · Bossler, Chittka und Schank, [IZA DP 17575, Dezember 2024, Tabelle B1](https://docs.iza.org/dp17575.pdf#page=38). Eigene Differenzen aus den gerundeten, gewichteten Tabellenzeilen. Verglichen wird die Veränderung des Abstands der Dreimonatswachstumsraten zur Gruppe 12,00–12,99 €. Juli verwendet die Gruppe 9,82–10,44 € gemäß Definition in Abschnitt 4, Oktober 10,45–11,99 €. Die Einteilung wechselt mit dem Startmonat. Der separat berechnete Betriebsverbleib ist eine Anteilsdifferenz.

| Tabellenkontrast | Log-Stundenlohn | Log-Monatslohn | Log-Stunden | Verbleib im Betrieb |
|---|---:|---:|---:|---:|
| Juli/April minus Juni/März | +0,0432 | +0,0120 | −0,0313 | +0,0199 |
| Oktober/Juli minus September/Juni | +0,0565 | +0,0454 | −0,0111 | −0,0133 |

Beispiel Oktober für den Monatslohn ergibt 0,0489 − 0,0035 = 0,0454. Die Monatsdaten 2022 schließen den öffentlichen Sektor aus. Für Lohn und Zeit werden nur im selben Betrieb beobachtete Personen verglichen. Überstundenvergütung, bestimmte Zuschläge und Sonderzahlungen sind herausgerechnet. Die Studie beschreibt die korrigierten bezahlten Stunden in Abschnitt 3, die Tabelle bezeichnet die Stundenspalte als vertraglich. Vor einer Harmonisierung die Originalvariablen klären. Der Verbleib schwankt über die Folgefenster. Ohne Kovarianzen keine eigenen Standardfehler durch Subtraktion. Die [P05-Karte](../../forschung/p05/lohn.json) trennt den publizierten Oktoberbefund und seine Unsicherheit von der Vorfassung. Der spätere [Verlagsvolltext](https://doi.org/10.1515/ger-2025-0062) ließ sich hier nicht erneut öffnen.

**Q36** · Bossler, Liang und Schank, [Journal of Public Economics 253, Tab. 10, Sp. 1–3](https://ying-liang.com/pdf/Paper_MW_minijobs.pdf#page=16). April 2022 zu April 2023, 16.769.582 Beobachtungen in 400 Kreisen. Exposition ist der gewichtete Kreisanteil unter 12 Euro im April 2022. Beide Reformstufen liegen im Vergleich. Bei **zehn Prozentpunkten** mehr Exposition ergeben sich aus 0,228, 0,132 und −0,087 jeweils mal 0,10 folgende logarithmische Kontraste.

| Ziel | Kontrast | Auf Kreisebene gruppierter Standardfehler, ebenfalls × 0,10 |
|---|---:|---:|
| Stundenlohn | +0,0228 | 0,0042 |
| Monatslohn | +0,0132 | 0,0062 |
| Vertragsstunden | −0,0087 | 0,0043 |

Beide Studien zeigen geringeres Wachstum beim Monatslohn als beim Stundenlohn. Unterschiedliche Nenner, Zeiträume, rollierende Lohnklassen gegenüber regionaler Betroffenheit, selektiver Betriebsverbleib und Stundenbegriffe verhindern eine direkte Größenvergleichsrechnung. Q36 weist selbst auf fehlende vergleichbare Vorperioden für ein Placebo hin. Wie viel der Unterschiede auf Zusammensetzung oder Minijobregeln entfällt, bleibt offen. Überlappende Daten und Autoren begründen keine unabhängige Replikation.

Anders als bei der [Einführung 2015](../f1/README.md) bestand schon eine allgemeine Untergrenze. 2022 änderten sich mehrere Regeln im selben Beobachtungsfenster. Weder die Zufriedenheitsbefunde von 2015 noch kurzfristige Lohnkontraste beantworten die Frage nach allen Jobs und Abgängen bei T+12. Beide 2022-Studien erschienen nach den historischen Wissensgrenzen. Sie dienen nur der nachträglichen Gegenprüfung. Es wird keine Prognose abgegeben.

## Offline ausführen

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek. `empirisch` bleibt leer. Die Ausgabe trennt `kunstpanel`, `vortrends`, `baender` und `studien`. Keine Eingabe für personenbezogene Verlaufsdaten.

```sh
python3 -B pilot/f6/pruefen.py --json
python3 -B -m unittest pilot.test_f6
```
