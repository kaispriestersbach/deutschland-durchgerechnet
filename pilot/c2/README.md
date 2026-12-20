# C2 · Wie bestimmt sind die 21 Programmfelder?

[Auftrag #10](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/10) · [A2 mit Fundstellen](../a2/README.md) · [Varianten](varianten.json) · [Prüfung](pruefen.py) · [Arbeitsbogen](bogen.py)

**Entwurf vom 20.12.2026. Keine menschliche Doppelprüfung.** Das [A2-Register](../a2/register.json) enthält keine anrechenbaren Voten. Alle 42 Bewertungen und die unabhängige Prüfung stehen aus. Die technische Sichtung hat die sieben archivierten PDFs nach Dateiprüfsumme, Seiten und Suchankern mit A2 abgeglichen. Die Entwürfe sind keine Urteile der Rollen A oder B. Kein Feld ist für eine Parteirechnung freigegeben.

## Gleiche Frage für alle Programme

Pro Langfassung betrachten wir genau eine Frage zu Arbeit (allgemeine Lohnuntergrenze), Familie (passendes formelles Zeitfenster) und Wohnen (Wohngeld). P01 grenzt das auf L1, K1 und später S2 ein. Die folgenden Klassen beschreiben **den numerisch bestimmten Teil der Quelle**, unabhängig von der fachlichen Freigabe.

- **Berechenbar** wäre eine vollständige, eindeutig datierte Regel für die untersuchte Größe mit allen nötigen Werten, Geltungsbereichen und Abgrenzungen zum Basispfad. Dafür gibt es in dieser Fassung keinen Nachweis.
- **Teilweise berechenbar** setzt mindestens eine bezifferte, für die Frage nutzbare Teilregel voraus. Für die vier Lohnziele lässt sich ein vorgegebener Stundenumfang gegen einen Zielwert prüfen. Bei den zwei weiteren Feldern sind nur ein Personalschlüssel oder eine Frist bestimmbar. Die Hauptgröße bleibt offen.
- **Offen** bedeutet, dass auch dafür die Angaben fehlen. Ein Verfahren ohne Eurobetrag, eine Ausbauabsicht ohne Zeitfenster oder eine Priorität ohne Tarif liefert keine Null. Dasselbe gilt für eine Leermeldung. Der AfD-Befund zu Werkstätten bleibt von der allgemeinen Lohnhöhe getrennt.

| Programm | Arbeit | Familie | Wohnen | Berechenbar | Teilweise berechenbar | Offen |
|---|---|---|---|---:|---:|---:|
| AfD | offen | offen | offen | 0 | 0 | 3 |
| BSW | Zielwert | offen | offen | 0 | 1 | 2 |
| CDU/CSU | offen | offen | offen | 0 | 0 | 3 |
| FDP | offen | offen | offen | 0 | 0 | 3 |
| Bündnis 90/Die Grünen | Zielwert | offen | offen | 0 | 1 | 2 |
| Die Linke | zweite Stufe | Schlüssel | Frist | 0 | 3 | 0 |
| SPD | Zielwert | offen | offen | 0 | 1 | 2 |
| **Gesamt** | **7 Felder** | **7 Felder** | **7 Felder** | **0** | **6** | **15** |

| Thema | Berechenbar | Teilweise berechenbar | Offen | Für die Rechnung freigegeben |
|---|---:|---:|---:|---:|
| Arbeit | 0 | 4 | 3 | 0 |
| Familie | 0 | 1 | 6 | 0 |
| Wohnen | 0 | 1 | 6 | 0 |

Jedes Feld zählt einmal. Zusatzlesarten erhöhen weder den Zähler noch den Nenner. Die Tabelle sagt nichts über die Güte der Programme aus. Für **alle 21 Felder** bleiben die tatsächliche Durchführung und Wirkung offen. Die Finanzierungsangaben in A2 können Hinweise auf Kostenträger enthalten. Sie belegen für keinen vergleichbaren Gesamtsaldo eine vollständige Deckung. Die frei gesetzten Zahlungen aus [C1](../c1/README.md) dürfen diese Lücke nicht schließen.

## Prüfpaar und Gegenproben

- Die [SPD auf PDF-Seite 23](https://www.spd.de/fileadmin/Dokumente/Beschluesse/Programm/2025_SPD_Regierungsprogramm.pdf#page=23) nennt einen Zielwert von 15 Euro spätestens ab 2026. 1.500 Cent je Stunde sind als Programmbefund gespeichert. Januar 2026 gehört zur gesonderten Modellannahme aus [P08](../../forschung/p08/README.md). Eine abweichende Umsetzung bleibt separat zu prüfen.
- Die [Union auf PDF-Seiten 32–33](https://www.cdu.de/app/uploads/2025/01/km_btw_2025_wahlprogramm_langfassung_ansicht.pdf#page=32) hält am Verfahren mit einer unabhängigen Kommission fest. Der Betrag bleibt leer. Ein externer Vergleichspfad ist weder eine Ankündigung noch die Festschreibung des bisherigen Stundensatzes.
- Die Linke nennt [auf S. 15](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=15) eine Untergrenze und [auf S. 26](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=26) eine Näherung für 2025. Der einzelne Geldwert gilt ausschließlich der zweiten Stufe. Die [Kinderzahlen je Fachkraft](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=38) liefern keinen Dienstplan. Die [Dreimonatsfrist](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=8) betrifft den Bescheid, keine garantierte Zahlung.

In [varianten.json](varianten.json) enthält jedes Feld den Programmbefund und eine separat gekennzeichnete Prüfannahme. Beides sind redaktionelle Vorschläge. Über die Feldkennung führt der Weg zurück zu A2 mit PDF-Seiten, Ausnahmen, Zuständigkeiten und Grenzen. Die Prüfannahme erhält keine erfundenen Zahlen. Eine weitere vertretbare Auslegung erfordert einen neuen datierten Stand.

Der Test entfernt Programm, Quellenort und redaktionellen Wortlaut und legt dieselben fachlichen Merkmale zunächst anonym, dann unter allen sieben Namen vor. In 147 Vergleichen müssen Einstufung, Teilwerte, Geldbetrag und Sperre identisch bleiben. Eine künstliche Bevorzugung lässt den Test scheitern. Die Kontrolle setzt nach der Textauslegung ein. Ob die Namen bereits die Auswahl oder Lesart der Originalstelle beeinflussen, muss die verdeckte Wiederholung nach [P11](../../forschung/p11/README.md) untersuchen.

## Welche Zeitstände außen vor bleiben

Der Informationsschluss ist der 22.02.2025 einschließlich. Die damalige Erstverfügbarkeit der heute archivierten Dateifassungen ist ungeklärt. Ein passendes Beschlussdatum reicht dafür nicht. Die [FDP-Ergänzung vom 13.01.2025](../quellenvergleich.md) stammt aus der Zeit vor dem Stichtag, gehört aber zu einer gesonderten Dokumentart. Die [Unterzeichnung des Koalitionsvertrags am 05.05.2025](https://www.bundesregierung.de/breg-de/aktuelles/koalitionsvertrag-2025-2340970) liegt danach. Beide Nachträge stehen mit eigenem Datum außerhalb der 21 Felder. Spätere Korrekturen bekommen neue Belege, Datum, Anlass und Verweis auf die Vorgängerfassung. Vor einer Erweiterung der Dokumentauswahl dieselben Regeln für alle sieben Programme neu festlegen.

## Zweite Sichtung vorbereiten

Die folgenden Befehle laufen offline aus dem Projektstamm mit Python ab 3.9. Der erste zeigt die Abdeckung, der zweite die einzelnen Einstufungen. Die beiden Arbeitsbögen enthalten Originaladresse und PDF-Prüfsumme, keine vorgeschlagenen Seiten oder Bewertungen. Jede Rolle erhält nur ihren eigenen Bogen. Ausgefüllte Dateien im geschützten Arbeitsbereich außerhalb des Repositorys verwahren.

```sh
python3 pilot/c2/pruefen.py
python3 pilot/c2/pruefen.py --felder
python3 -m unittest discover -s pilot -p 'test_c2*.py'
python3 pilot/c2/pruefen.py --bogen A > "$HOME/c2-a-leer.json"
python3 pilot/c2/pruefen.py --bogen B > "$HOME/c2-b-leer.json"
```

1. **A und B** lesen die festgelegten Originale getrennt. Stabiles Kürzel und Abgabezeit im ISO-Format mit Zeitzone eintragen. Zu jedem Feld die PDF-Seiten als Liste ab 1, Kontext, Instrument, Zielgruppe, Ebene, Ausnahmen, Beginn, Ende, Finanzierung, Wechselwirkungen, eigene Annahmen, Begründung und Teilregel eintragen. Bei unbekannten Angaben die Lücke ausdrücklich benennen. Eine Leermeldung erfordert Suchweg und Umfang.
2. **Codierung** nach [A2](../a2/README.md) als `bestimmt`, `auslegungsbedürftig`, `verfahrensziel`, `offen`, `schweigen` oder `beibehaltung`. Die Abdeckung gesondert nach den drei Klassen oben angeben. Nur ein belegter allgemeiner Stundenlohn kann eine positive ganze Centzahl erhalten. Sonst bleibt der Wert `null`. Mehrere Stufen und andere Einheiten in der Teilregel einzeln belegen.
3. **Vor dem Abgleich** beide Originalvoten mit Zeitstempel und Prüfsumme getrennt sichern. Frühere A2-Voten dürfen nur bei gleicher Quelle, Frage, Feldern und nachgewiesener Unabhängigkeit einmal angerechnet werden. In diesem Stand sind es null. `python3 pilot/c2/pruefen.py --vergleich A.json B.json` vergleicht lokal. Der Bericht enthält Kennungen der Voten als SHA-256 über kanonisches UTF-8-JSON, keine Personenkürzel oder Originalpassagen. Verschiedene Kürzel beweisen keine Unabhängigkeit.
4. **D** erhält je Abweichung beide unveränderten Voten, Originalstelle und abweichende Felder. Auch reine Sprachunterschiede sind zunächst ungeklärt. D dokumentiert separat Kennung, Datum, Rolle, Begründung, beide Lesarten, verbleibende Gegenstimme und Folgen nach [P01](../../forschung/p01/protokoll.md). Ohne belegte Klärung bleibt der Widerspruch gesperrt. »Formal gleich« belegt nur identische Einträge. Vor Vorliegen beider Bögen ist der Dissensstatus »ungeprüft«.

Die Übergabe an C4 erfolgt über `freigabe(daten, feld, zweck)`. Diese Fassung verweigert Regelanwendung, historische Eingabe und Saldovergleich. Erst eine neue Fassung mit dokumentierter Prüfung, geklärter Finanzierung für Salden und [Leitungsentscheidung](../../forschung/p12/README.md) kann den Status ändern.
