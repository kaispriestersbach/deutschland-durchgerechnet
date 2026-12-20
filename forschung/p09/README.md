# P09 · Vom Dienstplan zur Betreuungslücke und vom Lohn zur Bilanz

[Auftrag #39](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/39) · [Datenvertrag](vertrag.json) · [Rechnung](modell.py) · [Prüfung](pruefen.py) · [Tests](../test_p09.py)

**Fassung 1 vom 20.12.2026.** Der künstliche Prüffall P09-01 verbindet einen Modelljob, zwei Einrichtungen, zwei Anbieter und einen festen öffentlichen Etat. Die beiden Einrichtungen liegen in benachbarten Orten. Wir prüfen, wie ein Modell Personalverlagerungen, Zeit und Zahlungen weitergibt. Alle Werte sind konstruiert. Die Auswirkungen eines realen Programms bleiben offen.

## Vertrag für das Szenarienpaar

Basis und Reform lesen denselben Startzustand, dieselben Personen und denselben äußeren Pfad. Der historische Informationsschluss ist der 22.02.2025. Der Modellstart T am 01.01.2026 ist eine Annahme. Der Kalender umfasst 13 Monatsstände von T bis T+12 einschließlich. Alle Geldbeträge stehen in ganzen Cent zu konstanten Preisen von 2025. Für den Test bleibt der Preisindex 100. So fallen nominaler und preisbereinigter Wert zusammen. Das erlaubt keine Übernahme in einen Lauf mit Inflation ohne eigene Umrechnung.

Die gemeinsame Hülle in [vertrag.json](vertrag.json) liefert Kennung, Fassung, Stand, Informationsschluss, Preisjahr, Geltungsbereich und Herkunft für jede Teilgröße. Unter `schnittstellen` stehen je Größe in dieser Reihenfolge Lieferant, Einheit und Übergabezeit. Die Kombination aus Paar, Fassung, Arm, Variante, Monat, Objekt und Größe bezeichnet einen Wert eindeutig. Ein späterer Export muss diese Angaben mitführen. Ein JSON-Wert `null` für eine gesperrte Wirkung bleibt fehlend. Bei der Basisregel bedeutet `untergrenze_cent: null` nur, dass kein zusätzlicher Lohnschritt getestet wird.

| Stufe | Zustand und Übergabe | Grenze |
|---|---|---|
| Ausland | Exportnachfrage, Import- und Energiepreisindex je 100, Zinsänderung 0 Basispunkte, Reaktion der Handelspartner aus. Für alle Monate identisch. | Ein abweichender externer Pfad erfordert ein neues Paar. Die isolierte Marktprobe ändert keinen Weltmarktpreis. |
| Umsetzung | [P08](../p08/README.md) liefert die Lohn- und Zeitbeispiele. Nur die Reform setzt 15 Euro, 20 Zusagen, zusätzliche Schichten und den Modellzuschuss. | Gleichbleibende Stunden, vollständige Abrechnung und Besetzung wie angegeben sind Annahmen. |
| Bestand und Vergabe | Die Personalplanung meldet Plätze erst ab Dienstantritt. Die Vergabe liefert eine Liste eindeutiger Kinder. | Die Verbundbilanz folgt [P06](../p06/README.md). Andere Gebiete, Ersatzkräfte und zusätzliche Reserven fehlen. |
| Person und Haushalt | Ein Job der Ausgangsperson bestimmt das abgerechnete Brutto L1. K1 zählt die Lücke je Kind in der ursprünglichen Gruppe. | Der Job ist keinem Kind zugeordnet. Aus freier Zeit folgt keine neue Arbeitsstunde. Es gibt keine zusätzliche Einkommensbuchung. |
| Staat und Anbieter | Förderstelle und Haushaltsplanung melden Zuschuss und verbleibenden Auftrag. Der Kontenabgleich prüft beide Seiten jeder Zahlung. | Der Ausschnitt enthält keine Steuer-, Beitrags- oder Nettoauskunft. S2 und subjektive Wirkungen bleiben offen. |

## Übergabe 1 · Personal, Zuteilung und Zeit

20 Kinder haben vor Beginn jeweils 300 Minuten ungedeckten Bedarf pro Woche. An fünf Tagen wird 8–15 Uhr benötigt. Das bisherige Angebot deckt 7–14 Uhr, das passende 8–15 Uhr. Am Wochenende besteht hier kein Bedarf. Vier weitere Kinder im Nachbarort starten mit passenden Zeiten. Diese vier gehören nicht zur Ausgangsgruppe mit Lücke. Verliert der Nachbarort das passende Fenster, bleibt dort im Beispiel die frühere Lage von 7–14 Uhr als Ersatz.

| Zeitpunkt | Passende Plätze im Ausbauort | Im Nachbarort | Zusätzlich im Verbund | Offene Anmeldungen im Ausbauort | K1 im Ausbauort |
|---|---:|---:|---:|---:|---:|
| Basis, alle Monate | 0 | 4 | 0 | 20 | 300 min |
| Reform, Januar bis April 2026 | 8 | 4 | 8 | 12 | 180 min |
| Reform, ab Mai 2026 | 12 | 0 | 8 | 8 | 120 min |

**Handrechnung für die Zielwoche ab 06.07.2026.** Die zweite Schicht tritt erst im Mai an. Vier ihrer Plätze entstehen durch Verlagerung. Der Verbund gewinnt höchstens `min(20, 12) − 4 = 8` passende Plätze. Im Ausbauort bleiben `(12 × 0 + 8 × 300) / 20 = 120` Minuten pro Kind offen. Die Änderung beträgt −180 Minuten. Im Nachbarort entstehen zusätzlich 4 × 300 = 1.200 ungedeckte Minuten. Über beide Orte zusammen ergibt sich ein Rückgang von 3.600 − 1.200 = 2.400 Minuten pro Woche. Das ist eine eigene Summe. Der Nenner von K1 bleibt 20.

Die Messung verwendet die [Zielwoche aus P04](../p04/betreuung.md) und die [Einheiten aus P07](../p07/README.md). Die vierte und sechste Monatsstufe dürfen trotz gleicher Kapazität zeitlich nicht vertauscht werden. Das Modell kennt die verfügbaren Fenster. Anwesenheit, informelle Hilfe und veränderte Arbeitszeiten sind ungeprüft.

### Drei ausführbare Wege und die Zuteilung nach ODD

1. **Einfach** summiert zu jedem Stichtag alle schon fälligen Änderungen neu und vergibt nach aufsteigender Kennung.
2. **Bestand** übernimmt den Vormonat und bucht nur neue Zugänge und Abgänge. Die Reihenfolge bleibt gleich.
3. **ODD** verwendet dieselben Bestände und ein einmaliges Los unter gleichrangigen Kindern. Die Beschreibung folgt den sieben Elementen des [ODD-Protokolls von Grimm und Kollegen](https://www.jasss.org/23/2/7/7.pdf#page=1).

| Element | Festlegung der künstlichen Zuteilung |
|---|---|
| Zweck und Prüfmuster | Keine Mehrfachzuteilung, keine Überbelegung und gleiches Gruppenmittel wie in der einfachen Rechnung bei identischen Bedarfen. |
| Akteure, Zustand, Maßstab | 20 Kinder mit Kennungen 0–19 und je einem stellvertretenden Haushalt, eine Vergabestelle, zwei Standorte. Zustand je Monat sind verfügbare Plätze, Reihenfolge und Reservierungen. Die Nachbargruppe wird als Bestand geführt. |
| Ablauf | Dienstantritte buchen, Abgänge im Herkunftsort abziehen, der Reihe nach anbieten, bei Annahme einen Platz reservieren, Lücken und Zahlungen ermitteln. |
| Interaktion, Information und Zufall | Die Vergabe kennt Kapazität und Rang. Der Haushalt kennt das Fenster und den Bedarf. Haushalte konkurrieren um dieselben Plätze. Kein Lernen oder strategischer Tausch. Ein lokaler Python-Zufallsgenerator mit Startwert 37 mischt die Reihenfolge einmal vor T. |
| Initialisierung | Alle gleich priorisiert, im Ausbauort zunächst kein passendes Fenster. Dieselbe Reihenfolge gilt für Basis und Reform und bleibt über die Monate erhalten. |
| Eingaben | Ausschließlich das Szenarienpaar. Keine beobachtete Annahmequote, keine geschätzte Wartezeit. |
| Teilregeln und Ende | Nur ein vollständig passendes Fenster wird akzeptiert. Nach Vergabe aller verfügbaren Plätze oder Prüfung aller 20 Anmeldungen endet die Runde. Eine spätere Kapazitätserweiterung verlängert die bestehende Liste. |

Im Test erhalten nach Los zunächst die Kinder 13, 18, 0, 15, 9, 3, 5 und 6 ein neues Fenster. Ab Mai kommen 4, 14, 10 und 17 hinzu. Die einfache Reihenfolge bedient zunächst 0–7 und später 0–11. Das Gruppenmittel ist hier in allen Varianten gleich. Bei unterschiedlichen Bedarfen wäre das separat zu prüfen.

## Übergabe 2 · Abrechnung, Förderung und Gegenbuchung

Bei 6.000 bezahlten Minuten pro Monat ergeben sich für [L1 im Januar 2027](../p04/lohn.md) in der Basis `6.000 × 1.350 / 60 = 135.000` Cent. In der Reform sind es `6.000 × 1.500 / 60 = 150.000` Cent. Die Differenz von 150 Euro erreicht das Bruttokonto. Der Betrieb bucht die Gegenposition. Die Löhne sind hier in jedem Monat gleich.

Pro zugeteiltem neuem Fenster zahlt der Staat im Beispiel monatlich 100 Euro aus einem festen Etat von 1.200 Euro. Der Rest fließt an einen alternativen Anbieter. Der Zuschuss ist ein frei gewählter Rechenbetrag. Kosten je Betreuungsplatz und die Finanzierung realer Schichten bleiben ungeklärt.

| Ausschnitt, Euro pro Monat | Basis | Reform bei T | Reform bei T+6 |
|---|---:|---:|---:|
| Betrieb | −1.350 | −1.500 | −1.500 |
| Haushalt, Brutto | +1.350 | +1.500 | +1.500 |
| Staat | −1.200 | −1.200 | −1.200 |
| Einrichtungsträger | 0 | +800 | +1.200 |
| Alternativanbieter | +1.200 | +400 | 0 |
| **Rest aller Konten** | **0** | **0** | **0** |

Das Staatskonto weist jeweils 1.200 Euro Ausgaben aus. Die Änderung ist null, weil die andere Leistung vollständig oder teilweise verdrängt wird. Ein zweiter Lohnimpuls von außen, ein fehlender Gegenbeleg oder ein negativer Restetat sperrt den Lauf. Die einfache Bilanz erfasst ausschließlich diese drei Zahlungsarten.

## Sechs isolierte Marktproben

Alle drei Modellannahmen übernehmen für T+6 dasselbe finanzierte Paar. Die 1.200 Euro Umschichtung erzeugen in dieser künstlichen Prüfung zwölf Einheiten Nachfrage im Zielmarkt. Beim Alternativanbieter entfallen **in jeder Zeile zwölf Auftragseinheiten**. Eine Impulseinheit je 100 Euro ist eine Testkonvention. Sie beschreibt die Verschiebung von Aufträgen. Die Marktprobe ist keine zweite Auszahlung. Das Preisexperiment betrifft einen separaten Modellmarkt und wird nicht auf die nominell festgelegte Förderung zurückgespielt.

| Annahme | Freie Menge | Zusatzproduktion | Preisänderung je Einheit | Offene Nachfrage | Verdrängte andere Nachfrage im Zielmarkt |
|---|---:|---:|---:|---:|---:|
| Statisch | 12 | 0 | 0 € | 12 | 0 |
| Statisch | 4 | 0 | 0 € | 12 | 0 |
| Nachfrage bei festem Preis | 12 | 12 | 0 € | 0 | 0 |
| Nachfrage bei festem Preis | 4 | 4 | 0 € | 8 | 0 |
| Markträumung | 12 | 12 | 0 € | 0 | 0 |
| Markträumung | 4 | 4 | +8 € | 0 | 8 |

Statisch bleiben Menge und Preis unverändert. Bei festem Preis reagiert die Menge höchstens bis zur freien Kapazität. Bei Markträumung weicht zusätzlich pro Euro Preisanstieg eine Einheit anderer Nachfrage aus. Für diesen Test wird hinreichend ausweichfähige Nachfrage angenommen. Damit gilt in jeder Zeile **Zusatzproduktion + offene Nachfrage + verdrängte Nachfrage = 12**. Die Mengen des Alternativanbieters werden separat ausgewiesen. Eine Wohlfahrtssumme über verschiedene Leistungen ist daraus nicht ableitbar.

Im [Datenvertrag](vertrag.json) sind für alle Varianten L1, K1, Dritte, Platzbilanz, offene Anmeldungen, Förderbetrag, verbleibender Etat, Staatskonto und Kontenrest gleich definiert. Die isolierten Marktproben führen dieselben Prüfwerte mit. Reale Makroausgaben stehen für beide Erweiterungen auf `null`. Der [Modellvergleich P02](../p02/README.md) ordnet [PANTA RHEI](https://downloads.gws-os.com/2020_11_27_cc_43_2020_politikinstrumente-klimaanpassung.pdf#page=59), [QUEST](https://web.jrc.ec.europa.eu/policy-model-inventory/explore/models/model-quest/) und [ENV-Linkages](https://www.oecd.org/en/publications/investing-in-climate-for-growth-and-development_16b7cbc7-en/full-report/modelling-framework-for-the-oecd_e403ed47.html) als methodische Referenzen ein. Die Marktprobe repliziert keines dieser Modelle. Preisreaktion, Handelsverflechtung, Geldpolitik und Verhaltensänderungen benötigen eigene Daten und Prüfungen. Es gibt keine Modellgewichte.

## Wann die Rechnung stoppt

- Eine abweichende Zeitachse, eine fremde Einheit, ein zusätzlicher Außenpfad, unzulässige Bestände oder eine unausgeglichene Zahlung verwerfen das Paar. Keine Teilausgabe als gültiges Ergebnis übernehmen.
- Je Monat und Zahlungsart gibt es genau einen Lieferanten. [P06](../p06/README.md) regelt die getrennte Buchung von Gesamt- und Teilwirkungen. Für denselben Job ist nur die integrierte Abrechnung vorgesehen.
- Die Rückkopplung bleibt ausgeschaltet. Die technische Probe prüft nur einen centgenauen skalaren Fixpunkt. Bei höchstens einem Cent absoluter Änderung zwischen zwei aufeinanderfolgenden Werten endet die Schleife. Nach 20 erfolglosen Schritten stoppt sie ohne Ergebnis. Der Testwechsel zwischen 0 und 100 Cent muss scheitern. Die Schwellen sind technische Testwerte, keine Freigabe für eine gekoppelte Mehrgrößenrechnung.
- Bei gescheiterter Erweiterung die Ursache protokollieren und das gemeinsame Paar separat im einfachen Modus neu prüfen. Erst ein erfolgreicher Lauf darf als eigenständige bedingte Rechnung gezeigt werden. Eine fehlende Rechtsgrundlage oder eine offene Finanzierungsquelle wird dadurch nicht geheilt.

## Nachrechnen

Im Projektstamm mit Python ab 3.9 ausführen. Die Prüfung kontrolliert beide Übergaben gegen die Handwerte, sämtliche Monatsbestände und die sechs Marktproben. Die Tests verändern absichtlich einzelne Eingaben.

```sh
python3 forschung/p09/pruefen.py
python3 forschung/p09/vergleich.py
python3 -m unittest discover -s forschung -p 'test_p09*.py'
```

Der zweite Befehl erzeugt den [Vergleich als JSON](vergleich.py). Für jede berechnete Größe enthält er Basispfad, Reform und Differenz, für gesperrte Erweiterungen den Status und leere Werte. Nicht ganzzahlige Mittel erscheinen als Bruch.
