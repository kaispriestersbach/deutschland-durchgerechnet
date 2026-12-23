# Woher kommen die Abweichungen bei Familien?

**#81 · Diagnose für alle sieben Parteien · Entwurf**

Bei einer alleinerziehenden Person mit zwei Kindern und 60.000 € Bruttolohn ergibt die bisherige Rechnung für die Linke **+5.210 €** im Jahr. Das [ZEW, Abb. 35](https://ftp.zew.de/pub/zew-docs/gutachten/Bundestagswahlprogramme_ZEW_2025.pdf#page=49) zeigt **+2.077 €**. Nehmen wir vollen Unterhaltsvorschuss an, sinkt dieser genau um die Kindergelderhöhung von 129 € je Kind und Monat. 3.096 € entfallen. Übrig bleiben 1.154 € Steuerentlastung und 960 € Klimageld, zusammen **+2.114 €**.

Das ist eine überprüfbare Erklärung für diesen Modellfall. Bei 40.000 € im selben Familientyp verschlechtert dieselbe Annahmenfolge das Ergebnis von +4.799 auf +2.519 € gegenüber +4.610 € beim ZEW. Die Nähe zum Ziel belegt weder die interne ZEW-Rechnung noch einen tatsächlichen Vorschuss. Die [bisherige Kalibrierung](../abgleich/README.md) und die Verteilung der Programmvarianten bleiben als eigener Stand erhalten.

## Welche Gruppen reagieren?

Mittlerer absoluter Abstand der jährlichen Nettoveränderung zum [ZEW, Abb. 33–37](https://ftp.zew.de/pub/zew-docs/gutachten/Bundestagswahlprogramme_ZEW_2025.pdf#page=47), Euro je Beispiel, alle bezifferten Vergleiche gleich gewichtet. Die Gruppen überschneiden sich. Die sieben unbeschrifteten BSW-Werte bleiben leer.

| Gruppe | Vergleiche | Bisher | Nach allen drei Schritten | Näher | Weiter entfernt |
|---|---:|---:|---:|---:|---:|
| Alle | 168 | 356,43 | 215,11 | 38 | 20 |
| Mit Kindern | 100 | 507,89 | 273,59 | 37 | 20 |
| Alleinerziehend, ein Kind | 33 | 424,31 | 143,36 | 18 | 10 |
| Alleinerziehend, zwei Kinder | 33 | 696,91 | 238,04 | 19 | 9 |
| Paar, zwei Kinder | 34 | 405,56 | 434,50 | 0 | 1 |
| Mit modelliertem Bürgergeld, Wohngeld oder Kinderzuschlag | 37 | 812,45 | 638,23 | 12 | 8 |

[Bilanz nach Partei und Typ](ergebnisse/bilanz.csv) · [Alle Fälle mit Konten](ergebnisse/faelle.csv) · [21 Einzelbefunde und offene Fragen](ergebnisse/auffaellig.csv)

Ein Transferfall hat in mindestens einem der vier Zustände eine positive Zahlung nach Leistungswahl. Wir betrachten jeweils Referenz und Reform vor und nach den drei Schritten. Kindergeld und Vorschuss allein zählen dafür nicht. 18 Restabweichungen erreichen 500 €, davon zwölf mindestens 1.000 €. Fünf Ergebnisse haben das entgegengesetzte Vorzeichen zum ZEW, zwei davon gehören bereits zu den 18. Die Schwelle dient der Sichtung. Bei den Grünen weichen etwa +3 € für einen Single trotz anderem Vorzeichen nur geringfügig vom Ziel ab.

## Wie die Rechnung funktioniert

Die [Ausgangsannahmen](../abgleich/Methode.md) gelten weiter, einschließlich Juli 2024 als Referenz, eines Lohns, konstanter Monatsbeträge, voller Inanspruchnahme und Mietstufe III. Für Alleinerziehende mit zwei Kindern sind 554 € bruttokalt und 110 € Heizung angenommen. [diagnose.py](diagnose.py) berechnet für jeden Schritt Referenz und Reform neu. In der Falltabelle ergibt Bisher plus die drei Schrittspalten den Pfad. Die Delta-Spalten ergeben separat denselben Betrag. Rest ist Pfad minus ZEW. Nur die Spalten mit Suffix Monat zeigen monatliche Alternativen **vor** Auswahl. Die Textfelder nennen den gewählten Weg.

1. **Vorschuss.** Kinder von sieben und neun Jahren, anderer Elternteil außerhalb des Haushalts, kein privater Unterhalt, Anspruch und Bezug für alle Beispielmonate angenommen. Aus [301 € Vorschuss 2024](https://www.bmbfsfj.bund.de/resource/blob/178442/d66f5babac13f4cf5f8106a670a16b38/einleger-leistungen-fuer-alleinerziehende-2024-data.pdf#page=2) und 250 € Kindergeld folgen 551 € je Kind. Davon ziehen wir gemäß [§ 2 UVG](https://www.gesetze-im-internet.de/uhvorschg/__2.html) das jeweilige Kindergeld ab, mindestens bleibt null. Wir unterstellen unveränderten Mindestunterhalt und Fortgeltung dieser Kopplung in der Reform. Der Vorschuss mindert vereinfacht den Bürgergeldanspruch des Haushalts, erhöht das [Wohngeldeinkommen](https://www.gesetze-im-internet.de/wogg/__14.html) und mindert den [Kinderzuschlag](https://www.gesetze-im-internet.de/bkgg_1996/__6a.html) um 45 % je Kind bis auf null. Individuelle Überschüsse eines Kindes sind in der aggregierten Bürgergeldrechnung eine Grenze.
2. **Steueranteil.** Bei getrennten Eltern testen wir hälftige Kinderfreibeträge und hälftige Hinzurechnung bei unverändert vollem Geldzufluss. Hintergrund sind [§ 32 Abs. 6 EStG](https://www.gesetze-im-internet.de/estg/__32.html) und [§ 31 EStG](https://www.gesetze-im-internet.de/estg/__31.html). Bei Vorschuss ist die Übertragung des Kinderfreibetrags eingeschränkt. Eine gesonderte Übertragung des Freibetrags für Betreuung, Erziehung und Ausbildung ist hier ausgeklammert.
3. **Bedarf.** Nur für die FDP-Variante des ZEW setzen wir versuchsweise die früher projizierten Monatsbeträge aus dem [14. Existenzminimumbericht, Übersichten 2 und 4](https://dserver.bundestag.de/btd/20/044/2004443.pdf) ein. Für Alleinstehende 537 €, Paare zusammen 966 €, Kinder je nach Alter 341, 372 oder 450 €. Der Mehrbedarf folgt dem abgesenkten Satz. Die getrennte KiZ-Prüfung bleibt beim Ausgangsbedarf. Diese Auslegung verschlechtert das Ergebnis für das Paar bei 40.000 € um 984 €. Weiterhin liegt Bürgergeld mit 326,33 € nur 3,33 € monatlich über dem KiZ.

**Gegenproben.** Die beiden Spalten mit „Nur“ messen Einzeländerungen gegenüber Bisher. Die Interaktion ist der gemeinsame Effekt von Vorschuss und Halbteilung abzüglich beider Einzeleffekte. Die übrigen fünf Spalten messen einzeln die Änderung gegenüber dem Pfad. Wir verwenden die Referenzfreibeträge beim Erwerb, ändern die Bruttokaltmiete um ±20 %, halten den Steuerabzug beim Wohngeld auf der Referenzquote oder lassen die drei bedarfsgeprüften Leistungen weg. Diese Spalten sind nicht additiv. Keine Variante wird je Fall nach dem geringsten Fehler ausgewählt.

## Was zuerst zu klären ist

- **Hinzuverdienst.** Paar mit zwei Kindern, 60.000 €, Grüne. Der im Modell oberhalb 2.000 € fortgesetzte Freibetrag von 35 % des zusätzlichen Bruttolohns führt zu 271,83 € Bürgergeld pro Monat. Mit den Referenzfreibeträgen sinkt die Reformwirkung um 3.261,96 € auf 940 € gegenüber 957 € beim ZEW. Bemessungsgrundlage, Obergrenze und Erwerbsgutschrift müssen geklärt werden. Die Gegenprobe entscheidet keine dieser Fragen.
- **Steuerabzug und Leistungswechsel.** Paar mit zwei Kindern, 40.000 €, BSW. 1.426 € Steuerentlastung treffen auf 1.404 € weniger Wohngeld und 648 € weniger KiZ. Das ergibt −626 € gegenüber +1.005 €. Halten wir die Pauschale für die Steuerzahlung im Wohngeld konstant, ergibt sich +778 €. Hier ist der tatsächliche Steuerabzug entscheidend.
- **Fehlende Komponenten.** Bei 60.000 € desselben Paartyps bleiben für die FDP −2.332 € Differenz ohne modellierte Transferzahlung. Die geprüften Entzugsvarianten erklären den Rest nicht. Dafür brauchen wir die genaue Auslegung der Leistungsintegration und Steuerbasis.

## Auswahl und Leistungswahl im ifo-Vergleich

Die [49 Zeilen](ergebnisse/ifo.csv) verwenden die getrennte 2025-Rechnung ohne Arbeitsangebotsreaktion aus dem [ifo-Vergleich, Tabellen 3–9](https://www.ifo.de/DocDL/sd-2025-digital-02-bloemer-etal-bundestagswahl-2025-wahlprogramme-ZEIT.pdf#page=14). Je Gruppe zeigen wir zunächst die gewichtete Veränderung bei festen Transfers, dann den Unterschied durch Einschränkung von 172 auf 96 auswertbare Profile, anschließend auf denselben IDs den Wechsel zu Bürgergeld und zuletzt zur Leistungswahl. Für Alleinerziehende mit drei Kindern fehlen alle sieben engeren Vergleiche.

Beispiel FDP, Paare mit einem oder zwei Kindern. Der Wechsel von 36 auf 20 Profile kostet bereits 2.703,99 € vom ursprünglichen Plus von 3.211,37 €. Bürgergeld bringt 1.468,35 € hinzu. Die alternative Leistungswahl samt angenommener Integration bei der FDP kostet 3.273,90 €. Das Modell landet bei −1.298,17 €, ifo bei +5.195 €. Die Schritte erklären die Bewegung **innerhalb** des Modells. Die engere Auswahl deckt insgesamt kein Gewicht des obersten Einkommensfünftels ab. Der Abstand zum ifo lässt sich ohne dieselben Haushalte und Regeln nicht eindeutig aufteilen.

## Reproduktion

Vom Repository aus `python3 -B forschung/programmauftrag/r2/familien/pruefen.py` ausführen. `--schreiben` erneuert die vier Ergebnistabellen. [befunde.csv](befunde.csv) enthält die fachlichen Notizen und muss genau die auffälligen Fälle abdecken. Bei geänderten Beträgen die Aussagen erneut prüfen. Die [Vorbereitung für SOEP und PASS](Datenplan.md) prüft die Ausgangslage mit einem eigenen Verfahren. Bisher liegen ausschließlich synthetische Schnittstellentests vor.
