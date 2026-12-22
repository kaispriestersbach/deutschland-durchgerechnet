# R0 · Konsolidiertes Regelregister der sieben Wahlprogramme

**Bundestagswahl 2025 · 22. Dezember 2026 · [#79](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/79) · Arbeitsfassung nach dem KI-Abgleich**

[Regelregister](register.csv) · [32 Auslegungsfragen mit Gegenproben](fragen.csv) · [78 Nachträge und 14 Zusatzbefunde](aenderungen.csv) · [7 Programme × 35 Felder](matrix.csv) · [Textteile](spur.csv) · [Bisherige Kennungen](herkunft.csv)

**Erste Entscheidung für die Simulation** ist der gemeinsame Ausgangspfad. Was gilt an welchem Tag schon, was käme durch ein Programm hinzu und wie lange dauert der Übergang? Ohne diesen Bezug kann selbst ein wörtlich bezifferter Vorschlag zu einer falschen Differenz führen. Danach klären wir, welche Personen betroffen sind, welche Ansprüche sich ersetzen und wer die Kosten trägt.

Das Register führt **10.309 Positionen** zusammen. Darunter sind 5.541 Maßnahmen, 3.599 Ziele, 524 Festlegungen zum Erhalt, 506 Ablehnungen und 139 Prüfaufträge. Auch Bedingungen, Alternativen und Kontrollsummen sind enthalten. Die Zahl der Positionen lässt sich weder als Umfang einer Reform noch als Maß für deren Wirkung interpretieren. Die unabhängige fachliche Prüfung und die Freigabe zur Berechnung stehen aus.

## Welche Fragen zuerst zu entscheiden sind

Für die [18 P1-Fragen](../p1/README.md) liegen jetzt Arbeitsvorschläge, Varianten, Datenbedarf und Gegenproben vor. [Referenzszenario und Gegenfinanzierung](../p1/Rahmen.md) zeigen, wie sich die Annahmen auf den Vergleich auswirken. Die [262 Positionen](../p1/positionen.csv) behalten ihre ursprünglichen Kennungen und die offene fachliche Prüfung.

Die Priorität gilt für die jeweils betroffene Aussage. Eine offene Währungsumstellung begrenzt beispielsweise den Vergleich von Geldbeträgen, während sich Verfahrensrechte getrennt prüfen lassen. Die Reihenfolge ist ein fachlicher Vorschlag der KI. Kriterien sind die Abhängigkeit anderer Rechnungen, mögliche Änderungen der betroffenen Bevölkerung, Rechtsfolgen, Verteilungs- und Budgetrisiken sowie Doppelzählungen. Empirische Wirkungsgrößen und politische Bewertungen fließen hier nicht ein.

| Priorität | Wann wir eine Entscheidung brauchen | Leitfragen | Positionen |
|---|---|---:|---:|
| P1 | Vor dem betroffenen Vergleich. Die Auslegung kann den Vergleich unzulässig machen, Ansprüche ändern oder die Bilanz wesentlich verzerren. | 18 | 262 |
| P2 | Vor der Rechnung im jeweiligen Modul. Ausgestaltung, Finanzierung, Kapazität oder tatsächliche Nutzung beeinflussen den konkreten Fall. | 13 | 6.393 |
| P3 | Bei Konkretisierung. Ein Ziel oder Prüfauftrag lässt den Eingriff oder seine Größenordnung offen. | 1 | 3.654 |

**Empfohlene Bearbeitungsfolge für P1** im [Entwicklungsplan](../../../../konzept/Entwicklungsplan-0.3.md). Die Kennungen verweisen auf [fragen.csv](fragen.csv). Dort stehen für jede Frage die Arbeitspakete R0 bis R9, die mögliche Folge eines Fehlers, eine Gegenprobe und das Kriterium für die Abnahme.

| Schritt | Fragen | Vor einer Aussage zu klären |
|---|---|---|
| 1 · Vergleich festlegen | Q01–Q03 | Quellenverfügbarkeit, Rechtsstand und Beginn der Wirkung trennen. Ausgabenrahmen, tatsächliche Zahlung und Finanzierung konsolidieren. Bei einer anderen Währung die Umstellung von Verträgen, Kursen und Preisen belegen. |
| 2 · Betroffene bestimmen | Q04, Q13, Q18 | Wer ist wann aufenthalts- oder leistungsberechtigt? Ein Verfahren, ein Rechtsverlust, ein Leistungsende und eine Ausreise sind verschiedene Ereignisse. Eine Prüfung im Sexualstrafrecht und die Einführung einer Regel getrennt behandeln. |
| 3 · Renten über den Lebenslauf verfolgen | Q05, Q06, Q15, Q16 | Bezugsgröße der Quote, Versicherungsjahre, Eintritt, Weiterarbeit, Mindestbetrag und Steuern bestimmen. Für neue Versicherte Beiträge und spätere Ansprüche erfassen. |
| 4 · Verteilung prüfen | Q07, Q08, Q17 | Vermögen, Erbschaft, Lohn und Kapitalerträge getrennt variieren. Freibeträge, Tarifstufen und Unternehmensvermögen einbeziehen. Die Gruppen vor dem Eingriff festlegen, damit ein Wechsel der Rangfolge die Auswertung nicht verzerrt. |
| 5 · Ansprüche zusammenrechnen | Q09–Q11 | Mindestlohn und anrechenbare Stunden, Transferentzug und Sanktionen getrennt prüfen. Leistungen bei Geburt pro Anspruch mit allen Zahlungswegen abgleichen. |
| 6 · Öffentliche Konten schließen | Q12, Q14 sowie Q02 | Dieselben CO₂-Erlöse nur einmal verwenden. Wohnungen über Konzerngrenzen hinweg eindeutig zuordnen und eine Entschädigung gesondert verbuchen. Offene Finanzierungslücken zeigen. |

Für P2 folgen Gesundheitsversorgung, Bildung, Wohnen, Wärme, Investitionen, Arbeitszeit und Pflege (Q19–Q24), Vereine, Mobilität, Landwirtschaft, Digitales, Außenbeziehungen, Träger und Verfahrensschutz (Q25–Q31). **Sportvereine bleiben sichtbar**. Q25 trennt den Familienbeitrag vom Einnahmeausfall des Vereins, der Platzverfügbarkeit und der tatsächlichen Teilnahme. Aus dem Schulsport der AfD auf S. 163 folgt keine Beitragsänderung. Bei Q32 (P3) fehlt für beschleunigte Baubewilligungen ein belastbarer Zeitgewinn.

**So ist die Zuordnung zu lesen.** Q01 gilt für alle und wird in den Zeilen nicht wiederholt. Q02 bis Q32 sind für 379 ausgewählte Positionen konkret verknüpft, darunter alle 78 Nachträge direkt oder über ihre Bezugsregeln. Mehrere Fragen können dieselbe Position betreffen. Die höchste Dringlichkeit zählt. Die übrigen 9.930 Positionen erhalten eine vorläufige Einordnung nach Art und Wert. Ziele und Prüfaufträge ohne Wert fallen in P3, die anderen in P2. Diese Zuordnung muss vor jeder Modulrechnung am Einzelfall überprüft werden. Ein leeres Feld `Fragen` verweist auf die individuelle oder thematische `Offene_Annahme`. Es bedeutet keine Freigabe.

## Wo die Auslegung das Ergebnis verändert

Die Zahlenbeispiele sind [synthetische Gegenproben](../../../test_regelregister.py) mit bewusst gewählten Eingaben. Sie zeigen, wie empfindlich ein Ergebnis auf die Regelauslegung reagiert. Sie liefern keine Schätzung für Deutschland.

| Programm und Bezug | Übernommene Lesart | Offene Entscheidung oder Gegenprobe |
|---|---|---|
| AfD · S. 102 und 109 · Q04 | Unter „Remigration“ stehen verschiedene Vorgänge. N72 betrifft vollziehbar Ausreisepflichtige, N73 die freiwillige Rückkehr und N05 die im Syrien-Abschnitt benannten Gruppen. Die Einleitung eines Widerrufsverfahrens bleibt separat. | Überschneidungen je Person, Rechtsprüfung, Kapazität und Vollzug klären. Nur ein tatsächlicher Abgang mindert den Bestand. Die Ausgangskohorte einschließlich Ausgereister gesondert auswerten. Auch beim BSW auf S. 37 bleibt der Rückbezug auf Geduldete offen. |
| AfD, BSW, Linke, SPD, Grüne · N71, N75–N78 · Q05 | Rund 70 % des letzten Netto als Auslandsvergleich, mindestens 75 % des durchschnittlichen Erwerbsnettos und 53 % bzw. mindestens 48 % gesetzliches Rentenniveau haben verschiedene Bezugsgrößen. | Die Kennzahlen einzeln ausweisen. Keine der Prozentzahlen unmittelbar mit dem letzten Nettolohn jeder Person multiplizieren. |
| BSW · Q06 | 120 € Erhöhung und eine Untergrenze nach Versicherungsjahren sind gemeinsam zu prüfen. N74 grenzt zusätzlich die Steuerfreiheit ab. | Bei 900 € und 40 Jahren ergeben zuerst Zuschlag und dann Untergrenze 1.500 €, umgekehrt 1.620 €. An der Grenze von 2.000 € zusätzlich einen Euro sonstiges Einkommen testen. |
| BSW · N10 · Q07 | Die Sätze 1 %, 2 % und 3 % ab 25 Mio., 100 Mio. und 1 Mrd. € bilden einen Tarif. | Bei 120 Mio. € steuerlich bewertetem Vermögen ohne weitere Abzüge ergeben sich 1,15 Mio. € bei stufenweiser Belastung oder 2,4 Mio. € auf den Gesamtwert. Beide Varianten offen halten. |
| AfD · S. 21 und 148 · N70 · Q11 | Fünf frühere Einträge führen zu einem Anspruch über 20.000 € je Geburt mit Erstattung oder Gutschrift. Rentenrechte bleiben erhalten. | Vorbeiträge, maßgebliches Konto und Restguthaben klären. Die Wiederholung löst keine weitere Zahlung aus. |
| SPD · S. 26 · N34 · Q11 | Die 18 Monate Elterngeld sind eine Kontrollsumme aus zweimal sechs reservierten und sechs weiteren Monaten. | Parallelen Bezug, Alleinerziehende und unverbrauchte Monate prüfen. Die Gesamtdauer nicht zu den Teilzeiten addieren. |
| Grüne · S. 119 · N24 · Q13 | Neben der Prüfung steht eine Reformabsicht zur Zustimmungslösung. Beide Einträge tragen die Rolle „Auslegung offen“. | Prüfung ohne Änderung und Umsetzung nach Prüfung getrennt behandeln. Keine automatische Rechtsänderung unterstellen. |

## Was aus den beiden Lesungen wurde

Die [Erstlesung A](../README.md) und die [blinde KI-Zweitcodierung B](../zweit/README.md) bleiben als eigene Datenstände erhalten. Die Konsolidierung baut auf den 5.415 Konfliktvoten einschließlich der 77 Nachprüfungen auf. Die drei bereits beteiligten KI-Gruppen ordneten bei 1.633 mehrdeutigen Stellen die Lesarten den Einzelcodes zu. In dieser Phase kannten sie den Vergleich. Die Arbeit ist keine weitere unabhängige Lesung.

1. **Vom Textteil zur Position.** Für 1.606 Stellen enthält [zuweisungen.csv](zuweisungen.csv) die geprüfte Reihenfolge und Aufteilung. [Einzelfälle](einzelfaelle.csv) entscheiden 128 Stellen einschließlich 27 Überschneidungen mit dieser Prüfung. Bei den übrigen Stellen übernimmt das Verfahren eine eindeutige Zuordnung oder den Bestand. [15 gleiche Mehrfachnennungen](doppelt.csv) sind mit einer Hauptregel verbunden.
2. **Vom Nachtrag zur Regel.** In [aenderungen.csv](aenderungen.csv) haben 75 Nachträge ein eigenes Hauptprofil. N17, N62 und N64 verbinden bestehende Regeln zu Hinzuverdienst, Außenwirtschaftsförderung und Bahn. Die 14 Zusatzbefunde sind an den betreffenden Positionen vermerkt. Bei einer Primärregel gilt deren Priorität, sonst die höchste der verbundenen Regeln. Die Spalte `Regeln` enthält auch Querverweise.
3. **Vom Erstprofil zum neuen Stand.** [herkunft.csv](herkunft.csv) führt alle 10.114 früheren Einträge mit ursprünglichem Wert zurück. Von 9.485 Profilen sind 44 jetzt Kontext. [Ankerwechsel](bezuege.csv), [Wiederholungen](wiederholungen.csv) und [ergänzende Textteile](mitlesen.csv) halten den Belegweg fest. Alle 119 möglichen Auslassungen in A und 13 in B haben jetzt eine Hauptstelle.
4. **Vom Profil zur Modellfrage.** Ein passendes Erstprofil bleibt erhalten. Bei geänderter Bedeutung bleiben unsichere Parameter offen. [34 Konkretisierungen](profilfragen.csv) halten ergänzende Modellvorschläge fest. Bei 3.974 Positionen steht bislang nur eine allgemeine Feldfrage, bei 60 Bündeln sind die Teilprofile zu prüfen. Keine dieser beiden Gruppen liegt in P1. Auch P1 enthält vorläufige Modellannahmen.

[spur.csv](spur.csv) behandelt alle 13.882 Textteile. 7.722 sind Hauptstellen, 1.371 Belege oder Kontext mit Regelbezug und 4.608 ohne eigene Regel. Bei **181 Textteilen fehlt ein sicherer Bezug** zu einer Hauptregel, darunter 176 Wiederholungen und fünf Fortsetzungen. Zuerst die 17 Fälle mit P2 prüfen, danach 164 mit P3. Keine dieser Stellen trägt in B einen Maßnahmen- oder Prüfcode. Die fehlenden Verbindungen werden weder durch Satznähe erraten noch als Wirkung null angesetzt.

| Programm | Positionen | Davon Maßnahmen | P1 | P2 | P3 |
|---|---:|---:|---:|---:|---:|
| AfD | 1.167 | 580 | 43 | 752 | 372 |
| BSW | 784 | 353 | 30 | 445 | 309 |
| CDU/CSU | 1.589 | 768 | 36 | 899 | 654 |
| FDP | 1.037 | 608 | 27 | 692 | 318 |
| Grüne | 2.543 | 1.445 | 43 | 1.579 | 921 |
| Die Linke | 1.756 | 1.161 | 57 | 1.269 | 430 |
| SPD | 1.433 | 626 | 26 | 757 | 650 |
| **Gesamt** | **10.309** | **5.541** | **262** | **6.393** | **3.654** |

Die [Matrix](matrix.csv) hat 243 Kombinationen mit eigener Position. Schulsport der AfD ist bei Bildung (BI) erfasst. Währung und Zahlungsverkehr (GA) bleiben für die SPD offen. Es gibt keine fachlich bestätigte Leerstelle.

## Prüfen und weiterarbeiten

- **Kennungen.** Die ID bleibt bei eindeutiger Übernahme möglichst erhalten. `N70` verweist auf einen [Nachtrag](../zweit/nachtraege.csv), `K-spd-026-015.1` auf eine neu gebildete Position. `Textteil` bezeichnet den Hauptanker, `Belege` auch ergänzendes Textumfeld. `Quellen_A` benennt unmittelbar verarbeitete Einträge. `Profil_N` gibt das übernommene Profil an. Aus `Nachträge` allein folgt keine Übernahme aller Parameter.
- **Zahlen.** Ein Fragezeichen bedeutet unbekannt. 379 Positionen enthalten eine Angabe in `Wert`, darunter auch Ziele und Referenzen. Bei elf weiteren stehen Werte separat in `Teilwerte_A`. Angaben im `Zahlenhinweis` können aus dem Umfeld stammen. Einheit, Zeitraum, Geltungsbereich und Funktion der Zahl immer mitprüfen.
- **Prüfweg.** In [fragen.csv](fragen.csv) die Frage wählen, im Register nach der vollständigen Kennung in `Fragen` filtern und die Originalstellen lesen. `Bezüge` kann eine alte oder neue ID, einen Nachtrag oder einen Textteil nennen. Bei Nachträgen die verbundenen Positionen mitprüfen. Q32 gilt nur für die Beschleunigung, die daneben erwähnte Reparatur bleibt eigenständig. Für jede Entscheidung Lesart, fachliche Begründung, Stichtag und Verantwortlichkeit dokumentieren. Unaufgelöste Varianten getrennt rechnen, sofern die dafür nötigen Annahmen belegbar sind. Andernfalls die Aussage offen halten.

Vom Projektstamm mit Python ausführen. Der erste Aufruf vergleicht die fünf abgeleiteten Tabellen byteweise. Nach einer Änderung der Eingaben erzeugt `--schreiben` sie neu.

```sh
python3 forschung/programmauftrag/r0/konsens/register.py
python3 -m unittest discover -s forschung -p test_regelregister.py
```

Für die lokale Leseansicht zuerst den [Lesebogen aus den sieben Originalen](../README.md#reproduzieren-und-unabhängig-prüfen) erzeugen. Danach ausführen und die angezeigte Datei im Browser öffnen.

```sh
python3 forschung/programmauftrag/r0/konsens/register.py --lokal
```

Die Ansicht unter `output/forschung/programmauftrag-2025/r0/konsens/index.html` beginnt mit P1. Sie erlaubt Suche, Filter, den Vergleich mit den Originalstellen und den CSV-Export der Auswahl. Die Originaltexte und diese Ansicht bleiben lokal.
