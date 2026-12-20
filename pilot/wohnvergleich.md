# Wohngeld 2023 · Welcher Vorjahreswert war rechtzeitig bekannt?

[Interaktive Tabelle zum Herunterladen](wohnvergleich/vergleich.html) · [Reformprüfung F2](f2/README.md) · [Berechnung](wohnvergleich.py) · [Tests](test_wohnvergleich.py)

Für die Probe zählen alle Wohngeldhaushalte am 31. Dezember. Wir halten den letzten hier belegten, rechtzeitig veröffentlichten Bestand unverändert. Die Rechnung ist ein nachträglicher Test mit bekannten Ergebnissen. Sie trifft keine Aussage über den Effekt der Reform.

| Verwendete Fassung | Bestand Deutschland | Rolle |
|---|---:|---|
| [Jahresende 2021](wohnvergleich/2021.json) · [Destatis vom 05.12.2022](https://www.destatis.de/DE/Presse/Pressemitteilungen/2022/12/PD22_514_22311.html) | 595.290 | Vor Informationsschluss am 31.12.2022 belegte Eingabe. Zwei Jahre unverändert bis Ende 2023. |
| [Jahresende 2022](wohnvergleich/2022.json) · [Destatis-Zeitreihe vom 25.09.2026](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Soziales/Wohngeld/Tabellen/01-zv-bl-wohngeld-haush-ab-2005.html) | 651.825 | Nachträgliche Rechnung mit dem tatsächlichen Vorjahreswert gemäß P10. Diese Tabellenfassung war am Stichtag nicht zugänglich. |
| [Jahresende 2023](wohnvergleich/2023.json) · [Destatis vom 30.09.2024](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/09/PD24_373_22311.html) | 1.173.550 | Bereits bekanntes Ziel aus Q16. Keine unabhängige Bestätigung. |

Die Länderwerte für 2021 und 2023 stimmen einzeln mit den gleichnamigen Spalten der späteren Zeitreihe überein. Das Datum der Zeitreihe bezeichnet ihre Fassung. Es sagt nicht, wann die Zahl für 2022 erstmals erschien. Die Angaben sind auf Vielfache von fünf gerundet.

## Wie groß ist die Abweichung?

Der Betrag des Fehlers wird durch den beobachteten Bestand 2023 geteilt. Bei einem Nullbestand bliebe dieser Wert offen. Ein positives Vorzeichen der unbereinigten Differenz würde eine Überschätzung anzeigen. In allen 16 Ländern liegt die Fortschreibung für beide Ausgangsjahre unter dem tatsächlichen Bestand.

| Vergleich | Deutschland | Median der 16 Länder | Geringste Abweichung | Größte Abweichung |
|---|---:|---:|---:|---:|
| 2021 unverändert | 49,27 % | 51,82 % | Baden-Württemberg 43,23 % | Bremen 59,89 % |
| 2022 unverändert, nachträglich | 44,46 % | 45,35 % | Baden-Württemberg 41,07 % | Bremen 60,10 % |

<details>
<summary>Alle Länderwerte und beide Fortschreibungen prüfen</summary>

| Gebiet | 2021 | 2022 | 2023 | Fehler mit 2021 | Fehler mit 2022 |
|---|---:|---:|---:|---:|---:|
| Deutschland | 595.290 | 651.825 | 1.173.550 | 49,27 % | 44,46 % |
| Baden-Württemberg | 59.880 | 62.165 | 105.485 | 43,23 % | 41,07 % |
| Bayern | 54.880 | 58.230 | 102.630 | 46,53 % | 43,26 % |
| Berlin | 24.535 | 27.710 | 51.320 | 52,19 % | 46,01 % |
| Brandenburg | 22.450 | 25.970 | 46.140 | 51,34 % | 43,71 % |
| Bremen | 4.635 | 4.610 | 11.555 | 59,89 % | 60,10 % |
| Hamburg | 12.505 | 13.675 | 27.670 | 54,81 % | 50,58 % |
| Hessen | 38.430 | 42.725 | 73.010 | 47,36 % | 41,48 % |
| Mecklenburg-Vorpommern | 21.305 | 24.420 | 46.360 | 54,04 % | 47,33 % |
| Niedersachsen | 59.455 | 66.870 | 123.725 | 51,95 % | 45,95 % |
| Nordrhein-Westfalen | 157.850 | 170.975 | 300.380 | 47,45 % | 43,08 % |
| Rheinland-Pfalz | 24.540 | 24.315 | 44.170 | 44,44 % | 44,95 % |
| Saarland | 5.450 | 6.775 | 12.320 | 55,76 % | 45,01 % |
| Sachsen | 42.635 | 49.790 | 94.650 | 54,96 % | 47,40 % |
| Sachsen-Anhalt | 22.390 | 25.175 | 46.355 | 51,70 % | 45,69 % |
| Schleswig-Holstein | 25.290 | 25.970 | 45.215 | 44,07 % | 42,56 % |
| Thüringen | 19.060 | 22.450 | 42.565 | 55,22 % | 47,26 % |

</details>

Die Deutschlandzeile verwendet den veröffentlichten Bundeswert. Beim Ländermedian zählt jedes Land einmal. Die bundesweite Abweichung fällt im Rückblick kleiner aus. In Bremen steigt sie. Der kürzere zeitliche Abstand und die spätere Information verhindern einen fairen Vergleich als zwei zeitgleiche Vorhersagen.

Die Abweichungen sind rein beschreibend. Sie lassen sich mit diesen Daten weder in Bearbeitungsrückstände und geänderte Anspruchsbedingungen zerlegen noch in Effekte auf das verfügbare Einkommen übersetzen. Die Toleranz in [P10](../forschung/p10/matrix.json) ist offen. Es gibt keinen bestandenen empirischen Test.

```sh
python3 pilot/wohnvergleich.py
python3 pilot/wohnvergleich.py --tabelle
python3 -m unittest discover -s pilot -p test_wohnvergleich.py
```

## Lokaler Vergleich

Die HTML-Datei herunterladen und im Browser öffnen. Die Wahl des Ausgangsjahrs ändert die Tabelle. Der Ausdruck zeigt beide Jahre. Nur ein Klick auf eine Quelle braucht Netz. Die Balken verwenden für beide Ansichten dieselbe Skala von 0 bis 100 Prozent.

Die [statische Ansicht](wohnbild.py) entsteht mit `python3 pilot/wohnbild.py > pilot/wohnvergleich/vergleich.html`. Für die [Browserprüfung](wohnprobe.cjs) zunächst den [C3-Build](c3/README.md) mit den dort gebundenen npm-Paketen durchführen. Dann im Projektstamm `node pilot/wohnprobe.cjs` starten. Die erzeugten PDF- und Bildproben liegen lokal in `pilot/c3/build/`.
