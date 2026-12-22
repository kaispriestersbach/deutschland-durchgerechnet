# Was im Mittel über alle Lose passiert

[Modell und Datenbedarf](README.md) · [Berechnung](losverteilung.py) · [Gegenprobe](../test_losverteilung.py)

Für drei betriebliche Tauschrechte ergeben sich im künstlichen Verbund folgende Erwartungswerte. Die Wartezeit endet in der Rechnung spätestens bei T+12. Ein dann noch offener Antrag bleibt offen.

| Regel | Alle, Monate | Direkt, Monate | Spätdienst, Monate | Chance auf Platz bis T+12 je Spätdienstkind |
|---|---:|---:|---:|---|
| Feste Eingangsfolge | 5,60 | 0,80 | 10,40 | Erste zwei 100 %, übrige acht 0 % |
| Los mit vorab zugewiesenen Rechten | 5,60 | 2,15 | 9,05 | Erste drei je 12/13, übrige sieben 0 % |
| Los mit Vergabe bei konkreter Nachfrage | 5,60 | 2,76 | 8,44 | Alle zehn je 29,9964 % |

Bei gleicher Gesamtwartezeit gewinnt die Spätdienstgruppe durch den Wechsel der Rechtevergabe im Mittel rund 0,61 Monate. Die andere Gruppe wartet entsprechend länger. Das setzt dieselbe einmalige, gleichverteilte Reihenfolge, passende Zeitfenster und dauerhaft verfügbare Tauschrechte voraus. Der künstliche Eingangszeitpunkt begünstigt die direkt verfügbaren Familien. Nichts davon legt die tatsächlichen Verhältnisse in einem Vergabegebiet fest.

**Rechnung.** Bei festen Rechten kommen zehn direkt verfügbare und drei vorab berechtigte Kinder infrage. Die ersten acht und anschließend vier weiteren Plätze entsprechen zwei Ziehungen ohne Zurücklegen. Bei Vergabe auf Anfrage gehen alle 20 in die Ziehung. Sobald drei Spätdienstkinder erreicht sind, werden weitere übersprungen. Zusätzliche Plätze fallen dann an direkt verfügbare Kinder. Die Zahl der Spätdienstplätze ist daher zu beiden Zeitpunkten die Zahl in der ungefilterten Teilfolge, begrenzt auf drei. Die gemeinsame Verteilung wird mit Brüchen berechnet. Für die Wartefläche zählen vier Monate bis zur Erweiterung und acht weitere bis zum Beobachtungsende. In beiden Losregeln entscheidet dieselbe Reihenfolge über beide Zeitpunkte.

```sh
python3 -B -m pilot.g7.losverteilung
python3 -B -m unittest pilot.test_losverteilung
```

Der Test zählt für drei Rechte alle 184.756 bzw. 286 möglichen Anordnungen der Gruppen direkt aus. Die Rechnung umfasst null bis zehn Rechte. Für die externe Prüfung Vergabeverbünde und Testperioden unabhängig auswählen, Eintritt und Rückzug getrennt erfassen, Abweichungen je Gruppe und Horizont vergleichen und die Mindestverbesserung vor Einsicht begründen. Die Losverteilung beschreibt nur die Streuung durch die angenommene Vergabe. Sie liefert keine empirischen Toleranzgrenzen und kein Übernahmevotum.
