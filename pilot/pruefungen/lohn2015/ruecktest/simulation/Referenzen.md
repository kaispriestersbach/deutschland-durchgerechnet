# Historische Komponenten im Vergleich mit GETTSIM und EUROMOD

[Historische Standardfälle](Recht.md) · [Vergleichsprogramm](gettsim_abgleich.py) · [Tests](../../../../test_gettsim2015.py) · [B2](../../../../b2/README.md)

**GETTSIM 1.4.0 wurde ausgeführt. Bei EUROMOD J2.0+ haben wir die deutschen Systemdefinitionen geprüft.** Die Ergebnisse gelten für isolierte Berechnungen mit künstlichen Eingaben. Sie validieren weder vollständige Haushaltsbudgets noch Leistungsbezug oder Mindestlohnwirkungen. Die externe Software ersetzt keine unabhängige fachliche Prüfung.

## GETTSIM nachrechnen

Die Modellversion folgt [P02](../../../../../forschung/p02/README.md#probe-wiederholen). Installation mit dem [Paketverzeichnis](../../../../../forschung/p02/requirements.txt) in einer eigenen Umgebung. Getestet auf macOS mit Apple Silicon, Python 3.12.16, [GETTSIM 1.4.0](https://pypi.org/project/gettsim/1.4.0/), ttsim-backend 1.4.0 und NumPy 2.5.5. Erster Befehl für die Offline-Tests ohne GETTSIM, weitere Befehle für eine Neuberechnung ab Projektstamm.

```sh
python3 -B -m unittest pilot.test_gettsim2015
ziel=output/forschung/pruefstand/gettsim
mkdir -p "$ziel"
uv venv --python 3.12.16 "$ziel/venv"
uv pip install --only-binary=:all: --python "$ziel/venv/bin/python" -r forschung/p02/requirements.txt
"$ziel/venv/bin/python" -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.gettsim_abgleich \
    --details "$ziel/details.csv" > "$ziel/bericht.json"
```

Der [Adapter aus B2](../../../../b2/adapter.py) liefert die Ausgangsnamen. Das Programm ersetzt das Bürgergeldziel durch den Erwerbstätigenfreibetrag im ALG II und verwendet für Kranken- und Pflegeversicherung die Arbeitnehmerbeträge aus Erwerbseinkommen einschließlich der Gleitzone. GETTSIM erhält Eingangswerte und den Rechtsstichtag. Die Ergebnisse unserer Rechnung gehen erst in den Vergleich ein. `--details` schreibt alle Einzelwerte samt Rohbetrag. Ein erfolgreicher Programmlauf bedeutet, dass der Vergleich vollständig berechnet wurde. Die empirische Freigabe bleibt gesperrt.

## Was wird verglichen?

- **Jahrestarif.** Einzelveranlagung ohne Progressionsvorbehalt. Vorgegebenes zu versteuerndes Einkommen in Euro von 0 bis 300.000 in Zehnerschritten und je ein Euro unter, an und über vier Tarifgrenzen. Für 2015 verwenden wir den im Dezember hinterlegten Jahrestarif. Der frühere Informationsstand, die Dezemberkorrektur der Lohnsteuer und das Splitting sind hier ausgeklammert.
- **Kindergeld.** Nur der Monatsanspruch für das erste Kind. Der Zahlungsmonat einer Nachzahlung wird nicht geprüft.
- **Wohngeld.** Die Eingaben sind Personenzahl, berücksichtigte Miete und bereinigtes Monatseinkommen in Euro. Wir setzen ein bis drei Personen, Stufe I, Zehn-Euro-Intervallmitten und Werte innerhalb der Mietgrenzen und oberhalb der Mindestwerte an. Der GETTSIM-Basisbetrag geht der Zehn-Euro-Grenze voraus. Beträge von 1 bis 9 € gegenüber null in der Haushaltsrechnung weisen wir gesondert aus. Bei identischen Nullen ist keine Prüfung dieser Grenze möglich. Haushaltszuordnung, Einkommensbereinigung, Mietdeckel und Konkurrenz mit anderen Leistungen sind nicht Gegenstand dieses Tests.
- **Lohnfälle.** Ein Arbeitnehmer in Westdeutschland außerhalb Sachsens, über 23, ohne andere Einkünfte, ohne oder mit einem minderjährigen Kind. Monatsbrutto von 1 bis 7.000 € in Euro-Schritten, zusätzlich je ein Cent neben den in `faelle` genannten Schwellen. Die CSV enthält Brutto in Cent und das Kindermerkmal. Aktive Rentenversicherung beim Minijob prüft den Eigenanteil. Im historischen Panel gilt dagegen eine Befreiung. Krankenversicherung mit durchschnittlichem Zusatzbeitrag. Das Kürzel BG in der Ausgabe steht hier allein für den Freibetrag bei ALG II.
- **Zählweise.** Dieselbe Lohnzeile erzeugt sieben Ausgaben, einige davon sind vom Kindermerkmal unabhängig. Die Statuszeilen vergleichen Wahrheitswerte mit den vorgegebenen Grenzbereichen. Es handelt sich um Komponentenvergleiche, keine Anzahl unterschiedlicher Haushalte oder unabhängiger Beobachtungen. Die synthetische Verteilung liefert keine empirischen Fehlerquoten.

## Ergebnis des externen Laufs

Jede Tabellenzelle zeigt die Anzahl für **1. Dezember 2015 / 1. Januar 2016**. Für Geld vereinheitlichen wir den externen Betrag auf neun Nachkommastellen in Euro, um binäre Darstellungsreste zu entfernen. Die nächste Spalte trennt Treffer erst nach kaufmännischer Rundung des Endbetrags auf Cent ab. Das Maximum bezieht sich auf den danach verbleibenden Abstand.

| Komponente | Gleich | Erst nach Cent-Rundung gleich | Basis unter 10 € | Abweichend | Max. Abstand |
|---|---:|---:|---:|---:|---:|
| Jahressteuer | 29.966 / 29.949 | 0 / 0 | – | 44 / 63 | 1 € |
| Kindergeld | 1 / 1 | 0 / 0 | – | 0 / 0 | – |
| Wohngeld | 4.823 / 4.853 | 0 / 0 | 166 / 136 | 0 / 0 | – |
| Minijobgrenze | 14.046 / 14.046 | – | – | 0 / 0 | – |
| Gleitzone | 14.046 / 14.046 | – | – | 0 / 0 | – |
| ALG-II-Freibetrag | 14.024 / 14.024 | 22 / 22 | – | 0 / 0 | – |
| Krankenversicherung | 1.566 / 7.126 | 4.334 / 4.454 | – | 8.146 / 2.466 | 2 Cent |
| Pflegeversicherung | 1.074 / 1.078 | 11.654 / 11.632 | – | 1.318 / 1.336 | 2 Cent |
| Rentenversicherung | 576 / 2.194 | 13.068 / 11.452 | – | 402 / 400 | 1 Cent |
| Arbeitslosenversicherung | 8.018 / 7.864 | 5.626 / 5.776 | – | 402 / 406 | 1 Cent |

**Summe über beide Jahre** · 266.646 Vergleiche, davon 183.321 unmittelbar gleich, 68.040 erst nach Cent-Rundung gleich, 302 gesonderte Wohngeldfälle und 14.983 Abweichungen. Die vielen Fälle oberhalb derselben Bemessungsgrenze wiederholen denselben Rechenschritt.

### Warum liegt die Jahressteuer in 107 Fällen einen Euro auseinander?

Alle 107 Fälle liegen in Tarifzone c. Die [BMF-Datensammlung 2026, Tabellen 23 und 24, S. 29](https://www.bundesfinanzministerium.de/Content/DE/Downloads/Broschueren_Bestellservice/datensammlung-zur-steuerpolitik-2026.pdf?__blob=publicationFile&channel=MSN&v=8#page=31) gibt für 2015 und 2016 die jeweiligen Koeffizienten vor. Die direkte Dezimalrechnung in `tarifdiagnose` verwendet diese Angaben getrennt von der Ganzzahlrechnung in [abgaben.py](abgaben.py). Sie bestätigt hier sämtliche 107 Projektwerte.

Im [GETTSIM-Quellstand der Veröffentlichung](https://github.com/ttsim-dev/gettsim/tree/ff930421b58b6d9bf8152e333863c81448a564c1) stehen die Intervalle in `germany/einkommensteuer/einkommensteuertarif.yaml`. Die Funktion `parameter_einkommensteuertarif` leitet die Krümmung aus benachbarten Grenzsteuersätzen ab. Der [ttsim-Unterbau](https://github.com/ttsim-dev/ttsim) ermittelt in `tt/piecewise_polynomial.py` mit `_create_intercepts` die Stetigkeitskonstanten aus den vorangehenden Abschnitten. Für die Gleichung (b · z + 2.397) · z + c mit z als Einkommen oberhalb der zweiten Schwelle geteilt durch 10.000 ergeben sich folgende Unterschiede.

| Jahr | b laut BMF | b rekonstruiert | c laut BMF | c rekonstruiert |
|---|---:|---:|---:|---:|
| 2015 | 228,74 | 228,737440… | 948,68 | 948,68045 |
| 2016 | 225,40 | 225,397539… | 952,48 | 952,47745 |

Die Rekonstruktion reproduziert alle 107 externen Jahreswerte. Für 24.620 € im Jahr 2015 ergeben sich 3.906,0009978074 € und 3.905,998265… € vor dem Abrunden. Die Krümmung allein genügt dort für den Unterschied. Bei 16.780 € im Jahr 2016 ergeben sich 1.720,0016355340 € und 1.719,998847… €. Hier genügt die Konstante allein. Die Diagnose tauscht die Parameter einzeln gegen den jeweils rekonstruierten Wert aus. 2015 reicht bei allen 44 Fällen allein die Krümmung. 2016 reicht bei 47 Fällen nur die Krümmung, bei einem nur die Konstante. Bei sieben genügt wahlweise jeder der beiden Parameter, bei acht wirken sie erst zusammen. Wir behalten den BMF-Tarif bei.

### Was erklärt die Centabweichungen?

- **Krankenversicherung, Monatsbrutto 4.125 € im Jahr 2015.** Der [Projektweg](Recht.md) rundet 7,3 % von 4.125 € auf 301,13 € und 0,9 % auf 37,13 €, zusammen 338,26 €. GETTSIM multipliziert in `kranken/beitrag/beitrag.py` den kombinierten Satz mit der Bemessungsgrundlage und erhält 338,25 €.
- **Gleitzone, Monatsbrutto 474 € im Jahr 2015.** Die Bemessungsgrundlage vor Rundung beträgt 371,8455 €. Der Projektweg verwendet 371,85 €, verdoppelt den gerundeten Krankenversicherungsanteil von 27,15 €, zieht 34,60 € ab und addiert 3,35 € Zusatzbeitrag. Das ergibt 23,05 €. Ohne die Zwischenrundungen ergeben 15,5 % der ungerundeten Grundlage abzüglich 7,3 % von 474 € genau den GETTSIM-Wert von 23,0340525 € vor Endrundung.
- Die Dezimalrechnung in `beitragsdiagnose` lässt zur Gegenprobe die Zwischenrundung bei Bemessungsgrundlage, Beitragsanteilen und Zusatzbeiträgen weg. Damit lassen sich die externen Rohbeträge bei allen 14.876 Beitragsabweichungen bis auf höchstens ein Milliardstel Euro reproduzieren. Diese Grenze betrifft allein die Ursachendiagnose. Sämtliche Centabweichungen bleiben in der Bilanz sichtbar. Welcher Weg den realen Abrechnungen entspricht, bleibt anhand unabhängiger Lohnabrechnungen zu prüfen.

## EUROMOD als zweiter Vergleich

Das [JRC-Downloadportal](https://euromod-web.jrc.ec.europa.eu/download-euromod/) trennt Software, Modell und Mikrodaten. Im geöffneten [Modellarchiv J2.0+ vom Februar 2026](https://euromod-web.jrc.ec.europa.eu/sites/default/files/2026-02/EUROMOD_RELEASES_J2.0%2B.zip) enthält `XMLParam/Countries/DE/DE.xml` tatsächlich die Systeme `DE_2015` und `DE_2016`. SHA-256 des ZIP-Archivs `eb30758d9ab26f740818d62024282a9362a8b0b7879e32fb854744cf5e6f2b0a`.

Beide Systeme enthalten `tscee_de` für Arbeitnehmerbeiträge, `tin_de`, `tinit_de` und `tinjt_de` für die Steuer, `bch00_de` und `bchot_de` für Kindergeld und Kinderzuschlag, `bho00_de` für Wohngeld sowie `bunnc_de` und `bsaot_de` für ALG II und Sozialgeld. Bei bereits angepassten Löhnen vor einem Lauf die Mindestlohnregel `yem_de` deaktivieren und den Schalter protokollieren.

Die Prüfung des Archivs belegt die Zuordnung der Systeme. Ein Zahlenvergleich mit der EUROMOD-Rechenengine steht noch aus. Das JRC dokumentiert für die klassische Oberfläche unter macOS den Weg über eine Windows-VM. Für einen nächsten Lauf mit synthetischen Haushalten kann HHoT genutzt werden. Vorher müssen Jahres- und Monatsbezug, die konkrete Rechtsfassung, Steuereinheit, Beitragsstatus und Antragsannahmen übereinstimmen. Insbesondere belegt das Jahreslabel 2015 keine gesonderte Dezemberabrechnung. Die neueren Programmversionen dienen der technischen Kontrolle und sind nicht als damaliges Prognosewissen zulässig.
