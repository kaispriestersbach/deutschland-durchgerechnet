# G6 · Wie weit trägt die Rechnung bei einem Außenhandelsschock?

[Auftrag #44](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/44) · [Plan](plan.json) · [Quellenauszug](quellen.json) · [Rechnung](pruefen.py) · [Gegenproben](../test_g6.py) · [Externe Prüfung](votum.md)

**G6.1 vom 20.12.2026 · Technische Vorarbeit.** Im Beispiel kann dieselbe nominale Ausgabe für Importe nach einer Preisänderung weniger Güter kaufen. Bei gleicher Auslandsnachfrage kann ein Betrieb Aufträge verlieren, während ein anderer gewinnt. Die Angaben sind erfunden. Eine verlässliche Reaktion von Handelspartnern oder Investoren und eine wirtschaftliche Gesamtwirkung für Deutschland bleiben offen.

## Gemeinsamer Rahmen beider Arme

[G1](../g1/README.md) liefert W2 als technische Kennung mit 21 Kalenderjahren von 2025 bis 2045. Basis und Reform haben innerhalb eines Paars exakt dieselben Außenbedingungen. Die einzige Änderung der Finanzierungsrechnung ist ein Transfer ab 2026. Die getrennten Beispiele zu Aufträgen und Investitionen haben in beiden Armen dieselben Eingaben. Es werden keine Personen aus G1 übernommen.

| Größe | Konstanter Pfad und beide Pfade bis 2029 | Pfad mit Bruch ab 2030 |
|---|---:|---:|
| Exportnachfrage, Index 2025 = 100 | 100 | 90 |
| Allgemeiner Importpreisindex | 100 | 110 |
| Energiepreisindex als eigener Einfuhrpreistreiber | 100 | 120 |
| Zinsänderung zum Modellzins von 2 % pro Jahr | 0 Basispunkte | +100 Basispunkte |
| Investitionen und Produktivität, getrennte Indizes | 100 und 100 | 95 und 98 |
| Europäischer Handelsrahmen | Keine zusätzliche Hürde | Dauerhafte Handelshürde als Störprobe |

Für alle Indizes ist 2025 = 100. Euro, Mitgliedschaft und Währungsumrechnung bleiben im Test unverändert. Die Hürde hat keinen unterstellten konkreten Zollsatz. Die Zinsänderung betrifft den Finanzierungssatz des Beispiels. Geldpolitik, Spreads, Wechselkurs und europäische Ausgleichszahlungen werden nicht separat geschätzt. Die Produktivität bleibt ein externer Eintrag ohne zusätzliche Wirkung im Betrieb. Eine Änderung von Währung oder Binnenmarktzugang außerhalb des vereinbarten Rahmens stoppt die Übergabe.

## Was kostet die Finanzierung?

Die Probe teilt mit [G5](../g5/README.md) den fiktiven nominalen Transfer von 1.000 Euro pro Jahr ab 2026 gegenüber null in der Basis. Im ersten Schritt werden 60 % konsumiert, davon 20 % für Importe. Dem Haushalt verbleiben 400 Euro, inländische Anbieter erhalten 480 Euro und 120 Euro gehen ins Ausland. Bei Index 110 entsprechen die 120 Euro einem Warenwert von **109,09 Euro in Preisen von 2025**. Das ist eine zweite Darstellung derselben Ausgabe. Der Preisindex steht hier als Prüfannahme für einen separaten Warenkorb. Energieausgaben aus dem G4-Haushalt sind darin nicht enthalten.

Das Ausland finanziert in dieser Probe den gesamten Transfer und die laufenden Zinsen. Es gibt keine Tilgung, Beschäftigungsänderung oder Steuerrückflüsse. In G5 verändern Rückwirkungen die Beträge und den Finanzierungsbedarf. Die beiden Berechnungen dürfen deshalb nicht zusammengezählt werden.

- Der Anfangsbestand 2025 ist null. Zinsen fallen auf den jeweiligen Jahresanfangsbestand an. Es wird jährlich kaufmännisch auf volle Cent gerundet.
- Anfang 2030 beträgt die Schuld im Reformarm bei beiden Außenpfaden 4.121,61 Euro. Die Zinskosten belaufen sich auf 82,43 Euro beim konstanten Pfad und 123,65 Euro beim Bruch. Ende 2030 stehen entsprechend 5.204,04 und 5.245,26 Euro aus.
- Ende 2045 ergeben sich 24.297,37 bzw. 26.770,88 Euro. Dies setzt fortgesetzte Kreditverfügbarkeit voraus. Bei einer Kreditklemme wäre eine andere Finanzierung nötig. Aussagen zur Tragfähigkeit sind gesperrt.

Jede Jahresrechnung schließt die Zahlungsströme von Haushalt, Anbietern, Staat und Ausland auf null. Der Kredit ist eine Finanzierungsquelle und baut eine Forderung des Auslands auf. Der Außenhandelssaldo allein enthält keinen Kredit. Eine vollständige Leistungs- oder Zahlungsbilanz fehlt.

## Wer erhält die Aufträge und Investitionen?

Ein Musterbetrieb und die übrigen Anbieter teilen sich 2025 einen Korb von 1.000 Exportstücken und Investitionen im Wert von 20.000 Euro zu Preisen von 2025. Ohne Hürde erhält der Betrieb jeweils die Hälfte. Ab 2030 im Bruchpfad sind durch G1 noch 900 Stück und 19.000 Euro vorgegeben. Die Varianten verteilen diese Mengen unterschiedlich. Sie sind Sensitivitätsproben ohne Wahrscheinlichkeiten.

| Zusatzreaktion im Bruchpfad | Exportstücke im Betrieb / übrige | Investitionen im Betrieb / übrige in Euro von 2025 |
|---|---:|---:|
| Keine zusätzliche Umschichtung | 450 / 450 | 9.500 / 9.500 |
| Handelspartner senken den Auftragsanteil auf 40 % | 360 / 540 | 9.500 / 9.500 |
| Investoren senken den Anteil auf 35 % | 450 / 450 | 6.650 / 12.350 |
| Beide Reaktionen | 360 / 540 | 6.650 / 12.350 |

Die G1-Handelshürde gilt bereits für alle vier Zeilen. Eine weitere Kürzung der Gesamtnachfrage oder der gesamten Investitionen würde den Schock doppelt ansetzen. Die Annahmen zeigen nur eine Verschiebung zwischen Anbietern. Sie erklären weder das Niveau der G1-Pfade noch eine durch den Transfer ausgelöste Außenreaktion. Für Letztere fehlen unter anderem bilaterale Warenströme, ein Produktionsnetz, Lieferverträge, Ersatzmöglichkeiten, Sicherheiten und Kapitalmarktdaten.

## Unabhängige Referenzen

Die Modellrechnung liest die folgenden Zahlen erst nach dem Aufbau beider Paare. Der [Quellenauszug](quellen.json) dokumentiert die Abschrift. Die Offline-Prüfung kontrolliert Rechenweg und Prüfsummen. Eine unabhängige fachliche Begutachtung steht aus.

**Beobachtete Importpreise.** Aus [Destatis PM 076 vom 28.02.2025, Tabelle Importpreise](https://www.destatis.de/DE/Presse/Pressemitteilungen/2025/02/PD25_076_614.html) ergeben sich mit Basis 2021 = 100 im Januar 2024, Dezember 2024 und Januar 2025 die Gesamtindizes 111,7, 113,9 und 115,2. Der Quotient des letzten durch den jeweiligen Vergleichswert abzüglich eins liefert gerundet +3,1 % zum Vorjahr und +1,1 % zum Vormonat. Das trifft beide veröffentlichten Raten. Im Vorjahresvergleich lagen Energie bei +6,2 % und der Index ohne Energie bei +2,8 %. Der Gesamtindex enthält Energie bereits. Für einen späteren gemeinsamen Warenkorb wären getrennte Gewichte und eine einheitliche Preisbasis nötig. Die Höhe der künstlichen G1-Schocks wird durch diesen Vergleich nicht bestätigt.

**Revidierte Auslandsnachfrage.** [EZB, März 2025, Tabelle 2](https://www.ecb.europa.eu/pub/pdf/other/ecb.projections202503_ecbstaff~106050a4fa.en.pdf#page=5) und [Eurosystem, Juni 2025, Tabelle 2](https://www.ecb.europa.eu/pub/pdf/other/ecb.projections202506_eurosystemstaff~16a68fbaf4.en.pdf#page=5) messen die Auslandsnachfrage des Euroraums anhand gewichteter Einfuhren der Handelspartner. Die letzte Spalte stimmt für alle vier Jahre mit den im Juni ausgewiesenen Revisionen überein.

| Jahr | März, Veränderung in % | Juni, Veränderung in % | Juni minus März in Prozentpunkten |
|---|---:|---:|---:|
| 2024 | 3,4 | 3,5 | +0,1 |
| 2025 | 3,2 | 2,8 | −0,4 |
| 2026 | 3,1 | 1,7 | −1,4 |
| 2027 | 3,1 | 3,1 | 0,0 |

Die Revisionen sind Änderungen von Einschätzungen, keine isolierten Zolleffekte. Der [Szenarienvergleich des Eurosystems](https://www.ecb.europa.eu/pub/pdf/other/ecb.projections202506_eurosystemstaff~16a68fbaf4.en.pdf#page=8) variiert auch Unsicherheit und Gegenmaßnahmen. Die Region, Wachstumsraten und Zeiträume unterscheiden sich vom G1-Niveauindex für 2030. Beide Kontrollen sind erst nach dem Wahlstichtag 22.02.2025 verfügbar und dienen ausschließlich der Entwicklung.

**Methodische Grenze.** [Q43 · QUEST der Europäischen Kommission](https://web.jrc.ec.europa.eu/policy-model-inventory/explore/models/model-quest/) behandelt unter anderem Geld- und Fiskalpolitik sowie Friktionen auf Güter-, Arbeits- und Finanzmärkten. [Q44 · OECD ENV-Linkages](https://www.oecd.org/en/publications/investing-in-climate-for-growth-and-development_16b7cbc7-en/full-report/modelling-framework-for-the-oecd_e403ed47.html) modelliert bilaterale Handelsströme und unvollständige Austauschbarkeit nach Herkunft. G6 hat keine entsprechende Gleichgewichtslösung. Vor einer Übertragung müssten Schock, Regionen, Sektoren, Zeithorizont und geldpolitische Reaktion an eine unabhängig gerechnete Variante angeglichen werden.

## G4 und die Grenzen der Übergabe

[G4](../g4/README.md) besitzt die Energiebuchung der getrennten Umbauvariante `plan`. G6 liest nach Prüfung aller 42 Einträge nur die Jahresausgaben für Energie in Cent zu Preisen von 2025. Im Bruchpfad 2035 sind das 2.820 Euro für den unveränderten Haushalt bzw. 1.600 Euro mit Umbau. Keiner dieser Beträge ist eine Importrechnung. Der G4-Reformarm ändert das Gebäude und den Pkw, der G6-Reformarm den Transfer. Die Haushalte sind nicht verknüpft.

Eine doppelte Übergabe, ein zusätzlicher Preisaufschlag oder ein abgeänderter G1-Vertrag wird zurückgewiesen. Bereits belegte Schlüssel müssen beim Empfang über `energie(..., gebucht=...)` mitgegeben werden. Eine dauerhaft gemeinsam geführte Buchhaltung existiert noch nicht. `erneut_gebucht_cent = 0` dokumentiert ausschließlich die vermiedene Doppelbuchung.

Bei einem Strukturbruch bleiben nur angenommene Preise, überprüfbare Rechenbeispiele und die getrennten Quellenwerte sichtbar. `gesamtwirkung`, `reaktion_empirisch` und das [externe Votum](votum.md) bleiben offen. Daten zu originären Handelsreaktionen fehlen auch im konstanten Pfad. Es gibt keine Freigabe zur Kopplung, Hochrechnung oder BIP-Schätzung.

## Lokal nachrechnen

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek ausführen.

```sh
python3 -B pilot/g6/pruefen.py --json
python3 -B -m unittest pilot.test_g6
```

`pruefe(bericht())` aus `pilot.g6.pruefen` vergleicht den vollständigen Bericht mit einer Neuberechnung. `lauf(a, b)` erwartet zwei identische G1-Verträge für W2. Die Wertegruppen in `jahre["2030"]["strukturen"]["beide"]["reform"]` enthalten die Transferrechnung in nominalen Cent, den Warenkorb zu Preisen von 2025, die getrennte Exportprobe in Stück und die Investitionsprobe in Cent von 2025.
