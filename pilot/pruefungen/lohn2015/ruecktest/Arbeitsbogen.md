# F1 · Arbeitsbogen zur Entscheidung und zur getrennten Abgabe

**Leervorlage zum [Konzept](README.md) · 20.12.2026 · Keine Freigabe**

Für jeden Lauf unter eigener Kennung kopieren. Nur leere Formulare im Repository. Ausgefüllte Teile getrennt, zugriffsbeschränkt und nur nach Genehmigung ablegen. Teil III und IV vor der Öffnung niemals zu einer gemeinsamen Arbeitsdatei zusammenführen. Ein leeres Feld bedeutet offen. Für »entfällt« ist eine Begründung erforderlich.

## I · Nach zehn Arbeitstagen

- Laufkennung, Stand, Bezugsprotokoll, vorherige Fassung und Änderungen …
- Verantwortung L, U, Z, T, A, B, D und unabhängige Zielauswertung jeweils mit Vertretung und Konfliktprüfung …
- Bereits bekanntes Material pro Rolle, insbesondere Studien, Regionen, Tabellen, Zielperioden und frühere Projekte …
- Frühestes glaubwürdiges Signal gemäß Sichtung A / Sichtung B / Entscheidung D, Beleg und Gegenbeleg …
- B, zwölf Vorwerte, Scheintermin, alternative Zuordnungen, Vorwegnahme …
- Quelle je Pflichtfeld aus Abschnitt 3, Fassung, Beleg zur Verfügbarkeit und größte Lücke …
- Was ist kurzfristig klärbar, welche Änderung würde die Forschungsfrage ersetzen? …
- Kosten, Wartezeiten, nächster Termin und Zuständigkeit …

| Prüfung | Urteil vorbereiten / enger fassen / zurückstellen / offen | Beleg und nächster Schritt |
|---|---|---|
| A · Verdienst unter Reform | offen | |
| B · Beitrag der Reform | offen | |
| C · Arbeitszeit und Beschäftigung | offen | |
| C · Lebenszufriedenheit | offen | |

### Fragen für die Datenstellen

**Drei Voranfragen verschickt.** Die folgenden Fragen dienen zum Abgleich der Antworten. Die [allgemeinen Vorlagen](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/dbfe608b6267a29cd91dc7dab5bdb144a6c960a6/pilot/a3/anfragen.md) bleiben Entwürfe. Zunächst nur Metadaten erfragen. Keine Personenlisten und keine Auszüge mit Ergebnissen anfordern.

1. **FDZ der BA im IAB · [Antwort ausgewertet](Machbarkeit.md#auskunft-des-fdz-der-ba-im-iab).** Das FDZ bietet weder echte Monatsabrechnungen noch die gewünschte historische SIAB-Fassung an. **Offen für die Beschäftigung am 31.01.2016.** Welche wissenschaftliche Einrichtung übernimmt Vertrag und eigene Auswertung? Welche Fassung erlaubt die Zuordnung von Stunden und Verdienst zu B? Welche Ursprungsmeldungen reichen über B hinaus? Wie behandeln wir parallele Beschäftigungen, wechselnde Betriebsnummern, reine Einmalzahlungen, Unterbrechungen und fehlende Meldungen?
2. **SOEP.** Ist v30beta samt damaligen Gewichten und Fragebogenzuordnung archiviert und für ein genehmigtes Vorhaben zugänglich? Lassen sich Personen über diese Version hinweg bis 2016 zuordnen? Welche Felder belegen Interviewmonat, Verdienstmonat, Nebenjobs, Erwerbsstatus, Antwortfilter und Befragungsmodus? Welche Zugangsform deckt die nötige räumliche Auflösung ab?
3. **Statistische Ämter · [Erstauskunft und Nachfrage ausgewertet](Machbarkeit.md#auskunft-der-statistischen-ämter).** Den damaligen Verdiensterhebungen fehlen der Januar 2016 und die Zuordnung derselben Personen über die Zeit. Auch das Beschäftigtenpanel ab 2022 verliert die Zuordnung bei einem Arbeitgeberwechsel. Die [Prüfung von EVS und Mikrozensus](Machbarkeit.md#was-evs-und-mikrozensus-beitragen-können) zeigt, warum beide die Lücke für Januar 2016 offenlassen. **Offen für andere Abrechnungspartner.** Gibt es für den Vorlauf sowie Januar 2016 echte Abrechnungsmonate mit stabiler betriebsübergreifender Personenkennung und Abdeckung mehrerer Arbeitgeber? Woran lässt sich Wegfall des Verdiensts von einem Wechsel aus dem Datenbestand unterscheiden? Können Tarifpfade und Ausnahmen ohne rückwirkende Merkmale bestimmt werden?
4. **Alle Stellen.** Sind getrennte Zugriffsrollen, zurückgehaltene Zielwerte und ein zweiter unabhängiger Rechenlauf zulässig? Welche Bedingungen gelten für Träger, Kosten, Mindestfallzahlen, Raum, Aufbewahrung, Prüfung der Ergebnisse, Veröffentlichung von Code und Löschung?

## II · Prüfspezifikation vor Zugriff auf Zielwerte

- [ ] Vorhaben, getrennte Mandate, Rechte, zulässige Verarbeitung, Exportkontrolle und Löschfrist schriftlich belegt.
- [ ] Eingabe- und Zielbestände mit getrennten Manifesten, Bezugszeit, Veröffentlichung, Stand, Revisionen, Prüfsummen und Zugriffsprotokoll belegt.
- [ ] Historische Anspruchsregeln, Sonderpfade und Einhaltung, Grundgesamtheit, Jobschlüssel und stabile Kohortenzuordnung fixiert.
- [ ] Regionen, Branchen, Erwerbsformen, Gewichte, Ausfallregeln und gemeinsame Störungen dokumentiert.
- [ ] Trainingsfenster, reservierte Personen und Betriebsverbünde, Modellcode, Reformparameter und Quellen vorab datiert.
- [ ] Datierte Lösungen für fehlende Vergleichszellen, Scheintermin, Vorlauf, Lohnaufholung, Spillover und Selektion hinterlegt.
- [ ] Simulation der Präzision bei Null und ±δ mit Gruppenanzahl, empirischer Abdeckung, Halbbreite und Teststärke hinterlegt.
- [ ] Getrennter Test mit Kunstfällen einschließlich Fehlersperren nachvollzogen.
- [ ] Vorwissen, Sperren, unabhängige Prüfung und Zeitnachweis der Registrierung archiviert.

| Vorab zu entscheiden | Wert und Einheit | Begründung, Fundstelle und Dissens |
|---|---|---|
| Kleinste relevante Änderung δ | offen · Cent/Person/Monat | |
| A · zulässiger Fehler / Mindestvorteil gegen R1 | offen / offen · Cent/Person/Monat | |
| B · zulässiger Fehler / Mindestvorteil gegen R1 minus R0 | offen / offen · Cent/Person/Monat | |
| Gemeinsamer Unsicherheitsbereich für A und für B, Konstruktion und Niveau | offen | |
| Drift d, Übertragung s und erlaubte Kombinationen | offen · Cent/Person/Monat | |
| Grenzen für unbekannte Verdienste je Arm | offen · Cent/Person/Monat | |
| Unabhängige Regionen, Mindestbesetzung, Zufallsstarts | offen | |

## III · Nur Modellteam und Verwahrung

Abgabezeit, unveränderliche Versionskennung, unabhängiger Zeitnachweis und Empfang …

Je Ausgangsgruppe und für das Gesamtmittel eine Zeile. Alle Beträge in Cent je Person und Monat. Schätz- und Prognoseintervalle getrennt beilegen. Keine Mikrodaten in diesem Bogen.

| Gruppe | R0 | R1 | R1 minus R0 | M ohne Gesetz | M mit Gesetz | M-Differenz | Grenzen und Szenariokennung |
|---|---|---|---|---|---|---|---|
| Gesamte Ausgangsgruppe | | | | | | | |

Abhängigkeiten, Prüfsummen, Parameterlisten, Fehlergrenzen, Abweichungen und Ausführungsanleitung …

## IV · Nur getrennte Zielauswertung und Verwahrung

Auswertungszeit, Versionskennung, unabhängiger Zeitnachweis vor Offenlegung der Modellwerte …

- Beobachtetes Monatsmittel, Vollständigkeit, Ausfälle, Nachweise für Nullen und Nenner je Arm …
- Veränderung je Arm, nach Betroffenenanteil gewichteter Kontrast, Intervall und Abdeckung …
- Vorlauf, Scheintermin, Dreimonatszuordnung, alle drei Bänder, Gegenbelege und abweichende Signale …
- Empfindlichkeit gegenüber Drift, Übertragung und Ausfällen einschließlich Kipppunkten …
- Ist B überhaupt interpretierbar? Belege, Einschränkungen und Gegenposition …
- Technische Fehler, gesperrte Werte und Entscheidung zum Datenexport …

## V · Erst nach beiden Abgaben

| Prüfauftrag | Zulässige Zielmenge und Referenz | Fehler und Vorteil im ungünstigsten Fall | Urteil und Grenzen |
|---|---|---|---|
| A · Verdienst | | | offen |
| B · Reformbeitrag | | | offen |
| C · Begleitfragen | separat beschreiben | keine gemeinsame Wertung | offen |

Urteile für A und B getrennt. »Erfüllt« nur bei gemeinsamer Einhaltung beider Kriterien im gesamten zugelassenen Bereich. »Verfehlt« nur, wenn sie nirgends gemeinsam erfüllt sind. Sonst »unentschieden«. Ohne Voraussetzungen »nicht prüfbar«.

- Datum der Öffnung, Zugriffsprotokoll, Abweichungen, unveränderter Erstbefund …
- Nachrechnung und schriftliches Votum U, Gegenstimmen …
- Ausgabekontrolle Z, Entscheidung L, Umfang der zulässigen Aussage, Korrekturweg …

Die [Rechenprobe](kunstprobe.py) verwendet ausschließlich erfundene Werte. Aus dem Projektstamm mit `python3 -B pilot/pruefungen/lohn2015/ruecktest/kunstprobe.py` ausführen. Sie demonstriert die Bewertung, ersetzt aber weder Datentrennung noch eine empirische Prüfung.
