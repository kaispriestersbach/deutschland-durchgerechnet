# Wie belastbar sind die Aussagen des Mindestlohnmodells?

[Zur Simulation](README.md) · [Statistischer Versuch](Unsicherheit.md) · [Komponentenvergleich](Referenzen.md) · [Rechtsstände und Grenzen](Recht.md)

**Beide Arbeitspakete prüfen Verfahren mit erfundenen Daten.** Die Ergebnisse erlauben keine Aussage über die tatsächliche Mindestlohnwirkung. Wir haben die bisherige Haushaltsrechnung unverändert gelassen. Der Prüfstand führt weder echte Haushaltsdaten noch historische Zielwerte ein.

**Folgeprüfung** · Der folgende Bericht dokumentiert den Ausgangsstand aus [PR #77](https://github.com/kaispriestersbach/deutschland-durchgerechnet/pull/77). Für die anschließend untersuchten Fragen siehe [Wohngeldgrenzen](Wohngeldgrenzen.md), [Beitragsabrechnungen](Beitragspruefung.md), [EUROMOD](Euromod.md) und [Nachweisbarkeit](Vorhersagbarkeit.md).

## 1 · Wann würde das Verfahren eine Wirkung melden, die wir gar nicht eingebaut haben?

Wir vergleichen in acht Situationen drei Intervallverfahren mit jeweils 2.000 Wiederholungen und eingebauten Wirkungen von 0, −25 und +25 € im Monat. Das Ziel sind höchstens 2,5 % Fehlalarme bei Nullwirkung. In der [vollständigen Auswertung](Unsicherheit.md) stehen auch die Unsicherheit der geschätzten Raten und der Rechenweg.

- Bei **Abhängigkeit innerhalb einer Branche** melden der bisherige regionale Bootstrap und das regionale t-Verfahren bei Nullwirkung in 11,25 % und 8,20 % der Versuche eine Wirkung. Die Zusammenfassung in acht unabhängige Branchenblöcke senkt diese Rate auf 2,10 %. Bei eingebauten +25 € schließen die breiteren Blockintervalle aber nur in 23,05 % der Läufe null aus.
- Bei einer **gemeinsamen Störung des Verdienstunterschieds** über alle Regionen hinweg beträgt selbst die kleinste Fehlalarmquote 14,90 %. In diesem Versuchsaufbau sperren wir bei allen drei Verfahren die Aussage zur Richtung. Eine mathematische Gegenrechnung bestätigt die Größenordnung.
- **Falsch zugeordnete Beschäftigte** können den geschätzten Effekt stark abschwächen, obwohl die Fehlalarmquote unauffällig ist. Deshalb prüfen wir zusätzlich, ob die Intervalle auch von null verschiedene Effekte abdecken.

Die Sperren beruhen auf den im Versuch bekannten Störungen. Die spätere Erhebung muss zeigen, welche Betriebe, Regionen und Branchen sich tatsächlich getrennt betrachten lassen. Vor Einsicht in die zurückgehaltenen Ergebnisse müssen Vergleichsgruppe, vertretbare Trendabweichungen, Übertragungseffekte und methodische Abbruchregeln feststehen.

## 2 · Wo stimmen die Haushaltsrechnungen überein?

| Prüfung | Umfang | Befund |
|---|---:|---|
| Interne Haushaltsrechnung | 10.000 Fälle | Alle geprüften Budgetgleichungen erfüllt |
| Monatliche Lohnsteuer und Solidaritätszuschlag | 14.050 externe Lohnabrechnungen für 9.429 Fälle | Beide Haushaltssummen in allen verglichenen Fällen centgenau gleich |
| BMF-Prüftabellen aus [Recht.md](Recht.md) | 3 × 93 Jahreswerte | Alle gleich |
| GETTSIM 1.4.0 | 266.646 Einzelvergleiche | 107 Tarifdifferenzen von 1 € und 14.876 Beitragsdifferenzen von 1 bis 2 Cent rechnerisch erklärt |
| Wohngeld nach Tabelle vor der Reform 2016 | 616 ausgewählte Zellen | Alle gleich |
| Wohngeldgrenzen ab Januar 2016 | 18 Einkommensgrenzen | 11 gleich, 7 im Modell um 1 € höher |
| EUROMOD J2.0+ | DE_2015 und DE_2016 | Systeme im Archiv gefunden, Zahlenvergleich offen |

### Auswahl der Haushalte und Umfang der externen Abrechnung

[Der Generator](haushaltspruefung.py) erzeugt für Januar, September, Oktober und Dezember 2015 sowie Januar 2016 je 500 Fälle pro Haushaltstyp. Es gibt Alleinlebende, Alleinerziehende und zwei Paarvarianten mit Kind und festem Zweitverdienst. Die Fälle enthalten gezielt Beträge jeweils einen Cent unter, an und über den Beschäftigungs- und Beitragsgrenzen, Mehrfachbeschäftigung, verschiedene Mieten und alle sechs Mietenstufen. Weitere Löhne werden mit einem festen Startwert je Monat und Typ gezogen. Die Verteilung hat keine Bevölkerungsgewichte. Die Fälle sind einzelne Konstellationen und bilden keine zeitlichen Verläufe ab.

Für alle Fälle prüft das Programm die Lohnsumme, die Überleitung vom Brutto zum Netto, die Addition der Leistungen, den Abzug der Warmmiete, den Ausschluss gleichzeitiger ALG-II- und Wohngeld- oder Kinderzuschlagszahlungen und die Bedarfsdeckung bei unterstellter vollständiger Inanspruchnahme. Die letzte Bedingung gehört nur zu diesem Modellversuch. Eine interne Gleichung kann trotz eines falschen Leistungsbetrags aufgehen.

[PapVergleich.java](PapVergleich.java) berechnet Lohnsteuer und Solidaritätszuschlag je abzurechnendem Job mit einer [separaten Java-Implementierung der Programmablaufpläne](https://github.com/MarcelLehmann/Lohnsteuer/tree/c927dda22af2683316f712f694b1d228d7b0386f/LohnPapGenerator/src/de/powerproject/lohnpap/pap). Verglichen wird je Haushalt und Abgabenart die Summe. Gegenläufige Fehler einzelner Jobs könnten sich ausgleichen. In 571 Fällen gibt es keinen solchen Lohn. Diese Zeilen bleiben in den Vergleichsspalten leer. Die Java-Quelle ist ein Fremdprojekt. Beide Implementierungen folgen denselben gesetzlichen Vorgaben. Die externe Rechnung prüft weder die Wahl der Steuerklasse noch das gesamte verfügbare Einkommen.

Bei GETTSIM erklären abweichende Tarifkoeffizienten die 107 Jahressteuerfälle. Ohne Zwischenrundung lassen sich die 14.876 abweichenden Sozialbeiträge reproduzieren. [Einzelbeispiele, Zählweise und EUROMOD-Vorbereitung](Referenzen.md) dokumentieren die Grenzen. Für die fachliche Entscheidung über die Beitragsrundung fehlen unabhängige Abrechnungen.

### Wohngeld an der Anspruchsgrenze

Der [Tabellenvergleich](wohngeldabgleich.py) liest aus der [veröffentlichten Einpersonentabelle von 2009, Anlage 1](https://www.verwaltungsvorschriften-im-internet.de/pdf/BMVBS-36-20090429-KF01-A006.pdf) die ersten 44 Einkommenszeilen und 14 Mietspalten. Wir prüfen die jeweilige Obergrenze der Intervalle von 210 bis 640 € Einkommen und 50 bis 180 € Miete. 414 Zellen enthalten Zahlbeträge, 202 leere Zellen zählen als null. Der Ausschnitt prüft die für 2015 verwendete Tabellenrechnung nur in diesem Bereich.

Für 2016 verwenden wir die erste Betragsspalte der [BMUB-Broschüre „Wohngeld 2016/2017“, 2. Auflage, S. 16–19](https://www.stwno.de/images/wohngeld_2016_2017_bf.compressed.pdf#page=16) für ein bis drei Personen. Bei ausgeschöpfter Höchstmiete suchen wir den letzten ganzen Euro des bereinigten monatlichen Gesamteinkommens, bei dem noch Wohngeld gezahlt würde.

**Beispiel für einen offenen Fall.** Eine Person in Mietenstufe I, 312 € berücksichtigte Miete. Die Broschüre nennt 855 €. Bei 856 € liefert die Modellformel 9,6451328 € vor der Rundung und damit 10 € nach Rundung. Bei 857 € entfällt die Zahlung. Der Abstand von einem Euro betrifft die Einkommensgrenze. Er kann über den gesamten Mindestbetrag entscheiden. Eine Prüfung aller 18 Grenzen allein mit einer ungerundeten Zehn-Euro-Schwelle beseitigt die Unterschiede ebenfalls nicht. Vor einer Modelländerung brauchen wir eine unabhängige Vergleichsrechnung zu den sieben Fällen mit dokumentierter Reihenfolge von Rundung und Mindestbetragsprüfung.

## Reproduktion

Ab Projektstamm mit Python ab 3.9. Für die Gegenrechnungen mit Java und den Tabellen werden zusätzlich ein JDK mit javac, git, curl und pdftotext aus Poppler benötigt. Die Java-Quellen werden vor dem Kompilieren anhand der in haushaltspruefung.py hinterlegten SHA-256-Werte geprüft, nach Umwandlung von CRLF in LF. Das Tabellen-PDF wird bytegenau geprüft. GETTSIM hat eine eigene Umgebung gemäß [Referenzen.md](Referenzen.md).

```sh
modul=pilot.pruefungen.lohn2015.ruecktest.simulation
ziel=output/forschung/pruefstand
mkdir -p "$ziel/gettsim"
python3 -B -m unittest pilot.test_unsicherheit2015 pilot.test_haushaltspruefung2015 pilot.test_gettsim2015
python3 -B -m "$modul.unsicherheit" --ausgabe "$ziel/statistik.json"

git clone https://github.com/MarcelLehmann/Lohnsteuer.git "$ziel/lohnsteuer"
git -C "$ziel/lohnsteuer" checkout --detach c927dda22af2683316f712f694b1d228d7b0386f
python3 -B -m "$modul.haushaltspruefung" --ausgabe "$ziel" \
  --pap "$ziel/lohnsteuer/LohnPapGenerator/src/de/powerproject/lohnpap/pap"

curl -fL https://www.verwaltungsvorschriften-im-internet.de/pdf/BMVBS-36-20090429-KF01-A006.pdf -o "$ziel/wohnen15.pdf"
python3 -B -m "$modul.wohngeldabgleich" --tabelle "$ziel/wohnen15.pdf" > "$ziel/wohngeld.json"
```

Nun den GETTSIM-Lauf aus [Referenzen.md](Referenzen.md) ausführen. Anschließend die vier Ergebnisse zu einer eigenständigen HTML-Datei zusammenführen.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.pruefbericht output/forschung/pruefstand
```

Die Datei `Pruefbericht.html` lässt sich direkt im Browser öffnen. Die Quellen der Ansicht sind `statistik.json`, `haushalte.json`, `wohngeld.json` und `gettsim/bericht.json`. In `haushalte.csv` stehen die künstlichen Eingaben und Ergebnisse in Cent, in `gettsim/details.csv` die Komponenten in den im Spaltenkopf angegebenen Einheiten. Ohne `--pap` oder ohne `--tabelle` sind Teilläufe möglich. Dafür wird kein Gesamtbericht erzeugt. Bei abweichenden Lohnabzügen schreibt das Programm die Befunde und endet mit Fehlerstatus. Die offenen fachlichen Differenzen bei GETTSIM und den Orientierungsgrenzen bleiben im Bericht sichtbar.
