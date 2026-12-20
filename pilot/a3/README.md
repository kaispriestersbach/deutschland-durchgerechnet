# A3 · Welche Beobachtungen fehlen für die Musterfragen?

[Auftrag #3](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/3) · [Feldliste](felder.json) · [Anfrageentwürfe](anfragen.md) · [Quellen und Rechte aus P03](../../forschung/p03/katalog.json) · Arbeitsstand 20.12.2026

**Vorarbeit.** [#42](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/42) bleibt Voraussetzung. Es gibt keine genehmigten Forschungsdaten, unabhängigen Voten oder versendeten Anträge. Keine Zeile belegt eine Reformwirkung. Die Feldliste dokumentiert öffentlich einsehbare Instrumente, Tabellen und Lieferkandidaten. Tatsächlicher Dateninhalt, Fallzahlen, Ausfälle, Codes und zulässige Analysen sind im genehmigten Bestand zu prüfen.

## Was heute geht

1. **Lohn.** [L1](../../forschung/p04/lohn.md) braucht zwölf Vorlaufmonate bis B vor dem frühesten Signal und nach zwölf Monaten alle abhängigen Jobs je Ausgangsperson, einschließlich Abgängen. Der [VE-Produktbericht](https://www.forschungsdatenzentrum.de/sites/default/files/ve_2022_mdr_suf_teil2_produkt%20neu.pdf#page=25) beschreibt im April 2022 einzelne Jobs. F22 steckt in F21. Keine doppelte Addition und kein pauschaler Abzug ohne Prüfung der Einmalzahlungen. Auch [SOEP-Hauptverdienst](https://paneldata.org/soep-core/datasets/pgen/pglabgro) und Erwerbsstatus ergeben keine solche Monatsreihe. Im künstlichen Test ergeben 120.000 + 25.000 Cent insgesamt 145.000 Cent. Fehlt der zweite Betrag, bleibt die Summe offen. Nur ein belegter Monat ohne Verdienst ergibt null.
2. **Betreuung.** [K1](../../forschung/p04/betreuung.md) verlangt die vollständige Woche vor Ankündigung und den ersten Montag ab T + sechs Monaten mit sechs Folgetagen. Das Ausgangsmuster gilt unverändert. Erforderlich sind Berechtigung und persönliche Reservierung, tatsächliche Öffnung, Ausfälle, erreichbarer Ersatz und separate Anwesenheit je Datum. Ohne Anmeldung, Zuteilung, Wegeprüfung und Betriebskalender bleibt K1 synthetisch. [A1](../a1/README.md) enthält den Musterkalender.
3. **Soziales.** Der [PASS-Leitfaden zu Schlüsseln](https://doku.iab.de/fdz/reporte/2026/UserGuide/ch5.html) und die [Gewichtsdokumentation](https://doku.iab.de/fdz/reporte/2026/UserGuide/ch3.html) helfen bei der Vorbereitung für S2. Für W17 in SUF 0623 v2 müssen Wohnkosten, Bezug, Zuflussmonat, Haushaltswechsel und bereits enthaltene Transfers bestätigt werden. S1 und S3–S7 bleiben einzelne Messgrößen. Für S5 sind Papierfragen belegt, interne Feldnamen offen. Für K3 fehlen standardisierte Einzeldaten. Die [P07-Messblätter](../../forschung/p07/README.md) regeln die weitere Prüfung.

## Tagesfenster im DJI-Fragebogen

Die [Studienseite des DJI](https://surveys.dji.de/index.php?m=msw%2C0&sID=145), die [Korrespondenzliste, Blatt korrespondenz](https://surveys.dji.de/download.php?dID=1620&format=xlsx), der [Papierfragebogen 2023](https://surveys.dji.de/download.php?dID=1621&format=pdf) und die [Gewichtsinformation](https://surveys.dji.de/download.php?dID=1623&format=pdf) präzisieren die offenen P03-Felder. Gemeint ist [KiBS 2012–2023 v1](https://doi.org/10.17621/kibs2023), Welle 12. Hier nur der Zweig vor Schuleintritt nach Frage 3. Schulkinder separat prüfen.

| Papierfrage, Seite und Zeilen der Liste | Dokumentierte Eingabe | Grenze |
|---|---|---|
| F4–5 S. 3, Z. 21–34 und F7 S. 4, Z. 1422–1432 | KB001k unterscheidet unbezahlte von bezahlter Hilfe KB001j. Großeltern KB001b, Geschwister KB001l und Wochenstunden der Großeltern KB003b stehen separat. CB102a–d und f nennen Ausweichpersonen. | F5 kennt 996 für fehlende Großeltern und 0 für fehlende Regelmäßigkeit. Keine persönlichen Zeitkonten einzelner Helfender. Filter in F6 beachten. |
| F30 S. 9, Z. 160–174 | KB058a–e Besuchstag, KB059a–e Beginn, KB060a–e Ende, Montag bis Freitag | Übliche Nutzung außerhalb von Ferien und Schließtagen. Wochenende unbeobachtet. |
| F36–40 S. 11–12, Z. 47, 216 und 223–233 | KB014 gebuchte Umfangsklasse, KB085 geplante Tage einschließlich Zukunft, KB090 bisherige ungeplante Ausfälle, KB086a/b Personalgründe, KB088a Häufigkeit verkürzter Öffnung, KB079f Schwierigkeit einer Ersatzlösung bei unpassender Zeit | KB090 ist im Papierinstrument trotz Kurzlabel kategorisiert. Keine, bis eine Woche, bis zwei Wochen, mehr als zwei Wochen. Weder Grenzwerte noch Klassenmitten als beobachtete Tage behandeln. |
| F60 S. 15, Z. 491–515 | KW006a–g Wunschtag, KW007a–g Beginn, KW008a–g Ende, Montag bis Sonntag | Auch für wechselnde Schichten wird eine typische Woche erfragt. Der heutige Wunsch belegt keinen vorab gemeldeten Bedarf. |

Die generierten Felder kid, intjahr, intmon, methode, panel, buland und ialter (Z. 2–10) sind Kandidaten für Zuordnung und Prüfgruppen. Das DJI passt **gewicht** unter anderem an Kinderzahl, Alter, Land und institutionelle Betreuung an. Ein Gewicht für die Ausgangskohorte nach Ausfällen fehlt weiterhin. Pro Welle Filter, Modus, Sondercodes und Uhrzeitformat an der Lieferung kontrollieren. Für K2 sind diese Angaben nur Zusatzinformationen zum [ZVE-Tagebuch](https://www.forschungsdatenzentrum.de/sites/default/files/zve_2022_suf_mdr-produkt_v3.pdf). Aktivitäten 524, 947 und die Wegegruppe 92 anhand der [amtlichen Codeliste](https://www.forschungsdatenzentrum.de/sites/default/files/ZVE_Kodelisten_Aktivitaeten_0.pdf) trennen. Tagesgrenze 04 Uhr vor dem Vergleich auf Kalendertage umstellen. Fehlende Randzeiten offen lassen.

## Schicht, Wege und Ort

[SOEP 2023, F104–105](https://www.diw.de/documents/publikationen/73/diw_01.c.970614.de/diw_ssp1525.pdf) erfasst Distanz, Sonderfälle wie wechselnde Einsatzorte und Minuten des einfachen Arbeitswegs. Eine [Zuschlagsfrage 2022](https://www.diw.de/documents/publikationen/73/diw_01.c.928019.de/diw_ssp1376.pdf#page=54) ergibt keinen Schichtkalender. In den geprüften Feldern fehlt die datierte Kette aus Dienstbeginn und -ende, Bringweg, Rückweg und möglichen Wechseln zwischen Einrichtungen. **Stundensummen reichen für Zeitfenster nicht aus.**

**Probe Z1.** Fünf Tage Dienst von 8.20 bis 14.20 Uhr, 20 Minuten hin und 40 zurück, ergeben 8 bis 15 Uhr Bedarf. Genau dieses Angebot deckt alles. Beginnt derselbe Dienst eine Stunde später, fehlen trotz gleich langer Wochen 300 Minuten. Bei unbekanntem Mittwoch liegt die Lücke zwischen 240 und 660 Minuten. Wege sind im Bedarf enthalten. Private Hilfe wird für K2 gesondert geführt.

[DIW Regionaldaten](https://www.diw.de/de/diw_01.c.683748.de/regionaldaten.html) dokumentiert das Bundesland im Standardbestand, erweiterte Vertragsanforderungen und den Zugang zu Gemeinde- und Postleitzahlmerkmalen nur am DIW Berlin. Bundesländer aus KiBS und SOEP liefern keine individuellen Routen. Auch ein regionaler Mittelwert belegt keine Erreichbarkeit. Für eine spätere Prüfung müsste eine autorisierte Stelle lokal Fahrt- und Umstiegsminuten nach Verkehrsart, Richtung, Wochentag und Fahrplanstand ableiten und unvereinbare Wechsel kennzeichnen. Keine Adressen, Wegeprofile oder Identifikatoren im Projekt. Ohne erlaubte Zuordnung bleibt der Weg unbekannt.

## Feldliste und Informationsschluss prüfen

Im Projektstamm mit Python 3.9 oder neuer ohne Netzwerk ausführen.

```sh
python3 -B pilot/a3/pruefen.py
python3 -B pilot/a3/pruefen.py --json
python3 -B pilot/a3/pruefen.py --referenz S2-WG
python3 -B -m unittest discover -s pilot -p 'test_a3*.py'
```

[pruefen.py](pruefen.py) verbindet per P03-ID alle 20 Zeilen für 15 Indikatoren und zwölf Produkte. In **eingaben** steht links der lokale Begriff, rechts das Quellfeld oder die genaue Tabellen- oder Fragebogenstelle. Tabellen und Papierfragen sind keine importierbaren Variablennamen. **--json** ergänzt Einheit, Gewicht, Nutzungsrecht, Freigabeanforderung, Umgebung und Verknüpfungsgrenzen für den heutigen Prüfstand. Die älteren Hinweise aus P03 bleiben als Herkunft erkennbar. Zuständigkeit und Ausgabeprüfung für alle Zeilen regeln die [Entwürfe](anfragen.md).

**--referenz** prüft ausschließlich die bis einschließlich 22.02.2025 öffentlich dokumentierten Veröffentlichungsdaten aus P03. Unbekannte oder spätere Veröffentlichung sperrt die Auswahl auch bei früherem Bezugsjahr. Beispielsweise scheitert `--referenz S2-PASS`. Für frühere Informationsschlüsse akzeptiert die Python-Funktion `referenz` ein früheres Datum. Keine Freigabe von Datensätzen, späteren Revisionen oder Modellparametern. Vor einem echten Rücktest müssen A und B die damalige Fassung mit Archivbeleg und Prüfsumme bestätigen. Eine neue Quelle oder Lieferung erfordert eine neue Zuordnung und eine erneute Prüfung.
