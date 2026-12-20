"""Nachträgliche Tabellenprüfung zu F6. Keine empirische Freigabe."""
import argparse
from decimal import Decimal as D, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_UP
from hashlib import sha256
import json
from pathlib import Path

ORT = Path(__file__).resolve().parent
TABELLE = "ee0e1d7b7d603dd8b3c5c5e76a639ece9c41d0604b711cdbd7f153efa340f6ee"
PLAN = "a94ef2b8d1a814c5196e556abeaee701718253ec9ad07cfbf7986eb67c9d4448"


def lesen(pfad, soll):
    roh = pfad.read_bytes()
    if sha256(roh).hexdigest() != soll:
        raise ValueError("Stand erneut prüfen für " + pfad.name)
    return json.loads(roh)


def runde(wert, modus=ROUND_HALF_UP):
    return float(wert.quantize(D("0.01"), rounding=modus))


def wachstum(werte, i, rand=0):
    """Prozentänderung und ggf. äußere Ecke der Druckrundung in der Tabelleneinheit."""
    halb = D(rand) / 2
    return 100 * ((werte[i] + halb) / (werte[i-1] - halb) - 1)


def kalender(quelle, plan):
    ergebnis = {}
    for i, stufe in enumerate(("juli", "oktober"), 1):
        p = plan["stufen"][stufe]
        if (p["start"] != quelle["spalten"][i] or
                quelle["band_cent_inklusive"][i] != [p["cent"] - 5, p["cent"] + 4]):
            raise ValueError("Monat oder Messband stimmt nicht")
        formen = {}
        for form, zeile in quelle["zeilen"].items():
            m, s = zeile["monat_euro"], zeile["stunde_cent"]
            w = zeile["woche_zehntelstunden"]
            differenz = wachstum(m, i) - wachstum(s, i)
            unten = wachstum(m, i, -1) - wachstum(s, i, 1)
            oben = wachstum(m, i, 1) - wachstum(s, i, -1)
            formen[form] = {
                "monat_euro_delta": m[i] - m[i-1],
                "wochendelta_stunden": (w[i] - w[i-1]) / 10,
                "monat_prozent": runde(wachstum(m, i)),
                "stunde_prozent": runde(wachstum(s, i)),
                "monat_minus_stunde_pp": runde(differenz),
                "druckrundung_pp": [runde(unten, ROUND_FLOOR), runde(oben, ROUND_CEILING)]}
        ergebnis[stufe] = {"von": quelle["spalten"][i-1], "bis": p["start"],
                            "formen": formen, "isolierte_wirkung": None}
    return ergebnis


def abgaenge(ihs):
    t = ihs["t51"]
    if sum(t["betriebe"][1:]) != t["betriebe"][0]:
        raise ValueError("Betriebszählung unvereinbar")
    resultate = []
    for form in ("SV", "geB"):
        for i, gruppe in enumerate(ihs["gruppen"]):
            gesamt, sv, geb, al = t[form][i]
            resultate.append({
                "form": form, "betrieb": gruppe,
                "abgang_pp": gesamt / 100, "in_arbeitslosigkeit_pp": al / 100,
                "rechenrest_pp": (gesamt - sv - geb - al) / 100,
                "al_zu_abgang_prozent": runde(D(100) * al / gesamt)})
    return resultate


def diagnose(form, gruppe, ziel, panel, n, zeile):
    vor, se_vor, sterne_vor, nach, se_nach, sterne_nach = zeile
    return {
        "form": form, "betrieb": gruppe, "ziel": ziel, "panel": panel, "n": n,
        "placebo": vor, "se_placebo": se_vor, "sterne_placebo": sterne_vor,
        "ab_q3_2022": nach, "se_ab_q3_2022": se_nach, "sterne_ab_q3_2022": sterne_nach,
        "placebo_warnung_10": sterne_vor >= 1, "placebo_warnung_5": sterne_vor >= 2,
        "betrag_placebo_durch_betrag_nach_prozent":
            runde(abs(D(100) * D(vor) / D(nach))) if D(nach) else None,
        "transfer": False}


def schaetzungen(ihs):
    a3 = ihs["ta3"]
    pruefungen = []
    for form in ("SV", "geB"):
        if (ihs["t52"][form][0] != a3[form][0] or
                ihs["beobachtungen"][0] != a3["beobachtungen"][0]):
            raise ValueError("Tabellen 5.2 und A.3 weichen in der Hauptrechnung ab")
        for t, ziel in (("t52", "alle Abgänge"), ("t53", "in Arbeitslosigkeit")):
            for i, gruppe in enumerate(ihs["gruppen"]):
                pruefungen.append(diagnose(form, gruppe, ziel, a3["panel"][0],
                                            ihs["beobachtungen"][i], ihs[t][form][i]))
        pruefungen.append(diagnose(form, "gesamt", "alle Abgänge", a3["panel"][1],
                                    a3["beobachtungen"][1], a3[form][1]))
    return pruefungen


def bericht():
    plan = lesen(ORT.parents[1] / "f6/plan.json", PLAN)
    tabellen = lesen(ORT / "tabellen.json", TABELLE)
    d, h = tabellen["destatis"], tabellen["ihs"]
    if (plan["freigabe"] is not False or plan["empirisch"] is not None or
            min(h["bericht"], d["stand"]) <= max(s["schluss"] for s in plan["stufen"].values())):
        raise ValueError("Einordnung als nachträgliche Gegenprobe prüfen")
    return {
        "fassung": "Lohn2022.1", "stand": "2026-12-20",
        "zweck": "Nachträgliche Prüfung veröffentlichter Tabellen. Kein historisches Vorwissen.",
        "quellen": tabellen, "sha256_tabellen": TABELLE, "sha256_plan": PLAN,
        "kalender": kalender(d, plan), "abgaenge_q2_2022": abgaenge(h),
        "ihs_diagnosen": schaetzungen(h), "stufen": plan["stufen"],
        "sperren": plan["sperren"] + [
            "Destatis zählt wechselnde Jobs im jeweiligen Messband. Keine verknüpften Verläufe.",
            "IHS bündelt beide Erhöhungen. Betriebliche Abgänge sind keine individuellen Verdienstausfälle.",
            "Placebos und Panelwahl begrenzen die Übertragung. Fehlende Sterne belegen keine Gleichheit."],
        "empirisch": None, "freigabe": False, "fachvotum": None}


def pruefe(daten):
    def jsontext(obj):
        return json.dumps(obj, sort_keys=True, allow_nan=False)
    if jsontext(daten) != jsontext(bericht()):
        raise ValueError("Abweichende Nachrechnung oder unzulässige Freigabe")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    daten = bericht()
    print(json.dumps(daten, ensure_ascii=False, indent=2, allow_nan=False) if args.json else
          "F6 · 2 Zeitvergleiche in 3 Beschäftigungsformen, 8 Abgangsquoten und 18 "
          "Schätzpaare geprüft. Stufenwirkungen und Transfer gesperrt.")
