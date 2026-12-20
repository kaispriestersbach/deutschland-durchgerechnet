# Wer hat eine Stunde mehr?

[Zeitvergleich herunterladen](zeit.html) und lokal im Browser öffnen. Auf die Frage nach der Betreuung antworten und bei Bedarf die vollständigen Uhrzeiten aufklappen. Mit den Pfeiltasten wechselt die Auswahl. Der Ausdruck zeigt die gewählte Variante mit beiden Zeitplänen und den Forschungsgrenzen. Ohne JavaScript erscheinen alle Varianten. Es gibt keine Datenübertragung beim Wechsel.

Die [Zeitprobe G3](../g3/README.md) zählt 1.440 Minuten je Person vom 6. Juli 2026 um 4 Uhr bis zum Folgetag um 4 Uhr. Senkrechte Schnitte bei Mitternacht grenzen die Kalendertage ab. 60 und 45 Minuten der Kinder überlappen sich. Die betreuende Person braucht in diesem Beispiel dafür eine Stunde. Die halbe Stunde paralleler Sorge am späten Nachmittag gehört bereits zum Tagesbudget. Wer die Kinder von 14 bis 15 Uhr betreut, beeinflusst diese halbe Stunde nicht.

Für die zwei Personen zusammen beträgt die eindeutige Sorgezeit einschließlich paralleler Hilfe im Tagebuch 270, 270 oder 210 Minuten. Personalzeit der Kita ist kein Teil dieser Summe und bleibt zu erheben. Aus keiner dieser Zahlen lässt sich ablesen, wie gerecht die Aufteilung empfunden wird.

## Nachrechnen

```sh
python3 pilot/zeit/bauen.py
python3 -m unittest discover -s pilot -p test_zeit.py
(cd pilot/c3 && npm ci --ignore-scripts && mkdir -p build)
node pilot/zeit/browser.cjs
```

Der [Browserlauf](browser.cjs) verwendet die festgeschriebenen Paketversionen aus [C3](../c3/README.md) und lokal installiertes Chrome. Er prüft drei Auswahlen, vier Breiten, Tastaturwechsel, automatisierte axe-Regeln und den Offlinebetrieb. In `pilot/c3/build` entstehen die Ausdrucke und zwei Bildschirmproben. Menschliche Nutzungs- und Barrierefreiheitstests stehen aus.

[Zeitverwendung 2022](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Zeitverwendung/Tabellen/erwerbsarbeit-unbezahlte-arbeit-geschlecht-zve.html?nn=210184) beschreibt unbezahlte Arbeit in Deutschland. (1.758 − 1.226) / 7 ergibt 76 Minuten pro Tag. Die Gruppenmittel sind keine Vorgabe für einzelne Tagespläne. Für die [Studie zum Kitazugang](../f3/README.md) bleiben die Übertragungsgrenzen aus F3 und G3 bestehen.
