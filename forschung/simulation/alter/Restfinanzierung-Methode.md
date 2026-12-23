# Vom Finanzierungsvorschlag zum Lebenssaldo

[Ergebnisse](Restfinanzierung.md) · [Quellen und Auslegung der acht Maßnahmen](../deckung/Methode.md) · [Berechnung](restfinanzierung.py) · [Paarvergleich](restvergleich.py) · [Tests](../../test_restfinanzierung.py)

## Welche Teile der Rechnungen passen zusammen?

Der [Ausgangsvergleich](Gegenfinanzierung-Methode.md) enthält die Steuer- und Transferregeln von #81 auf dem Stand von #104, die Lebensverläufe von #82 und die bisher verwendeten 16 Finanzierungen. Für jedes Programm nehmen wir die zusätzlichen Maßnahmen aus [#80](../deckung/README.md) hinzu und vergleichen **bei gleicher Bevölkerung, Laufzeit und Finanzierung**. Die staatlichen Leistungen aus Rente und Pflege, die Erwerbsannahmen, die drei Erbzweige und die Vermögensränge bleiben gleich.

Die [50 geprüften Programmstellen](../deckung/ergebnisse/register.csv) sind eine Auswahl. Wir übernehmen nur die acht als `variante` behandelten Regeln und prüfen ihre Kennungen gegen das Programmregister. Die 20 offenen Positionen sind weiterhin unbeziffert. Auch die übrigen Positionen ergeben hier keinen zusätzlichen freien Betrag. Beispielsweise sind bei BSW und SPD Kapitalerträge bereits in die Tarifrechnung eingegangen. Ein Verkauf staatlicher Beteiligungen liefert keinen jährlichen Steuerertrag.

**Die Ausgangssalden von #80 und #82 sind verschieden.** Der frühere Vergleich mit 5.243 Profilen enthält unter anderem Preis- und Unternehmenswirkungen. In den Lebenszeitkonten verwenden wir die [direkten Steuer- und Transferprofile](Lebenskonten-Methode.md) aus 20.100 synthetischen Fällen. Die bisher getrennten Rechnungen zu weiteren [Programmausgaben](../ausgaben/README.md) und [ersparten Eigenzahlungen](../nutzen/README.md) bleiben separat. Die nachfolgenden Restbeträge beziehen sich ausschließlich auf die abgebildeten Ausschnitte. Sie messen weder die Finanzierbarkeit der Gesamtprogramme noch den Saldo des Bundeshaushalts.

## Wer trägt die acht Maßnahmen?

| Programm und Kennung aus #80 | Rechnung für 2026 bis 2029 | Belastung und offene Annahme |
|---|---|---|
| AfD · afd-z057001.1 | Die Hälfte der über Mediaagenturen abgerechneten Werbung entfällt ab 2026. | Medienanbieter verlieren 29,98 Mio. € Umsatz im Jahr. Folgewirkungen auf Löhne fehlen. |
| AfD · afd-70.4 | Die bilateralen Finanzzuschüsse sinken bis 2029 um ein Viertel des ausgewählten Titels. | Der Betrag fehlt den ausländischen Empfängern. Inländische Projektanteile sind unbekannt. |
| BSW · bsw-z017027.1 | Finanztransaktionssteuer auf einen Teilmarkt. | Satz und steuerlicher Geltungsbereich sind gesetzt. |
| CDU/CSU · union-57.2 | Bis 2029 entfallen 10 % ausgewählter Bezüge in Ministerien und Bundestagsverwaltung. | Der Stellenanteil wird auf Löhne übertragen. Die Personalstruktur fehlt. |
| FDP · fdp-z037012.1 | Wie bei der Union mit engerer Auswahl der Ressorts und ohne Bundestagsverwaltung. | 10 % sind hier eine Vergleichsannahme. |
| Grüne · gruene-z074001.2 | Ab 2026 volle Tarifbesteuerung der Kapitalerträge nach Freibeträgen. | Eine mögliche Auslegung der Angleichung. Ausweichreaktionen sind offen. |
| Die Linke · linke-18.1 | Satz von 0,1 % auf den gleichen Teilmarkt wie bei BSW und SPD. | Nur hier ist der Satz im Programm genannt. Die breitere Parteischätzung wird nicht addiert. |
| SPD · spd-z019027.1 | Finanztransaktionssteuer auf einen Teilmarkt. | Satz, europäische Abstimmung und nationale Zuweisung des Ertrags sind Annahmen. |

**Zeitverlauf.** Aus den [Buchungen von #80](../deckung/ergebnisse/konten.csv) kommen die realen Jahresbeträge für Werbung, Zuschüsse, Personal und Transaktionen. Bei Personal und Zuschüssen greifen 25, 50, 75 und 100 % des Zielbetrags. Ab 2030 schreiben wir den Jahresbetrag von 2029 in Euro von 2025 konstant fort, solange das Programm gilt. Bei langen Laufzeiten sinkt dadurch sein Gewicht gegenüber wachsenden Einkommen. Für die Grünen wächst die Steuerbasis mit den Profilen und dem neu aufgebauten Vermögen. Bei befristeter Umsetzung endet die zusätzliche Regel nach 2029, 2033 oder 2045. Vermögensunterschiede und Schuldendienst können fortbestehen.

**Personal.** 40 % des entfallenden Bruttolohns fehlen als Steuern und Sozialbeiträge. Die übrigen 60 % sind zugleich öffentliche Nettoersparnis und privater Nettoverlust. Wir verteilen den Verlust proportional zum Lohn der Alters- und Vermögensgruppen. Ein beobachteter Arbeitsplatz im öffentlichen Dienst liegt uns nicht vor. Ersatzarbeit, zusätzliche Transferansprüche, Pensionsänderungen aus dem Stellenabbau und der Wert entfallender Dienstleistungen sind offen.

**Finanztransaktionssteuer.** Einheitliche Testbasis sind 1.755,67 Mrd. € Kassamarktumsatz auf Xetra und in Frankfurt, einmal gezählt. Bei 0,1 % ergeben sich 1,75567 Mrd. € jährlich. Im Hauptlauf tragen Finanzdienstleister die Steuer. Die Gegenprobe belastet stattdessen die Haushalte proportional zu ihren positiven Kapitalerträgen im Ausgangsprofil. Diese dienen als Ersatz für unbekannte Handelsumsätze. Wir rechnen alle 64 Kombinationen in beiden Varianten. Die volle Weitergabe verändert das anfängliche Aufkommen nicht. Später verändern sich Sparen und damit gegebenenfalls Steuerzahlungen. Handelsverlagerung und alternative Steuerbasen aus #80 bleiben außerhalb dieser Gegenprobe.

**Kapitaltarif.** Wir verwenden die Option `kapital_tarif` im [Steuermodell](../steuer/regeln.py). Das ersetzt die separate Kapitalbesteuerung und berechnet die Steuer- und Transferprofile einschließlich der Leistungsinanspruchnahme neu. Für die zusätzlichen Reaktionen auf Renten und Erträge aus Ersparnissen werden die in diesem Lauf verwendeten Kurven mit 48 Stützfällen je Rang und Phase neu gebildet. Die 6,705 Mrd. € der früheren Rechnung auf anderen Haushalten werden nirgends gutgeschrieben.

## Reihenfolge der jährlichen Finanzierung

1. Wie im [bisherigen Vergleich](Gegenfinanzierung-Methode.md) wird die Primärlücke für Rente und Pflege separat finanziert. Wahlweise gelten der bisherige Mix, eine Nettoumlage, Lohnbeiträge oder Kredit. Das zusätzliche Geld aus #80 ordnen wir dem allgemeinen Steuer- und Transferkonto zu. Eine Verrechnung zwischen beiden Konten oder eine alternative Zweckbindung untersuchen wir hier nicht.
2. Die Änderung der Haushaltszahlungen mit öffentlichem Gegenkonto umfasst auch entgangene Nettobezüge, weitergegebene Transaktionssteuern oder das neue Steuerprofil. Die privaten Lasten gehen in die jährliche Sparrechnung ein. Nur der außerhalb der Haushalte aufgebrachte Betrag wird noch gesondert vom Finanzierungsbedarf abgezogen.
3. Der verbleibende Bedarf wird nach Referenznetto, pro erwachsener Person, nach Netto oberhalb eines lohnindexierten Freibetrags von 15.000 € oder zur Hälfte auf Kredit finanziert. Der letzte Weg gilt bis 2070, mit 1 % Realzins und Tilgung 2071 bis 2100. Überschüsse führen spiegelbildlich zu Erstattungen beziehungsweise Guthaben. Ein geringerer Bedarf bedeutet daher nicht automatisch einen höheren Saldo für jede Gruppe.
4. Jeder Pfad schreibt das Vermögen separat fort. Daraus folgen neue Erträge, Steuern, Transfers und künftige Restlücken. Der Lebenssaldo misst die erwartete Änderung der verbleibenden Geldflüsse pro Person bis Alter 110, real mit 2 % auf 2025 oder das spätere Geburtsjahr abgezinst. Die Annahmen nach 2070 sind besonders unsicher.

## Dateien und Leseschlüssel

- [Restkonten](ergebnisse/restkonten.csv) und [Konten bei Weitergabe](ergebnisse/weitergabekonten.csv) zeigen neun Stichtage je Kombination in Mrd. Euro von 2025. `ohne80` ist der frühere Bedarf für #81, `luecke81` der neue Betrag vor Umlage und Schuldendienst. `differenz` misst den gesamten Rückgang einschließlich späterer Rückwirkungen. `betriebe` und `ausland` sind die direkten Gegenposten. `haushalte` ist die verbleibende Gegenbuchung einschließlich veränderter Steuern und Transfers vor Umlage, kein Lebenssaldo. `regeln` nennt die aktuell wirksamen Regeln. Nach ihrem Ende kann die Differenz weiter von null abweichen. Die übrigen Felder entsprechen den [bisherigen Konten](Gegenfinanzierung-Methode.md#daten-und-leseschlüssel).
- [Lebenssalden](ergebnisse/restfinanzierung.csv) und [Weitergabe](ergebnisse/weitergabefinanzierung.csv) enthalten alle 16 Kombinationen bei gleicher Laufzeit. Für die [Stabilität über vier Laufzeiten](ergebnisse/reststabilitaet.csv) und die [Gegenprobe](ergebnisse/weitergabestabilitaet.csv) gelten die bisherigen Kriterien. Ein Wechsel erfordert Beträge jenseits eines halben Cents auf beiden Seiten von null. Die zusätzliche Schwelle von 1.000 € ist frei gewählt.
- Der [Paarvergleich](ergebnisse/restvergleich.csv) ordnet jede Variante genau derselben Finanzierung und Laufzeit zu. `wechsel_durch_deckung` zählt Vorzeichenwechsel vom alten zum neuen Lauf, `wechsel_durch_weitergabe` vom neuen Lauf zur alternativen Lastverteilung. `delta_min` und `delta_max` messen die kleinste und größte Änderung durch die Zusatzmaßnahmen in Euro. `einschliesslich_weitergabe` prüft alle neuen Varianten zusammen, `durchgehend` schließt den alten Stand ein. Die Zeilen mit `dauer=alle` bündeln die vier Laufzeiten. Leere Weitergabefelder kennzeichnen Programme ohne diese Steuer.

## Reproduktion

Vom Repository-Stamm mit den versionierten Eingaben und Ergebnissen der Vorgängerrechnung ausführen.

```sh
python3 -B -m forschung.simulation.alter.restfinanzierung
python3 -B -m forschung.simulation.alter.restvergleich
python3 -B -m unittest forschung.test_restfinanzierung
python3 -B -m forschung.simulation.alter.finanzansicht --mit-deckung
```

Der erste Befehl berechnet die 640 Kombinationen seriell neu. Die beiden ersten Befehle vergleichen die Tabellen mit dem gespeicherten Stand und erneuern sie nur mit `--schreiben`. Für die interaktive Ansicht reicht der letzte Befehl. Danach `output/forschung/restfinanzierung-82/index.html` lokal öffnen. Die Auswahl wechselt zwischen bisheriger Rechnung, zusätzlichen Maßnahmen und vollständiger Weitergabe.
