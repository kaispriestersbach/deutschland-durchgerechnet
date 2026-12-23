# Was lässt sich für Juli und Oktober 2022 getrennt beobachten?

**[Gemeinsame Verhaltensregel für 2015 und 2022](../lohnmodell/README.md)** · Lohnlücke, Minijobgrenze, zeitlicher Verlauf und Übertragung auf die jeweils andere Reform.

**[Rücktest der unveränderten Gruppenregel von 2015 an der 12-Euro-Stufe](Transfer.md)** · Vergleich mit den veröffentlichten Lohn- und Stundenreaktionen im Oktober 2022.

Lohn2022.1 vom 20.12.2026 · [#43](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/43) · [F6.1](../../f6/README.md) · [Tabellenwerte](tabellen.json) · [Rechnung](pruefen.py) · [Tests](../../test_lohn2022.py)

**Die beiden Zeitfenster zeigen bei Minijobs ein unterschiedliches Muster.** Der Monatsverdienst wuchs von April bis Juli relativ stärker als der Stundenlohn. Von Juli bis Oktober blieb er dahinter zurück. Die Unterschiede betreffen wechselnde Gruppen von Jobs am jeweiligen Mindestlohn. Bei betrieblichen Abgängen zeigt eine zweite Untersuchung schon vor beiden Stufen deutliche Unterschiede nach Mindestlohnbetroffenheit. Wer aus einem Betrieb ausscheidet, kann andernorts weiter verdienen.

Die Gegenprobe ergänzt die Q35- und Q36-Rechnungen. Beide hier verwendeten Veröffentlichungsstände liegen nach den Informationsgrenzen 30.06. und 30.09.2022. Die Auswahl der Tabellen und Rechnungen erfolgte nach Einsicht. Das ist eine nachträgliche Prüfung ohne Vorregistrierung, unabhängige Replikation oder Freigabe.

## Drei Querschnitte der Verdiensterhebung

[Destatis, Jobs im Mindestlohnbereich, Stand 07.12.2026](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Mindestloehne/Tabellen/mindestlohnbereich.html) · Spalten April, Juli und Oktober 2022, jeweils die drei Beschäftigungsformen unter durchschnittlichem Bruttomonatsverdienst, Bruttoverdienst je Stunde und Arbeitsstunden je Woche. Vollzeit und Teilzeit jeweils ohne Minijobs. Die Bruttoangaben schließen Sonderzahlungen, Zuschläge und Überstundenvergütung aus. Die Arbeitszeit umfasst bezahlte Urlaubs-, Krankheits- und Feiertage und schließt Überstunden aus.

| Form | Brutto im Monat in € | Brutto je Stunde in € | Stunden je Woche |
|---|---:|---:|---:|
| Vollzeit | 1.584 → 1.669 → 1.927 | 9,82 → 10,45 → 11,99 | 37,1 → 36,8 → 37,0 |
| Teilzeit | 917 → 968 → 1.106 | 9,82 → 10,45 → 12,00 | 21,5 → 21,3 → 21,2 |
| Minijob | 315 → 340 → 370 | 9,82 → 10,45 → 12,00 | 7,4 → 7,5 → 7,1 |

Je Fenster berechnen wir zweimal die prozentuale Änderung zum Startwert. Die letzte Spalte zieht das Wachstum des Stundenlohns von dem des Monatslohns ab. Erst danach wird gerundet. Die Klammer zeigt eine äußere Grenze bei angenommener Druckrundung um einen halben Euro je Monatswert und einen halben Cent je Stundenwert. Für die Untergrenze teilen wir den kleineren Endwert durch den größeren Anfangswert beim Monatslohn und umgekehrt beim Stundenlohn. Für die Obergrenze kehren wir die Richtungen um. Die Grenzen sind keine Konfidenzintervalle.

| Zeitraum 2022 | Form | Monat | Stunde | Differenz in Prozentpunkten |
|---|---|---:|---:|---:|
| April bis Juli | Vollzeit | +5,37 % | +6,42 % | −1,05 [−1,22 bis −0,87] |
| | Teilzeit | +5,56 % | +6,42 % | −0,85 [−1,08 bis −0,63] |
| | Minijob | +7,94 % | +6,42 % | +1,52 [+1,08 bis +1,96] |
| Juli bis Oktober | Vollzeit | +15,46 % | +14,74 % | +0,72 [+0,55 bis +0,89] |
| | Teilzeit | +14,26 % | +14,83 % | −0,58 [−0,79 bis −0,36] |
| | Minijob | +8,82 % | +14,83 % | −6,01 [−6,42 bis −5,59] |

Die einbezogenen Stundenlöhne liegen in den drei Monaten bei 9,77–9,86, 10,40–10,49 und 11,95–12,04 Euro. Deshalb bleibt der ausgewiesene Vollzeitwert 11,99 € im Oktober stehen. Eine Stundenkürzung derselben Personen lässt sich aus Mittelwerten wechselnder Jobs nicht ableiten. Je Band können andere Jobs hinzukommen oder wegfallen. Gleichzeitig stieg im Oktober die [Minijobgrenze von 450 auf 520 Euro](https://www.bmas.de/DE/Service/Gesetze-und-Gesetzesvorhaben/mindestlohnerhoehungsgesetz.html). Ankündigung, Saisonalität und Veränderungen der Zusammensetzung bleiben mögliche Erklärungen. Anders als bei Q35 fehlt der Vergleich mit einer höheren Lohnklasse. Die Verdiensterhebung überschneidet sich als Datenquelle mit den früheren Arbeiten.

## Was das Beschäftigtenpanel ergänzen kann

**Nachtrag vom 22.12.2026 zur [FDZ-Auskunft](../lohn2015/ruecktest/Machbarkeit.md#auskunft-der-statistischen-ämter).** Mit dem [VE-Beschäftigtenpanel 2022–2024](https://www.forschungsdatenzentrum.de/de/10-21242-62361-2024-00-01-1-1-0) ließe sich prüfen, ob der Unterschied zwischen Stundenlohn und Monatsverdienst auch bei denselben fortbestehenden Minijobs auftritt. Dafür würden wir die im April 2022 ausgewählten Jobs im selben Betrieb bis Juli und Oktober verfolgen, auch wenn sie das jeweilige Lohnband verlassen. Für jedes Zeitfenster wären die Veränderungen von Monatsbrutto, bezahlten Stunden und Stundenlohn gemeinsam auszuweisen. Fehlende Folgemeldungen und ergänzte Werte müssten wir gesondert zählen. Dieser Vergleich ist ein Vorschlag. Es liegt kein Datenzugang vor.

Zwei Grenzen bleiben für [F6](../../f6/README.md) entscheidend.

- **Personenbezug.** Das FDZ hat auf Nachfrage bestätigt, dass die Zuordnung über EF3 bei einem Arbeitgeberwechsel endet, selbst wenn beide Betriebe in der Stichprobe sind. Bleibt die Folgemeldung aus, ist der weitere Verdienst unbekannt. Wir setzen ihn nicht auf null. EF3 allein führt auch parallele Jobs bei verschiedenen Arbeitgebern nicht zusammen. Ein Vergleich der durchgehend beobachteten Jobs kann durch selektive Abgänge verzerrt sein. Siehe [FDZ-Methodenbericht, Abschnitte 2.5.2 und 2.7](https://www.forschungsdatenzentrum.de/sites/default/files/ve_beschaeftigtenpanel_2022_2024_mdr_teil1.pdf#page=13).
- **Zeitbezug.** Juli und Oktober 2023 liegen im Panelzeitraum. Der [geplante Vorlauf](../vorlauf/lohn2022.md) von Juni 2019 bis Mai 2020 einschließlich Scheintermin im November 2019 fehlt vollständig. Die Aprilgruppe 2022 kann deshalb nur die Zusatzfrage beantworten. Die ursprüngliche Ausgangsgruppe und die getrennten Wirkungen beider Stufen bleiben offen.

**Ergänzende Haushaltsdaten.** Die [Prüfung von EVS und Mikrozensus](../lohn2015/ruecktest/Machbarkeit.md#was-evs-und-mikrozensus-beitragen-können) zeigt, welche Vergleiche möglich bleiben. Ein einzelnes EVS-Haushaltsbuch umfasst nur ein Quartal und kann deshalb Juli und Oktober 2023 nicht gemeinsam abbilden. Die persönlichen Nettoeinkommensklassen des Mikrozensus 2022 liefern keinen exakten Bruttolohn.

## Wohin führen Abgänge?

Bekhtiar et al., IHS im Auftrag der Mindestlohnkommission, Januar 2025, [Kapitel 5.1, Tabelle 5.1, S. 54–56](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2025/Auswirkungen-Beschaeftigungsbewegung-Lohnstruktur.pdf?__blob=publicationFile&v=3#page=54). Das zweite Quartal 2022 liegt vor der Julistufe. Die gewichteten Betriebsquoten beziehen sich auf die **gesamte Beschäftigung am Quartalsende**. 18.976 Betriebe in der Tabelle. SV steht für sozialversicherungspflichtige, geB für geringfügige Beschäftigung einschließlich Nebenjobs. AL bezeichnet Arbeitslosigkeit.

| Abgang aus | Gesamt | In SV | In geB | In AL | Rechenrest | AL-Quote geteilt durch Gesamtquote |
|---|---:|---:|---:|---:|---:|---:|
| SV | 6,02 % | 2,64 % | 0,32 % | 0,78 % | 2,28 Pp. | 12,96 % |
| geB | 1,97 % | 0,95 % | 0,19 % | 0,12 % | 0,71 Pp. | 6,09 % |

Den Rechenrest erhalten wir durch Abzug der drei gedruckten Zielquoten. Er ist keine eigenständige Statusgruppe. Etwa Selbstständigkeit und Nichterwerbstätigkeit lassen sich in diesen Daten nicht gesondert nachweisen. Auch der Quotient zweier gewichteter Mittel ist keine individuelle Übergangswahrscheinlichkeit. Für F6 bleibt der Verdienst bei unbekanntem Verbleib offen. Die drei Betriebsgrößenklassen werden jeweils separat nachgerechnet.

## Was verraten die Placebos?

[Definition und Schätzung, S. 43–46](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2025/Auswirkungen-Beschaeftigungsbewegung-Lohnstruktur.pdf?__blob=publicationFile&v=3#page=43) und [Stichprobe, S. 53](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2025/Auswirkungen-Beschaeftigungsbewegung-Lohnstruktur.pdf?__blob=publicationFile&v=3#page=53). Das IHS vergleicht Betriebe nach ihrem geschätzten Anteil der Beschäftigten unter 12 Euro im zweiten Quartal 2022. Dieser Anteil wird mithilfe der Verdiensterhebung zugespielt. Im durchgehenden Betriebspanel 2019–2023 dient Q2 2022 als Referenz. Die Placebospalte bündelt frühere Zeiträume. Die zweite Schätzung bündelt Q3 2022 bis Q4 2023 und damit **beide** Erhöhungen. Das Modell berücksichtigt unter anderem Branche, Region, Quartal, Lockdowns und Inflation. Gewichte kombinieren Stichprobengewicht und Betriebsgröße im Referenzquartal. Standardfehler sind auf Betriebsebene gruppiert.

[Tabellen 5.2 und 5.3, S. 64–68](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2025/Auswirkungen-Beschaeftigungsbewegung-Lohnstruktur.pdf?__blob=publicationFile&v=3#page=64), jeweils Abgänge, Spalten 1–3. Hier stehen Originalkoeffizienten mit Standardfehlern in Klammern. Hochgestellte Zahlen bezeichnen die Zahl der Signifikanzsterne der Quelle für p unter 0,10, 0,05 und 0,01. Wegen Druckrundung übernehmen wir die Markierungen direkt. Wir rechnen die Koeffizienten weder in Personen noch in Lohneffekte um.

| Abgang | Betriebe | Placebo | Ab Q3 2022 |
|---|---|---:|---:|
| geB | Alle | 4,318³ (1,426) | 5,305³ (1,129) |
| geB | 1–4 | −0,606 (1,804) | 0,078 (1,801) |
| geB | 5–150 | 4,851³ (1,145) | 5,836³ (1,060) |
| geB | 151 und mehr | 5,736¹ (3,321) | 6,736³ (2,372) |
| SV | Alle | −1,157 (1,331) | −2,634² (1,279) |
| geB in AL | Alle | 0,004¹ (0,003) | −0,001 (0,003) |
| SV in AL | Alle | −0,010¹ (0,006) | −0,011¹ (0,006) |

Bei geB-Abgängen insgesamt erreicht der Betrag des Placebos **81,39 %** des späteren Koeffizienten (4,318 / 5,305). Das ist ein Größenvergleich. Ein Abzug als vermeintliche Korrektur würde eine Fortsetzung der früheren Abweichung unterstellen. Für kleine Betriebe bleibt der Vergleich unpräzise. Bei großen Betrieben hängt die Warnung vom gewählten Niveau ab. Fehlende Sterne belegen weder parallele Trends noch Wirkungslosigkeit.

[Anhang A.3, S. 129, Spalten 1 und 2](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2025/Auswirkungen-Beschaeftigungsbewegung-Lohnstruktur.pdf?__blob=publicationFile&v=3#page=129). Der Prüfer gleicht die Gesamtrechnungen aus Tabelle 5.2 mit Spalte 1 ab. Bei Öffnung des Panels für zeitweise beobachtete Betriebe steigt die Zahl der Beobachtungen von 278.255 auf 330.165. Für geB stehen 0,035³ (0,013) und 0,058³ (0,011), ein Verhältnis von 60,34 %. Das Placebosignal bleibt. Für SV stehen −0,011 (0,014) und −0,014 (0,017). Die ursprüngliche Signifikanz nach der Reform entfällt. Den auffälligen Größenunterschied der gedruckten Koeffizienten zwischen beiden Spalten lassen wir ohne eigenmächtige Umskalierung stehen. Vor quantitativem Transfer wären Einheit und Spezifikation mit Replikationsmaterial zu klären. Die nach Größe ausgewiesenen Beobachtungszahlen der Regressionen summieren sich zudem nicht zur Gesamtzahl. Es erfolgt keine eigene Zusammengewichtung.

## Was bleibt gesperrt?

Die 18 Schätzpaare sind 16 Zeilen für zwei Formen, zwei Abgangsziele und vier Gruppierungen plus zwei alternative Gesamtrechnungen. Sie sind statistisch abhängig. Weder der veröffentlichte Placebovergleich noch die drei Monatsquerschnitte erfüllen die [F6-Anforderungen](../../f6/plan.json) an früh fixierte Personen, alle Jobs, zwölf Vorperioden, den Scheintermin und die getrennten Zielmonate Juli und Oktober 2023. Dafür fehlen insbesondere vollständige Verläufe und eine gültige Gegenwelt je Stufe. Die isolierten Wirkungen bleiben leer.

Offline im Projektstamm mit Python ab 3.9. Der Prüfer bindet die übertragenen Zahlen und den F6-Plan per SHA-256. Die Übertragung wurde anhand der Originaltabellen geprüft. Die Prüfsummen erkennen lokale Änderungen, spätere Revisionen auf den Webseiten erfordern einen neuen Quellenabgleich.

```sh
python3 -B pilot/pruefungen/lohn2022/pruefen.py --json
python3 -B -m unittest pilot.test_lohn2022
```
