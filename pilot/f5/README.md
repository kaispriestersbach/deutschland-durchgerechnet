# F5 · Was kann eine unabhängige Stelle jetzt prüfen?

[Auftrag #25](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/25) · [Bestand](bestand.json) · [Prüfer](pruefen.py) · [Zeitprüfung H2](h2.py) · [Leerer Prüfbogen](votum.md) · [Tests](../test_f5.py)

**F5.2 vom 20.12.2026 ist eine interne Vorbereitung.** Vier historische Berichte sind technisch wiederholbar. Die fachliche Übergabe von F4 fehlt in diesem Stand. Eine externe Stelle hat noch keine Replikation dokumentiert. Es gibt keine Entscheidung über den Freigabeumfang, keine Veröffentlichung und keine hinterlegte Prognose. Auch eine erfolgreiche technische Wiederholung hält alle sechs Bereiche gesperrt.

## Den Stand identifizieren und nachrechnen

Die 64 Dateien beruhen auf den historischen Vorarbeiten mit einem Nachtrag. [F5.1](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/e36e5449749713d0e30efe016ff80e508875c49b/pilot/f5) sichert den alten Stand. F5.2 ersetzt ausschließlich die drei im Nachtrag benannten E1-Dateien wegen der [Berichtigung der Altersgruppe](../e1/README.md). Die vier Sollberichte und die übrigen 61 Dateien bleiben unverändert. Grundlage sind die [historischen Vorarbeiten](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/6ff7bac9c3859b3fca43b522bce110e2ed272361) mit Quellstand `6ff7bac9c3859b3fca43b522bce110e2ed272361`. Die F5-Werkzeuge selbst kommen erst danach hinzu. Für die spätere Übergabe muss L zusätzlich die tatsächliche Revision mit F5, die Prüfsummen der Werkzeuge und den autorisierten Umfang getrennt bestätigen. Die jetzige Manifestkennung lautet `5e51c1c14c69aa1836979dd2de24032fff00622efd893b9f9318ae04581107ff`. Sie kennzeichnet die Originalbytes der JSON-Datei. Sie belegt keine Identität oder Hinterlegungszeit.

1. Z klärt die erlaubte Einsicht und Ausgabe. Die Prüfstelle erhält erst danach einen eigenen unveränderten Stand. Vor Ergebniseinsicht sind Unabhängigkeit, Vergleichsgruppen, eigene Sollrechnungen und deren Quellen im [Bogen](votum.md) zu sichern.
2. In einer getrennten Umgebung Python ab 3.9 mit Standardbibliothek und Zeitzonendaten für Berlin verwenden. Aus dem Projektstamm ausführen. Für die letzten beiden Befehle jeweils eigene unbenutzte Pfade außerhalb des Repos und eine autorisierte Vergleichsdatei verwenden.

```sh
python3 -B pilot/f5/pruefen.py
python3 -B -m unittest discover -s pilot -p 'test_f5.py'
python3 -B pilot/f5/pruefen.py --json > /tmp/f5-eigener-lauf.json
python3 -B pilot/f5/pruefen.py --vergleich /tmp/f5-vergleichslauf.json
```

3. Das Werkzeug prüft die Dateibytes und berechnet die vollständigen Berichte für F1–F3 und F6 neu. SHA-256 der Berichte verwendet UTF-8-JSON, sortierte Schlüssel, keine ASCII-Escapes, keine zusätzlichen Leerzeichen oder abschließenden Zeilenumbrüche. Eine Abweichung im historischen Bestand stoppt den Lauf. Der optionale Vergleich nennt abweichende Berichte und meldet jede Abweichung der Gesamtausgabe mit Exitcode 1. Er übernimmt keine fremden Voten.
4. U wiederholt die fachliche Herleitung aus den Originalbelegen und dokumentiert Abweichungen sowie unzugängliche Schritte. A und B sichten unabhängig. D klärt Dissens, T verfolgt Abhängigkeiten, Z prüft Ausgaben. U bleibt außerhalb von Erstellung, Schlichtung und Entscheidung. L entscheidet danach einzeln und getrennt über Veröffentlichung. Der [Designauftrag P11](../../forschung/p11/README.md), die [Entscheidung P12](../../forschung/p12/README.md) und die [Implementierungsprüfung D-P](../dp/README.md) bleiben eigene Nachweise.

## Prüfauftrag und gesperrte Aussagen

Die Zahlen sind bekannte Kontrollwerte. Eine echte Replikation braucht eigene Herleitungen und, für einen empirischen Nachweis, die jeweils zulässigen Einzeldaten.

| Bereich | Konkrete Gegenrechnung für U | Sperre und Nacharbeit |
|---|---|---|
| [F1](../f1/README.md) | Q25-Rohdifferenzen von 1,105 € pro Stunde und 0,15 Punkten aus den Tabellen nachbilden. Die ursprüngliche Gruppe einschließlich aller Jobs, Abgänge und fehlenden Werte nachverfolgen. | 2015 bleibt Entwicklungsfall. Zeitpunkt der ersten glaubwürdigen Ankündigung und historische Datenfassung für Januar 2016 offen. |
| [F2](../f2/README.md) | Die bekannte Fortschreibung für 2023 ergibt 595.290 − 1.173.550 = −578.260 Haushalte. Absoluter Fehler 49,27 % bezogen auf den Istwert. Reine Haushalte, Teilhaushalte und Zahlungen separat prüfen. | Keine damalige Projektprognose, keine kausale Zurechnung, keine vorab begründeten Toleranzen. |
| [F3](../f3/README.md) | Vier Quotienten aus Tabellen 3 und 4 bilden. Die F-Statistik der ersten Stufe und die abweichenden Q38-Angaben gegenprüfen. | Alle 36 Übertragungen gesperrt. Fehlende Individualdaten, unklare Vergleichbarkeit und Eingriffsunterschiede schließen einen Stundenparameter aus. |
| [F4](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/24) | Erst nach gesonderter Übergabe sieben Programme mit verdeckten Namen, identischen Gegenfällen und gleichem Informationsschluss prüfen. | Keine Aufnahme aus einem parallelen Arbeitsstand. Bei Vorlage neuer Bestand mit F4-Revision, Prüfsummen, Ausgaben, Voten und erneuter Prüfung aller betroffenen Vergleiche. |
| [F6](../f6/README.md) | 11,49 € − 10,45 € ergeben einschließlich beider Grenzen 105 Centwerte. Alle 105 liegen unter 12 €. Beschäftigungsarten, Abgänge und veränderte Minijobgrenzen separat prüfen. | Technisch ausgewertet. Das nahe Juliband ist im Oktober mitbetroffen. Weder der isolierte Julieffekt noch der gesamte Pfad oder der zusätzliche Oktoberschritt sind empirisch bestätigt. |
| H2 | Vorab Verfahren und künstliche Terminproben prüfen. Erst später datenbezogen wiederholen. | Kein ursprünglicher Datenabzug, kein Zeitbeleg, kein Vergleich mit zukünftigen Werten. |

## Rechte und Verantwortung vor jeder Weitergabe

| Material | Jetzt vorgesehen | Noch durch Z, U und L zu belegen |
|---|---|---|
| Eigener Code, Handrechnungen und Dokumente | Lokale interne Wiederholung | Rechteinhaber, Beitragserlaubnisse, Abhängigkeiten, Lizenz und Empfängerkreis jeder Kopie. Aus dem privaten Bestand folgt keine Veröffentlichungserlaubnis. |
| Studien und Parteienprogramme | Quellenverweise, eigene Zusammenfassungen und begrenzte Rechenwerte | Je Original konkrete Fassung, erlaubte Übernahme, Quellenangabe und Ausgabeform prüfen. Keine Original-PDFs oder fremden Datensätze im Übergabebestand. |
| Amtliche Tabellen, Haushaltsunterlagen, künftige GENESIS-Auszüge | Getrennte Nachweise je Datenstand | Je Tabelle Nutzungsbedingungen, Änderungsvermerk, Archivierung, Beleg der Erstverfügbarkeit und Weitergaberecht prüfen. |
| Geschützte Einzeldaten | Kein Zugang oder Export | [E1](../e1/README.md) verlangt zuvor genehmigten Zweck, berechtigte Personen, Umgebung, zulässige Verknüpfungen, Ausgabekontrolle und Löschbeleg. |
| Anschriften, Erklärungen und Originalvoten | Außerhalb des Repos | Beschränkte Zugriffe, Aufbewahrung, Löschung und bereinigte veröffentlichungsfähige Zusammenfassung dokumentieren. |

Laut [P01](../../forschung/p01/register.json) sind Auftraggeber, Geld- und Sachmittel, Bedingungen und Rollen ungeklärt. Leere Listen lassen keine Aussage über Interessenkonflikte zu. Vor der Prüfung und bei Änderungen sind Mandate, Beteiligungen, Beratung, Mittel und Einflussrechte mit Zeitraum offenzulegen. Betroffene treten zurück. Unabhängige Vertretungen wiederholen die Schritte. Abweichende Voten bleiben im Original erhalten. Keine Förderung darf die Unterdrückung einzelner Ergebnisse erlauben.

## Gleiche Möglichkeit zur sachlichen Korrektur

**Vorschlag F5-K1 nach [P01](../../forschung/p01/README.md).** Aus [A2](../a2/register.json) erzeugt der Bericht je Programm dieselben drei Prüffelder mit URL, SHA-256 des Hauptprogramms, PDF-Seiten, Lesart und vorläufigem Status. Vor einem Versand muss die Redaktion den vollständigen Kontext und spätere Ergänzungsbeschlüsse separat prüfen. Der [einheitliche Text](votum.md) ist eine unversandte Vorlage. Bisher gab es keine Kontakte.

Alle sieben erhalten nach ausdrücklichem Auftrag denselben Rückkanal und 14 Kalendertage ab gemeinsamem Versandtag. Ende ist der 14. Folgetag um 23:59 Uhr in Berlin. Bei fehlgeschlagener oder offener Zustellung an nur eine Partei entfällt die gemeinsame Frist. Nach Behebung beginnt sie für alle neu. Zustimmung und Schweigen ersetzen keine Prüfung. Ein Vetorecht ist nicht vorgesehen.

Sachliche Fehler in einer damaligen Fundstelle werden am Original und dem Informationsschluss 22.02.2025 geprüft. Spätere Deutungen bekommen eine eigene datierte Quelle. Die ursprüngliche Lesart bleibt als Vorfassung erhalten. Auch abgelehnte und verspätete Hinweise sind mit Begründung zu protokollieren.

**Korrekturprobe.** Ein fehlerhaftes Zitat in F4 sperrt die zugehörigen Belege, Ableitungen, Ansichten und Exporte. Bei unbekannter Reichweite alle Bereiche anhalten, alte Verweise warnen, bei möglicher Offenlegung sofort den Zugang unterbrechen und Z einschalten. Ein kritischer Befund oder eine fehlende Prüfung sperrt die Aussage bis zur Korrektur und erneuten unabhängigen Prüfung. Bei erheblicher Einschränkung den verbleibenden Bereich begründen, Hinweise mit Frist sichern. T reproduziert den alten Fehler und fügt einen Regressionstest hinzu. U prüft die neue Version, L entscheidet erneut. Bei Änderung nach Einsicht sind frische Prüfdaten nötig. Der [P01-Fehlerweg](../../forschung/p01/protokoll.md) verlangt für die bereinigte Historie auch Vorgänger, Konsequenzen und Dissens.

## H2 · Terminierter Verfahrensentwurf

Der [P10-Plan](../../forschung/p10/README.md) nennt den deutschen Nominallohnindex [GENESIS 62361-0013](https://genesis.destatis.de/datenbank/online/statistic/62361/table/62361-0013) mit vorgesehener Basis 2025 = 100. Vollzeit, Teilzeit und geringfügige Beschäftigung jeweils für Q1, Q2 und Q3 2029 bilden neun Zielzellen. Dieser Methodentest erlaubt keine Aussage zur Wirkung einer Partei oder zu allen Ausgangspersonen in L1.

| Berliner Ortszeit | Schritt und Sperre |
|---|---|
| 30.11.2028 | Bis Tagesende verfügbare Fassung für Q1–Q3 aus 2008–2028 archivieren. Je Datei Tabelle, Basis, Bereitstellung, Abruf, Originalbytes und Prüfsumme sichern. Fehlende Zellen, Methodenbruch oder geänderte Basis stoppen diesen Plan. |
| 01.–15.12.2028 | Nach Abschluss der Eingangsfassung spätestens bis Tagesende des 15.12. beide Modelle mit je neun Punkten und 90-%-Intervallen, Referenz, Daten- und Codefassung, Bewertungsplan und Grenzen extern datierbar hinterlegen. Bei Fristversäumnis bleibt nur ein Rückblick. |
| Nach jedem Zielquartal 2029 | Z sichert je Zelle die erste Veröffentlichung mit Zeitpunkt und Ausgabeversion. Keine späteren Werte als Ersatz. |
| 31.03.2030 | Ausschließlich erste Veröffentlichungen prüfen. Wenn Daten fehlen, Lücke und betroffene Gruppen dokumentieren. |
| 30.09.2030 | Die dann verfügbare Fassung getrennt gegen dieselben Vorhersagen prüfen. Keine Überschreibung der Erstauswertung. |

Referenz ist der Vorjahreswert desselben Quartals. Das Trendmodell addiert den Zuwachs von 2027 auf 2028. Der 18. kleinste absolute Fehler aus 19 Vorperioden bestimmt je Gruppe, Quartal und Modell den Radius. Untergrenze mindestens null. P10 berechnet Prognose minus Beobachtung, mittleren absoluten Fehler, mittleren vorzeichenbehafteten Fehler, Trefferquote einschließlich Rand, mittlere Breite und Winkler-Score. Zur Breite kommt das 20-Fache des Abstands außerhalb des Intervalls. Für absoluten Fehler und Score ist der Gewinn der Referenzfehler abzüglich Trendfehler. Drei Quartale pro Gruppe reichen für keinen belastbaren Kalibrierungsnachweis.

Die [Zeitprüfung](h2.py) akzeptiert nur als künstlich gekennzeichnete Proben. Die Tests simulieren Terminverletzungen, vertauschte Gruppen, geänderte Prognosen und vermischte Fassungen. Die echten Felder bleiben leer. Die Uhrzeit einer Testeingabe belegt keinen tatsächlichen Termin. Vor einer echten Anwendung fehlen eine autorisierte Datenübernahme, ein unabhängig bestätigter Zeitnachweis, fachlich begründete P10-Grenzen, ein verifiziertes Erstveröffentlichungsarchiv und ein Leitungsbeschluss. Kein Termin ist als automatische Ausführung eingerichtet.
