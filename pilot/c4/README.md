# C4 · Wann kippt das Ergebnis?

[Auftrag #12](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/12) · [Musterrechnung](varianten.py) · [Handwerte](referenzen.json) · [Prüfung und Export](pruefen.py) · [Tests](../test_c4.py)

**Technischer Prüfbericht C4.1 vom 20.12.2026.** Der Modelljob bringt bei 15 € je Stunde und **90 bezahlten Stunden** genau so viel Monatsbrutto wie bei 13,50 € und 100 Stunden. Beim Betreuungsplatz 7–14 Uhr kippt der Zeitgewinn schon durch einen einzigen Schließtag. Die Untersuchung dient der Entwicklung. Für reale Wirkungen, Netto oder Aussagen über Parteien fehlt die Freigabe.

## Aufbau des Vergleichs

Die Modellfamilie aus B1 hat einen Job und ein Kind. Der Verdienstmonat ist Januar 2027, die Messwoche läuft vom 6. bis 12. Juli 2026. Der tägliche Bedarf einschließlich Wegen liegt montags bis freitags bei 8–15 Uhr. Der alte Platz deckt 8–13 Uhr ab. Das sind 1.500 von 2.100 Minuten. Lohn und Zeit werden getrennt variiert. Ein Platzangebot erzeugt keine zusätzlichen Erwerbsstunden.

Jede Außenlage umfasst **80 Paare** mit derselben Basis. Wir kreuzen fünf Stundenzahlen, vier neue Angebote, einen offenen bzw. geschlossenen Mittwoch und die Annahme bzw. Ablehnung des neuen Platzes. Bei Ablehnung bleibt der alte Platz bestehen. Der Ausfall am neuen Platz betrifft die Familie dann nicht. Im Protokoll bezeichnen `von`, `bis` und `geschlossen` das angebotene Fenster, die Ergebnisminuten dagegen den tatsächlich reservierten Plan. Ob das Kind anwesend war, bleibt unbekannt.

Die [Solltabelle](referenzen.json) enthält getrennt festgelegte Tagesminuten und Lohnprodukte. Die Sollrechnung vervielfacht Tageswerte, die Ist-Rechnung schneidet Zeitfenster und rechnet mit den B1-Funktionen. Die bekannten B1-Handfälle dienen zugleich als Kontrolle. Es gibt keine unabhängige menschliche Prüfung. Die technischen Toleranzen für Geld, Zeit und Bilanz aus P10 sind null. Eine falsche Basis und ein um denselben Betrag falscher Vergleich müssen auch bei korrekter Differenz scheitern.

### Prüfprotokoll für den Verdienst

| Bezahlte Stunden bei 15 € | Soll brutto | Ist brutto | Änderung zur Basis |
|---:|---:|---:|---:|
| 85 | 1.275 € | 1.275 € | −75 € |
| 90 | 1.350 € | 1.350 € | 0 € |
| 95 | 1.425 € | 1.425 € | +75 € |
| 100 | 1.500 € | 1.500 € | +150 € |
| 110 | 1.650 € | 1.650 € | +300 € |

Die Suche nach einem unveränderten Verdienst ergibt im Raster eine einzige Stundenzahl. Die Handkontrolle teilt die 1.350 € Basis durch 15 €. Jede weitere Stunde verändert die Differenz um 15 €. Der Stundenumfang ist vorgegeben. Eine tatsächliche Reaktion der Arbeitszeit bleibt offen.

### Prüfprotokoll für das Kind und die Angehörige

Bei Annahme des Angebots ohne gemeinsamen Ausfall. Alle Angaben außer den Uhrzeiten sind Minuten je Woche. Gewinn bezeichnet zusätzlich passende Minuten gegenüber dem alten Platz. Ein positives Vorzeichen bedeutet entsprechend weniger Lücke.

| Angebot | Geöffnet / passend ohne Ausfall | Lücke Soll / Ist | Gewinn | Lücke bei geschlossenem Mittwoch Soll / Ist | Gewinn dann |
|---|---:|---:|---:|---:|---:|
| A · 7–14 Uhr | 2.100 / 1.800 | 300 / 300 | +300 | 660 / 660 | −60 |
| B · 8–15 Uhr | 2.100 / 2.100 | 0 / 0 | +600 | 420 / 420 | +180 |
| C · 8–13 Uhr wie bisher | 1.500 / 1.500 | 600 / 600 | 0 | 900 / 900 | −300 |
| D · 10–17 Uhr | 2.100 / 1.500 | 600 / 600 | 0 | 900 / 900 | −300 |

- **Lage und Dauer.** A, B und D sind gleich lange geöffnet. Die Zeit vor 8 oder nach 15 Uhr hilft in diesem Fall nicht. A mit vier Tagen deckt 4 × 360 = 1.440 Minuten. B deckt selbst an vier Tagen noch 1.680 Minuten.
- **Annahme.** Bei Ablehnung bleiben 600 Minuten ungedeckt und der Gewinn bleibt null. Die Lohnänderung bleibt gleich. Bei 85 Stunden und A mit Schließtag treten −75 € und −60 passende Minuten gemeinsam auf.
- **Private Hilfe.** Rein als Annahme übernimmt eine Verwandte die gesamte verbleibende Zeit. Ihre Einsatzdauer von 0 bis 900 Personenminuten wird separat berechnet. Die Entlastung liegt zwischen −300 und +600 Minuten. Die Übereinstimmung mit dem Zeitgewinn folgt aus der vollständigen Übernahme. Tatsächliche Hilfe und gewonnene Freizeit sind unbekannt.

### Außenlage, Struktur und Unsicherheit getrennt prüfen

1. **Gemeinsamer Schock.** Zusätzlich fällt am Donnerstag, 9. Juli, sowohl am alten als auch am neuen Platz die Betreuung aus. Die eigene Basis hat dann 900 Minuten Lücke. Die übrigen Bedingungen einschließlich Preisindex 100 im Preisjahr 2025 bleiben gleich. Für dieselben 80 Paare ergeben sich 420 bis 1.200 Minuten Lücke und −300 bis +480 zusätzliche passende Minuten. Das Lohnraster bleibt unverändert. Die Spannen verwenden ausschließlich Differenzen innerhalb derselben Außenlage.
2. **Alternative Versorgung.** A mit geschlossenem Mittwoch hat ohne Ersatz 660 Minuten Lücke. Ein Ersatz mit den überlappenden B1-Fenstern 9.15–12.45 und 12.15–14.30 Uhr deckt 315 Minuten und senkt die Lücke auf 345. Der Gewinn wechselt von −60 auf +255. Bei fehlendem Mittwochsbericht liegt die Lücke zwischen 240 und 660 Minuten. Ein fehlender Bericht belegt keinen Ausfall.
3. **Finanzierungsstruktur.** Der getrennte C1-Lauf H04 umfasst ein anderes Profil und das Modelljahr 2026. Bei angenommener Zahlung eines Zuschusses von Juli bis Dezember steigt dessen Modellrest im Jahr um 199,98 €. Der Staatssaldo sinkt um 139,98 €. Mit Zusatzabgabe oder Kürzung des Bücherkaufs bleibt der Staatssaldo gegenüber der Basis jeweils gleich. Die 139,98 € tragen alternativ Fondsmitglied oder Buchhandel als Zusatzbelastung bzw. entfallenen Umsatz. Alle vier Jahresdifferenzen je Variante stimmen mit den Handwerten überein. Kein Posten fließt in die B1-Rechnung.
4. **Stichprobenunsicherheit.** Es gibt keine Zufallsstichprobe. Standardfehler, Konfidenzintervalle und Szenariowahrscheinlichkeiten bleiben offen. Die Anzahl der Kombinationen hat keine statistische Bedeutung. Struktur- und Prognoseprüfungen benötigen eigene reservierte Daten.

## Sperrprotokoll

14 absichtlich ungültige Eingaben sollten und mussten scheitern. Sieben verändern Informationsschluss, Monat, Woche, Ausgangsgruppe, Brutto-/Nettobezug, Preisindex oder den gemeinsamen Schock. Weitere Fälle betreffen widersprüchliche Basisregeln, einen simulierten ungeklärten Dissens, einen doppelten Transfer und einen fehlenden Gegenposten. Der doppelte Transfer wäre in der Summe sogar ausgeglichen.

Die drei übrigen Fälle prüfen die Erstverfügbarkeit gegen den P03-Katalog. Ein vorgetäuschtes Datum 21.02.2025 für SOEP v40 scheitert am Katalogeintrag 27.06.2025. Das korrekte Datum liegt nach dem Informationsschluss 22.02.2025. Auch eine ungeklärte Erstverfügbarkeit der Verdiensterhebung scheitert. Der Wohngeldbeleg vom 30.09.2024 passiert die Datumsprüfung. Es werden nur Metadaten gelesen. Bei C2 werden alle 21 Programmfelder für Regelanwendung, historische Eingabe und Saldovergleich geprüft. Alle 63 erwarteten Sperren wurden ausgelöst.

## Prüfpaket und Gegenprüfung

Ab Projektstamm mit Python ab 3.9 und der Standardbibliothek. Die ZIP-Datei muss neu sein. Die Tests brauchen weder GETTSIM noch Netz oder Forschungsdaten.

```sh
python3 -B pilot/c4/pruefen.py
python3 -B pilot/c4/pruefen.py --json
python3 -B -m unittest discover -s pilot -p 'test_c4*.py'
python3 -B pilot/c4/pruefen.py --paket /tmp/dd-c4.zip
```

Das Paket enthält die benötigten Projektdateien und `protokoll.json` mit Soll und Ist je Fall, Prüfsummen, Sperrgründen und fehlenden Größen. In einen leeren Ordner entpacken und dort ausführen.

```sh
python3 -B pilot/c4/pruefen.py --vergleich protokoll.json
python3 -B -m unittest discover -s pilot -p 'test_c4*.py'
```

Für die unabhängige Prüfung zuerst den Referenzfall und mindestens je einen Vorzeichenwechsel aus den Eingaben selbst berechnen. Vergleichswerte mit Datum separat festhalten, dann das Protokoll öffnen. Insbesondere Gruppenbezug, Zahlungsseiten, Annahme und gemeinsame Störung prüfen. Abweichungen je Kennzahl, Einheit und Szenario dokumentieren und den Vergleich bei jeder Abweichung sperren. Die Prüfsummen dienen der Reproduktion. Die externe fachliche Prüfung steht aus.
