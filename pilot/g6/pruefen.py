"""G6.1 · Technische Außenwirtschaftsproben. Kein Gesamtmodell."""
import argparse
from decimal import Decimal, ROUND_HALF_UP
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.g1 import pruefen as g1
from pilot.g4 import pruefen as g4


STAND = {
    "pilot/g6/plan.json": "3ee5d8561ded383af62a783ed0fbd72ea9e4a60927d758651ef844e796485891",
    "pilot/g6/quellen.json": "b60c23b4a471f8b781c7edaba6ad8b07104b3352c6262a38e56a7981bb02dcc2",
    "pilot/g1/pruefen.py": "692f6488a13c243cf6787e2d95e55b52e64ea7b53fcb2c88bb7884e3eeb86138",
    "pilot/g4/pruefen.py": "0adec3e7f3e1588dee118a147c410af062cf4609e8b049037071816c355f119d",
    "forschung/p09/vertrag.json": "e601d58141afb79e4828f06ce0efdf078e3a973be4a469939190f3e9446d923c",
}
STRUKTUREN = ("einfach", "partner", "investoren", "beide")
ARME = ("basis", "reform")


def check(ok, text):
    if not ok:
        raise ValueError("G6 · " + text)


def lese(datei):
    daten = (ROOT / datei).read_bytes()
    check(sha256(daten).hexdigest() == STAND[datei], "Fassung prüfen · " + datei)
    if datei.endswith(".json"):
        return json.loads(daten)


def referenz():
    werte = lese("pilot/g6/quellen.json")
    quellen = g1.lade("konzept/quellen.json")
    check(all(werte[f"Q{i}"] == quellen[i-1]["url"] for i in (43, 44)), "Modellreferenzen")
    d = werte["destatis"]
    zahlen = {k: Decimal(str(v)) for k, v in d["gesamt"].items()}
    test = {}
    for monat, bezug in (("2024-01", "vorjahr"), ("2024-12", "vormonat")):
        rate = 100 * (zahlen["2025-01"] / zahlen[monat] - 1)
        test[bezug] = float(rate.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))
        check(test[bezug] == d["januar_2025_" + bezug + "_prozent"], "Destatis · " + bezug)
    e = werte["auslandsnachfrage"]
    revision = [float(Decimal(str(j)) - Decimal(str(m)))
                for m, j in zip(e["maerz_2025"], e["juni_2025"])]
    check(len(revision) == 4 and revision == e["revision"], "Revision der Auslandsnachfrage")
    return {**werte, "nachgerechnet_prozent": test, "nachgerechnet_prozentpunkte": revision,
            "parameter": None}


def prozent(betrag, satz):
    check(type(betrag) is int and betrag >= 0 and type(satz) is int and satz >= 0, "Einheit prüfen")
    wert, rest = divmod(betrag * satz, 100)
    check(rest == 0, "Nicht ganzzahliger Prüfwert")
    return wert


def finanzierung(plan, jahr, arm, anfang, zins_delta):
    check(arm in ARME and type(jahr) is int and jahr in g1.JAHRE, "Kalender oder Arm")
    check(type(anfang) is int and anfang >= 0 and type(zins_delta) is int, "Schuld oder Zinseinheit")
    transfer = plan["nominal_cent"] if arm == "reform" and jahr >= plan["ab"] else 0
    konsum = prozent(transfer, plan["konsum_prozent"])
    importe = prozent(konsum, plan["davon_import_prozent"])
    bp = plan["basiszins_bp"] + zins_delta
    check(bp >= 0 and plan["tilgung_cent"] == 0 and importe <= konsum <= transfer, "Finanzierung prüfen")
    zins = (anfang * bp + 5000) // 10000
    kredit = transfer + zins
    konten = {"haushalt": transfer - konsum, "anbieter": konsum - importe,
              "staat": kredit - transfer - zins, "ausland": importe + zins - kredit}
    check(sum(konten.values()) == 0, "Nicht ausgeglichene Zahlungsströme")
    return {"transfer_cent": transfer, "konsum_cent": konsum, "zusatzimporte_cent": importe,
            "anfang_cent": anfang, "zins_bp": bp, "zinskosten_cent": zins, "kredit_cent": kredit,
            "ende_cent": anfang + kredit, "zahlungsstroeme_cent": konten}


def verteilung(probe, aussen, struktur):
    """Umschichten innerhalb fester G1-Mengen. Kein zweiter aggregierter Schock."""
    check(struktur in STRUKTUREN and aussen["partnerreaktion"] in ("aus", "Handelshürde"), "Struktur")
    huerde = aussen["partnerreaktion"] == "Handelshürde"
    partner = huerde and struktur in ("partner", "beide")
    investor = huerde and struktur in ("investoren", "beide")
    export = prozent(probe["export_stueck_2025"], aussen["exportnachfrage_index"])
    invest = prozent(probe["investition_cent_2025"], aussen["investitionsindex"])
    x = prozent(export, probe["partner_bei_huerde_prozent" if partner else "partner_anteil_prozent"])
    i = prozent(invest, probe["investor_bei_huerde_prozent" if investor else "investor_anteil_prozent"])
    check(x <= export and i <= invest, "Ungültige Aufteilung")
    return {"exportmenge_stueck": x, "uebrige_exporte_stueck": export - x,
            "investition_cent": i, "uebrige_investitionen_cent": invest - i}


def energie(basis, reform, daten, *, gebucht=()):
    vertrag = g4.pruefe_uebergabe(daten, basis, reform, "plan", gebucht=gebucht)
    check(vertrag["buchung"] == "nur G4" and vertrag["kopplung"] is False
          and vertrag["importrechnung"] is None, "Zuordnung des Energieaufwands")
    werte = {}
    for zeile in vertrag["zeilen"]:
        _, _, jahr, arm, _, _ = zeile["schluessel"]
        check(zeile["energiepreis_index"] == basis["jahre"][jahr]["energiepreis_index"],
              "Energiepreisindex")
        werte.setdefault(jahr, {"erneut_gebucht_cent": 0})[arm + "_cent"] = zeile["energieausgaben_cent"]
    return werte


def lauf(basis, reform):
    for datei in STAND:
        if not datei.startswith("pilot/g6/"):
            lese(datei)
    plan = lese("pilot/g6/plan.json")
    vertrag = g1.pruefe_paar(basis, reform)
    check(vertrag["variante"] == "W2" and vertrag["indexbasis"] == plan["preisjahr"], "W2 und Preisjahr")
    g4_werte = energie(basis, reform, g4.uebergabe(basis, reform, "plan"))
    anfang = dict.fromkeys(ARME, 0)
    jahre = {}
    for j in g1.JAHRE:
        jahr = str(j)
        pfad = vertrag["jahre"][jahr]
        bruch = pfad["partnerreaktion"] == "Handelshürde"
        arme = {}
        for arm in ARME:
            zahlung = finanzierung(plan["transfer"], j, arm, anfang[arm],
                                    pfad["zinsveraenderung_basispunkte"])
            anfang[arm] = zahlung["ende_cent"]
            # Gleiches nominales Importbudget, in Einheiten des Testkorbs zu 2025er Preisen.
            menge = Decimal(zahlung["zusatzimporte_cent"]) * 100 / pfad["importpreis_index"]
            arme[arm] = {**zahlung, "importe_zu_2025_cent": int(menge.quantize(1, rounding=ROUND_HALF_UP))}
        strukturen = {}
        for name in STRUKTUREN:
            probe = verteilung(plan["teilprobe"], pfad, name)
            strukturen[name] = {arm: {**werte, **probe, "zahlungsstroeme_cent":
                                       dict(werte["zahlungsstroeme_cent"])} for arm, werte in arme.items()}
        jahre[jahr] = {"aussenpfad": pfad, "strukturbruch": bruch,
                       "rahmen": plan["europa"]["bruch" if bruch else "konstant"],
                       "g4": g4_werte[jahr], "strukturen": strukturen, "gesamtwirkung": None,
                       "uebertragbar": False, "reaktion_empirisch": None}
    return {"kennung": vertrag["kennung"], "preisjahr": plan["preisjahr"], "kopplung": False,
            "gesamtwirkung": None, "jahre": jahre}


def bericht():
    plan = lese("pilot/g6/plan.json")
    paare = {p: lauf(g1.aussenpfad("W2", p), g1.aussenpfad("W2", p)) for p in g1.PFADE}
    return {**plan, "paare": paare, "referenz": referenz()}


def pruefe(daten):
    soll = bericht()
    check(g1.gleich(daten, soll), "Ausgabe weicht vom geprüften Stand ab")
    return soll


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        ergebnis = pruefe(bericht())
        if args.json:
            print(json.dumps(ergebnis, indent=2, ensure_ascii=False, allow_nan=False))
        else:
            print("G6.1 · Zwei W2-Pfade und vier Strukturen geprüft. Kopplung und Gesamtwirkung gesperrt.")
    except (ValueError, KeyError, OSError) as exc:
        parser.error(str(exc))
