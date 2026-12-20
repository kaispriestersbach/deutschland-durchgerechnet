# F1 · Was lässt sich über den Mindestlohn von 2015 sagen?

[Auftrag #21](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/21) · [Plan und Ausgangsfälle](plan.json) · [Separate Prüfwerte](pruefwerte.json) · [Rechnung](pruefen.py) · [Tests](../test_f1.py)

**F1.1 vom 20.12.2026 · Entwicklungsfall.** Der eigene historische Wirkungsnachweis bleibt gesperrt. Es fehlt ein zum damaligen Informationsstand verfügbarer Längsschnitt mit allen Jobs, Abgängen, bezahlten Stunden und Zufriedenheitsangaben. [E4 #20](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/20) enthält nur technische Beispiele. Unabhängige Freigaben fehlen. Aus den veröffentlichten Tabellen lassen sich einzelne Unterschiede nachrechnen. Die bekannte Literatur und die künstlichen Tests dienen der Entwicklung. Die Reform 2022 gehört ausschließlich in F6.

## Welches Wissen zu welchem Zeitpunkt?

| Zeit | Festlegung und Beleg |
|---|---|
| November 2012 bis Oktober 2013 | Zwölf volle Verdienstmonate vor dem konkreten Signal. Oktober 2013 ist **Kandidat** für den Ausgangsmonat B. Der [Bundestag dokumentiert frühere Forderungen](https://www.bundestag.de/webarchiv/textarchiv/2013/44404676_kw17_sp_lohnpolitik-212080). Eine vorweggenommene Lohnanpassung ist möglich. |
| Spätestens 27. November 2013 | [Öffentliche Einigung](https://www.bundestag.de/webarchiv/textarchiv/2013/48077057_kw48_koalitionsvertrag-214102) mit [Betrag und Starttermin im Koalitionsvertrag](https://www.bundestag.de/resource/blob/194886/696f36f795961df200fb27fb6803d83e/koalitionsvertrag-data.pdf#page=68). Vor einem echten Lauf frühere Signale für gerade diesen Reformpfad prüfen und B gegebenenfalls in einer neuen Fassung vorziehen. |
| 11. und 15. August 2014 | Ausfertigung und Verkündung des [Tarifautonomiestärkungsgesetzes, BGBl. I S. 1348, Art. 1](https://www.bgbl.de/xaver/bgbl/start.xav?start=%2F%2F%2A%5B%40attr_id%3D%2527bgbl114s1348.pdf%2527%5D&startbk=Bundesanzeiger_BGBl). Rechtsstand für den Test am 31.12.2014 schließen. Die später beschlossene Regel definiert den untersuchten Eingriff. Nur Ausgangsmerkmale zur Gruppierung verwenden. |
| Januar 2015 → Januar 2016 | Allgemein 8,50 Euro brutto je Zeitstunde ab 1. Januar 2015. Das [L1-Protokoll](../../forschung/p04/lohn.md) misst das laufende Monatsbrutto aller ursprünglich Betroffenen im Januar 2016 über alle abhängigen Jobs. Stunden, Beschäftigung und Lebenszufriedenheit separat verfolgen. |

**Historische Datenfassung offen.** Eine Wellenbezeichnung belegt kein damaliges Zugriffsdatum. Vor Einsicht durch das Analyseteam muss die Datenverantwortung Anbieter, Version, Erhebungs- und Verdienstmonate, Bereitstellungsdatum, spätere Korrekturen, Prüfsummen und Rechte je Datei sichern. Nur am Informationsschluss verfügbare Fassungen zulassen. Fehlende frühere Fassungen sperren die historische Prognoseprüfung. Spätere Revisionen, Abgänge und Zielmonate getrennt unter Verschluss halten, erst nach Fixierung der Ausgangsgruppen zur Prüfung öffnen. Hier sind nur die technischen Eingaben über SHA-256 gebunden. Es gab weder einen realen Datenabzug noch eine verdeckte Prüfung.

## Wer fällt unter die Regel?

Für 2015 gilt die [verkündete Fassung](https://www.bgbl.de/xaver/bgbl/start.xav?start=%2F%2F%2A%5B%40attr_id%3D%27bgbl114039.pdf%27%5D) des MiLoG, insbesondere §§ 1, 20, 22 und 24.

- Arbeit in Deutschland einschließlich Minijobs und Arbeitgebern im Ausland auf Beschäftigtenstatus und vorrangige Branchenregeln prüfen. Selbstständigkeit, Berufsausbildung und Ehrenamt getrennt halten. Unter 18-Jährige ohne abgeschlossene Berufsausbildung sind ausgenommen.
- Praktika nach § 26 BBiG grundsätzlich einbeziehen. Ausnahmen sind vorgeschriebene Praktika, Orientierung bis drei Monate, ausbildungs- oder studienbegleitende Praktika bis drei Monate ohne gleichartiges Vorpraktikum beim selben Ausbildenden sowie Einstiegsqualifizierung und Berufsausbildungsvorbereitung nach den genannten Vorschriften. Tatsächliche Tätigkeit prüfen.
- Bei Langzeitarbeitslosigkeit unmittelbar vor Beschäftigungsbeginn nach § 18 Abs. 1 SGB III die [ersten sechs Beschäftigungsmonate](https://dserver.bundestag.de/btd/18/111/1811118.pdf#page=1) ausnehmen. Zeitlich wechselnde Ansprüche als eigenen Verlauf führen.
- Nach § 24 Abs. 1 können für den Geltungsbereich verbindlich gemachte abweichende Tarifregeln und bestimmte Verordnungen vorgehen. Die Übergangsregel reicht bis Ende 2017, ab 2017 mindestens 8,50 Euro. Für die in § 24 Abs. 2 definierte ausschließliche Zustellung periodischer Presse an Endkunden gelten 2015 75 % und 2016 85 % des Ausgangsbetrags. Änderungen am Zieltermin daher gesondert auswerten. Kein pauschaler Branchenabschlag.

Im Kunstpanel gibt es pro zugeordneter Person genau einen regulären Job. Die drei übrigen Fälle sind belegt ausgenommen, einem Sonderpfad zugeordnet bzw. ungeklärt. Das Programm übernimmt diese Testcodes. Ein echter Rechtsabgleich je Job und Zeitraum fehlt. Bei mehreren Jobs entscheidet der niedrigste abgedeckte Ausgangssatz für die Person. Ein erwiesener Anspruch unter 8,50 Euro genügt. Ungeklärte weitere Jobs verhindern sonst die Zuordnung zum Vergleich. Neue Zugänge verändern den Nenner nicht.

## Was zeigen die Originaltabellen?

**Q25** · Gülal und Ayaita, [SOEPpapers 969, 2018, Tabellen 2, 5 und A2–A4](https://www.diw.de/documents/publikationen/73/diw_01.c.584177.de/diw_sp0969.pdf#page=24). Vergleich 2014–2015 zwischen 1.057 Betroffenen unter 8,50 Euro und 1.887 Personen zwischen 8,50 und 12,75 Euro, beide Male beschäftigt. Der aus Brutto und tatsächlicher Wochenzeit ermittelte Ausgangslohn kann bereits Erwartungen widerspiegeln.

Aus [Tabelle A2](https://www.diw.de/documents/publikationen/73/diw_01.c.584177.de/diw_sp0969.pdf#page=36) ergibt sich für den Stundenlohn (8,436 − 6,457) − (11,525 − 10,651) = **+1,105 Euro je Stunde**. Für Lebenszufriedenheit liefern die gerundeten Mittelwerte +0,150 Skalenpunkte. Beide Rechnungen sind unbereinigte Gruppenunterschiede. Der kontrollierte Schätzer verwendet standardisierte Zufriedenheit.

| Q25, Ziel und Vergleich | Schätzer in Standardabweichungen | Robuster Standardfehler |
|---|---:|---:|
| Leben, Hauptmodell | +0,098 | 0,039 |
| Leben, auch 2015 ausgeschiedene Personen | +0,080 | 0,038 |
| Arbeit, Hauptmodell | +0,138 | 0,042 |
| Persönliches Einkommen, Hauptmodell | +0,162 | 0,039 |
| Leben, Vorvergleich 2013–14 | +0,025 | 0,053 |
| Leben, Vorvergleich 2012–13 | −0,098 | 0,058 |

Mit Abgängen liegt der Schätzer um 0,018 Standardabweichungen niedriger. Die frühere negative Vorentwicklung schwächt die Paralleltrendannahme. Ein unauffälliger zweiter Vorvergleich beweist keine Gleichwertigkeit.

**Q26** · Bossler und Broszeit, [IAB Discussion Paper 15/2016, Tabellen 2, 4 und 6 A](https://doku.iab.de/discussionpapers/2016/dp1516.pdf#page=18). Der [Verlagsvolltext 2017](https://doi.org/10.1111/labr.12117) war zum Abgleich nicht zugänglich. Alle Zahlen beziehen sich auf die Vorfassung. Das LPP erfasst hier 2.754 durch beide Wellen beobachtete Beschäftigte, davon 109 nach dem Reallohn 2013 unter der Grenze. Die zweite Welle folgt 2015. Kleine Betriebe fehlen und es gibt nur eine Vorwelle.

| Q26, jeweils mit Kontrollen | Höhere Ausgangslöhne | Nur Vergleichslöhne über 10 Euro |
|---|---:|---:|
| Lohnzufriedenheit in Punkten, Standardfehler in Klammern | +0,731 (0,258) | +0,725 (0,259) |
| Arbeitszufriedenheit in Punkten | +0,169 (0,211) | +0,196 (0,212) |

Der fernere Vergleich ändert die Schätzer um −0,006 und +0,027 Punkte. Der Schätzer für Arbeit lässt auch einen Rückgang zu. Tabelle 4, Spalte 1 berichtet für den logarithmierten Lohn +0,204 (0,030) bei 5.292 Beobachtungen. Das ist eine weitere Einheit. Lebenszufriedenheit wird hier nicht geschätzt.

**Grenze des Vergleichs.** Die Arbeitszufriedenheit hat in beiden Hauptmodellen ein positives Vorzeichen bei unterschiedlicher Präzision. Die Skalen und Stichproben unterscheiden sich. Ohne Kovarianz gibt es aus den Einzelstandardfehlern keinen abgesicherten Test der Modellunterschiede. Weder der Stundenlohn noch die Zufriedenheit mit dem Lohn ersetzt den Monatsverdienst aller ursprünglich Betroffenen. Für bezahlte Stunden, Januar 2016 und die Zielgruppe einschließlich Austritten fehlt eine gleichartige gemeinsame Messung. Arbeitsdruck bleibt als eigenständige Frage offen. Die [P05-Karten](../../forschung/p05/lohn.json) und der [B3-Abgleich](../b3/README.md) liefern keinen übertragbaren Parameter.

## Gegenproben mit erfundenen Daten

Die fünf regulären Personen je Gebiet N und S haben in B je 100 bezahlte Stunden und sechs Punkte Lebenszufriedenheit. Die Programmrechnung bestimmt vor Öffnung der Zielwerte die Gruppen und vergleicht Änderungen innerhalb des Ausgangsgebiets. Sie gewichtet die Gebietsergebnisse mit den Anteilen der Betroffenen. Branche und Beschäftigungsform sind hier konstant. Die folgenden Beträge sind ausschließlich **Prüfwerte für die Software**.

| Probe | Beobachtung im Kunstpanel |
|---|---|
| Vorlauf und Scheintermin | Ein stabiler Verlauf ergibt zwölfmal null. Bei monatlich einem Cent zusätzlichem Stundenlohnanstieg unter der Grenze beträgt der Gruppenabstand der Änderungen bis Oktober 2013 +1.100 Cent Monatsbrutto. Die Scheinreform im April 2013 zeigt mit Zuordnung im November 2012 bereits +500 Cent. |
| Abgang | Die vier betroffenen Personen starten mit zusammen 326.000 Cent. Im Zielmonat ergeben 100, 0, 95 und 90 Stunden zu 850 Cent zusammen 242.250 Cent. Die Vergleichslöhne bleiben konstant. Differenz je Person −20.937,5 Cent und −28,75 Stunden. Die vorgegebene Lebenszufriedenheit ergibt separat +0,25 Punkte. |
| Auswahl | Nur bei Verbleibenden steigt der mittlere Stundensatz um 33⅓ Cent. Der Bruttokontrast beträgt dann −916⅔ Cent. Bleibt stattdessen N2 mit 100 Stunden beschäftigt, beträgt der Kontrast aller vier +312,5 Cent. Ein Abgang ist kein Stundenlohn von null. |
| Fehlender Verlauf | Fehlt das Brutto von N2, bleibt der Kontrast offen. Unter der Annahme von 83.750 Cent für N2 erreicht er genau null. Die Szenarien sind keine belegten Obergrenzen. |
| Vergleich und Übertragung | Hauptband 100 bis unter 110 %, eng 100 bis unter 105 %, fern 110 bis unter 120 % der Grenze. Steigen zwei nahe Vergleichslöhne um 20 Cent je Stunde, verändert sich der Kontrast um −1.000, −2.000 bzw. 0 Cent. |
| Rückkehr zur üblichen Lohnhöhe | Zwei zusätzliche Ausgangsmonate zu 860 statt 840 Cent verschieben S2 beim Dreimonatsmittel in die Vergleichsgruppe. Der Kontrast ändert sich auf −24.583⅓ Cent. |
| Fehlende Gegenwelt | Eine leere Vergleichszelle sperrt den Gesamtkontrast. Eine bereits ohne Reform bestehende relative Drift von −20.937,5 Cent würde den gesamten Ausgangsunterschied der Änderungen erklären. |

Erst reale Daten ermöglichen die Prüfung von Tarifschocks, Pendelräumen, verknüpften Betrieben und einer unbeeinflussten Gegenwelt. Vorher die Relevanzgrenze und plausible Drift begründen, Ausfälle je Schicht prüfen und genügend unabhängige Regionen für das [P04-Verfahren](../../forschung/p04/README.md) nachweisen. Die [P10-Sperren](../../forschung/p10/README.md) gelten auch bei exakt passender Kunstprobe. Keine Schätzung einer nationalen Wirkung, keine bestätigende Inferenz und keine Übernahme nach F6.

## Offline wiederholen

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek ausführen. Die Ausgabe trennt `kunstpanel`, `studien` und `Q25_roh`. Der Wert `empirisch` bleibt leer. Die Eingaben `kunstverlauf` bedeuten Cent je Stunde, bezahlte Monatsstunden und Lebenszufriedenheit von 0 bis 10. Das Programm nimmt keine externen Personendaten entgegen.

```sh
python3 -B pilot/f1/pruefen.py --json
python3 -B -m unittest pilot.test_f1
```
