# Die externe Prüfung vorbereiten

[Auftrag für das Erstgespräch](auftrag.md) · [Issue #41](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/41) · [P11](../../forschung/p11/README.md) · [Prüfbogen](../../forschung/p11/votum.md) · [Rollen und Interessen](../../forschung/p01/README.md)

**Stand 20.12.2026.** Vorbereitende Arbeitshilfe außerhalb des unveränderten Prüfpakets. Es gibt keine Beauftragung und kein Urteil. Keine privaten Erklärungen in diesem Verzeichnis ablegen.

## Erstkontakt und Auswahl

Zunächst nur den kurzen Auftrag übermitteln. Er enthält keine erwarteten Lösungen. Den vollständigen Projektstand und insbesondere die Ausgabe der Gegenproben erst nach der Klärung der Rollen gezielt übergeben. Das öffentliche Repository ist frei einsehbar. Frühere Einsicht festhalten. Wer die Lösungen schon kennt, kann ihre unabhängige Herleitung nicht durch nachträglich eingetragene Erwartungen belegen.

| Fachgebiet | Frage für das Vorgespräch | Vor Zuordnung klären |
|---|---|---|
| Politikevaluation und Arbeitsmarkt | Wie würden Sie die Wahl der Ausgangsgruppe und mögliche Vorwegnahme prüfen? | Mitwirkung an Studien, Modellen und Aufträgen der betroffenen Stellen |
| Betreuung und soziale Messung | Wie grenzen Sie verfügbare Zeit, tatsächliche Nutzung sowie Angaben von Eltern und Kindern ab? | Eigene Evaluationen, Kontakte zu Trägern, Verantwortung für Erhebungen |
| Politische Texte und Verfahren | Welche Vergleichsprobe trennt Auslegungsspielraum vom Einfluss eines Namens? | Frühere Kodierung oder Beratung zu den konkreten Programmen |
| Gesamturteil | Welche Teile können Sie selbst verantworten, welche erfordern weitere Fachkenntnis? | Getrennte Rollen für Erstellung, Prüfung, Leitung und Nachprüfung |

Vergleichbare Informationen zu Umfang, verantwortlicher Person, Aufwand, Vergütung, frühestem Termin und nicht abgedeckten Teilen erfragen. Eine Einrichtung kann geeignete Personen vorschlagen. Ihre institutionelle Zugehörigkeit allein bestimmt die Unabhängigkeit nicht. Namen, Erklärungen und Antworten über einen vorab vereinbarten geschützten Weg verwalten.

## Vor der Einsicht

1. Die unbeteiligte Leitung und die Prüfperson wenden P01 auf die einzelnen Aussagen an. Dazu auch bei einer Fehlanzeige Datum und Bezug festhalten. Eigene Veröffentlichungen, enge Mitwirkung, Mandate, Förderungen, Beratungen, Beziehungen und Einflussrechte prüfen. Bei Konflikten oder ungeklärten Bindungen ihren Teil zurückstellen und Ersatz klären. Die prüfende Person wirkt weder bei der Erstellung und Schlichtung noch beim Freigabebeschluss mit.
2. Zuständigkeit für alle fünf Arbeitsschritte aus P11 schriftlich zuordnen. Bei geteilter Prüfung Gesamtverantwortung, fachliche Grenzen und unabhängigen Ersatz für kritische Nachprüfungen festhalten. Vor der Beauftragung die zwei Personen für die getrennte Kodierung benennen. Fünf Personentage sind ein Schätzwert für die gesamte Prüfung. Offene Arbeit nicht durch Fristen oder Auswahl nach dem erwarteten Urteil verdecken.
3. [Paketfassung 1](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/937c7aa4e63b16a476d44fa6a563d9f5583aa152/forschung/p11) und die von der Leitung unabhängig bestätigte Inhaltskennung abgleichen. Nur die 75 Manifestdateien und das Manifest gehören zum ZIP. Für spätere Befunde oder diese ergänzende Arbeitshilfe die jeweilige Revision und vorherige Kenntnis getrennt dokumentieren. Eine neue Designfassung erfordert ein neues Paket.

## Zwei getrennte Auslegungen für G5

[Offline-Hilfe](namensprobe.py) und [Tests](../test_namensprobe.py) benötigen Python ab 3.9. Im Projektstamm ausführen. Beim Export einen noch nicht vorhandenen Ordner außerhalb des Projekts angeben.

```sh
python3 -B pilot/designpruefung/namensprobe.py
python3 -B pilot/designpruefung/namensprobe.py --export /pfad/zur/geschuetzten/ablage/probe
python3 -B -m unittest pilot.test_namensprobe
```

- U erzeugt die Unterlagen und hält den Gesamtsatz zurück. A und B erhalten jeweils nur ihren eigenen Bogen der ersten Runde. Auslegung, Mehrdeutigkeit, Belegstufe, Ausgabe und Begründung eigenständig festhalten. Beide Bögen getrennt mit Abgabedatum und Zeitzone sichern. Bis dahin keine Namenskarte, Referenzlösung oder fremde Bewertung zeigen.
- Erst danach die zweite Runde einzeln in der vorab gezogenen Reihenfolge aushändigen. Die Namen sind fiktive Zuordnungen zu demselben Text. Die technische Probe ändert nur den Namen. Vor der Aufdeckung alle Antworten festhalten. U vergleicht zuerst innerhalb jeder Person mit dem verdeckten Text, anschließend zwischen beiden für denselben Namen. Die Zuordnung bleibt bis zum Abschluss bei U. Die zweite Runde zeigt den Namen bewusst, eine vollständige Verblindung ist daher ausgeschlossen.
- Gleicher Wortlaut kann wiedererkannt werden. Erinnerung, Reihenfolge und der Wunsch nach konsistenten Antworten begrenzen die Aussagekraft. Gleichlautende Antworten bei dieser Aufgabe beweisen keine allgemeine Neutralität. Abweichungen je Feld samt Begründung festhalten, einschließlich Unterschiede ohne Einfluss auf das Rechenergebnis. Betroffene Zuschreibungen sperren und unabhängig schlichten und nachprüfen lassen.
- Kein Import als Originalbewertung der 21 Felder in [C2](../c2/README.md). Der Test weist keiner Partei eine Forderung zu. Die Technik kennt weder die Identität noch die Unabhängigkeit der Beteiligten und trifft keine Freigabeentscheidung.

U ergänzt für jede der fünf Proben und ein eigenes Gegenbeispiel den Prüfbogen, dokumentiert Lücken und legt die Einzelvoten vor. Ungeklärte kritische Befunde bleiben bis zur gesonderten Nachprüfung gesperrt. Die Entscheidung [P12](../../forschung/p12/README.md) und die spätere Prüfung der [Software](../dp/README.md) bleiben separat.
