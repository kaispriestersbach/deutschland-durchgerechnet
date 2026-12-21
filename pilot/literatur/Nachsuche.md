# P05 · Was aus den offenen Verweisen geworden ist

Ergänzung vom 22.12.2026 nach Kenntnis der früheren Treffer. [Auswertung](nachsuche.py) · [Acht Suchläufe](repositorien.json) · [Berichtssuche](Berichte.md) · [Protokoll der unabhängigen Auswahl](../../forschung/p05/volltext.md)

| Lauf | Rohverweise | Zur Sichtung pro Person |
|---|---:|---:|
| Erste Suche | 500 | 468 |
| Register mit DOI oder OpenAlex-Kennung | 1.042 | 580 |
| Q38 und N06 | 92 | 92 |
| Crossref ohne DOI im eigenen DOI-Feld | 134 | 134 |
| Repositorien und internationale Websuche | 96 | 85 |
| **Zeilen in fünf Bögen** | | **1.359** |

**Crossref.** Die neun neu geladenen Antworten stimmen in SHA-256, Werk-DOI und Referenzreihenfolge mit den hinterlegten Daten überein. Alle 134 früher leeren Positionen haben jetzt eine auffindbare Bezeichnung. Die Kennung enthält die Karte und die Position ab eins. Der Link in diesem Bogen zeigt auf den **zitierenden** Beitrag. Erst den zitierten Text suchen und beim Volltextübergang den Link durch seinen eigenen Fundort ersetzen. Eingebettete DOI, Reihen und Titelvarianten gesondert vergleichen. Ohne Einsicht ins gedruckte Verzeichnis ist seine Vollständigkeit weiterhin unbekannt.

**Web.** Je einmal kurze Websuche mit den acht gespeicherten Suchtexten und Domainfiltern. Deutschland über EconStor, IZA und peDOCS, ergänzend international über NBER, PMC, IZA und OECD. DL1/DL2 und DK1/DK2 lieferten 6/16 und 6/8 Blöcke. IL1/IL2 und IK1/IK2 lieferten 18/15 und 11/16 Blöcke. Alle Quellenblöcke in Rückgabereihenfolge, URL-Parameter entfernt, Seitenanker für den Abgleich ignoriert. Teilweise nennt der Index nur Autor oder Reihe. Bei IL1-018 ist der Textauszug durch die Nummer des NBER-Papiers ersetzt. Elf identische Links gingen auf frühere Zeilen zurück. Andere Adressen bleiben erhalten, etwa [IZA-Papier 17575](https://docs.iza.org/dp17575.pdf) und [RePEc](https://ideas.repec.org/p/iza/izadps/dp17575.html). Nur eine gezielte Ergänzung, keine vollständige Abfrage aller Kataloge. Länder, Publikationsjahr, Sprache, Übersetzbarkeit der Intervention und Fassung gemäß [Suchplan](suchplan.md) nachgelagert prüfen.

**Wiederholung.** Die Koordination legt in einem privaten Ordner CR für Q25, Q26, Q27, Q35, Q36, Q39, N01, N04 und N05 je die unveränderte Antwort der ersten URL aus dem Feld abrufe der gleichnamigen [Metadaten](metadaten/Q25.json) als Datei mit Kartenkennung und Endung .json ab. Die beiliegenden leeren Bögen sind ohne Neuabruf nutzbar. Neue Antworten bei verändertem Hash separat auswerten. Kein Übertragen alter Entscheidungen.

```sh
set -C
: "${CR:?Crossref-Ordner}" "${SICHTUNG:?geschützter Ordner}"
python3 -B pilot/literatur/nachsuche.py --crossref "$CR" --bogen > "$SICHTUNG/leer-c.csv"
python3 -B pilot/literatur/nachsuche.py --bogen > "$SICHTUNG/leer-web.csv"
```

Ohne `--bogen` gibt das Programm den Herkunftsnachweis für die Koordination aus. Die [Auflösung der Voten](README.md) funktioniert für jeden Lauf separat. Die beiden Sichtungen, der Abgleich der Studienfamilien zwischen allen fünf Läufen, der Abgleich mit den Originalverzeichnissen, weitere Zitate eingeschlossener Publikationen sowie die fachlichen Entscheidungen sind offen. Keine rückwirkende Änderung von P11.
