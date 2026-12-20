# Darf man Monatslohn, Stundenlohn und Arbeitszeit zusammen einsetzen?

[Historischer Fall 2022](f6/README.md) · [Nachrechnung](logwerte.py) · [Prüfungen](test_logwerte.py)

Der Monatsverdienst eines Jobs wäre bei einem einheitlichen Satz für alle bezahlten Stunden das Produkt aus Stundensatz und bezahlter Zeit. Bei positiven Werten wird daraus nach Logarithmieren eine Summe. Für lineare Regressionen müsste dieselbe Beziehung zwischen den Koeffizienten gelten, **wenn** diese Gleichheit für alle beobachteten Werte gilt und Stichprobe, Transformation, Modellmatrix und Gewichte übereinstimmen. Der Schätzer wendet dann dieselbe lineare Abbildung auf drei Zielgrößen an.

Diese Annahmen gelten nicht automatisch. Eine präzise Rechenfrage kann verhindern, dass drei getrennt berichtete Schätzwerte gleichzeitig als feste Vorgaben für eine Lohnrechnung verwendet werden. Dazu ziehen wir vom logarithmischen Monatslohnkoeffizienten den für den Stundenlohn und den für die Stunden ab.

| Gegenprobe | Monatslohn | Stundenlohn | Zeit | Rest | Maximale Abweichung durch Rundung |
|---|---:|---:|---:|---:|---:|
| Q35 · Juli | 0,0120 | 0,0432 | −0,0313 | 0,0001 | 0,0003 |
| Q35 · Oktober | 0,0454 | 0,0565 | −0,0111 | 0 | 0,0003 |
| Q36 · je Anteilseinheit | 0,132 | 0,228 | −0,087 | −0,009 | 0,0015 |

- Die ersten beiden Zeilen beruhen auf den Differenzen in [Bossler, Chittka und Schank, Tabelle B1](https://docs.iza.org/dp17575.pdf#page=39) aus F6. Bei jeder Differenz gehen zwei Tabellenzeilen ein. Sechs gedruckte Koeffizienten mit je vier Nachkommastellen erlauben zusammen bis zu 6 × 0,00005 Rundungsabweichung. Beide Reste sind damit vereinbar. Das bestätigt keine Kausalwirkung.
- Bei [Q36, Tabelle 10](https://ying-liang.com/pdf/Paper_MW_minijobs.pdf#page=16) stehen drei Koeffizienten mit je drei Nachkommastellen. Die Spalte zur Zeit misst **Vertragsstunden**. Der Rest kann nicht allein aus dieser Druckrundung stammen. Ein Grund für die fehlende Gleichheit könnte eine abweichende Abgrenzung der Stunden sein. Dafür wären Variablenbildung und Auswertungscode zu prüfen. Aus dem Rest lässt sich weder ein Fehler der Studie noch die Zahl der Überstunden ableiten.

Die Zeilen haben unterschiedliche Bezugsgrößen. Eine Rangfolge der Koeffizienten ergibt keinen Sinn. Die Restrechnung ist kein statistischer Test. Keine der Zahlen wird als Modellparameter übernommen. Der Aufruf `python3 pilot/logwerte.py` liest die getrennten Literaturwerte aus F6 und berechnet die Tabelle erneut.
