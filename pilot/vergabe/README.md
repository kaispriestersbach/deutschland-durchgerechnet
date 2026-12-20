# Wer wartet auf die längere Betreuung?

[Ansicht herunterladen](vergabe.html) und lokal im Browser öffnen. Die Interaktion benötigt JavaScript. Alle Daten sind in der Datei enthalten. Die [Regeln und Wartezeiten](../g7/README.md) und die [Grenzen eines Vergleichs mit anderen Modellen](../kopplung.md) sind getrennt dokumentiert.

1. Im Juli 2026 bei Losfolge 37 vergleichen, welche der 20 Familien warten. Anmeldungen 1 bis 10 können das Fenster unmittelbar nutzen. Die anderen zehn brauchen einen Diensttausch. Die sichtbare Nummer ist die technische Kinderkennung aus G7 plus eins. Die Reihenfolge wurde bewusst so gewählt und ist keine Beobachtung.
2. Die Zahl der verfügbaren Dienstwechsel von zehn auf drei setzen. Ändert sich die Identität der Wartenden bei gleicher Losfolge? Der Vergleich der beiden rechten Spalten zeigt, was eine Reservierung vor oder nach dem Angebot ändert.
3. Ohne Tausch bleiben im Juli zwei Zeitfenster frei. Die zehn vergebenen Angebote sparen je fünf Stunden Betreuungslücke pro Woche, im Nachbarort fallen 20 Stunden zusätzlich an. Netto sinkt die Lücke um 30 Stunden.
4. Zum April zurückgehen. Dann sind acht Fenster verfügbar, im Nachbarort entfällt keines. Deshalb kann die Bilanz über beide Orte vor der Ausweitung sogar günstiger ausfallen.

Der [Generator](bauen.py) berechnet für vier Kapazitäten und 100 Startwerte jeweils drei Regeln mit G7 und prüft die Belegung sowie die Zeitbilanz an allen 13 Monatsständen. Die Datei enthält ausschließlich die 20 künstlichen Zugangsmonate je Fall. Der [Browsertest](browser.cjs) prüft beide Kapazitätsphasen offline, die Zahlen der drei Spalten, Tastaturfokus, vier Breiten, axe und den PDF-Ausdruck. Ein moderierter Nutzertest fehlt.

```sh
python3 -B pilot/vergabe/bauen.py
(cd pilot/c3 && npm ci --ignore-scripts && mkdir -p build)
node pilot/vergabe/browser.cjs
```

Der Browserlauf verwendet die Paketversionen aus [C3](../c3/README.md) und lokal installiertes Chrome.
