# Fünf Beispiele und der Stand der Forschung

Nach dem Entpacken der [Projektdateien](https://github.com/kaispriestersbach/deutschland-durchgerechnet/archive/refs/heads/main.zip) die [Einstiegsseite](index.html) lokal im Browser öffnen. Die Übungen brauchen keine Anmeldung und keine Datenverbindung. Die fünf Anwendungen enthalten JavaScript. Quellen und Links zu GitHub öffnen externe Seiten.

| Frage | Beispiel | Worauf achten? |
|---|---|---|
| Wer gewinnt eine Stunde? | [Tagebuch](../zeit/README.md) | 105 Minuten Bedarf zweier Kinder können 60 Minuten Betreuung einer Person erfordern. |
| Wer wartet? | [Vergabe](../vergabe/README.md) | Dieselbe Zahl offener Anträge kann sehr unterschiedlich verteilte Wartezeiten verdecken. |
| Bleibt mehr vom Lohn? | [Lohn und Kita](../c3/README.md) | 90 Stunden zu 15 Euro ergeben dasselbe Brutto wie 100 Stunden zu 13,50 Euro. Das verfügbare Einkommen bleibt offen. |
| Was genau kündigen die Parteien an? | [Programmstellen](../programmvergleich/README.md) | Politische Absicht, Zuständigkeit und Annahmen zur Umsetzung einzeln prüfen. |
| Welchen Unterschied macht der Datenstand? | [Wohngeld](../wohnvergleich.md) | Was heute für das Vorjahr bekannt ist, war möglicherweise zum Prognosezeitpunkt noch nicht verfügbar. |

## Welche Arbeiten warten auf wen?

Die [Aufgabenliste](aufgaben.json) ist eine Momentaufnahme der 48 Projektaufgaben am 20.12.2026. Zu jeder offenen Aufgabe nennt die Ansicht die nächste fehlende Arbeit. Die vollständigen Kriterien und späteren Änderungen stehen in den jeweiligen GitHub-Issues. Es gibt keine automatische Synchronisation, keine Gewichtung und keinen Fortschrittswert in Prozent.

1. **Forschungsdesign.** [P05](../../forschung/p05/README.md) braucht zwei unabhängige Sichtungen. [P07](../../forschung/p07/README.md) braucht begründete Mess- und Fallzahlgrenzen. Die benannte Fachprüfung dokumentiert Interessen und prüft das [Designpaket P11](../../forschung/p11/README.md). Erst die [Leitung in P12](../../forschung/p12/README.md) entscheidet über den Pilotumfang.
2. **Menschen und Daten.** Für Programme und Studien müssen verschiedene Personen unabhängig urteilen. [D1](../d1/README.md) benötigt zwei getrennte Runden mit je fünf Teilnehmenden. Für die spätere [Softwareprüfung](../dp/README.md) zählt die tatsächlich getestete Fassung. [E1](../e1/README.md) benötigt eine zuständige Person und dokumentierte Datenrechte. Persönliche Prüfprotokolle, Einzeldaten und vertrauliche Verträge gehören nicht in dieses öffentliche Repository.
3. **Prüfung über die Zeit.** [H1](../h1/README.md) braucht ein zweites Team. Der [H2-Test](../h2/README.md) ist an eine rechtzeitige Abgabe im Dezember 2028 gebunden. Beobachtungen aus 2029 und die getrennten Vergleiche 2030 können erst später vorliegen. [H3](../h3/README.md) enthält den Vorschlag zum weiteren Umgang mit dem Stand. Es gibt weder einen Betriebs- noch einen Archivbeschluss.

### Warum eine bestandene Rechnung keine eindeutige Lösung garantiert

Im [Vergleich](../kopplung.md) beträgt der zusätzliche Konsum bei festen Preisen im konstanten Pfad 721,15 Euro. Die Iteration beginnt bei null. Die [Gegenrechnung](../h1/README.md) zeigt, dass auch 721,16 Euro die gerundete Modellgleichung exakt erfüllen. Ein erneuter Lauf mit demselben Startwert allein hätte das nicht entdeckt.

Der [vollständige Suchtest](../test_fixpunkte.py) prüft 140.001 Centbeträge pro Modellvariante und Außenlage. Für einen nichtnegativen Betrag x ist die zusätzliche lokale Nachfrage höchstens x und der Bruttolohnzuwachs höchstens 50/98 × x + 1 Cent. Die Abzüge können bei steigendem Lohn nicht sinken. Damit muss jede Lösung x ≤ 0,8 × (100.000 + 50/98 × x + 1) + 0,5 erfüllen. Größere Beträge als 140.000 Cent scheiden aus. Für die übrigen sieben Kombinationen mit Transfer gibt es jeweils genau eine Lösung. Vor dem Transfer erlaubt die Rundung bei fester Preisvorgabe mit 60 oder 80 Prozent Konsumquote und bei knapper Kapazität sowohl null als auch einen Cent. Beide Arme beginnen bei null. Die Rechnung ergibt deshalb vor dem Eingriff eine Differenz von null. Die Unsicherheit realer Verhaltensannahmen ist eine eigene Frage.

## Offline-Paket bauen

Im Projektstamm mit Python ab 3.9 arbeiten. Für das ZIP einen noch freien Dateinamen wählen.

```sh
python3 pilot/stand/bauen.py
python3 -m unittest pilot.test_stand pilot.test_fixpunkte
python3 pilot/stand/bauen.py --paket /tmp/dd-beispiele.zip
(cd pilot/c3 && npm ci --ignore-scripts && mkdir -p build)
node pilot/stand/browser.cjs
```

Der [Generator](bauen.py) nimmt nur den Einstieg, die fünf fertigen Ansichten, eine Startanleitung und eine Prüfsummenliste auf. Die ursprünglichen Programme, Forschungsdaten und persönlichen Voten sind nicht enthalten. Die [Browserprüfung](browser.cjs) verwendet die festgeschriebenen Versionen aus C3 und lokal installiertes Chrome. Sie prüft die Navigation ohne Netz, die Filter, vier Breiten und automatisierte axe-Regeln. Ein moderierter Nutzertest bleibt erforderlich. Die Beispiele sind von GitHub Pages ausgeschlossen.
