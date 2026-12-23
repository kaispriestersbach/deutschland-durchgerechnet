# Was hängt von der Gegenfinanzierung ab?

**#82 · 23. Dezember 2026** · [Annahmen und Reproduktion](Gegenfinanzierung-Methode.md) · [Alle Gruppen](ergebnisse/gegenfinanzierung.csv) · [Stabilität über alle Laufzeiten](ergebnisse/finanzstabilitaet.csv) · [Kassenkonten](ergebnisse/gegenkonten.csv)

[Folgerechnung mit den acht zusätzlichen Maßnahmen aus #80](Restfinanzierung.md)

**Die Finanzierung kann umkehren, wer innerhalb eines Jahrgangs besser abschneidet.** Im [Laufzeitvergleich](Laufzeiten.md) blieb die Reihenfolge zwischen oberem Vermögenszehntel und unterem Fünftel bei 309 von 329 Vergleichen gleich. Wenn zusätzlich die Finanzierung variiert, bleiben **138 von 329** stabil. In diesen 138 Fällen schneidet das untere Fünftel besser ab. Das kann auch bedeuten, dass es weniger verliert.

Wir betrachten zunächst die 47 Jahrgänge 1959 bis 2005, die im Ausgangsjahr 2025 zwischen 20 und 66 Jahre alt waren. Wir vergleichen die Wirkung relativ zur Referenz. „Oben“ und „unten“ bezeichnen Vermögensränge innerhalb desselben Jahrgangs. Die Ergebnisse sind Gruppenmittel aus synthetischen Haushalten. Die gewählten Umlagen und Kreditquoten sind gemeinsame Rechenannahmen.

## Was ändert allein die Finanzierung?

Pro Programm gibt es 47 Jahrgänge × 4 Laufzeiten = 188 Vergleiche. **Innerhalb jedes Vergleichs bleibt die Laufzeit gleich.** Wir ändern nur die Finanzierung. Für Steuern und Transfers (#81) gibt es vier Wege, für Rente und Pflege (#82) ebenfalls vier. Die ersten drei Spalten teilen die 188 Vergleiche nach dem Ergebnis über alle 16 Kombinationen auf. Die letzten beiden zeigen, wann schon eine Änderung eines einzigen Blocks gegenüber dem bisherigen Hauptlauf genügt. Sie können sich überschneiden.

| Programm | Unten besser | Oben besser | Reihenfolge wechselt | Wechsel nur #81 variiert | Wechsel nur #82 variiert |
|---|---:|---:|---:|---:|---:|
| AfD | 0 | 2 | 186 | 184 | 4 |
| BSW | 29 | 0 | 159 | 63 | 0 |
| CDU/CSU | 0 | 0 | 188 | 188 | 0 |
| FDP | 0 | 0 | 188 | 188 | 7 |
| Grüne | 188 | 0 | 0 | 0 | 0 |
| Die Linke | 188 | 0 | 0 | 0 | 0 |
| SPD | 183 | 5 | 0 | 0 | 0 |

In **721 von 1.316** Vergleichen wechselt die Reihenfolge. In 708 davon gibt es auf beiden Seiten des Wechsels einen Abstand von jeweils mehr als 1.000 Euro. Die Zusatzschwelle ist frei gewählt. Die Abhängigkeit lässt sich genauer zuordnen.

- In 612 Fällen reicht es, den Ausgleich der Steuer- und Transferlücke zu ändern. Eine isolierte Änderung der Renten- und Pflegefinanzierung reicht dort nicht.
- In 11 Fällen kann jeder der beiden Blöcke für sich das Ergebnis drehen. Es gibt keinen Fall, in dem das allein mit der Renten- und Pflegefinanzierung gelingt.
- In 98 Fällen müssen beide Blöcke vom Hauptlauf abweichen. Davon entfallen 96 auf das BSW und zwei auf die AfD.

**Über alle Laufzeiten zusammen** liegt das untere Fünftel bei Grünen und Linken in allen 47 Jahrgängen vorn. Bei der SPD gilt das für 44 Jahrgänge. In den Jahrgängen 1959 bis 1961 ändert die Laufzeit die Reihenfolge, die Finanzierung allein tut es nicht. Bei den übrigen vier Programmen wechselt die Reihenfolge in jedem der 47 Jahrgänge mindestens einmal unter den 64 Varianten.

### Welche Annahme macht den Unterschied?

Beim **BSW** hat die Verteilung pro Kopf großen Einfluss. Ohne diese Variante bleibt der Vorteil des unteren Fünftels in 45 von 47 Jahrgängen über alle Laufzeiten und übrigen Finanzierungen erhalten. Bei **AfD und FDP** wechselt die Reihenfolge auch ohne Kopfvariante in allen 47 Jahrgängen, bei **CDU/CSU** in 45. Der Freibetrag allein dreht gegenüber dem Hauptlauf die Reihenfolge bei der AfD in 178 von 188 Vergleichen, bei der Union in 155 und bei der FDP in 163.

Der Grund liegt im Umfang der zu deckenden Lücke und darin, wer sie trägt. Für 2026 ergibt der Steuer- und Transferblock im Modell bei AfD, BSW, Union und FDP einen zusätzlichen Bedarf von rund 116, 164, 89 und 144 Milliarden Euro. Bei Grünen, Linken und SPD liegt der Betrag zwischen rund −2 und +3 Milliarden Euro. Eine andere Umlegung desselben großen Fehlbetrags hat mehr Einfluss auf den Lebenssaldo. Im Renten- und Pflegeblock können zugleich hohe zusätzliche Kosten entstehen.

## Beispiel für den Jahrgang 1990 bei vier Jahren Laufzeit

Jede Zahl ist der Unterschied **Saldo oben minus Saldo unten** in abgezinsten Euro je Person. Ein Plus spricht für das obere Zehntel, ein Minus für das untere Fünftel. Ausgangspunkt ist die Nettoumlage für #81 und der Mix aus Netto, Lohn und Kredit für #82. Jede weitere Spalte ändert nur den angegebenen Finanzierungsweg.

| Programm | Hauptlauf | #81 Kopf | #81 Freibetrag | #81 halber Kredit | #82 Netto | #82 Lohn | #82 Kredit |
|---|---:|---:|---:|---:|---:|---:|---:|
| AfD | 7.101 | 18.296 | -3.527 | 12.152 | 6.136 | 7.276 | 7.565 |
| BSW | -16.144 | -409 | -31.082 | -9.047 | -23.523 | -14.709 | -12.480 |
| CDU/CSU | 2.793 | 11.282 | -5.265 | 6.623 | 2.747 | 2.804 | 2.813 |
| FDP | 3.703 | 17.432 | -9.330 | 9.897 | 2.511 | 3.934 | 4.294 |
| Grüne | -6.821 | -6.965 | -6.684 | -6.886 | -7.106 | -6.765 | -6.688 |
| Die Linke | -91.693 | -91.972 | -91.429 | -91.818 | -100.377 | -90.215 | -87.666 |
| SPD | -11.419 | -11.163 | -11.662 | -11.303 | -11.503 | -11.396 | -11.385 |

Bei der FDP verliert das untere Fünftel im Hauptlauf 1.896 Euro, während das obere Zehntel 1.807 Euro gewinnt. Mit dem angenommenen Freibetrag von 15.000 Euro auf das Referenznetto gewinnt das untere Fünftel 261 Euro und das obere Zehntel verliert 9.068 Euro. Der höhere Anteil der oberen Gruppen an der Umlage verändert hier beide Vorzeichen.

Beim BSW lässt sich das Zusammenspiel beider Blöcke sehen. Der Kopfbeitrag allein verkleinert den Abstand auf −409 Euro. Kombiniert mit der Lohnfinanzierung bei Rente und Pflege dreht er sich auf +1.039 Euro, kombiniert mit der Kreditfinanzierung auf +3.221 Euro. Keine der isolierten Änderungen in der Tabelle zeigt diese Umkehr.

### Wer gewinnt oder verliert gegenüber der Referenz?

Kleinster und größter Lebenssaldo desselben Jahrgangs bei vier Jahren Laufzeit, über alle 16 Finanzierungen. Die Extremwerte verschiedener Gruppen können aus unterschiedlichen Varianten stammen. Sie dürfen deshalb nicht zur Berechnung des Abstands voneinander abgezogen werden.

| Programm | Unten Minimum | Unten Maximum | Oben Minimum | Oben Maximum |
|---|---:|---:|---:|---:|
| AfD | -4.019 | 139 | -4.904 | 15.254 |
| BSW | -5.083 | 4.028 | -38.492 | 2.137 |
| CDU/CSU | -2.944 | -151 | -5.519 | 8.388 |
| FDP | -4.517 | 596 | -10.615 | 14.147 |
| Grüne | 178 | 388 | -7.025 | -6.209 |
| Die Linke | 10.110 | 14.827 | -90.428 | -72.635 |
| SPD | 573 | 718 | -11.092 | -10.493 |

## Wie oft kippt der eigene Saldo in den sechs Vermögensgruppen?

Jede Zeile enthält 47 Jahrgänge × 6 Gruppen × 4 Laufzeiten = 1.128 Vergleiche. Die ersten drei Spalten beziehen sich auf alle Finanzierungen bei jeweils gleicher Laufzeit. Die letzte Spalte zählt Wechsel, bei denen sowohl Gewinne als auch Verluste von mehr als 1.000 Euro vorkommen.

| Programm | Immer Gewinn | Immer Verlust | Wechsel | Davon beidseits über 1.000 € |
|---|---:|---:|---:|---:|
| AfD | 57 | 156 | 915 | 559 |
| BSW | 5 | 53 | 1.070 | 1.041 |
| CDU/CSU | 0 | 261 | 867 | 632 |
| FDP | 0 | 82 | 1.046 | 891 |
| Grüne | 526 | 481 | 121 | 10 |
| Die Linke | 417 | 459 | 252 | 226 |
| SPD | 777 | 328 | 23 | 0 |

In 4.294 von 7.896 Fällen kippt der Saldo, davon in 3.359 Fällen mit mehr als 1.000 Euro auf beiden Seiten. Die Renten- und Pflegefinanzierung allein verändert das Vorzeichen in 1.389 Fällen. Sie kann also für den einzelnen Gruppensaldo sehr wichtig sein, auch wenn sie die Reihenfolge zwischen oben und unten selten umkehrt. Bei der Linken genügen Änderungen in diesem Block in 244 der 252 Wechselfälle.

**Alle 186 Jahrgänge von 1925 bis 2110.** Bei fester Laufzeit bleiben von 31.248 Fällen 5.463 durchgehend im Plus und 12.607 im Minus. 13.175 wechseln das Vorzeichen, drei liegen an der Nullgrenze. Werden auch die Laufzeiten variiert, behalten 2.795 von 7.812 Kombinationen aus Partei, Jahrgang und Vermögensgruppe die Richtung. Der bisherige Laufzeitvergleich mit fester Finanzierung ergab 5.406. Jede Kombination wird einmal gezählt. Diese Zahlen sind keine Bevölkerungsanteile.

## Wer zahlt später für die Kredite?

Gewichteter Jahrgangssaldo in Euro bei vier Jahren Laufzeit. „Halb“ verschiebt die Hälfte der Steuer- und Transferlücke einschließlich Zinsen auf das Schuldenkonto. „Beide“ finanziert zusätzlich den gesamten positiven Restbedarf für Rente und Pflege auf Kredit. Alle Wege berücksichtigen Tilgung und Zinsen. Die Werte sind jeweils auf 2025 oder das spätere Geburtsjahr abgezinst.

| Programm | 1990 Hauptlauf | 1990 Halb | 1990 Beide | 2060 Hauptlauf | 2060 Halb | 2060 Beide |
|---|---:|---:|---:|---:|---:|---:|
| AfD | 683 | 3.815 | 4.215 | -177 | -2.673 | -3.082 |
| BSW | -818 | 3.586 | 6.739 | -2.270 | -5.780 | -9.098 |
| CDU/CSU | -253 | 2.122 | 2.140 | 55 | -1.836 | -1.871 |
| FDP | 92 | 3.932 | 4.442 | -397 | -3.457 | -3.998 |
| Grüne | -808 | -848 | -733 | -149 | -117 | -263 |
| Die Linke | -5.929 | -6.006 | -2.526 | -2.670 | -2.618 | -6.339 |
| SPD | -602 | -530 | -499 | -72 | -128 | -202 |

Bei allen sieben Programmen fällt der Saldo für den Jahrgang 1990 in der kombinierten Kreditvariante günstiger aus als im Hauptlauf. Für den Jahrgang 2060 ist er jeweils ungünstiger. Dieses Ergebnis hängt auch vom gemeinsamen Tilgungszeitraum 2071 bis 2100 ab. Der Jahrgang 1990 ist zu Beginn der Tilgung bereits 81 Jahre alt. Der Jahrgang 2060 erreicht während der Tilgungsphase das Erwerbsalter.

**Grenzen.** Das Modell vergleicht Programmausschnitte. Der Freibetrag ist eine gesetzte Modellgröße. Die Lohnvariante belastet auch private Arbeitgeber, ohne eine spätere Überwälzung auf Löhne oder Preise anzusetzen. Die Kreditvariante unterstellt unabhängig vom Schuldenstand 1 % Realzins. Andere Zinsen, Tilgungszeiten, Verhaltensänderungen oder Ausgabenkürzungen sind hier nicht geprüft. Für individuelle Prognosen und eine empirische Bewertung fehlen verbundene Lebensverlaufsdaten.
