# G4 · Wann treffen höhere Energiepreise auf fehlende Alternativen?

[Auftrag #29](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/29) · [Prüfplan](plan.json) · [Rechnung](pruefen.py) · [Gegenproben](../test_g4.py) · [Bogen für die Fachprüfung](votum.md)

**G4.1 vom 20.12.2026 · Technische Machbarkeitsprüfung.** Beim erfundenen Haushalt erhöht der G1-Preissprung 2030 die jährliche Energierechnung um 190 Euro. Im selben Jahr sind weder das Gebäude umgebaut noch das Netz erweitert. Zugang, Kosten und direkte CO₂-Emissionen bleiben getrennte Ergebnisse. Für reale Haushalte, nationale Minderungen und eine Kopplung an G6 fehlen Daten und die unabhängige Prüfung.

## Welche Daten die Rechnung benötigt

Alle Zahlen des Haushalts, auch Energiepreise, Emissionsfaktoren, Zeitgrenzen und Investitionen, sind frei gesetzte Prüfwerte in Preisen von 2025. Die Quellen beschreiben Messmöglichkeiten und Vergleichsgrößen. Aus ihnen wurden keine individuellen Verläufe abgeleitet.

| Größe und Einheit | Quelle zur späteren Prüfung | Offene Daten |
|---|---|---|
| Wohngebäude, m², Baualter, Heizung, Eigentum | [Zensus 2022, Wohnungen und Energieträger](https://www.destatis.de/DE/Presse/Pressemitteilungen/Zensus2022-Pressemitteilungen/PM_zenus2022_45.html) | Gebäude und Wohnungen getrennt zählen. Eigentümer, Mieter, Sanierungszustand und tatsächliche Lasten verbinden. |
| Endenergie in kWh pro Jahr, Gas und Strom getrennt | [Destatis, Energieverbrauch privater Haushalte](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Umwelt/UGR/private-haushalte/_inhalt.html) | Abrechnung, Wetterbereinigung, Nutzwärme, Leerstand, Anlagenwirkungsgrad und Mehrverbrauch nach Sanierung. |
| Bedarf an Wegen, Pkw-km/Jahr, Liter oder kWh pro 100 km | [Mobilität in Deutschland 2023, Ergebnisbericht](https://www.mobilitaet-in-deutschland.de/pdf/MiD2023_Ergebnisbericht.pdf#page=67) | Fahrzeugbesetzung, Mehrzweckwege, ausgefallene Wege, Ladezugang und reale Verbräuche. |
| Erreichbarkeit von Arbeit und Lebensmitteln, Minuten je einfachem Weg | [Thünen-Landatlas, Lebensmittelgeschäfte](https://literatur.thuenen.de/digbib_extern/dn060163.pdf#page=36) | Haustür, Öffnung, Fahrplan mit Warte- und Rückweg, Barrierefreiheit, freie Plätze, tatsächliche Ziele und Erschwinglichkeit. |
| Importpreisindex 2025 = 100 und Endpreise in Cent je kWh bzw. Liter | [G1-Außenpfad](../g1/README.md) und [UBA-Methodik zu Endverbrauchspreisen](https://www.umweltbundesamt.de/publikationen/endverbrauchspreise-der-energietraeger-fuer-die) | Beschaffung, Preisbindung, Vertriebs- und Netzkosten, Steuern, Abgaben, CO₂-Preis und Verzögerung je Vertrag. |
| Direkte Verbrennung in g CO₂ je kWh Gas bzw. Liter Benzin | [UBA, CO₂-Emissionsfaktoren für fossile Brennstoffe](https://www.umweltbundesamt.de/publikationen/co2-emissionsfaktoren-fuer-fossile-brennstoffe-0) | Heizwertbezug, Brennstoffgemisch, zeitlich passende Stromerzeugung, Herstellung, Vorketten und weitere Treibhausgase. |

**Zeitgrenze.** Dies ist eine Entwicklungsrechnung mit später bekannten Unterlagen. Erhebungsjahr und damalige Verfügbarkeit sind getrennt zu belegen. Keine Rückdatierung auf den 22.02.2025. Die Quellen liefern keine gemeinsame Stichprobe von Gebäuden, Verträgen und Wegen.

## Was Q31 als beschlossen oder geplant führt

Das [UBA-Instrumentenpapier Q31](https://www.umweltbundesamt.de/publikationen/instrumente-fuer-die-treibhausgas-projektionen-2025) erschien im Dezember 2024. Die Annahmen wurden am 06.11.2024 abgeschlossen. Das Mit-Maßnahmen-Szenario (MMS) enthält bereits beschlossene und weitgehend umgesetzte Instrumente. Das Mit-weiteren-Maßnahmen-Szenario (MWMS) ergänzt damals geplante Instrumente. Die Zuordnung beschreibt den damaligen Modellstand. Sie ersetzt keine aktuelle Rechtsprüfung.

- **Gebäude.** [Tabelle 1, S. 23](https://www.umweltbundesamt.de/system/files/medien/11850/publikationen/projektionen_2025-instrumentenpapier_korr_2.pdf#page=23) führt das Gebäudeenergiegesetz in beiden Szenarien und eine Weiterentwicklung der energetischen Standards nur im MWMS. Ein einzelner Sanierungstermin lässt sich daraus nicht ableiten.
- **Verkehr.** [Tabelle 96](https://www.umweltbundesamt.de/system/files/medien/11850/publikationen/projektionen_2025-instrumentenpapier_korr_2.pdf#page=98) setzt das Deutschlandticket 2025 mit 58 Euro monatlich an und beendet es im MMS danach. [Tabelle 113](https://www.umweltbundesamt.de/system/files/medien/11850/publikationen/projektionen_2025-instrumentenpapier_korr_2.pdf#page=112) unterstellt im MWMS die Fortsetzung ab 2026 für real 58 Euro. Die Gegenprobe gibt für 2026 im MMS einen fehlenden Tarif aus. Das bedeutet weder kostenlose Beförderung noch fehlenden Busverkehr.

G4 vergleicht eigene Ablaufvarianten. Die Ticketprobe bleibt außerhalb des Haushalts. Auch eine finanzierte Fahrkarte schafft keine Verbindung. Für einen späteren Instrumententest nach [P08](../../forschung/p08/README.md) sind Beschluss, Mittelabfluss, Genehmigung, Bau, verfügbare Leistung und tatsächliche Nutzung je Standort zu belegen.

## Den Preis und den Umbau getrennt nachrechnen

Ein selbst bewohntes Einfamilienhaus mit 100 m² verbraucht für die Heizung 12.000 kWh Gas pro Jahr. Der Pkw fährt 10.000 km bei sieben Litern je 100 km. Alle übrigen Ausgaben bleiben außerhalb der Rechnung. Die Basis behält Haus und Fahrzeug ohne Ersatzinvestition. Beide Arme sehen denselben [G1-Pfad](../g1/pruefen.py).

| Träger | Fester Preisanteil | Importabhängiger Anteil bei Index 100 | Endpreis bei 120 | Direkte Emissionen im Beispiel |
|---|---:|---:|---:|---:|
| Gas | 7 ct/kWh | 5 ct/kWh | 13 ct/kWh | 200 g CO₂/kWh |
| Benzin | 120 ct/l | 50 ct/l | 180 ct/l | 2.300 g CO₂/l |
| Strom | 20 ct/kWh | 10 ct/kWh | 32 ct/kWh | 0 g CO₂/kWh am Verbrauchsort |

Der Endpreis ist fester Anteil plus importabhängiger Anteil mal Energieindex geteilt durch 100. Bei 100 kosten Heizung und Pkw 1.440 + 1.190 = **2.630 Euro**. Im Pfad `bruch` ab 2030 bei 120 sind es 1.560 + 1.260 = **2.820 Euro**. Die Differenz von 190 Euro steckt bereits in den Endpreisen. Der allgemeine Importpreisindex von 110 wird dafür nicht zusätzlich verwendet. Bei unveränderten Mengen bleibt die direkte Verbrennung bei 2.400 + 1.610 = 4.010 kg CO₂ im Jahr.

| Variante | Ablauf und Finanzierungsgrenze | Laufende Energie 2035 im Pfad mit Bruch |
|---|---|---:|
| Basis | Unveränderter Bestand | 2.820 € |
| Plan | 2031 Gebäudehülle für 18.000 €, danach 9.000 kWh Gas. 2032 Busangebot, 2033 Netzkapazität. 2034 Wärmepumpe für 15.000 € mit 3.000 kWh Strom. 2035 Elektroauto für 24.000 € mit 20 kWh je 100 km. | 1.600 € |
| Spät | Alle Termine drei Jahre später. Bis 2035 nur die Hülle und der Bus fertig. | 2.430 € |
| Begrenzt | Hülle wie geplant. Ohne zusätzlichen Netzanschluss fallen beide elektrischen Umstellungen aus. Der Busausbau unterbleibt ebenfalls. | 2.430 € |

Im Plan werden 2035 die 3.000 kWh für Wärme und 2.000 kWh fürs Auto zusammen einmal abgerechnet. Einschließlich Fahrzeugkauf ergibt das 25.600 Euro in diesem Jahr. Der Unterschied zur Basis ist **+22.780 Euro** trotz 1.220 Euro weniger laufender Kosten. Die direkten Emissionen der erfassten Verbrennung fallen auf null. Über Stromerzeugung oder Klimaneutralität sagt das nichts aus.

Anschaffungen werden einmal bei Inbetriebnahme bezahlt. Für die kumulierte Probe 2025–2045 stehen im Plan mit Bruch 57.000 Euro Anschaffungen und 15.190 Euro geringere laufende Kosten gegenüber. Die Differenz beträgt 41.810 Euro undiskontiert. Restwerte, ersetzte Anschaffungen, Kredite, Förderung, Wartung, öffentliche Kosten von Netz und Bus sowie Mietumlagen fehlen. Eine Rentabilitätsrechnung und ein öffentlicher Saldo sind gesperrt.

## Ist Arbeit oder Versorgung erreichbar?

Die Probe nimmt die schnellste verfügbare Verbindung je Ziel. Einfache Wege bis einschließlich 45 Minuten zur Arbeit und 20 Minuten zum Lebensmittelgeschäft zählen als erreichbar. Mit Auto gelingen beide Wege in 25 und 10 Minuten. Ohne Auto braucht man zuerst 65 Minuten mit dem Bus zur Arbeit und mangels Bus zum Geschäft 35 Minuten zu Fuß. Nach dem Busausbau sind es 40 und 15 Minuten. Der Eintrag `bus_alt_min: null` bezeichnet hier ausdrücklich die fehlende Verbindung zum Geschäft. Unbekannte Verfügbarkeit darf nicht als gesicherter Ausfall eingetragen werden.

Die Alternative ohne Auto ist eine isolierte Erreichbarkeitsprobe. Für die Haushaltsrechnung bleiben Pkw-Kilometer konstant. Ohne beobachtete Verkehrsmittelwahl folgen aus einer neuen Linie weder vermiedene Fahrten noch neue Fahrgeldausgaben. Die Preiswirkung auf die zeitliche Erreichbarkeit ist unbekannt.

## Übergabe an G6

Alle drei G1-Varianten und beide Außenpfade werden von 2025 bis 2045 je mit den drei Umbauvarianten geprüft. Die 18 Paare sind Alternativen. Sie dürfen weder summiert noch auf G1-Personen hochgerechnet werden. Das Wanderungsszenario beeinflusst diesen Einzelhaushalt nicht.

```python
from pilot.g1.pruefen import aussenpfad
from pilot.g4.pruefen import lauf, uebergabe, pruefe_uebergabe

a = aussenpfad("W2", "bruch")
b = aussenpfad("W2", "bruch")
jahre = lauf(a, b, "plan")["jahre"]
probe = uebergabe(a, b, "plan")
pruefe_uebergabe(probe, a, b, "plan", gebucht=[])
```

Der Vertrag enthält 42 Einträge je Paar. Der Schlüssel besteht aus G1-Kennung, Umbauvariante, Jahr, Arm, Haushalt und Konto. Die übernehmende Stelle muss schon belegte Schlüssel im Laufregister mitgeben. Wiederholte Schlüssel, ergänzte Schockbeträge und geänderte Pfade scheitern am Abgleich. Der Prüfer führt selbst kein dauerhaftes Buch.

G1 liefert hier den Energieindex als angenommenen Importpreistreiber. G4 verbucht ausschließlich den daraus abgeleiteten Endverbrauch. [G6 #44](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/44) darf die ausgewiesenen Haushaltsbeträge und die Erreichbarkeit mit Auto nur lesen. Die Importrechnung bleibt leer. Für die Handelsbilanz fehlen Importmengen, Herkunft, Währung und Preise frei Grenze. Auch ein indirekter Energieanteil im allgemeinen Importpreis müsste vor einer Kopplung herausgerechnet werden. Nachfrage, Zins, Investitionen und Produktivität erzeugen in dieser Probe keine weitere Rückwirkung.

## Prüfung

Im Projektstamm ab Python 3.9 mit der Standardbibliothek ausführen. Die JSON-Ausgabe enthält vier ausgewählte Jahre und Summen. `lauf` liefert die vollständige Reihe. `pruefe(bericht())` vergleicht alle Berichtsfelder mit dem Neuaufbau.

```sh
python3 -B pilot/g4/pruefen.py --json
python3 -B -m unittest pilot.test_g4
```

Die Fachentscheidung steht aus. Der [leere Prüfbogen](votum.md) trennt die Nachrechnung von der Entscheidung über empirische Teilwirkungen und die G6-Kopplung.
