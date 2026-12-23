# Daten, Zuordnung und Grenzen

[Ergebnisse](README.md) · [Aufbau der Haushalte](modell.py) · [Berechnung und Kontrollen](pruefen.py) · [Tests](../test_bevoelkerung.py)

## Datenstand und Nutzungsumfang

Verwendet werden ausschließlich veröffentlichte Tabellen des Statistischen Bundesamts, Fachserie 15, EVS 2018. Die Impressen auf Seite 1 gestatten die Weiterverbreitung mit Quellenangabe. Wir verwenden Tabellenauszüge, eigene Berechnungen und synthetische Profile. Es wurden keine geschützten Einzeldaten importiert. Für jede spätere Einzeldatenquelle bleiben Zugang, Zweck, Bearbeitungsort, Verknüpfungsrechte und zulässige Ausgaben vor Import mit [#17](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/17) zu belegen.

| Quelle und Fassung | Gegenstand | Übernommene Felder |
|---|---|---|
| [Heft 4, April 2020, Korrektur November 2020](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Konsumausgaben-Lebenshaltungskosten/Publikationen/Downloads-Konsumausgaben/evs-einnahmen-ausgaben-privater-haushalte-2152604189004.pdf?__blob=publicationFile&v=4#page=99) | Private Haushalte, 2018, Monatsmittel in Euro | Tabellen 6.1, 6.4, 6.9, 6.10 und 6.15, Zeilen 1, 2, 3, 8, 11, 17, 19, 35 und 43. Kinderverteilung aus 6.5–6.7 und 6.11–6.14, Zeile 2. Tabelle 1.3 für Randwerte. |
| [Heft 5, Mai 2020, Korrektur Oktober 2021](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Konsumausgaben-Lebenshaltungskosten/Publikationen/Downloads-Konsumausgaben/evs-aufwendung-privater-haushalte-2152605189004.pdf?__blob=publicationFile&v=4#page=115) | Gleiche Gliederung, monatliche Konsumausgaben in Euro | Dieselben Typen und Klassen, Zeilen 4, 13 und 72. Gesamtwerte und Einkommensränder aus 1.3. |
| [Heft 2, April 2019](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Vermoegen-Schulden/Publikationen/Downloads-Vermoegen-Schulden/evs-geld-immobilienvermoegen-schulden-2152602189004.pdf?__blob=publicationFile&v=5#page=30) | Bestände am 01.01.2018, Beträge in 100 €, Hochrechnung in Tausend | Tabellen 1.3 und 1.5, Zeilen 2, 21, 25, 28, 29 und 47. Haus- und Grundbesitz aus 4.3 und 4.5, Zeile 3. |

Die Dateien [zellen.csv](zellen.csv), [kinder.csv](kinder.csv), [raender.csv](raender.csv) und [bestand.csv](bestand.csv) enthalten die Ausgangswerte. S4 und S5 nennen die erste Seite der jeweiligen Doppelseite. Die Eigentümerzahlen zu S2 30 bzw. 34 stehen auf Seite 78 bzw. 82. Kennzeichnungen der Quelle bleiben erhalten. „/“ bedeutet keine Angabe, „–“ steht für nichts vorhanden, Klammern markieren eine eingeschränkte Aussagekraft. Ein geklammerter negativer Betrag bleibt negativ.

Die Stichprobe richtet sich an private Haushalte in Deutschland. Personen in Einrichtungen und regelmäßig mindestens 18.000 € monatlich netto erzielende Haushalte sind nicht abgedeckt. Die unterste Klasse umfasst auch Werte unter null. Die Kennung 0 steht für unter 900 €, die Kennung 5000 für die offene obere Klasse. Die Bestandsbefragung hat 55.711 erfasste Haushalte, die laufende Rechnung 52.782. Die Einkommensklassen des Bestands beruhen auf Selbsteinstufung und schließen laut Fußnote Landwirte aus. Ihre Gewichte werden separat normiert. Alle Angaben bleiben in damaligen Euro. Das ist keine Fortschreibung auf das Wahljahr.

## Ein gemeinsamer Datensatz

1. **Einkommensklasse und Typ** bilden den gemeinsamen Schlüssel. Voraussetzung sind dieselben Kategorien in Heft 4 und 5. Wir übernehmen nur Kombinationen mit Gewicht. Keine Rekonstruktion unterdrückter Kleingruppen aus Differenzen. Die Spalte `Erfasst` zählt Befragte, `Tausend` gibt das gerundete Hochrechnungsgewicht an. Die Profilgewichte multiplizieren dieses mit 1.000. Die vielen angezeigten Stellen beim Aufteilen sind rechnerische Einheiten und keine entsprechende Messgenauigkeit.
2. **Kinder unter 18** werden bei Familien anhand der nach Typ und Einkommen ausgewiesenen Kinderzahlen aufgeteilt. Die höchsten Kategorien bleiben 3+ beziehungsweise 4+. Verbleibende Masse bei unterdrückten Untergruppen trägt „Anzahl offen“. Geringe Rundungsdifferenzen werden proportional nach größten Resten verteilt. Alleinlebende und Paare ohne Kinder erhalten 0. Bei sonstigen Haushalten bleiben die Familienverhältnisse offen. Die Erwachsenen- oder Kinderzahl bestimmt hier keine Steuerfreibeträge.
3. **Einnahmen** bleiben innerhalb jeder Ausgangsgruppe gleich. Das sonstige Brutto ist der Rest nach Erwerb, Vermögenseinnahmen und öffentlichen Transfers. Wenn ein Bestandteil fehlt, bleibt auch der Rest leer. Vermögenseinnahmen enthalten unter anderem zugerechnete Mieten. Sie sind keine Bemessungsgrundlage für eine Kapitalsteuer. Der Saldo aus Brutto und Netto umfasst Abzüge und Zuschüsse. Das ausgegebene Netto enthält die Transfers bereits. Kindergeld einschließlich Kinderzuschlag ist ein Gruppenmittel und kein individueller Anspruch.
4. **Ausgaben** werden dem gleichen Profil zugeordnet. Wohnen einschließlich Energie und Instandhaltung sowie Nahrung einschließlich alkoholfreier Getränke sind im Konsum enthalten. Wir ziehen beide nicht nochmals ab. Der Nettoüberschuss nach Konsum darf negativ sein. Wir unterstellen weder eine neue Schuld noch eine Deckung aus Rücklagen.
5. **Unveränderliche Kennungen** verbinden in der jeweiligen Variante die [Haushalte](ergebnisse/haushalte.csv) mit ihren [Ranggewichten](ergebnisse/raenge.csv). Die Kennung enthält Typ, Klasse, Kinderkategorie, Vermögensprofil und den modellierten Bezugsstatus (1, 0 oder x für offen). Varianten mit anderer Aufteilung werden auf Gruppenebene verglichen. Für Reformen innerhalb einer Variante bleiben die Ausgangsprofile fest.

## Wie die Vermögenswerte zugeordnet werden

Aus den beiden Einkommensverteilungen bilden wir kumulierte Gewichtsintervalle. Jeder laufenden Einkommensklasse wird das nach Überlappung gewichtete Mittel der Bestandsklassen zugeordnet. Diese Brücke unterstellt vergleichbare Rangpositionen. Die ursprüngliche Eigeneinstufung eines bestimmten Haushalts ist unbekannt.

Die Zielwerte für Geldvermögen, Immobilien und Gesamtschulden werden getrennt angepasst. Die Zeilensummen ergeben sich aus dem jeweiligen Mittel je Typ mal seinem Gewicht im Modell. Die Spaltensummen folgen aus dem Rangmittel je Einkommensklasse mal dem Klassengewicht. Ein gemeinsamer Faktor pro Komponente bringt die Summe der Spalten auf die Summe der Zeilen. Eine iterative proportionale Anpassung skaliert abwechselnd beide Ränder. Sie bricht nach 250 Durchläufen ohne Konvergenz ab. Die relative numerische Toleranz ist 10⁻¹⁰. Die Varianten „nur Typ“ und „nur Rang“ lassen jeweils eine Verknüpfung weg.

Die Wahrscheinlichkeit von Haus- und Grundbesitz beginnt beim entsprechenden Rangwert. Wir verändern die Chancen p/(1−p) innerhalb eines Haushaltstyps um einen gemeinsamen Faktor, bis die mittlere Eigentümerquote des Typs passt. Dafür genügen 60 Bisektionsschritte. Grundbesitz umfasst auch andere Immobilien als die eigene Wohnung.

**Frei gewählte Streuung innerhalb der Zelle.** Die relativen Faktoren jeder Spalte werden durch ihren gewichteten Mittelwert geteilt. Dadurch bleiben die angepassten Komponentenmittel bis auf Euro-Rundung erhalten.

| Profil | Anteil innerhalb des Eigentumsstatus | Geld | Immobilien | Schulden |
|---|---:|---:|---:|---:|
| 0 · ohne Grundbesitz | 20 % | 0 | 0 | 0,2 |
| 1 · ohne Grundbesitz | 80 % | 0,35 | 0 | 0 |
| 2 · mit Grundbesitz | 80 % | 0,85 | 0,75 | 1,8 |
| 3 · mit Grundbesitz | 20 % | 4 | 2 | 0,6 |

Das Nettovermögen ist Geld plus Immobilien abzüglich Schulden. Die Gegenprobe „gleiche Werte je Status“ beseitigt die willkürliche Streuung innerhalb beider Eigentumsgruppen. Die [Mediane](ergebnisse/vermoegen.csv) wurden nicht zur Anpassung verwendet. Sie sind bereits bekannt, stammen aus derselben Erhebung und sind keine unabhängigen Prüfwerte. Die auf 100 € gerundeten Komponenten können vom separat gerundeten Nettowert abweichen. Aus diesen Profilen dürfen weder eine Quote überschuldeter Haushalte noch Belastungen der reichsten 1 oder 0,1 % abgeleitet werden.

## Wie aus einem Transfermittel eine Bezugsannahme wird

Wir modellieren als einzelne Leistungsart ALG II und Sozialgeld zusammen, entsprechend Zeile 17. Alle anderen öffentlichen Zahlungen bleiben im Gesamtwert. In 13 von 35 verwendbaren Gruppen fehlt der Einzelbetrag. Dort bleibt der Status offen. Ein Strich in der Quelle wird dagegen als Null behandelt.

Für einen veröffentlichten positiven Mittelwert M setzen wir den Betrag B je beziehendem Haushalt als Minimum aus 900 € und den öffentlichen Transfers abzüglich des ausgewiesenen Kindergeldmittels an. Falls das Kindergeld nicht ausgewiesen ist, begrenzt nur der öffentliche Gesamtbetrag die Zahlung. Der unbekannte Kindergeldbetrag bleibt in den Daten offen. Die Bedingung 0 ≤ M ≤ B wird geprüft. Die angenommene Bezugsquote beträgt M/B. Ganzzahlige Gewichte werden nach größten Resten verteilt.

In der Basis werden in jeder Kinderkategorie zuerst die Profile mit geringstem Nettovermögen berücksichtigt. Die Gegenprobe verteilt denselben Umfang proportional zum Gewicht. Weitere Varianten begrenzen den Zahlbetrag auf 500 bzw. 700 €. Der verbleibende öffentliche Transfer verändert seine Zusammensetzung, während sein Gesamtbetrag fest bleibt. Die Zusatzannahmen ersetzen keine Prüfung von Bedarfsgemeinschaft, Vermögensfreibetrag, Antrag, Wartezeit, Sanktion oder Bezug mit PASS und Verwaltungsstatistik. Eine Zuordnung der anderen Transferarten zu Personen ist noch offen.

## Verteilung und Warenkorb

Die Dezile beruhen auf dem monatlichen Haushaltsnetto vor jedem Eingriff ohne Bedarfsgewichtung. Gleichstände an einer Grenze werden proportional nach Teilgewichten aufgeteilt. Bei gleichen Rundungsresten entscheidet die Kennung. Jeder Eintrag der Rangtabelle ist nur mit seinem Teilgewicht zu zählen. „Rang nach Klasse“ behandelt alle innerhalb einer Einkommensklasse als ranggleich. Die [Kreuztabelle](ergebnisse/gruppen.csv) zeigt auch unbesetzte Kombinationen. Ein Modellgewicht von null belegt nicht, dass die Gruppe in der Bevölkerung fehlt. Max_Zelle_pct und Max_Profil_pct messen die größte Gewichtsdominanz innerhalb der Auswertung. Echte Einzelgewichte und effektive Stichprobengrößen lassen sich daraus nicht ermitteln.

Die Funktion `warenpositionen` nimmt je Profil eine bereits klassifizierte Liste eindeutiger Warenpositionen in Cent an. Erfasste, ausgeschlossene, unklare und fehlende Beträge bleiben getrennt. Unklare Positionen zählen nur in der weiten Variante. Bei unvollständiger Summe oder fehlendem Betrag bleibt der Teilkorb unbekannt. Die Preisprobe setzt ausdrücklich 50 oder 100 % des Nahrungsaggregats als hypothetischen Teilkorb ein. Sie hält Mengen fest, verwendet 0, 50 oder 100 % Weitergabe und prüft je Gruppe die Identität aus Preisvorteil plus Nettoerlösänderung gleich Steuerausfall. Die Cent-Rundung pro Haushaltskorb kann kleine Restbeträge erzeugen. Der Anteil am Konsum ist das Verhältnis der gewichteten Summen.

## Vor einer Freigabe

Mit [#41](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/41) vor Öffnung neuer Prüfwerte Stichprobe, Gruppengrenzen, größte zulässige Gewichtsanteile, Mindestfallzahlen, Toleranzen und Abbruchregeln dokumentieren. Unabhängige Kreuztabellen zu Einkommen, Typ, Konsum und Bezug sowie das tatsächliche Erhebungsdesign prüfen. Alle Tabellen hier sind Entwicklungsdaten. Ohne solche Prüfungen bleiben Aussagen über die reale Bevölkerung, Unsicherheitsintervalle und vollständige Programmwirkungen gesperrt.

**Dateikontrolle** mit SHA-256 der verwendeten PDF-Ausgaben.

```text
5567fb332d56e4dd4a587f143e6a60eec68c3e0e22caa8648785bde229a49cf4  Heft 2
ca43ac6eea91804b2a68d25e4e0e25fa70ab1091780ebdd60aa6aaf780fde613  Heft 4
a58a44aed239ef94a5082aa6f284e02a01f15f6744dc0ccf9cbb5123102687b0  Heft 5
```
