# AI Peer Review · Deutschland durchgerechnet 0.3

**22. Dezember 2026 · KI-Gutachten von OpenAI Codex** · [Original als PDF](Peer-Review-0.3.pdf) · [Gegenproben und Prüfstand](README.md)

Geprüft wurden [Commit `eba9d13`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/eba9d131a3dfe8b2838317f65135d3024a41da47) und ein separater lokaler Entwurf des Lohnmodells M.1. Die Seitenzahlen beziehen sich auf das PDF. Die [unabhängige Fachprüfung](../../p11/README.md) bleibt offen.

## 01 · Deutschland durchgerechnet

Was lässt sich aus sieben Wahlprogrammen über den Alltag von Haushalten, die Lage von Betrieben und die öffentlichen Finanzen ableiten?

> **Empfehlung · Grundlegende Überarbeitung (Major Revision).** Die Rechenwege eignen sich für eine Veröffentlichung als dokumentierte Methodenstudie mit künstlichen Fällen. Für Aussagen über Gewinner und Verlierer in Deutschland fehlen belastbare Vergleichsdaten und eine unabhängige Prüfung der Regeln.

### Was das Projekt leistet

Das Projekt zeigt überzeugend, wo eine politische Zusage auf praktische Grenzen stößt. Es trennt bei der Kinderbetreuung benötigte, angebotene und tatsächlich verfügbare Zeit. Es ordnet Zahlungen einem Gegenkonto zu und hält ungelöste Programmpunkte sichtbar. Diese Verknüpfungen sind der wissenschaftlich interessanteste Beitrag.

Das Konzept beschränkt die bisherigen Aussagen zu Recht auf Fallbeispiele. In der nächsten Fassung sollte direkt neben jedem Ergebnis stehen, welche Annahme sein Vorzeichen oder seine Größenordnung bestimmt. Drei Gegenproben zeigen, warum das wichtig ist.

| Prüffrage | Befund an künstlichen Fällen | Seite |
| --- | --- | ---: |
| Wer zahlt die Reform? | **11 von 84** Vergleichen wechseln das Vorzeichen, wenn sich die Verteilung derselben Zusatzsteuer ändert. | 3 |
| Wie lange wirkt ein höherer Mindestlohn? | **25,75 € oder 12,88 €** mehr Monatsbrutto im Hauptjob. Beide Verläufe ergeben dieselben kurzfristigen Modellwerte. | 4–5 |
| Wer gewinnt Betreuungszeit? | Bei **sechs fehlenden Tagesnachweisen** ist eine Entlastung vor Ort sicher, für beide Orte zusammen bleibt die Richtung offen. | 6 |

### Was zuerst zu ändern ist

Vor dem nächsten Modellvergleich sollten zwei Fehlerquellen im Code geschlossen werden. Liest die Software eine Folge von Jobdaten nur einmal, kann sie irrtümlich null Euro verbuchen. Außerdem akzeptiert die Haushaltsrechnung eine unpassende Vergleichsbasis. Für die geprüften Tabellen fand ich keinen Beleg, dass diese Fehler aufgetreten sind. Die Nachweise stehen auf Seite 7.

**Prüfstatus.** Dieses Gutachten ist eine KI-gestützte fachliche und technische Prüfung. Es ersetzt weder das externe Fachvotum in P11 noch die Entscheidung der Forschungsleitung. Gegenstand sind die lokale Arbeitsfassung 0.3 und die gesondert bezeichnete Weiterentwicklung des Lohnmodells.

**Fundstellen**

- Projektziel und Reichweite · [`konzept/Konzept-0.3.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/konzept/Konzept-0.3.md?plain=1#L32-L53), Z. 32–53 und 223–239. [`Entwicklungsplan-0.3.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/konzept/Entwicklungsplan-0.3.md?plain=1#L5-L18), Z. 5–18, 105–115.
- Votum und Zuständigkeit · [`forschung/p11/README.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/p11/README.md?plain=1#L5-L16), Z. 5–16. Prüfstand und Wiederholung auf S. 8–9.

---

## 02 · Welche Regeln sind vergleichbar?

Die erste Lesung erfasst 13.882 Textteile. Ob eine Forderung richtig in eine Rechenregel übersetzt wurde, ist eine zweite, eigenständige Frage.

### 1 · Fehlende Regeln können den Vergleich verschieben

Das konsolidierte Register R0 enthält 10.309 Positionen. 379 sind über die gemeinsame Ausgangsfrage hinaus ausdrücklich mit Auslegungsfragen verknüpft. Bei 9.930 ist die Priorität vorläufig nach Art und Wert gesetzt. Die KI-Lesungen haben 5.415 Unterschiede bearbeitet. Auch nach diesem Abgleich können beide Lesungen dieselbe Regel übersehen haben.

R2 wählt 68 Stellen aus. Davon gehen 36 in die laufende Teilrechnung ein, 16 in Erbfälle, vier in Zugangsproben und fünf in Fortführungen. Sieben bleiben offen. Ein Paket mit wenigen bezifferten Änderungen kann so geringe Effekte zeigen, obwohl eine offene Zusage für denselben Haushalt erheblich wäre.

### Drei Stichproben aus den Wahlprogrammen

| Fundstelle im PDF | Belegter Eckwert | Was das Modell ergänzt |
| --- | --- | --- |
| FDP · S. 14 | Grundfreibetrag schrittweise um mindestens 1.000 € erhöhen. Spitzensteuersatz ab 96.600 €. | R2 setzt sofort 1.000 € an und streckt eine Tarifzone. Zeitpunkt und Verlauf beeinflussen das Ergebnis. |
| Die Linke · S. 11 | 16.800 € steuerfrei und 53 % ab 85.000 € Jahreseinkommen. | Die Eckwerte lassen den Verlauf dazwischen offen. R2 vergleicht zwei Tarifverläufe. |
| Grüne · S. 83 | Das Kindergeld soll zur Hälfte auf den Unterhaltsvorschuss angerechnet werden. | Wie viel davon übrig bleibt, hängt im Fall H1 auch von der Grundzahlung und vom Antrag ab. |

Die drei geprüften Eckwerte sind nachvollziehbar erfasst. Die Stichprobe erlaubt keine Fehlerquote für das Register.

### Prüfung vor dem historischen Vergleich

Der Informationsschluss ist der 22. Februar 2025. Alle sieben archivierten PDFs stimmen mit ihren Prüfsummen überein. Für jede Fassung ist die erste öffentliche Verfügbarkeit noch offen. Das Abrufdatum 20. Dezember 2026 belegt den gesicherten Stand, lässt aber den früheren Zugang ungeklärt.

> **Empfehlung.** Je Partei dieselben Themen, Zielgruppen und Stichtage nebeneinanderstellen. Eine gemeinsame Teilrechnung und die jeweiligen Ergänzungen getrennt zeigen. Bei jeder fehlenden Regel angeben, welche Aussage sie ändern könnte.

**Fundstellen**

- Belege · [FDP, PDF S. 14](https://www.fdp.de/sites/default/files/2024-12/fdp-wahlprogramm_2025.pdf#page=14)   ·   [Die Linke, PDF S. 11](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=11)   ·   [Bündnis 90/Die Grünen, PDF S. 83](https://cms.gruene.de/uploads/assets/Gruenes-Bundestagswahlprogramm-2025.pdf#page=83). Tarifprüfung siehe S. 3.
- Projekt · [`forschung/programmauftrag/r0/konsens/README.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r0/konsens/README.md?plain=1#L9-L15), Z. 9–15, 36, 54. [`r0/p1/fassungen.csv`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r0/p1/fassungen.csv#L2-L8), Z. 2–8.
- Rechenstand · [`forschung/programmauftrag/r2/Methode.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r2/Methode.md?plain=1#L5-L9), Z. 5–9 und 20–31. [`r2/ergebnisse/quellen.csv`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r2/ergebnisse/quellen.csv).

---

## 03 · Wer trägt die Zusatzsteuer?

Eine ausgeglichene Rechnung lässt offen, wer die Kosten trägt. Ein Haushalt mit hohem Gehalt gewinnt in einer Variante 54 € und verliert in der anderen rund 1.804 €.

### 2 · Derselbe Finanzbedarf, andere Belastung

Ich habe für 2026 alle sieben Teilpakete mit denselben zwölf Haushalten gerechnet. Die Variante „Steuer“ verteilt den positiven Finanzbedarf anteilig auf Löhne und Ausschüttungen einschließlich der modellierten Zinsen. Alle 84 Ergebnisse stimmen auf den Cent mit der gespeicherten Tabelle überein.

In der Gegenprobe tragen nur Löhne die Zusatzsteuer. Der Deckel von 10 % der jeweiligen Basis bleibt bestehen. Beide Varianten decken pro Paket genau denselben Betrag. Die direkten Maßnahmen bleiben unverändert. Gezeigt ist die jährliche Änderung des Restbetrags nach dem Warenkorb gegenüber der passenden Referenz.

| Auswahl 2026 | Vor Finanzierung | Mit Kapitalerträgen | Nur Löhne |
| --- | ---: | ---: | ---: |
| Union · H8 | +3.170,04 € | +53,57 € | **−1.804,47 €** |
| FDP · H5 | +752,60 € | +166,17 € | **−183,46 €** |
| FDP · H11 | +5.650,13 € | −2.995,39 € | **+3.545,05 €** |
| AfD · H2 | +1.455,60 € | +231,06 € | **−499,01 €** |

H8 hat ein hohes Gehalt, H5 bezieht Rente und arbeitet, H11 erzielt hohe Kapitalerträge, H2 ist ein Ehepaar mit Kind und einem Lohn. Die Gegenprobe ist eine eigene Finanzierungsannahme ohne politische Zuordnung.

**Elf Vorzeichenwechsel** entfallen auf die Teilpakete AfD (7), FDP (2) und Union (2). In vier Paketen ist überhaupt ein positiver Betrag zu decken. Die übrigen drei benötigen in dieser Probe keine Zusatzsteuer. Aus den 84 Kombinationen lässt sich kein Bevölkerungsanteil ableiten. Ich empfehle, im Rechner zunächst beide Ergebnisse nebeneinander zu zeigen und Fälle mit Vorzeichenwechsel zu markieren.

### Zwei weitere Grenzen der Eurobeträge

**Tarifverlauf.** Für H8 ergeben die zwei FDP-Rechenwege bereits vor Finanzierung +5.909,04 € und +3.590,04 €. Die zweite Variante lässt die Streckung bis 96.600 € weg. Der Abstand von 2.319 € zeigt den Beitrag dieser Entscheidung. Die zweite Variante lässt einen Programmeckwert aus. Sie lässt sich deshalb nur als Gegenprobe verwenden.

**Zahlbarkeit.** Für H4 verbucht das Linke-Szenario 4,72 Mio. € Vermögensteuer bei rund 4,57 Mio. € ungedecktem Liquiditätsbedarf. Vor einer Aussage zum verfügbaren Etat müssen Fälligkeit, Verkauf, Stundung und Zahlungsausfall getrennt modelliert werden. Die Sollbuchung bleibt als Rechentest nützlich.

**Fundstellen**

- Projekt · [`forschung/programmauftrag/r1/modell.py`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r1/modell.py#L263-L295), Z. 263–295. [`r2/modell.py`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r2/modell.py#L106-L114), Z. 106–114 und 161–185. [`r2/Methode.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r2/Methode.md?plain=1#L45-L50), Z. 45–50.
- Daten · [`r2/ergebnisse/haushalte.csv`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r2/ergebnisse/haushalte.csv#L153), Z. 153 und 245. [`varianten.csv`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r2/ergebnisse/varianten.csv#L57), Z. 57 und Variante Steuer. Eigene Probe · [`gegenproben.py`](gegenproben.py), r2().
- Rechtsvergleich · [§ 32a Abs. 1 EStG](https://www.gesetze-im-internet.de/estg/__32a.html) und [`r2/tarife.py`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r2/tarife.py#L6-L19), Z. 6–19. Abgleich der Grundformel ab 2026, keine vollständige Steuerprüfung.

---

## 04 · Wie lange hält der Lohnzuwachs?

Aus den ersten drei Monaten nach der Reform von 2022 lässt sich der Lohnzuwachs ein Jahr später nicht eindeutig ableiten.

### 3 · Zwei Verläufe treffen dieselben frühen Werte

Für dieselben 720 Modellpersonen bleiben Lohnprofile, Stundenregeln und Zufallsverläufe gleich. Ich wende die Stressregel aus D.1 auf M.1 mit Lohnvorgeschichte an. Dadurch sinkt das Gewicht der Anhebung nach dem dritten Monat bis Oktober 2023 auf die Hälfte.

*Modellgewicht der Anhebung* · Oktober bis Dezember 2022 jeweils 95,54 %. Im Oktober 2023 fortgeschrieben 95,54 % oder unter der Stressannahme 47,77 %.

Anteil der modellierten Anhebung im jeweiligen Monat. Die Kurven zeigen gewählte Modellgewichte. Sie sind keine beobachteten Lohnzuwächse oder geschätzten Wahrscheinlichkeiten.

| Verlauf | Okt. 2022 | Nov. 2022 | Dez. 2022 | Okt. 2023 |
| --- | ---: | ---: | ---: | ---: |
| Konstant | 4,06 | 4,15 | 4,20 | **+25,75 €** |
| Ab Monat 4 sinkend | 4,06 | 4,15 | 4,20 | **+12,88 €** |

2022 · Unterschiede im Wachstum des Monatsbruttos in Logpunkten. 2023 · Zusätzliches Monatsbrutto im Hauptjob je Ausgangsperson gegenüber dem Pfad ohne Erhöhung. Beide Profile gleich gewichtet.

Beide Rechnungen liefern vor Rundung dieselben frühen Werte. Der spätere Eurobetrag halbiert sich mit dem Gewicht. Welcher Verlauf wahrscheinlicher ist, bleibt offen.

### Was für den geplanten Haupttest L1 fehlt

M.1 startet im Juli 2022. Der Bundestag hatte die Erhöhung auf zwölf Euro am 3. Juni bereits beschlossen. L1 verlangt einen Ausgangsmonat vor dem ersten glaubwürdigen öffentlichen Signal und den Verdienst aus allen abhängigen Jobs. M.1 misst den Hauptjob. Bei einem zweiten Job oder einem frühen Wechsel können beide Größen auseinanderlaufen.

> **Folgerung.** Beide Zeitverläufe als Szenarien zeigen. Für L1 ist eine vorab definierte Kohorte mit vollständigen Jobwechseln, Nebenjobs und belegten Nullmonaten erforderlich.

**Fundstellen**

- Kalender · [Bundesrat, Drucksache 265/22 (Beschluss), S. 1](https://dserver.bundestag.de/brd/2022/0265-22B.pdf#page=1). Messziel · [`forschung/p04/lohn.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/p04/lohn.md?plain=1#L7-L15), Z. 7–15 und 27–33.
- Lokales Modell · `pilot/pruefungen/lohnmodell/Mobilitaet.md` (lokal), Z. 5–13, 87–112 und 130–150. `tempo.py` (lokal), Z. 12–29.
- Auswertung · `interaktion.py` (lokal), Z. 155–182. `wachstum.py` (lokal), Z. 56–106. Eigene Probe · [`gegenproben.py`](gegenproben.py), lohn(), M1.persistenz.

---

## 05 · Wie belastbar ist die Modellwahl?

Mit Lohnvorgeschichte sinkt der mittlere Fehler über beide Reformen. Schon das Weglassen eines einzelnen Vergleichsfensters dreht diesen Befund um.

### 4 · Der Vorteil hängt an der Welle 2016

| Mittlerer absoluter Fehler | 2015/16 | 2022 | Beide Reformen | Ohne Welle 2016 |
| --- | ---: | ---: | ---: | ---: |
| Vorversion L.1 | 0,819 | 0,225 | 0,522 | **0,687** |
| M.1 mit Vorgeschichte | 0,635 | 0,323 | **0,479** | 0,775 |

Logpunkte im Monatsbrutto. Pro Profil und Zeitfenster zuerst den Absolutfehler bilden. Beide Reformen jeweils gleich gewichten. Die letzte Spalte verändert nur die Auswertung, ohne neue Anpassung der Parameter.

Für 2016 meldet M.1 beim Stundenlohn 9,79 Logpunkte gegenüber 6,47 im Literaturvergleich. Die Stundenreaktion von −3,26 Logpunkten bringt das Monatsbrutto dennoch nahe ans Ziel. Lohn, Stunden und Beschäftigung brauchen jeweils einen eigenen Test.

### Zwei nachgerechnete Literaturwerte

**Bonin et al.** In Tabelle 8.9 steigen 17,88 % und 16,37 % der Ausgangsgruppe in die beiden höheren Lohnklassen auf. Das sind 34,25 % aller 794 Ausgangsfälle. Bezogen auf die drei gerundeten Beschäftigungsanteile ergeben sich 36,65 %. Diese Kalibrierung lässt die Abgänge aus dem Nenner fallen. Für L1 bleiben sie relevant.

**Bossler, Chittka und Schank.** Die Koeffizienten aus Tabelle B1 ergeben nach Abzug des Septembervergleichs 4,54, 4,13 und 4,68 Logpunkte. Diese kurzfristigen Kontraste bei Verbleib im selben Betrieb sind korrekt übertragen. Für die Präzision der Differenzen braucht es wegen der gemeinsamen Referenz die Kovarianzen.

L1 vergleicht mit Löhnen bis knapp 10 % über der neuen Grenze. Steigen auch diese durch die Reform, misst L1 nur den relativen Gewinn. Deshalb die alternativen Lohnbänder aus P04 prüfen.

### 5 · Gemeinsame Störungen bleiben im Intervall unsichtbar

Ich habe die Projektprobe mit 24 Regionen, je 2.000 Versuchen und 9.999 Wiederziehungen wiederholt. Bei nominal 97,5 % sinkt die tatsächliche Abdeckung von **96,20 % auf 78,05 %**, wenn alle regionalen Differenzen denselben Zufallsfehler mit 12 € Standardabweichung enthalten. Die mittlere Intervallhalbbreite bleibt bei 17,88 €.

Mit den bekannten Varianzen des Kunstmodells ergibt die analytische Kontrolle 18,54 € bzw. 32,67 € Halbbreite. Der gemeinsame Fehler geht mit vollem Gewicht ein. Im Feld ist seine Größe unbekannt. Ohne tragfähige Annahme hierzu sollte die Analyse beschreibend bleiben, wie es P04 vorsieht.

**Fundstellen**

- Originale · [Bonin et al. (2018), Tab. 8.9, PDF S. 146](https://ftp.iza.org/report_pdfs/iza_report_83.pdf#page=146)   ·   [Bossler et al., IZA DP 17575, Tab. B1, Sp. 2, PDF S. 39](https://docs.iza.org/dp17575.pdf#page=39).
- Projekt · `pilot/pruefungen/lohnmodell/Mobilitaet.md` (lokal), Z. 87–112. L1 · [`forschung/p04/lohn.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/p04/lohn.md?plain=1#L37-L45), Z. 37–45.
- Replikation · [`pilot/pruefungen/lohn2015/ruecktest/simulation/vergleich.py`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/pilot/pruefungen/lohn2015/ruecktest/simulation/vergleich.py#L86-L117), Z. 86–117. [`schocktest.py`](schocktest.py) und [`schock.json`](schock.json).

---

## 06 · Wessen Zeit wird frei?

Die Unterscheidung zwischen zugesagten Stunden und wirklich erreichbaren Zeitfenstern überzeugt. Die geplante Messung sollte die Belastung von Nachbarorten ebenso sichtbar machen.

### 6 · Eine fehlende Meldung ist kein Schließtag

K1 zählt nach sechs Monaten die ungedeckten Minuten pro Woche für Kinder mit vorab gemeldeter Lücke. Bei einem Bedarf von 8 bis 15 Uhr und einem Angebot von 7 bis 14 Uhr an fünf Tagen fehlen 300 Minuten. Ein geschlossener Mittwoch erhöht die Lücke auf 660 Minuten. Bei Ersatz von 9 bis 13 Uhr bleiben 420 Minuten.

Ist der Mittwoch unbekannt, erlaubt die Messregel 240 bis 660 Minuten. Gegenüber einer vollständig dokumentierten Woche mit 300 Minuten Lücke ergibt das −60 bis +360 Minuten. Das Vorzeichen bleibt offen. Diese Spanne folgt allein aus der fehlenden Beobachtung.

### Neue Gegenprobe mit zwei Einrichtungen

Im Fall P09 erhalten zwölf der 20 Kinder im Ausbauort passende Plätze. Vier Kinder im Nachbarort verlieren passende Zeit. Ich habe bei einer wachsenden Zahl der zwölf neu versorgten Kinder jeweils den Mittwoch als unbekannt gesetzt. Alle übrigen Zeiten einschließlich der Basis und des Nachbarorts bleiben belegt.

| Fehlende Mittwoche | K1 je Kind im Ausbauort | Summe beider Orte |
| --- | ---: | ---: |
| 0 | −180 min | −2.400 min |
| 5 | −180 bis −75 min | −2.400 bis −300 min |
| 6 | −180 bis −54 min | **−2.400 bis +120 min** |
| 8 | −180 bis −12 min | −2.400 bis +960 min |
| 9 | **−180 bis +9 min** | −2.400 bis +1.380 min |

Je fehlendem Mittwoch kommen höchstens 420 ungedeckte Minuten hinzu. K1 behält 20 Kinder im Nenner. Die Summe beider Orte berücksichtigt auch die vier Kinder mit zusammen 1.200 Minuten zusätzlicher Lücke.

**Konsequenz für den Feldtest.** Die Richtung kann im Verbund bereits bei sechs fehlenden Tagen kippen, im Ausbauort erst bei neun. Das sind Schwellen dieses Beispiels. Für den Vergleich braucht es Orte ohne Ankündigung oder Personalabzug. Beginnen stark belastete Orte früher, muss das Team die Vergleichbarkeit der Vortrends prüfen.

**Soziale Folgen.** Schmitz findet für Mütter mit eingeschränktem Zugang Hinweise auf höhere Lebenszufriedenheit. Bei Vätern ist der Befund statistisch unklar. Die Studie liefert keinen Umrechnungsfaktor von Betreuungsminuten in Wohlbefinden oder zusätzliche Arbeitszeit.

**Fundstellen**

- Projekt · [`forschung/p04/betreuung.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/p04/betreuung.md?plain=1#L7-L13), Z. 7–13 und 27–53. [`p04/messung.py`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/p04/messung.py#L42-L64), Z. 42–64. [`p09/README.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/p09/README.md?plain=1#L21-L31), Z. 21–31.
- Zusatzrechnung · [`gegenproben.py`](gegenproben.py), messung(), P09_zusatz_minuten. Fehlende Zeiten ergeben Grenzen, keine Konfidenzintervalle.
- Literatur · [Schmitz (2020), European Journal of Population](https://link.springer.com/article/10.1007/s10680-019-09526-z). Qualitativer Abgleich mit dem Abstract. Tabellenwerte ungeprüft.

---

## 07 · Zwei stille Fehlerquellen

Beide Gegenproben laufen auch im archivierten Git-Stand. Sie betreffen die Wiederverwendung des Codes. Die regulären Aufrufe im geprüften Projekt vermeiden beide Fälle.

### 7 · Ein Iterator verwandelt Lohn in null Euro

**Hohe Priorität vor einem Datenimport.** Die Funktion monatsbrutto prüft erst alle Jobs mit any(), sucht danach fehlende Abrechnungen und summiert zum Schluss. Eine Liste kann sie mehrfach lesen. Ein einmal lesbarer Iterator ist schon nach der ersten Prüfung leer.

| Eingabe in Cent | Liste | Iterator | Fachlich erwartet |
| --- | ---: | ---: | ---: |
| 150000 und 20000 | 1.700 € | **0 €** | 1.700 € |
| 150000 und fehlend | unbekannt | **0 €** | unbekannt |
| Leer, ohne Nullnachweis | unbekannt | **0 €** | unbekannt |

Aufruf jeweils mit vollstaendig=True. Beispiel für die zweite Zeile · monatsbrutto(iter([150000, None]), vollstaendig=True). Die geprüften Projektaufrufe übergeben Listen.

**Abhilfe.** Die Eingabe am Anfang einmal in ein Tupel umwandeln oder ungeeignete Typen sofort zurückweisen. Tests für Listen, Iteratoren, fehlende Belege und belegte Nullmonate ergänzen. Ein unbekannter Verdienst darf durch die Darstellungsform niemals zu null werden.

### 8 · Eine unpassende Referenz kehrt das Vorzeichen um

**Hohe Priorität vor der Verbindung weiterer Module.** R2 prüft, ob ein Referenzlauf übergeben wurde. Variante, Datenstand und Rolle dieses Laufs bleiben ungeprüft. Für H1 habe ich im Grünen-Szenario 2026 „Kein Antrag H1“ einmal mit derselben Variante und einmal mit der normalen Referenz verbunden. Die Funktion akzeptiert beide Aufrufe.

| Vergleichsbasis | Rest Basis | Rest Reform | Vorteil H1 | Staatsbedarf |
| --- | ---: | ---: | ---: | ---: |
| Ohne Antrag, korrekt | 1.967,20 € | 3.514,20 € | **+1.547 €** | +1.686,66 € |
| Direkt, unpassend | 8.807,20 € | 3.514,20 € | **−5.293 €** | −5.153,34 € |

Beträge je Jahr. Negativer Bedarf bedeutet Überschuss. Die Differenz von 6.840 € entspricht der Grundzahlung in der unpassenden Referenz. Die gespeicherte Zeile 962 verwendet den korrekten Vergleich.

**Abhilfe.** Referenz und Reform gemeinsam erzeugen oder der Referenz eine geprüfte Kennung für Datenstand, Variante, Rolle und Kalender mitgeben. R1 zeigt einen Teil dieser Prüfung. Der absichtlich falsche Aufruf muss künftig vor der ersten Buchung abbrechen.

**Fundstellen**

- Lohn · [`forschung/p04/messung.py`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/p04/messung.py#L8-L20), Z. 8–20. [`forschung/test_p04.py`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/test_p04.py#L13-L27), Z. 13–27. Fachregel · [`p04/lohn.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/p04/lohn.md?plain=1#L29-L33), Z. 29–33.
- Haushalte · [`forschung/programmauftrag/r2/modell.py`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r2/modell.py#L161-L175), Z. 161–175. Richtige Paarung · [`r2/pruefen.py`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r2/pruefen.py#L133-L145), Z. 133–145.
- Vergleich · [`r1/modell.py`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r1/modell.py#L364-L369), Z. 364–369. [`r2/ergebnisse/varianten.csv`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/programmauftrag/r2/ergebnisse/varianten.csv#L962), Z. 962. Eigene Proben · [`gegenproben.py`](gegenproben.py), messung() und r2().

---

## 08 · Wie weit reicht die Prüfung?

Die Demo zeigt Werte einer ZEW-Studie mit einer eigenen Finanzierungsrechnung. Die neueren Programmrechnungen und das Lohnmodell sind davon getrennt zu beurteilen.

### 9 · Der Hinweis zum Vorzeichen ist zu bestimmt

Ein Single mit 80.000 € Jahresbrutto hat im Grünen-Beispiel laut Grafik 32 € weniger im Jahr. Bei 70 % Ausgleich rechnet die Demo 70 % von 4 Mrd. € geteilt durch 83.577.140 Personen hinzu. Das ergibt 33,50 € und die Meldung über einen Wechsel ins Plus. Der Staatssaldo ist aber nur in ganzen Milliarden angegeben.

| Angenommener Saldo | Jahreseffekt in Euro | Anzeige in ganzen Euro |
| --- | ---: | ---: |
| 3,6 Mrd. € | −1,85 € | −2 € |
| 4,0 Mrd. € | +1,50 € | +2 € |
| 4,4 Mrd. € | +4,85 € | +5 € |

Mittlere Spalte auf Cent gerundet. Die äußeren Werte sind eigene Rechenbeispiele, die bei üblicher Rundung ebenfalls 4 Mrd. € ergeben. Sie bilden kein statistisches Intervall und behaupten keine ungedruckten ZEW-Werte.

**Empfehlung für die Anzeige.** „Bei den angezeigten Werten liegt der Effekt nahe null. Die Rundung der Ausgangsdaten kann das Vorzeichen ändern.“ Die Quellenhinweise trennen die ZEW-Ergebnisse und die eigene Pauschale bereits verständlich.

### Was sich technisch wiederholen ließ

| Prüfstand | Forschung | Pilot | Einordnung |
| --- | ---: | ---: | --- |
| Git-Export eba9d13 | 262 | 693 | 955 Tests bestanden |
| Lokaler Export, ohne Laufdaten | 262 | 818 gemeldet | 18 Skip-Meldungen |
| Lokal mit sieben Ergebnisordnern | 262 | 823 | 1.085 Tests bestanden |

Python 3.9.6. Ohne Laufdaten entfällt auch eine ganze Testklasse. Die Zahl der übersprungenen Tests lässt sich daher nicht durch einfaches Subtrahieren ermitteln.

R1 bestand mit 40 Läufen über vier Jahre. R2 reproduzierte 240 Jahresvergleiche und 168 Erwerbsvarianten. Ausgehend von H.1, K.1 und L.1 habe ich die M.1-Pfade und ihre Auswertung neu erzeugt. Beide JSON-Dateien waren bytegleich. Die Ergebnisse der Vorstufen habe ich übernommen.

Ich habe die Rechenformel aus der lokalen Demo ausgewertet und die Abbildungen 33–37 und 42 im Original eingesehen. Von 175 Feldern sind sieben leer. Eine unabhängige Doppelerfassung aller Zellen, ein Test der Live-Seite und eine Replikation der ZEW-Mikrosimulation waren nicht Teil der Prüfung.

**Fundstellen**

- Original · [Stichnoth und Hebsaker, ZEW (2025), Abb. 33–37 und 42](https://www.zew.de/fileadmin/FTP/gutachten/Bundestagswahlprogramme_ZEW_2025.pdf). Darstellung · [`demo.html`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/demo.html#L88-L94), Z. 88–94, 109–119 und 127–149.
- Lokaler Test · `pilot/test_mobilitaet.py` (lokal), Z. 58–64. Eigene Probe · [`gegenproben.py`](gegenproben.py), demo(). [Prüfablauf](README.md) und [Prüfsummen](Paket.sha256).

---

## 09 · Was vor der nächsten Fassung zählt

Mein Vorschlag ist, zuerst eine überprüfbare Aussage je Rechenweg fertigzustellen. Für jede Aussage sollten Zuständigkeit, Beleg und Abbruchgrund gemeinsam feststehen.

### Unmittelbar vor der nächsten Auswertung

**Entwicklung.** Die beiden Fehler auf Seite 7 beheben. Der vollständige Testlauf sollte fehlende Eingaben melden und alle betroffenen Prüfungen nennen. Den Kurztest ohne Laufdaten separat kennzeichnen. Alle zulässigen Eingabeformen müssen dasselbe Ergebnis liefern. Unpassende Referenzen muss der Code ablehnen.

**Forschungsleitung und Programmcodierung.** Zwei Personen sollten unabhängig anhand des Originaltexts prüfen, was sich für wen, wann und um welchen Betrag ändert. Eine dritte klärt Abweichungen. Auch übereinstimmende Codes und als irrelevant ausgeschlossene Textteile gehören in die Stichprobe. Sonst bleiben gemeinsame Auslassungen der KI-Lesungen unsichtbar.

Ich würde alle Regeln mit möglichem Vorzeichenwechsel vorziehen. Für die übrigen Positionen die Stichprobe nach Partei und Themenfeld schichten, das Auswahlverfahren veröffentlichen und Fehlklassifikationen getrennt nach Richtung, Betrag, Geltungsbereich und Ausnahmen berichten.

### Vor Einsicht in neue Prüfdaten

**Methodik und unabhängige Fachprüfung.** Für L1 und K1 je eine kleinste praktisch relevante Änderung, die unabhängigen Beobachtungseinheiten und den Umgang mit Ausfällen vorab begründen. Die Projektziele von 80 % Teststärke und 97,5 % Intervallabdeckung je Hauptgröße unter der vorgesehenen Abhängigkeit prüfen. Die künstlichen 25 € im Schocktest sind keine solche Relevanzgrenze.

**Datenverantwortliche.** Für L1 alle Jobs im Zielmonat nachweisen. Aus einem mittleren Tagesentgelt für einen längeren Zeitraum lässt sich der Verdienst im Januar 2016 nicht ablesen. Für K1 die Vergaberegel und Bedarf, Öffnungszeiten und Personalbewegungen verbinden. Bereits eingesehene Literaturwerte bleiben Entwicklungsdaten. Ein unabhängiger Rücktest erfordert bislang ungenutzte Zielwerte und eine vorab fixierte Modellfassung.

### Welche Aussagen heute vertretbar sind

> **Als Methodenbeispiel geeignet** sind die bedingten Haushaltsrechnungen, die Zeitfenster und die dokumentierten Gegenproben. **Zurückstellen** würde ich bundesweite Verteilungsquoten, kausale Jahresbeträge und eine Rangfolge der Programme. Eine gemeinsame Verteilung von Haushalt, Erwerb und Vermögen muss erst an zurückgehaltenen Daten geprüft werden.

Das technische P11-Paket umfasst 75 Dateien und verweist noch auf Konzept 0.2. Für die externe Begutachtung von 0.3 sollten R0 bis R2 und der gewählte Lohnstand ein eigenes, unveränderliches Prüfpaket erhalten. Die fünf bestandenen P11-Gegenproben sind kein Fachvotum.

**Fundstellen**

- Projekt · [`konzept/README.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/konzept/README.md?plain=1#L3-L7), Z. 3–7. [`Konzept-0.3.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/konzept/Konzept-0.3.md?plain=1#L75-L82), Z. 75–82, 223–239 und 281–326. [`forschung/p04/README.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/p04/README.md?plain=1#L27-L39), Z. 27–39.
- Prüfauftrag · [`forschung/p11/paket.json`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/p11/paket.json#L292-L307), Z. 292–307. [`forschung/p12/README.md`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/eba9d131a3dfe8b2838317f65135d3024a41da47/forschung/p12/README.md?plain=1#L5-L17), Z. 5–17. Datenlage · `pilot/pruefungen/lohn2015/ruecktest/Machbarkeit.md` (lokal), Anfang.
