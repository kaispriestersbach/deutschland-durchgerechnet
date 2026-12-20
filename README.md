# Deutschland durchgerechnet

Wie verändern politische Maßnahmen das Einkommen, die verfügbare Zeit und die Lebensqualität von Menschen in Deutschland?

Das Projekt entwickelt einen wissenschaftlich überprüfbaren Szenariorechner. Der aktuelle Stand umfasst das Forschungskonzept, den Entwicklungsplan und eine erste Demo. Eine eigenständige bundesweite Simulation steht noch aus.

## Start mit Phase 0

[Die zwölf Forschungsaufträge](konzept/Phase-0.md) beginnen mit dem Forschungsauftrag, dem Modellinventar und der Datenprüfung. Das [Arbeitsregister mit Wirkungsdiagrammen und Prüfmatrix](forschung/README.md) enthält erste Hypothesen. Noch keine davon ist für eine kausale Prognose freigegeben.

[Meilensteine auf GitHub](https://github.com/kaispriestersbach/deutschland-durchgerechnet/milestones) · [Offene Aufgaben](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues)

Für die Grundlagen sind zwölf Wochen geplant. Der anschließende Pilot hat eine eigene Wochenzählung und dauert einschließlich unabhängiger Prüfung 17 Wochen. Der Horizont bis Monat 48 beschreibt einen möglichen Ausbau.

## Einstieg

- [Forschungskonzept](konzept/Konzept.md) mit den ersten Rechenbeispielen zu Mindestlohn und Kinderbetreuung
- [Entwicklungsplan](konzept/Entwicklungsplan.md) mit Arbeitspaketen, Prüfkriterien und Aufwandsschätzung
- [Druckfassung](konzept/Deutschland-durchgerechnet.pdf) und [interaktive Lesefassung](konzept/Deutschland-durchgerechnet.html)
- [Quellenverzeichnis](konzept/quellen.json)

## Demo lokal ausprobieren

Nach dem Klonen lässt sich [index.html](index.html) direkt im Browser öffnen. Die Demo zeigt Ergebnisse der [ZEW-Studie zur Bundestagswahl 2025](https://www.zew.de/publikationen/reformvorschlaege-der-parteien-zur-bundestagswahl-2025-finanzielle-auswirkungen) und ergänzt eigene Rechenvarianten. Der pauschale Ausgleich pro Kopf ist ein Gedankenexperiment.

Das [Originalgutachten](https://www.zew.de/fileadmin/FTP/gutachten/Bundestagswahlprogramme_ZEW_2025.pdf) ist beim ZEW abrufbar. Für den optionalen lokalen Link in der Demo die PDF unter `quellen/ZEW-2025.pdf` ablegen.

## Lesefassungen neu erzeugen

Für die HTML-Fassung werden Python 3 und Pandoc benötigt. Der PDF-Export nutzt Node.js, das Paket Playwright und eine lokale Chrome-Installation. Beide Befehle im Projektstamm ausführen.

```sh
python3 forschung/pruefen.py
python3 konzept/werkzeuge/bauen.py
node konzept/werkzeuge/druck.cjs
```
