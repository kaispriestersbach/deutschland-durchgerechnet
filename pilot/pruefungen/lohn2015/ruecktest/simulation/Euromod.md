# EUROMOD für hypothetische Haushalte 2015 und 2016

Wir haben die vier Konstellationen aus [haushaltspruefung.py](haushaltspruefung.py) mit der JRC-Rechenengine ausgeführt. Die 10.000 Haushaltsfälle enthalten 22.500 Personen. Vier Monatsstichproben fallen ins Jahr 2015, eine ins Jahr 2016. Jedes Jahressystem behandelt die Fälle desselben Jahres nach denselben Regeln. Die Wiederholungen sind keine unabhängigen Beobachtungen.

## Ergebnisse

**Kindergeld.** Der pro Haushalt summierte Anspruch `bch00_s` entspricht bei allen 10.000 Fällen dem ersten Betrag von `transfers.kindergeld` für das erste Kind bzw. null ohne Kind. 2015 sind es 6.000 Fälle mit 188 €, 2016 sind es 1.500 mit 190 €. Die übrigen 2.500 Fälle sind kinderlos. Der Vergleich prüft weder den Auszahlungstermin noch die Anrechnung im SGB II.

**Arbeitnehmerbeiträge.** Die Tabelle vergleicht die monatliche Summe `tscee_s` mit der Summe der vier Zweige von `abgaben.sozial`. Eingeschlossen sind nur Personen mit genau einem Job über 850 € monatlich. Zweitverdienende im Haushalt werden einzeln berücksichtigt. Die 11.099 Personenfälle sind in beiden Varianten dieselben.

| Jahr und Variante | Fälle | direkt gleich | erst auf Cent gleich | abweichend | maximaler Abstand |
|---|---:|---:|---:|---:|---:|
| 2015 Standard | 8.843 | 4.032 | 2.170 | 2.641 | 16,29 € |
| 2015 West | 8.843 | 4.032 | 2.177 | 2.634 | 0,02 € |
| 2016 Standard | 2.256 | 1.008 | 653 | 595 | 18,23 € |
| 2016 West | 2.256 | 1.008 | 775 | 473 | 0,02 € |

Der Parameter `$tsceepi_thres` in `XMLParam/Countries/DE/DE.xml` gewichtet die Beitragsbemessungsgrenzen für Ost und West nach Bevölkerungsanteilen. EUROMOD verwendet so 5.900 und 6.032 € monatlich für Renten- und Arbeitslosenversicherung. Das [Projekt](Recht.md) verwendet die Westgrenzen von 6.050 und 6.200 €. Die Kontrollläufe ändern ausschließlich diese Konstante in Gruppe 2. Damit prüfen wir die Erklärung für den Unterschied. Die Westgrenze selbst ist in diesem Lauf vorgegeben.

- Im Standardlauf weichen RV und AV bei jeweils 522 bzw. 125 Personen ab. In den Westläufen stimmen beide nach Cent-Rundung vollständig überein.
- In beiden Varianten bleiben für KV 1.930 bzw. 237 und für PV 202 bzw. 70 Abweichungen von einem Cent. Die bereits für [GETTSIM](Referenzen.md) dokumentierte Dezimaldiagnose reproduziert alle 44.396 Einzelbeträge der Westläufe bis auf 10⁻⁹ € durch Weglassen der Zwischenrundung. Die Summe wird separat gerundet. Bei 4.125 € Monatslohn ohne Kind 2015 beträgt sie im Projekt 844,61 € und extern vor Rundung 844,59375 €. Deshalb kann die Summe um zwei Cent abweichen.
- Für die Einordnung als direkt gleich wird der externe Eurobetrag auf neun Nachkommastellen normalisiert. Erst danach wird kaufmännisch auf volle Cent gerundet. Die Abweichungen bleiben in der Bilanz.

## Eingaben und Grenzen

[euromod_abgleich.py](euromod_abgleich.py) übergibt numerische Personenzeilen an `DE_2015` und `DE_2016` mit der jeweiligen Konfiguration `DE_JAHR_hhot`. Das Spaltenschema stammt aus der Kopfzeile von `Input/DE_training_data.txt`, ergänzt um `poass`. Sämtliche Zeilen entstehen lokal aus Kunstfällen. Es werden keine EU-SILC-Daten benötigt. Jede Haushalts-ID verknüpft die Personen über Partner- und Eltern-IDs. Alter 40, gegebenenfalls Partner 39 und Kind vier Jahre, Gewicht eins, bei Beschäftigung zwölf Monate, erste Person 40 Wochenstunden und zweite Person gemäß Modellstunden. Mieten stehen bei der ersten Person. Übrige Felder haben den Wert null. Diese Hilfsannahmen begrenzen die Verwendbarkeit für andere Leistungen.

Mehrfachjobs gehen summiert in `yem` ein und bleiben für die betreffende Person aus dem Beitragsvergleich ausgeschlossen. Die Mindestlohnanpassung ist über `MWA=False` deaktiviert. Alle Personen-IDs, Haushaltszuordnungen und übertragenen Löhne wurden gegen die Ausgabe geprüft. Sämtliche vier Läufe endeten ohne Warnung oder Fehler. Diese Gegenprobe erlaubt keine Aussage über tatsächlichen Leistungsbezug, Lohnsteuerabzüge, Verhaltenswirkungen oder Prognosegüte. Die nach 2015 erschienene Software ist nur zur technischen Prüfung geeignet.

## Reproduktion

Das [JRC-Portal](https://euromod-web.jrc.ec.europa.eu/download-euromod/) beschreibt die verfügbaren Oberflächen und für die klassische Version unter macOS eine Windows-VM. Der klassische Installer wird dort in Version 3.8.9 angeboten, die Beta-Oberfläche in Version 0.5.5 für Linux und Windows. Wir verwenden die Engine 3.8.8 des [Python-Connectors 0.3.1](https://pypi.org/project/euromod/0.3.1/) und das [Modell J2.0+](https://euromod-web.jrc.ec.europa.eu/sites/default/files/2026-02/EUROMOD_RELEASES_J2.0%2B.zip). Die SHA-256 des Modell-ZIPs steht in [Referenzen.md](Referenzen.md). Der Adapter prüft zusätzlich beide DE-XML-Dateien.

Lokal getestet unter macOS auf Apple Silicon mit vorhandener Rosetta-Übersetzung. Das x64-Assembly ließ sich im nativen ARM64-Prozess nicht laden. Der folgende experimentelle Weg entpackt das unveränderte Linux-x64-Wheel und lädt dessen .NET-Assemblies über [Python.NET mit CoreCLR](https://pythonnet.github.io/pythonnet/python.html). Mono ist unter macOS die Voreinstellung von Python.NET und wird hier nicht verwendet. Die [.NET-Laufzeit](https://dotnetcli.blob.core.windows.net/dotnet/release-metadata/10.0/releases.json) liegt lokal im Arbeitsordner. Kein offizieller macOS-Port.

Aus dem Projektstamm in einem leeren Arbeitsordner, mit vorhandenem `uv` und heruntergeladenem Modell-ZIP am angegebenen Pfad ausführen.

```sh
set -e
mkdir -p output/forschung/fortsetzung/euromod
cd output/forschung/fortsetzung/euromod
unzip -q ../../pruefstand/gettsim/euromod.zip '*/XMLParam/*' '*/Input/DE_training_data.txt'
curl -fsSL 'https://files.pythonhosted.org/packages/4f/5a/b0aaff4c5d7c4ddabb3afc311b7a5e8138b41fca70667b41cef0220f8f9e/euromod-0.3.1-py3-none-manylinux2014_x86_64.whl' -o connector.whl
echo 'dd05267e87405e75a384fd0ef6aa66c54f6e9cbd7ee8520a423d4216f4442906  connector.whl' | shasum -a 256 -c -
unzip -q connector.whl -d package
curl -fsSL https://builds.dotnet.microsoft.com/dotnet/Runtime/10.0.16/dotnet-runtime-10.0.16-osx-x64.tar.gz -o runtime-x64.tgz
echo 'd0ee2807121728e01e0520f8e87c6cec3f0b450c86e6ceb41e52b73df2a02cf5f13d9845f7c2df0085ae93346710c4de12c91ddafe079d336f5ce78b9a2fa5cb  runtime-x64.tgz' | shasum -a 512 -c -
mkdir dotnet-x64
tar -xzf runtime-x64.tgz -C dotnet-x64
export UV_CACHE_DIR="$PWD/cache" UV_PYTHON_INSTALL_DIR="$PWD/py"
uv venv --python cpython-3.12.16-macos-x86_64-none venv64
uv pip install --only-binary=:all: --python venv64/bin/python --python-platform x86_64-apple-darwin pandas==3.1.2 numpy==2.5.5 'polars[rtcompat]==2.2.0' pythonnet==3.2.1 clr-loader==0.3.1
HOME="$PWD" DOTNET_ROOT="$PWD/dotnet-x64" DOTNET_CLI_HOME="$PWD" PYTHONNET_RUNTIME=coreclr PYTHONPATH="$PWD/package:$PWD/../../../.." venv64/bin/python -Bu -m pilot.pruefungen.lohn2015.ruecktest.simulation.euromod_abgleich EUROMOD_RELEASES_J2.0+ . > lauf-final.log 2>&1
```

Die Dateien `eingabe-JAHR.tsv`, `standard-JAHR.tsv` und `west-JAHR.tsv` ermöglichen die Einzelprüfung. In `ergebnis.json` steht unter `jahre` die Bilanz nach Jahr, Variante und Komponente. Der technische Lauf setzt `freigabe=false` und `empirisch=null`. Die Beispiel-ID bezeichnet bei KG den Haushalt und sonst die Person. Die vier Offline-Tests in `pilot/test_euromod2015.py` prüfen nur die Schnittstelle.
