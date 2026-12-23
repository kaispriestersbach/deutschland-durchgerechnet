# Forschungsdaten für Erwerbseinkommen und Familienleistungen

**Arbeitsfassung für #81 · 23. Dezember 2026 · kein Versand, kein bewilligter Zugang**

Die wissenschaftliche Einrichtung muss zunächst bestätigen, dass sie das Vorhaben unabhängig durchführen und die Datennutzung verantworten kann. Die Berechtigung ist offen. Die Formulare bleiben bis zur Bestätigung ohne personenbezogene Angaben, verbindliche Termine, Zusicherungen und Unterschriften. Ausgefüllte Unterlagen und Forschungsdaten gehören ausschließlich in die dafür freigegebene Umgebung. In Git bleiben die fachlichen Textbausteine.

## Gemeinsamer Titel

Erwerbseinkommen und Familienleistungen in Deutschland 2024

## SOEP · Vertragsantrag und Bestellung

[DIW-Zugang](https://www.diw.de/sixcms/detail.php?id=diw_01.c.601584.de) · [Antragsformular](https://www.diw.de/documents/dokumentenarchiv/17/diw_01.c.55673.de/soep_antrag_datenweitergabevertrag.pdf) · [Bestellung](https://www.diw.de/de/diw_01.c.357906.de/soep_bestellformular_mod.html)

Vorab prüfen, ob an der beteiligten Einrichtung ein passender Datenweitergabevertrag besteht und eine Ergänzung genügt. Sonst Antrag durch die zuständige Projekt- oder Bereichsleitung. Auf Seite 2 Titel, Laufzeit, dienstliche Kontaktdaten, Einrichtung und Anschrift vervollständigen. Weitere berechtigte Personen derselben Einrichtung mit institutionellen Adressen und Unterschriften aufnehmen. Bei anderen Einrichtungen separate Verträge prüfen. Außerhalb deutscher Hochschulen und anerkannter außeruniversitärer Forschungsinstitute den Nachweis unabhängiger Forschung mit dem DIW klären und gegebenenfalls beilegen. Erst nach beiderseitigem Vertrag die Daten bestellen. Vorgeschlagen sind [SOEP-Core v42eu](https://www.diw.de/en/diw_01.c.1018683.en/edition/soep-core_v42eu__data_1984-2025__eu-edition.html) im Stata-Format bei Berechtigung für die EU-Edition, ohne Regionalzusätze. Vertragsgebiet bestätigen.

### Begleittext an das SOEP-Team

Sehr geehrtes SOEP-Team,

für das Vorhaben „Erwerbseinkommen und Familienleistungen in Deutschland 2024“ möchten wir prüfen, wie genau eine statische Mikrosimulation die berichteten Zahlungen von Bürgergeld, Wohngeld und Kinderzuschlag für unterschiedliche Haushaltsformen abbildet. Wir untersuchen besonders, wie sich zusätzlicher Arbeitsverdienst bei Alleinerziehenden und Paaren mit Kindern auf das verfügbare Einkommen auswirkt. Die Ergebnisse sollen dazu dienen, die Unsicherheit von Verteilungsrechnungen zu Reformvorschlägen der Bundestagswahl 2025 transparent zu machen.

Für die erste Untersuchung benötigen wir aus SOEP-Core den Haushaltsquerschnitt 2024 mit zugehörigen Personen- und Kindermerkmalen, Hochrechnungsfaktoren, Erwerbseinkommen, Wohnkosten, Unterhalt und aktuellen Leistungsbeträgen. Getrennte Randverteilungen reichen nicht aus, da mehrere Leistungen im selben Haushalt zusammentreffen. Wir möchten die gewichteten Abweichungen nach Familientyp und Erwerbssituation mit einer separaten PASS-Auswertung auf Gruppenebene vergleichen. Eine Verknüpfung von Einzeldaten beider Erhebungen ist nicht vorgesehen.

Können Sie uns bitte bestätigen, wie in der aktuellen Lieferung die Angaben zum Interviewmonat, zum Unterhaltsvorschuss je Kind und zur Dauer des Leistungsbezugs abgegrenzt werden können? Uns interessiert auch, welche Angaben zur Vermögensprüfung zeitlich passen und ob eine Mietstufe ohne zusätzliche regionale Identifikatoren verfügbar ist. Falls einzelne Merkmale fehlen, werden wir die entsprechenden Grenzen der Analyse ausweisen.

Vielen Dank und freundliche Grüße

## PASS · Anlage 2

[Zugangsweg](https://fdz.iab.de/datenzugang/scientific-use-files/) · [Word-Formulare und Bearbeitungshinweise](https://doku.iab.de/fdz/access/Antrag_SUF.zip) · [PASS SUF 0625 v1](https://fdz.iab.de/pd_hd/panel-arbeitsmarkt-und-soziale-sicherung-pass-version-0625-v1/)

### 1b · Ziele, Hypothesen und Verfahren

Wie viel von einem höheren Arbeitsverdienst bleibt Haushalten mit niedrigen Einkommen nach der Anrechnung auf Sozialleistungen? Wir untersuchen, wie sich der finanzielle Anreiz zur Ausweitung der Erwerbstätigkeit zwischen Alleinerziehenden, Paaren mit Kindern und Haushalten ohne Kinder unterscheidet. Besonders relevant ist der Übergang vom Bürgergeld zu Wohngeld und Kinderzuschlag. Die Untersuchung dient auch dazu, die Aussagekraft von Modellrechnungen zu steuer- und sozialpolitischen Reformvorschlägen der Bundestagswahl 2025 zu beurteilen.

Wir erwarten erstens, dass der zusätzliche verfügbare Betrag bei gleicher Erhöhung des Bruttolohns je nach Ausgangslohn und Familienkonstellation variiert. Zweitens erwarten wir größere Abweichungen zwischen modellierten und berichteten Einzelzahlungen in der Nähe eines Wechsels der Leistungsart. Drittens prüfen wir, ob sich bei Alleinerziehenden mit eindeutig zugeordneten Unterhaltszahlungen der mittlere absolute Fehler durch deren Berücksichtigung verringert.

Wir nutzen den Querschnitt der PASS-Welle 18 im Jahr 2024. Im ersten Schritt betrachten wir Haushalte in Mietwohnungen mit einer gemeinsamen Bedarfseinheit, höchstens drei minderjährigen Kindern und höchstens einem regelmäßigen Erwerbseinkommen. Wir beziehen auch Haushalte ohne Leistungsbezug ein. Andere Haushaltsformen und fehlende Merkmale werden in der Auswahlbilanz sichtbar. Bei der Zuordnung von Leistungsperioden berücksichtigen wir den Interviewmonat und vermeiden Mehrfachzählungen.

Wir rekonstruieren den Haushaltsbedarf aus Zusammensetzung, Alter und Wohnkosten. Aus Brutto- und Nettolohn, Unterhalt und weiteren anrechenbaren Einkommen berechnen wir mögliche monatliche Leistungen. Vermögen und Bezugsdauer berücksichtigen wir, soweit sie zeitlich passend vorliegen. Die berichteten Zahlungen dienen als Vergleichsgrößen. Für fehlende Mietstufen, Vermögen und unklare Karenzzeiten berechnen wir getrennte Szenarien. Wir dokumentieren den Anteil der Fälle, die nur unter Zusatzannahmen berechenbar sind.

Anschließend vergleichen wir für erwerbstätige Haushalte den Ausgangslohn mit einem um 100 Euro höheren monatlichen Bruttolohn bei gleichbleibender Haushaltsstruktur. Wir berechnen Steuern, Beiträge und Transfers für beide Zustände auf derselben Grundlage. Wir weisen aus, wie viel vom zusätzlichen Verdienst nach Abgaben und Leistungsentzug verbleibt. Für Fälle mit verfügbaren Arbeitszeitangaben prüfen wir, welcher Stundenausweitung dies bei konstantem Stundenlohn entspräche. Die Simulation beschreibt finanzielle Anreize. Tatsächliche Arbeitszeitreaktionen lassen sich daraus allein nicht bestimmen.

Wir berichten gewichtete Mittelwerte und absolute Abweichungen der monatlichen Leistungsbeträge sowie den Anteil der Haushalte mit übereinstimmendem Bezugsstatus. Die Analyse erfolgt getrennt nach Familienform und Erwerbssituation. Wir prüfen die Fallzahlen und die Eignung der Stichprobe für jede Untergruppe. Abweichungen können unter anderem durch Bewilligungszeiträume, Nichtbeantragung und vereinfachte Modellregeln entstehen. Vergleiche mit SOEP-Ergebnissen erfolgen ausschließlich auf Ebene freigabefähiger Gruppenwerte.

### 1c · Arbeitsmarkt- und Berufsforschung

Gegenstand ist der finanzielle Ertrag einer Ausweitung der Erwerbstätigkeit im unteren Lohnbereich. Wir untersuchen, wie sich dieser Ertrag an den Grenzen der Erwerbsfreibeträge und beim Wechsel der Leistungsart verändert. Wir prüfen, welche Familien bei gleichem zusätzlichem Bruttolohn besonders geringe Zugewinne erzielen und wie sensibel die Einordnung gegenüber den Annahmen zum Leistungsbezug ist.

### 2b · Erforderlichkeit

PASS erfasst die Erwerbssituation und die Leistungsbiografien von Haushalten mit und ohne Grundsicherungsbezug. Wir benötigen die gemeinsame Beobachtung von Erwachsenen, Kindern, Erwerbseinkommen, Wohnkosten, laufenden Leistungen und Unterhaltsvorschuss sowie die Haushaltsgewichte. Veröffentlichte Tabellen lassen nicht erkennen, welche Beträge im selben Monat derselben Familie zuzuordnen sind. Ein allgemeines Haushaltspanel allein bietet für die Prüfung der Leistungsperioden und des ausgewiesenen Unterhaltsvorschusses andere Erhebungsbedingungen. Wir nutzen hierfür PASS und vergleichen die Ergebnisse mit einer getrennten SOEP-Auswertung. Wir beantragen weder eine Verknüpfung mit administrativen Daten noch das Mobilitätsmodul.

### Offene Formularfelder und Versandweg

- Ansprechpartner und dienstliche Empfangsadresse auf Seite 1. Unter 1d verbindliches Enddatum und unter 1e Drittmittel einschließlich Förderstellen bzw. bestätigte Eigenfinanzierung. Unter 2a nur PASS SUF Wellen 1–19.
- Unter 3a–e verbindliche Einrichtung, Rechtsform, Anschrift, tatsächliche Verarbeitungsorte und Partner mit eigenem Datenzugang. Unabhängige Forschung durch geeigneten Nachweis belegen oder öffentliche Hochschule vermerken. Kooperationsstellen mit Datenzugriff beantragen den Zugang jeweils selbst.
- Unter 4a nur benötigte Beschäftigte mit dienstlichen Kontaktdaten. Keine ausgelagerte Verarbeitung durch Dritte. Bei einem bereits bestehenden Vertrag für dasselbe Vorhaben den Änderungsweg prüfen.
- Anlage 3 mit der zuständigen IT ausfüllen. Vor Versand beide Word-Dateien prüfen, einschließlich der Bestätigungen. Antrag und Sicherheitskonzept als Word-Dateien ohne Vorabunterschrift an das FDZ der BA im IAB. Nach Bewilligung gelten die gesonderten Unterschriftsanforderungen des FDZ für den Vertrag und die Verpflichtungserklärungen.

## Anlage 3 · Vorschlag zur Abstimmung mit der Einrichtung

1. **Räume.** Genaue Büro- und Serverstandorte mit Raumnummern, Zutrittsverfahren, Schlüsselberechtigten, Schließzeiten und Sichtschutz dokumentieren.
2. **Speicherung.** Vorgesehen ist ein institutioneller Server mit getrennten Bereichen für SOEP und PASS. IT muss Betreiber, Standort, Verschlüsselung, Schlüsselverwaltung, Rollen, Sicherungskopien und Löschung bestätigen. Keine Speicherung auf mobilen Geräten. Keine Forschungsdaten in Git, externen KI-Diensten oder ungeschützten Protokollen.
3. **Homeoffice.** Für den Entwurf ist ausschließlich die Verarbeitung in zugelassenen Diensträumen vorgesehen. Abweichungen vorab abstimmen und die zusätzlichen Sicherungen im Formular dokumentieren.
4. **Zugriffe.** Persönliche Konten für berechtigte Beschäftigte, abgesicherte Anmeldung, Netz- und WLAN-Schutz, Bildschirmsperre, Aktualisierungen und Zugriffsprotokollierung mit der IT abgleichen. Keine Weitergabe von Zugangsmitteln, Individualdaten, Ausdrucken oder Bildschirmaufnahmen. Nur geprüfte Aggregatergebnisse nach den jeweiligen Vertragsregeln verwenden.
5. **Vertragsende.** Zuständigkeit für Löschung der Originale, Arbeitskopien und abgeleiteten Einzeldaten einschließlich Sicherungen klären. Nachweis und Publikationsmeldungen nach Vertrag vorsehen.
6. **Unterrichtung.** Einweisung aller gegenwärtigen und später zugelassenen Mitarbeitenden sowie Kontakt der verantwortlichen Leitung ergänzen. Keine der Schutzmaßnahmen ist hiermit als umgesetzt bestätigt.

## Technische Übergabe

Der [Feldplan](../familien/Datenplan.md) beschreibt v41eu und SUF 0624 v1. Die aktuell angebotenen Lieferungen enthalten weitere Wellen. Auswertungsjahr bleibt 2024. Die Versionskennungen im Auswerter sind bindend. Neue Lieferungen bis zur Prüfung der Zuordnung separat halten. Den Antrag auf die wissenschaftliche Fragestellung beschränken, keine pauschale Nutzung für alle Projektteile voraussetzen. Die Lohnerhöhung um 100 € ist ein methodischer Vorschlag für die beantragte Analyse.

Die Datenstellen zusätzlich nach Verfügbarkeit der sechs Einkommensmonate vor Bewilligungsbeginn, Erwerbsabsetzbeträgen, Anträgen und Bezug nach SGB II und XII, individuellen Vermögensbeständen sowie der Steuer- und Beitragspflicht fragen. Für den erweiterten Zugang bleiben fehlende Voraussetzungen unbekannt.

Vor der ersten Auswertung Versionsnummer, DOI, Dateistand und Prüfsummen im geschützten Bereich protokollieren. Für SOEP v42eu die Felder der BOH-Frage 63, Haushalts- und Personenschlüssel sowie Gewichte gegen den Feldplan prüfen. Für PASS 0625 v1 die Welle 18 isolieren und Episoden, Leistungsfilter, Sondercodes und Gewichte mit der neuen Korrespondenzliste abgleichen. Korrekturen früherer Wellen separat erfassen. Erst nach bestandenem Feldvergleich, Join- und Gewichtstest einen eigenen Versionsschlüssel im Auswerter freigeben. Keinesfalls neuere Dateien durch bloßes Umbenennen als alte Version einlesen.
