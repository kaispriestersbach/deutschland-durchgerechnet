"""Fachlicher Erstabgleich von EVS-Berichtszeilen mit der Lieferregel in § 12 UStG.

Die Nummern links sind Zeilen von 63231-01, keine erfundenen SEA- oder Zollcodes.
Jede Regel bezieht sich auf die inländische Lieferung der bezeichneten Ware.
"""
from .quelle import check

# Zeilen, modellierter Ausgangssatz, Prüfstellen in Anlage 2, Grund der Einordnung.
# Bei offenen Klassen bezeichnen die Nummern mögliche Teilmengen, keine Gesamtfreigabe.
REGELN = (
    ("4-6", None, "", "Sammelposten mit unterschiedlichen Waren"),
    ("7 183-190 192-196", 19, "", "Alkohol und Tabak außerhalb der Reform"),
    ("191", 19, "", "Bier und Malztrunk außerhalb der modellierten Lebensmittelregel"),
    ("8", 7, "13 14 31", "Getreide und typische Back- und Teigwaren"),
    ("9 10", 7, "13", "Getreide einschließlich Reis"),
    ("11 12", 7, "14", "Getreidemehl"),
    ("13-14 16-23 25-29", 7, "31", "Backwaren und Getreidezubereitungen"),
    ("30", None, "13 14 31", "Restgruppe ohne vollständige Zusammensetzung"),
    ("31 32", None, "1 2 28", "Tierart und Abgrenzung lebender Tiere prüfen"),
    ("33-40", 7, "2", "Fleisch für den Verzehr"),
    ("41-44", 7, "2 28", "Fleisch und Zubereitungen"),
    ("45 49-52", None, "3 28", "Unter anderem Ausnahmen für Hummer, Austern oder Kaviar prüfen"),
    ("46 47", 7, "3", "Speisefisch, keine Zierfische"),
    ("48", None, "28", "Fischkonserven und mögliche Ausnahmen bei Zubereitungen"),
    ("53 63 64 67 70", None, "4 33 35", "Milcherzeugnis, Pflanzenerzeugnis oder Getränk unterscheiden"),
    ("54-57 59-61 65-66 68-69", 7, "4", "Milch, Milchprodukte und Speiseeier"),
    ("58", None, "33 35", "Pflanzendrink und feste Zubereitung unterscheiden"),
    ("62", 7, "4 31", "Käse und typische panierte Erzeugnisse"),
    ("71", None, "4 26", "Butter und Fette, Teilpositionen prüfen"),
    ("72-74 76", 7, "26", "Speiseöle und Speisefette für den Verzehr"),
    ("77 78", None, "26", "Fettart und Verarbeitung prüfen"),
    ("75", 7, "4", "Butter"),
    ("79-81 99 105-107", None, "11 32", "Früchte und Zubereitungen, Grenzfälle und Säfte prüfen"),
    ("82-98 100-104", 7, "11", "Essbare Früchte und Nüsse"),
    ("108 109 125 129 130 134-136", None, "10 11 15 32", "Gemüse, Kochbananen oder verarbeitete Mischung"),
    ("110-124 126 128 132 133", 7, "10", "Essbares Gemüse, Speisekartoffeln und Hülsenfrüchte"),
    ("127", None, "10", "Position 0714 nur teilweise erfasst, etwa Topinambur"),
    ("131", 7, "15 32", "Typische Kartoffelzubereitungen"),
    ("137 139 141 150", None, "29 33 41 43", "Rezeptur und Art des Süßungsmittels prüfen"),
    ("138 140 142", 7, "29", "Zucker und typische Zuckersirupe"),
    ("143", 7, "4 32", "Honig und Fruchtzubereitungen"),
    ("144", 7, "32", "Nusszubereitungen"),
    ("145 147 148", 7, "30", "Kakaohaltige Lebensmittel"),
    ("149", 7, "33", "Speiseeis als Ware"),
    ("151-155 158-162", None, "12 18 21 28 31 33 36 39", "Zutaten, Darreichung und Warenposition fehlen"),
    ("156", 7, "33", "Suppen als Ware"),
    ("157", 7, "31", "Pizza und Quiche als Backware"),
    ("163", None, "", "Ware nicht näher bezeichnet"),
    ("164 173 180 182", None, "4 33 35", "Zusammensetzung und Milchanteil fehlen"),
    ("165", 19, "32", "Frucht- und Gemüsesäfte ausdrücklich ausgenommen"),
    ("166 170 172", None, "12 21 33", "Abgrenzung von Zubereitungen und Fertiggetränken"),
    ("167 171", 7, "12", "Kaffee oder Tee zur Zubereitung"),
    ("168 169", 7, "33", "Extrakte und Ersatzkaffee zur Zubereitung"),
    ("174", 19, "34", "Abgepacktes Trinkwasser für Endverbraucher"),
    ("175 179", None, "33 35", "Auch Pulver oder Tabletten enthalten"),
    ("176-178 181", 19, "35", "Typische Erfrischungsgetränke ohne begünstigten Milchanteil"),
    ("197", None, "", "Nachrichtlich über alle Warengruppen, kein inländischer Umsatz"),
)

# Zeilen der gruppierten Tabellen 02–08 auf die Positionen der Detailtabelle 01.
GRUPPEN = (4, 5, 6, 8, 31, 45, 53, 71, 79, 108, 137, 151, 163,
           164, 165, 166, 170, 173, 174, 175, 180, 183, 184, 193, 197)


def regeln():
    ergebnis = {}
    for teile, satz, nummern, grund in REGELN:
        for teil in teile.split():
            grenzen = teil.split("-")
            for i in range(int(grenzen[0]), int(grenzen[-1])+1):
                check(i not in ergebnis, "Doppelte Regel für Zeile " + str(i))
                if i == 197 or satz == 19:
                    status = "ausgeschlossen"
                elif satz is None:
                    status = "offen"
                elif i >= 164:
                    status = "Reformumfang offen"
                else:
                    status = "Kandidat"
                ergebnis[i] = dict(satz_prozent=satz, anlage_2_nr=nummern,
                                   reform=status, begruendung=grund)
    return ergebnis
