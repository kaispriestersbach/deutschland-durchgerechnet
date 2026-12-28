# Methode von Lauf 7

[Ergebnisse](README.md) · [Zuordnung](zuordnung.csv) · [Beschlossene Regel](../Zielregel.md) · [Methode von Lauf 6](../lauf6/Methode.md)

Lauf 7 übernimmt Haushalte, Steuerrechnung, Umlagen und Jahreskonten aus Lauf 6. Neu sind die Trennung in zwei Spalten und zwei korrigierte Eingaben. Beide Spalten rechnen mit denselben 168.880 Teilfällen. Die feinere Aufteilung gegenüber Lauf 6 entsteht durch die zusätzlichen Steuerpakete und ändert keine Summe.

## Wie ordnen wir zu?

Die Tabelle [zuordnung.csv](zuordnung.csv) enthält jeden gebuchten Posten mit Registerkennung, Spalte und Grund. Der Code liest sie direkt. Ein Posten ohne Zuordnung bricht den Lauf ab.

* `kern` bedeutet: Das Programm nennt eine Höhe oder legt die Änderung eindeutig fest, etwa durch Abschaffung oder eine genannte Rechenregel.
* `annahme` bedeutet: Das Programm nennt ein Ziel ohne Weg oder eine Maßnahme ohne Höhe. Der Betrag stammt aus einer Studie oder von uns.

Bei Zweifeln haben wir die Stelle im veröffentlichten Wahlprogramm nachgelesen. Das Register allein reicht nicht. Beim [Familiensplitting der AfD (S. 60)](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=60) und bei den [Netzentgelten der Grünen (S. 17)](https://cms.gruene.de/uploads/assets/Gruenes-Bundestagswahlprogramm-2025.pdf#page=17) führt es keinen Wert, obwohl der Text die Änderung beschreibt. Die [Grenzfälle](../Zielregel.md#grenzfälle) hat die Projektleitung einzeln entschieden.

**Auch im Kern stecken Annahmen.** Sie betreffen die Umsetzung, nicht die Höhe des Vorhabens. Beispiele sind die vollständige Übernahme der Netzentgelte bei den Grünen, ein Zielwert von 24,9 % für „unter 25 Prozent“ bei der FDP, der Tarifverlauf der Linken bis 85.000 €, die Laufzeit ihres Bildungsfonds, der Anteil einbehaltener Gewinne bei der Union und die Nutzung des kostenlosen Mittagessens. Alle Steuerregeln gelten sofort, auch wenn ein Programm wie bei den Minijobs der Grünen eine schrittweise Einführung vorsieht.

**Einige Steuerblöcke enthalten beides.** Wir trennen sie so:

| Programm | Im Kern | Erst in der zweiten Spalte |
|---|---|---|
| AfD, Familie | Splitting neben dem bisherigen Kinderfreibetrag | Kinderfreibetrag von 12.000 € |
| BSW, Sozialversicherung | Einbezug aller, keine Zusatzbeiträge | Freibetrag und höhere Beitragsgrenzen |
| CDU/CSU, Bürgergeld | Karenzzeit entfällt | Neue Freibeträge für Erwerbstätige |
| FDP, Sozialversicherung | Beiträge Selbständiger nach Einnahmen | Senkung auf 40 % |
| Grüne, Familie | Pauschbetrag von 1.500 €, hälftige Anrechnung des Kindergelds | Gutschrift für Alleinerziehende, höherer Betreuungsabzug |
| Die Linke, Familie | Alle bezifferten Teile | Nur hälftige Anrechnung beim Unterhaltsvorschuss |
| Die Linke, Pflege | 100.000 Stellen in Heimen | 100.000 Pflegekräfte in Krankenhäusern |

Steuerregeln wirken aufeinander. Die Differenz der Spalten ist deshalb nicht die Summe einzelner Posten.

## Welche Eingaben sind korrigiert?

**Körperschaftsteuer.** Das Finanztableau der [Bundestagsdrucksache 21/323, S. 14, lfd. Nr. 5](https://dserver.bundestag.de/btd/21/003/2100323.pdf#page=14) beziffert einen Prozentpunkt im Jahr 2028 auf 4,295 Mrd. €. Das entspricht einer Basis von 429,5 Mrd. €. Lauf 7 rechnet mit konstanten Werten von 2025. Wir skalieren deshalb mit dem nominalen Bruttoinlandsprodukt aus der Steuerschätzung vom Mai 2025.

Das [Finanzministerium Baden-Württemberg, S. 1](https://fm.baden-wuerttemberg.de/fileadmin/redaktion/m-fm/intern/Dateien_Downloads/Steuern/A1Mai2025.pdf) nennt dazu Steuereinnahmen und Steuerquote.

| | 2025 | 2028 |
|---|---:|---:|
| Steuereinnahmen in Mrd. € | 979,749 | 1.078,843 |
| Steuerquote in % des BIP | 22,30 | 22,48 |
| Daraus nominales BIP in Mrd. € | 4.393 | 4.799 |

429,5 × 4.393 / 4.799 ergibt **393,2 Mrd. €**. Dass Gewinne wie das BIP wachsen, ist eine Annahme. Mit dem Landesanteil Bremens an der Körperschaftsteuer aus [derselben Schätzung](https://www.senatspressestelle.bremen.de/sixcms/media.php/13/20250519_Tabellen_Steuersch%C3%A4tzung_Mai2025.pdf) (237,9 und 268,2 Mio. €) wären es rund 381 Mrd. €. Die Gegenproben zeigen 261,1 und 429,5 Mrd. € als äußere Werte.

**Renten.** Der Zuschlag von BSW und Linken gilt für alle 26.207.756 gesetzlichen Renten mit einem mittleren Zahlbetrag von 1.095 €. Quelle ist die [DRV-Statistik, Band 236, PDF S. 23](https://www.deutsche-rentenversicherung.de/SharedDocs/Downloads/DE/Statistiken-und-Berichte/statistikpublikationen/statistikband_rente.pdf?__blob=publicationFile#page=23). Die Verteilung auf Familien bleibt wie in Lauf 6.

## Wie prüfen wir den Lauf?

* **Anschluss an Lauf 6.** Mit dessen Eingaben muss die zweite Spalte alle Werte der dortigen [Gruppentabelle](../lauf6/ergebnisse/gruppen.csv) treffen. Das gilt für sieben Programme, vier Jahre, drei Umlagen und 30 Gruppen mit weniger als 0,00001 Abweichung.
* **Konten.** In jedem Jahr gleichen sich Familien, Staat, Betriebe, Versicherungsträger, Ausland und übrige Empfänger aus.
* **Gegenproben.** Jede ändert genau eine Annahme gegenüber ihrer Spalte.

| Probe | Änderung |
|---|---|
| `kst_alt`, `kst_2028` | Basis der Körperschaftsteuer von 261,1 oder 429,5 Mrd. € |
| `rente_alt` | Zuschlag nur für Altersrenten wie in Lauf 6 |
| `gebunden` | Zusätzliche Rentenbeiträge decken keine laufenden Ausgaben |
| `mit_rente` | Kern von SPD und Grünen mit vollem Rentenbeitrag der Selbständigen |
| `ohne_mini` | Kern von BSW und Grünen ohne Überführung der Minijobs |
| `ohne_betrieb` | Kern von FDP und Union ohne niedrigere Unternehmenssteuern |
| `stellen`, `stellen_voll` | Neue Stellen ohne zusätzliches Einkommen der Familien, mit und ohne Rückfluss von Abgaben |
| `tarif` | Tarif der Bundestagsfraktion der Linken statt eigener Kurve |
| `ohne_splitting`, `ohne_netz` | AfD-Kern ohne Familiensplitting, Kern der Grünen ohne Netzentgelte |

```bash
python3 -B -m forschung.simulation.gesamt.lauf7.pruefen
python3 -B -m unittest forschung.test_gesamt_lauf7
```

Der Prüflauf braucht mit sechs Prozessen rund drei Minuten. Mit `--schreiben` erzeugt er die Tabellen neu. `python3 -B -m forschung.simulation.gesamt.lauf7.text` setzt danach die Tabellen im Bericht ein.
