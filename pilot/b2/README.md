# B2 · Welche Einzelregeln halten der Gegenrechnung stand?

[Auftrag #6](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/6) · [Sollrechnung](soll.py) · [Modellanschluss](adapter.py) · [Freigabeliste mit Einzelwerten](freigabeliste.json) · [Prüfung](pruefen.py)

**Vorarbeit vom 20.12.2026.** GETTSIM 1.4.0 reproduziert 70 von 89 Prüfwerten unmittelbar. 15 weitere stimmen erst nach Cent-Rundung des Endbetrags. Vier weichen ab. Eine Nettozahl für die [Musterfragen](../a1/README.md) bleibt gesperrt. Die Sollrechnung verwendet eigene Dezimalformeln aus den unten verlinkten Quellen. Die unabhängige menschliche Zweitprüfung steht aus. [Pilotentscheidung](../../forschung/p12/README.md), historische Rechtsprüfung und fachliche Abnahme stehen aus.

## Warum ein Cent und ein halbes Jahr wichtig sind

| Fall | Soll | Modell nach ggf. Cent-Rundung | Ist minus Soll | Entscheidung |
|---|---:|---:|---:|---|
| 1.349,15 € brutto monatlich, RV am 22.02.2025 | 102,17 € | 102,16 € | −0,01 € | Übergangsbereich sperren |
| 1.350,55 € brutto monatlich, RV am 22.02.2025 | 102,34 € | 102,35 € | +0,01 € | Übergangsbereich sperren |
| 11.784 € zu versteuern, Wissen am 01.07.2024 | 25 € | 0 € | −25 € | damalige Rechnung sperren |
| 15.000 € zu versteuern, Wissen am 01.07.2024 | 581 € | 548 € | −33 € | damalige Rechnung sperren |

**Beispiel RV.** Bei 1.349,15 € ergibt die Arbeitnehmerformel 2.000 × (1.349,15 − 556) / 1.444 = 1.098,545706… €. Nach [§ 20 SGB IV](https://www.gesetze-im-internet.de/sgb_4/__20.html) und [Rundschreiben, S. 21](https://www.kbs.de/SharedDocs/Downloads/DE/VersicherungsrechtBeitraegeMeldungen/Downloads/Uebergangsbereich_idF_20_12_2022.pdf?__blob=publicationFile&v=2#page=21) zuerst auf 1.098,55 € runden. Davon 9,3 % ergeben 102,16515 €, also 102,17 €. Der rohe Modellwert 102,16475069… € passt zur ungerundeten Grundlage. Bloßes Runden am Ende behebt das Problem nicht. Die beiden kritischen Fälle sind gezielte Grenzproben. Bei 1.350 € und 1.500 € ergeben sich nach Rundung dagegen übereinstimmend 102,27 € und 121,60 €. Die Prüfung betrifft die Regel 2025. Der Zielmonat Januar 2027 erfordert einen eigenen Rechtsstand.

**Beispiel ESt.** GETTSIM erhält für beide 2024-Gruppen denselben Rechtsstichtag 01.07.2024. Nur die Sollrechnung wechselt den Wissensstand. Damals galten [11.604 € und der Faktor 922,98](https://stberh.bundesfinanzministerium.de/lsth/2024/A-Einkommensteuergesetz/IV-Tarif/Paragraf-32a-Druck/inhalt.html). Erst die [Verkündung am 05.12.2024](https://www.recht.bund.de/bgbl/1/2024/386/VO.html) brachte rückwirkend [11.784 € und 954,80](https://ao.bundesfinanzministerium.de/esth/2024/A-Einkommensteuergesetz/IV-Tarif-31-34b/Paragraf-32a/inhalt.html). Für die abschließende Jahresbetrachtung mit Wissen vom 22.02.2025 stimmen beide Modellwerte. Bei einer Rekonstruktion der Erwartung im Juli den ursprünglichen Tarif separat versionieren und prüfen.

## Prüfumfang und Herleitung

Die 18 Gruppen enthalten künstliche Einzelwerte. Jeder Tabellenwert gehört zu einer getrennten Rechnung. Das Eingabefeld in der Freigabeliste hat die je Gruppe genannte Einheit. Beträge sind Euro pro Monat, die Einkommensteuer Euro pro Jahr. Stichtag ist der 22.02.2025, soweit nicht anders angegeben. Frühere Zeitstände prüfen einzelne historische Regeln. Heute verfügbare Gesetzestexte, Tabellen und Handbücher sind Nachweise für die Rekonstruktion. Ihre bloße Verfügbarkeit heute belegt keine historische Veröffentlichung genau dieser Dokumentfassung.

| Regel und Fallzahl | Festgelegte Eingaben und Sollweg | Gültigkeit der Probe |
|---|---|---|
| Mini 6, Midi 6 | Einzelner regelmäßiger Job. [Geringfügigkeits-Richtlinien S. 3](https://www.minijob-zentrale.de/SharedDocs/Downloads/DE/Rundschreiben/Geringf%C3%BCgigkeitsrichtlinien-2023.pdf?__blob=publicationFile&v=3#page=3) und [§ 8 SGB IV](https://www.gesetze-im-internet.de/sgb_4/__8.html). 12,41 bzw. 12,82 × 130 / 3 auf volle Euro aufrunden. | Mini bis einschließlich 538 € am 01.07.2024 bzw. 556 € 2025. [Übergangsbereich](https://www.gesetze-im-internet.de/sgb_4/__20.html) 2025 darüber bis einschließlich 2.000 €. Nur Einstufung. |
| RV 16 | Gewerblicher versicherungspflichtiger Minijob ohne Befreiung. [Mindestens 175 €](https://www.minijob-zentrale.de/DE/die-minijobs/rentenversicherungspflicht/detailseite) × 18,6 % abzüglich [15 % des tatsächlichen Entgelts](https://www.gesetze-im-internet.de/sgb_6/__168.html). Im Übergangsbereich siehe oben. Regulär 9,3 % bis 8.050 €. | Arbeitnehmeranteil, unter Regelaltersgrenze, voller Monat. Übergangsbereich gesperrt. |
| AV 5 | [§ 341](https://www.gesetze-im-internet.de/sgb_3/__341.html) und [§ 346 SGB III](https://www.gesetze-im-internet.de/sgb_3/__346.html). Arbeitnehmeranteil 1,3 % bis 8.050 €. | Nur reguläre Beschäftigung, keine Altersbefreiung. |
| KV 6 | [14,6 %](https://www.gesetze-im-internet.de/sgb_5/__241.html) und als Testkasse [2,5 % Referenz-Zusatzbeitrag 2025](https://www.bundesgesundheitsministerium.de/presse/pressemitteilungen/finanzentwicklung-gkv-2025) bis 5.512,50 €. [Je zur Hälfte](https://www.gesetze-im-internet.de/sgb_5/__249.html), [Zusatzanteil separat gerundet, S. 148](https://gkv-ag.de/wp-content/uploads/2025/05/Pflichtenheft-EA_V2025-2.pdf#page=148). | Regulär gesetzlich versichert. Die reale Kasse kann andere Sätze haben. GETTSIM liefert hier einen kombinierten Betrag. Getrennte Rundung ist damit nur an den Testpunkten bestätigt. |
| PV 6 | [BMG-Tabelle vom 20.12.2024](https://www.bundesgesundheitsministerium.de/presse/pressemitteilungen/bundesrat-billigt-stabilisierung-der-pflegefinanzen). 3.200 € bei 30-jähriger Person außerhalb Sachsens. Kinderlos 2,4 %, mit einem Kind 1,8 %, je weiterem Kind unter 25 bis zum fünften −0,25 Prozentpunkte. | Alle vorhandenen Kinder unter 25. Kinderzahl und Zuschlagspflicht vorgegeben. |
| ESt 13 | Grundtarif für eine Person, zu versteuerndes Einkommen bereits in vollen Euro, keine Sondertatbestände. 2024 siehe oben. [§ 32a EStG 2025](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/IV-Tarif-31-34b/Paragraf-32a/paragraf-32a.html) mit 12.096 € Grundfreibetrag, Zonenwechsel bei 17.444 €, Jahresbetrag abrunden. | Nur genannte Tarifpunkte ohne Progressionsvorbehalt. Keine Ermittlung des zu versteuernden Einkommens aus dem Bruttolohn. |
| KG 6 | [§ 66 EStG, Tabelle](https://esth.bundesfinanzministerium.de/esth/2025/tabellarische-Uebersicht/Kindergeld.html). Null bis zwei Ansprüche × 250 € im Juli 2024 bzw. 255 € 2025. | Monatsbetrag bei vorab geklärter Zuordnung. |
| BG 18 | Erwerbstätig, über 25, kinderlos, nur Lohn, keine höheren Absetzungen. Erste 100 € frei. Zwischen 100 und 1.000 € zunächst 20 %. Vom 30.06. zum 01.07.2023 [Anstieg auf 30 % oberhalb 520 € bis 1.000 €](https://www.arbeitsagentur.de/vor-ort/datei/bildungsziel-planung-2023_ba144973.pdf#page=30). Danach [10 % bis 1.200 €, BA Rz. 11.157](https://www.arbeitsagentur.de/datei/fw-p11-11b-sgb-ii-stand-01072023_ba044381.pdf#page=68). | Nur Erwerbsfreibetrag. Bei 1.000 € wechselt er von 280 € auf 328 €. Das ist kein Auszahlungsbetrag. |
| WG 7 | Eine Person, anrechenbare Miete M bereits 500 €, Y vorgegeben ab 396 €. [Anlage 2](https://www.gesetze-im-internet.de/wogg/anlage_2.html) und [Anlage 3 WoGG](https://www.gesetze-im-internet.de/wogg/anlage_3.html). 1,15 × (500 − (0,04 + 0,0004797 × 500 + 0,00004080 × Y) × Y) auf volle Euro runden. | Nur [Basisformel ab Januar 2025](https://www.recht.bund.de/bgbl/1/2024/314/regelungstext.pdf?__blob=publicationFile&v=3#page=3). Bei Y = 604 bzw. 734 liegen die Beträge mit 363,49902328 € und 313,50018348 € knapp beiderseits eines halben Euros. |

Beitragsgrenzen und Sätze nach [DRV, Werte ab Januar 2025](https://www.deutsche-rentenversicherung.de/SharedDocs/Downloads/DE/Traeger/BayernSued/Zahlen_und_Tabellen/ZuT_2025_1.pdf?__blob=publicationFile&v=4#page=2) und [Meldung vom 22.11.2024](https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2024/241122-sv-rechengroessen-vo-2025). Für die Cent-Rundung gelten [§ 1](https://www.gesetze-im-internet.de/beitrvv/__1.html) und [§ 2 BVV](https://www.gesetze-im-internet.de/beitrvv/__2.html). Die Liste bewahrt den rohen Ist-Wert. Bei numerischen Ergebnissen wird für den Vergleich auf neun Nachkommastellen vereinheitlicht, bei Beiträgen dann extern kaufmännisch auf Cent gerundet. Maßgeblich ist der Vergleichswert abzüglich Soll. Die Einstufungen Mini und Midi verwenden stattdessen einen Wahrheitswert für die Abweichung.

## Was offen bleibt

- Mehrfachjobs, wechselndes Entgelt, Ausnahmen, Beitragsgruppen, Sonderzahlungen, Arbeitgeberanteile, Sachsen und unterjährige Teilmonate brauchen eigene Fälle. Lohnsteuerabzug, Steuerklassen, Splitting, Abzüge, Kinderfreibetrag, Solidaritätszuschlag und Kirchensteuer sind ungeprüft.
- Für Bürgergeld, Kinderzuschlag, Wohngeld und Kinderbetreuung fehlen eine geprüfte Haushaltszuordnung, Bedarfe, Vorrang, Vermögen, lokale Mietgrenzen, Gebühren, geteilte Betreuung, Antrag und tatsächliche Zahlung. Kein automatischer Anspruch oder Bezug. Keine Addition der isolierten Testergebnisse.
- [P02](../../forschung/p02/README.md) bleibt bei Version und offenem Zugang unverändert. Neu sind die Berechnung ausgewählter Beträge, der historische Tarifkonflikt in Euro und die RV-Abweichung. Als Ersatz bleiben die eigenständige Bruttorechnung für L1 und das Zeitfenster für K1. Die Sollformeln gelten ausschließlich für die aufgeführten Fälle.
- [EUROMOD, Deutschlandbericht Y16, S. 28–30](https://euromod-web.jrc.ec.europa.eu/sites/default/files/2026-02/Y16_CR_DE.pdf#page=28) beschreibt die Vergleichsstellen. Für Mini, Midi und Beiträge zuerst Beschäftigungsform und Arbeitnehmeranteil in `tscee_de` angleichen. Für ESt dieselbe Bemessungsgrundlage und Einzelveranlagung in `tin_de` und `tinit_de` verwenden. Kindergeld über `bch00_de`, Wohngeld über `bho00_de`, Bürgergeld über `bunnc_de` bzw. `bsaot_de` zuordnen. Dort erst Anspruchseinheit, Monatsbezug und angenommene Inanspruchnahme abgleichen. Bereits angehobene Löhne mit ausgeschalteter MWA-Option einlesen. Das in P02 vorgesehene J2.0+ wurde hier nicht ausgeführt. Vor einem Zweitlauf Zuordnung zur konkreten Systemversion bestätigen.

## Wiederholen

Ab Projektstamm mit Python ab 3.9 prüfen die ersten beiden Befehle das Archiv ohne Netzwerk und ohne GETTSIM. Für die Neuberechnung die [Umgebung aus P02](../../forschung/p02/README.md#probe-wiederholen) mit Python 3.12.16 verwenden.

```sh
python3 -B pilot/b2/pruefen.py
python3 -B -m unittest discover -s pilot -p 'test_b2*.py'
"$umgebung/venv/bin/python" -B pilot/b2/pruefen.py --live
"$umgebung/venv/bin/python" -B pilot/b2/pruefen.py --ausgabe
```

Der letzte Befehl erzeugt einen neuen Vergleich als JSON auf der Standardausgabe. Ein erfolgreicher Live-Abgleich bedeutet, dass auch die bekannten Abweichungen reproduziert wurden. Veränderungen am Archiv oder am Rechenweg getrennt versionieren und erneut prüfen.

`vergleich(lauf)` übergibt dem austauschbaren Aufruf nur Regelkürzel, Rechtsdatum und eine Liste dezimaler Eingaben als Text. Er erwartet gleich viele Zahlen oder Wahrheitswerte in gleicher Reihenfolge. Der [Adapter](adapter.py) zeigt alle gesetzten Zwischenwerte und Modellziele. Bewusst vorgegebene Eingangsknoten ersetzen die vorgelagerten Berechnungen. GETTSIM erhält weder den Wissensstand noch die Sollwerte. `pruefe(lade())` liefert die offline geprüften Gruppen. Beide Funktionen sind ausschließlich für die Testmatrix bestimmt.
