# P04 · Zwei Fragen vor der Auswertung festlegen

[Auftrag #34](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/34) · [Lohnprotokoll](lohn.md) · [Betreuungsprotokoll](betreuung.md) · [Versionsnachweis](versionen.json) · [Rechenproben](messung.py)

**Fassung 1 vom 20.12.2026.** Die beiden Protokolle legen den Untersuchungsplan vor dem Zugriff auf zurückgehaltene Prüfdaten fest. Verwendet wurden öffentliche Methodenliteratur, bekannte Vorbefunde, Metadaten und konstruierte Beispiele. Es gab keinen Zugriff auf geschützte Einzelangaben oder zurückgehaltene Prüfergebnisse. Die fachliche Zeichnung, eine externe Registrierung und die Freigabe zur Auswertung stehen aus.

| Frage | Hauptgröße und Vorzeichen | Für wen soll die Antwort gelten? |
|---|---|---|
| Was bewirkt eine höhere Lohnuntergrenze? | L1 in Cent je Monat nach zwölf Monaten. Positiv bedeutet mehr Bruttoverdienst. | Alle vorab betroffenen Personen, auch nach Jobverlust oder Wechsel. |
| Was bewirkt das Angebot passender Betreuungszeiten? | K1 in Minuten je Woche nach sechs Monaten. Negativ bedeutet weniger ungedeckten Bedarf. | Kinder mit vorab gemeldeter Lücke, einschließlich abgelehnter Angebote. |

Für jede Zielgruppe interessiert uns der Mittelwert der Differenz zwischen dem Ergebnis unter dem Eingriff und dem Ergebnis derselben Menschen ohne diesen Eingriff. Nur einer der beiden Verläufe wird beobachtet. Deshalb braucht jede Aussage eine begründete Vergleichsgruppe. Die Definitionen aus [P01](../p01/README.md) und die [Messlücken aus P03](../p03/README.md) gelten weiter.

## Was bereits feststeht

1. **Kalender vor der Messung.** Zuerst Rechts- und Informationsstand, früheste glaubwürdige Ankündigung, vorgesehener Beginn und Beobachtungsfenster der konkreten Variante aus [P08](../p08/README.md) eintragen. Im historischen Wahlvergleich gilt der 22.02.2025 als Informationsschluss. Was später tatsächlich geschah, bleibt außerhalb der damaligen Eingaben. Ereignisse mit bekannten Befunden wie die Erhöhung 2022 sind Rücktests.
2. **Ausgangsgruppe beibehalten.** Vor dem Eingriff festlegen, wer dazu zählt. Für jede Gruppe die Zahlen vor und nach jedem Ausschluss, unbekannte Zugehörigkeit, Abgänge, fehlende Werte und erschlossene Werte getrennt ausweisen. Die Nichterfüllung einer Zusage gehört zum untersuchten Verlauf.
3. **Vergleich.** Für jede vorab definierte Gruppe die mittlere Änderung vom Ausgangsfenster zum Zielfenster ermitteln. Die Änderung der Vergleichsgruppe abziehen. Unterschiede zunächst innerhalb der vorab definierten Schichten berechnen und anschließend nach deren Anteil in der betroffenen Ausgangsgruppe gewichten. Innerhalb einer Schicht gilt pro Person bzw. Kind das gleiche Gewicht. Eine repräsentative Zielpopulation braucht gesondert belegte Stichprobengewichte. Ohne diese beschränkt sich die Aussage auf die untersuchte Gruppe.
4. **Prüfen, wo der Vergleich trägt.** Eine Zelle ohne Vergleichseinheiten bleibt offen. Zahl und Anteil solcher Fälle berichten. Die restlichen Zellen dürfen keine Gesamtaussage für die gesamte Ausgangsgruppe liefern. Ein Vergleich für den abgedeckten Teil ist separat als explorativ auszuweisen.
5. **Vorzeichen und Unsicherheit.** Pro Fall genau ein zweiseitiger Haupttest gegen null. Als gemeinsame Familie beider Pilotfragen planen wir vorsorglich eine [Bonferroni-Korrektur](https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm) mit je 2,5 % Irrtumsniveau und zweiseitigen 97,5-%-Intervallen. Auch beim Ausfall einer Frage bleibt diese Aufteilung bestehen. Pro Frage gilt die erste vorab festgelegte Anwendung als Hauptanalyse. Zusätzliche Varianten bilden keine weiteren bestätigenden Tests. Weitere Zeitpunkte, Teilgruppen und soziale Folgegrößen sind explorativ. Ein unpräziser Nullbefund ist kein Nachweis praktischer Gleichwertigkeit. Siehe [Übung B](../p01/streitfaelle.md#fall-b--der-erhoffte-gewinn-an-lebenszufriedenheit-bleibt-unklar).

### Warum ein Vorher-Nachher-Vergleich täuschen kann

Ein frei erfundenes Beispiel für L1. Das Monatsbrutto der betroffenen Gruppe wächst im Mittel von 1.350 auf 1.440 Euro. Im selben Zeitraum nehmen die Vergleichsverdienste von 1.600 auf 1.660 Euro zu. Die Differenz der Änderungen beträgt 30 Euro. Sie wäre nur dann als Wirkung interpretierbar, wenn die Betroffenen ohne Reform ebenfalls 60 Euro hinzugewonnen hätten und die Vergleichsgruppe unbeeinflusst geblieben wäre. Lohnaufholung, regionale Schocks oder die Auswahl der Personen können diese Annahme verletzen.

## Fehlende Werte und Präzision

Vor jeder Schätzung den Anteil fehlender Ergebnisse nach Ausgangsgruppe, Zeit und Schicht melden. Soweit möglich, die jeweilige Spannweite aus den Protokollen zeigen. Eine Auswertung ausschließlich der verbliebenen Fälle dient als Diagnose. Eine zusätzliche Gewichtung nach der Chance, beobachtet zu werden, ist nur als Sensitivitätsanalyse vorgesehen. Dafür innerhalb der vorab festgelegten Zellen die Beobachtungsanteile je Arm schätzen und die beobachteten Fälle mit deren Kehrwert gewichten. Bei Ausfall ganzer Zellen scheitert die Methode. Sie setzt voraus, dass die Beobachtung innerhalb der Zelle vom unbeobachteten Ergebnis unabhängig ist. Sie beseitigt keine systematische Auswahl nach unbeobachteter Belastung oder Verdienstausfall.

**Offene Schwellen sperren beide Hauptanalysen.** Ein Betrag von 150 Euro oder eine Stunde aus einem Musterhaushalt sagt nichts darüber, welche Veränderung im Mittel relevant wäre. Vor der ersten Einsicht in Zielwerte müssen L und U je Frage Folgendes begründen und in einer neuen Fassung festhalten.

| Entscheidung | Erforderlicher Nachweis |
|---|---|
| Kleinste praktisch relevante Änderung δ | Betroffene und unabhängige Fachpersonen begründen getrennt, ab welcher Veränderung eine konkrete Entscheidung anders ausfällt. Einigung und Dissens in Originaleinheiten dokumentieren. |
| Präzision und Zahl unabhängiger Gruppen | An unabhängigen Vorperioden Streuung der Veränderung, Gruppengrößen, zeitliche und räumliche Abhängigkeit sowie Ausfallquoten schätzen. Aus ihnen die nötige Fallzahl und Zahl unabhängiger Gruppen ableiten. |
| Fehlertoleranz und Teststärke | Als Projektregel mindestens 80 % Teststärke bei ±δ und geplante Intervallhalbbreite höchstens δ. Vorher simulieren, ob beides bei ungleichen Gruppen, Ausfällen und der tatsächlichen Einführung erreichbar ist. Auch Fehlerrate unter Null und Intervallabdeckung kontrollieren. |
| Empfindlichkeit | Vorab die fachlich noch glaubwürdigen Abweichungen von gemeinsamen Trends und die Szenarien für selektive Ausfälle festhalten. Berichten, wann die Richtung oder die Entscheidung relativ zu δ kippt. |

**Schätzverfahren.** Für vollständige Daten gilt die oben definierte gewichtete Differenz. Bei Lücken zunächst die Grenzen für die gesamte Ausgangsgruppe berichten. Ohne vertretbare Festlegung zum Umgang mit Ausfällen vor der Auswertung bleibt der Haupttest gesperrt. Für einen zulässigen Test planen wir ein gruppiertes Bootstrap-Verfahren mit 9.999 Wiederholungen und den empirischen Quantilen 1,25 % und 98,75 %. Zufallsstart, Gruppierung und Schichtung vor dem Datenzugriff fixieren. Bei unbesetzten Vergleichszellen in den Wiederholungen die Ursache und Häufigkeit melden und die Inferenz aussetzen. Erst die vorab verlangte Simulation kann zeigen, ob das Verfahren bei den verfügbaren Gruppen hinreichend zuverlässig ist.

Eine erste Orientierung liefert die Normalapproximation. Bei Testniveau 0,025 pro Frage darf der Standardfehler höchstens etwa δ geteilt durch 3,08 betragen, damit eine Verschiebung um δ mit ungefähr 80 % Teststärke erkennbar ist. Die [Rechenprobe](messung.py) berechnet die Quantile. Diese Näherung ersetzt keine Fallzahlplanung mit dem tatsächlichen Gruppendesign.

## Was bei einer Änderung geschieht

Der [Versionsnachweis](versionen.json) hält Datum und Prüfsummen beider Protokolle, dieser gemeinsamen Regeln und der Rechenproben fest. Im ersten Commit mit diesem Nachweis ist die Ausgangsfassung rekonstruierbar. Der Git-Verlauf dokumentiert den Zeitpunkt innerhalb des Projekts. Eine unabhängige Vorabregistrierung ist gesondert vorzunehmen.

- **Vor dem Datenzugriff** braucht jede konkrete Anwendung einen Eintrag mit Ereignis, Orten, Datenfassung, Fallauswahl, Schichtgrenzen, Abhängigkeiten, Schätzprogramm, Präzisionsplanung, Prüfdatenkennung und Bestätigung von L und U. Z bestätigt die erlaubte Nutzung. Die Daten selbst bleiben außerhalb von Git.
- **Änderung** als neue Fassung mit Vorgänger, Datum, Anlass, betroffenen Feldern, erwarteter Konsequenz, bereits gesehenen Ergebnissen und zuständiger Prüfung ergänzen. Alte Einträge erhalten. Bereits bekannte Studienergebnisse ausdrücklich nennen.
- **Nach Einsicht** gilt eine geänderte Analyse als explorativ, bis sie mit einer vorab festgelegten neuen, unbenutzten Stichprobe geprüft wurde. Die ursprüngliche Auswertung mit allen Gegenbefunden bleibt nachvollziehbar. Aus einem bekannten Rücktest entsteht dadurch keine echte Prognose.

P05 prüft die Literatur für die beiden genauen Zielgrößen. P06 erfasst Kausalpfade, konkurrierende Erklärungen und Wirkungen auf Dritte. P07 muss die Messinstrumente mit den Einheiten und Zeitfenstern abgleichen. Auch bei bestandener Strukturprüfung bleibt der Status beider Wirkungsaussagen **offen**.

### Methodische Grundlagen

Die Regeln zur Angabe von Vorwissen und Änderungen orientieren sich an der [Anleitung des Center for Open Science](https://www.cos.io/initiatives/prereg). Für gruppierte Daten sind [Zuordnungs- und Stichprobendesign](https://www.nber.org/papers/w24003) sowie [Gruppengrößen und Korrelationen bei der Fallzahlplanung](https://pmc.ncbi.nlm.nih.gov/articles/PMC4521133/) relevant. Für die [Prüfung möglicher Trendverletzungen](https://academic.oup.com/restud/article-abstract/90/5/2555/7039335) verwenden wir den Ansatz von Rambachan und Roth als Orientierung. Kalender, Testfamilie und angestrebte Teststärke sind Festlegungen dieses Entwurfs.
