# Was vor der nächsten Entscheidung fehlt

[Aufgabenübersicht #72](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/72) · [50 Einzelaufträge](abnahme.json) · [Erzeugung](uebergabe.py) · [Tests](../test_abnahme.py)

Stand 22.12.2026, Abgleich mit den 28 fachlichen Issues. Alle 50 Punkte sind offen. Die ursprüngliche [Übersicht](README.md) und das eingefrorene Forschungsdesign behalten ihre jeweilige Fassung. Punkt 03 enthält hier die neu recherchierten 311 Verweise. Die Liste synchronisiert sich nicht automatisch. Vor neuer Ausgabe Änderungen in #72, Einzelissues und Bezugsversionen abgleichen.

## Unmittelbar einsetzbar

- **01–02.** Erstkontakt.md enthält nur den Auftrag. Vorwissen, Unabhängigkeit, Finanzierung, Rollen und sicheren Ablageort klären. P11.zip nach der Beauftragung gezielt übergeben. Im Ordner Namen erst Stufe 1, nach getrennter Sicherung Stufe 2 an A und B geben. Vergleich ausschließlich an U. Keine nachträgliche Blindheit unterstellen.
- **03.** Für jede Person nur das eigene Literaturpaket mit den fünf leeren Bögen und der Anleitung verwenden. Herkunftslisten, frühere Befunde und die jeweils andere Abgabe bleiben getrennt. Pro Suchlauf eigene Kennungen für die spätere Volltextprüfung beibehalten. [Suchbilanz](../literatur/Nachsuche.md)
- **04–05 und 27.** [Messblätter](../../forschung/p07/Teilhabe.md) und [Rechteprüfung](../e1/Rechte.md) getrennt vervollständigen. Für den [historischen Rücktest](../pruefungen/lohn2015/ruecktest/Arbeitsbogen.md) zusätzlich die konkreten Datenstände und Zugangsauskunft dokumentieren. Eine Zusage für eine neuere Welle reicht nicht.
- **09 und 11–12.** Separat je das richtige Programmpaket mit den dazugehörigen sieben Originalen aus zulässiger Quelle bereitstellen. Die Hashkontrolle belegt nur die Fassung. Die unabhängige Auslegung und der Beleg der damaligen Verfügbarkeit fehlen.
- **13–17.** Die Datei Moderation.html ausschließlich zur [gemeinsamen Auszählung](../moderation/README.md) der ersten Runde verwenden. Erst nach geprüfter Übernahme die zweite erzeugen. Das D2-Paket nach dem Test mit den tatsächlichen Korrekturen neu herstellen.
- **46–49.** Für die zweite unabhängige Modellrechnung nur H1-Auftrag.json aushändigen. H2 enthält die leere Archivvorlage. Zukünftige Werte und Zeitnachweise stehen aus. Die [Termine und Grenzen](../h2/README.md) bleiben verbindlich für diesen Entwurf.

Die Blätter 01 bis 50 sind für die Koordination. Sie verweisen auf die eigentlichen Prüfverfahren. A und B sind Rollen innerhalb des jeweiligen Auftrags. Ihre Besetzung je Verfahren getrennt und konfliktfrei klären. Den Koordinationsordner niemals als Ganzes an Prüfende weitergeben. Der Export erzeugt keine Rechteverwaltung, sendet nichts und nimmt keine Abnahme vor.

## Lokal neu erzeugen

Im Projektstamm mit Python ab 3.9. Für die Vollausgabe werden zusätzlich Poppler, die drei [Originalberichte](../literatur/Berichte.md), die neun [Crossref-Antworten](../literatur/Nachsuche.md) im Unterordner cr und die [sieben Originalprogramme](../programmpruefung/README.md) benötigt. Für ZIEL einen noch freien Ordner in einer getrennten Ablage wählen. Ohne beide Optionen entstehen ausschließlich die 50 Leerblätter, Start.md und inventar.json. Die SHA-256-Werte binden die Orientierungshilfen und den Modulprüfer. Für tatsächliche Abnahmen gelten zusätzlich die jeweiligen Modulmanifeste. Die zufällige Reihenfolge der Namensprobe vor Verwendung einmalig sichern.

```sh
: "${ZIEL:?neuer externer Ordner}" "${QUELLEN:?Berichte und cr}" "${PROGRAMME:?Originalprogramme}"
python3 -B -m pilot.stand.uebergabe "$ZIEL" --quellen "$QUELLEN" --programme "$PROGRAMME"
```
