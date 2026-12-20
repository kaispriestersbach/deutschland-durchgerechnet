"""G7 · Wartezeiten und Verdrängung, technische Prüfung ohne empirische Modellwahl."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from forschung.p09 import modell as p09
from pilot.f5 import pruefen as f5
from pilot.g1.pruefen import aussenpfad, pruefe_paar
from pilot.g7.modell import fehler, fordere, lauf, profile

STAND = {
    "forschung/p09/vertrag.json": "e601d58141afb79e4828f06ce0efdf078e3a973be4a469939190f3e9446d923c",
    "forschung/p09/modell.py": "0996dc1010b3d203488cebbe031865f558a62528e267b68cd1fa8e88b2b4ea8a",
    "pilot/g7/plan.json": "b8c7962f71805636e7d42c7d3c7ba4b3dcb46ab7c6084b6cc66e8f40d2e3e4a7",
    "pilot/g7/pruefwerte.json": "9ffe0e899251c29efa6ba9f77bc44c5273f5307a10b991a76ae9e6ee846c84a7",
}
WEGE = ("warteschlange", "los_fest", "agenten")


def lade(name):
    fordere(name in STAND, "Nur feste Testeingaben")
    pfad = ROOT / name
    fordere(pfad.resolve() == pfad, "Dateiumleitung")
    roh = pfad.read_bytes()
    fordere(sha256(roh).hexdigest() == STAND[name], f"Neue Fassung zuerst prüfen · {name}")
    return json.loads(roh) if name.endswith(".json") else None


def paar(v, plan, tausch):
    reihen, zeiten = {}, {}
    for regel in WEGE:
        reihen[regel], zeiten[regel] = lauf(v, plan, regel, tausch, plan["los"])
    monate = []
    for zeilen in zip(*reihen.values()):
        grund = {k: v for k, v in zeilen[0].items() if k != "vergabe"}
        fordere(all(grund == {k: v for k, v in x.items() if k != "vergabe"} for x in zeilen),
                "Verschiedene Kapazitäten")
        monate.append({**grund, **{k: x["vergabe"] for k, x in zip(WEGE, zeilen)}})
    return monate, zeiten


def gegen_p09(v, plan, monate):
    for k, modus in (("warteschlange", "einfach"), ("agenten", "odd")):
        basis, warte = lauf(v, plan, k, plan["diensttausch"]["hauptprobe"], plan["los"], "basis")
        fordere(all(t is None for t in warte), "Unerwarteter Zugang in der Basis")
        alt, neu = (p09.lauf(v, arm, modus) for arm in ("basis", "reform"))
        for t, m in enumerate(monate):
            z = m[k]
            fordere(m["t"] == t and basis[t]["vergabe"]["luecke_minuten"] == alt[t]["K1"]
                    and z["kinder"] == neu[t]["zuteilung"] and z["luecke_minuten"] == neu[t]["K1"]
                    and z["verlust_nachbar_minuten"] == neu[t]["dritte"]
                    and m["netto"] == neu[t]["netto_plaetze"]
                    and z["entlastung_minuten"] == (alt[t]["K1"] - neu[t]["K1"]) *
                    v["gemeinsam"]["kinder"] - neu[t]["dritte"], "P09-Abgleich")


def lose(v, plan):
    start = plan["wiederholungen"]
    seeds = range(start["erster_start"], start["letzter_start"]+1)
    resultate = {}
    for k in ("los_fest", "agenten"):
        gruppen = {g: [] for g in plan["gruppen"]}
        erhalten = [0] * v["gemeinsam"]["kinder"]
        for s in seeds:
            _, zeiten = lauf(v, plan, k, plan["diensttausch"]["knapp"], s)
            profile_s = profile(zeiten, plan)
            for g in gruppen:
                gruppen[g].append(profile_s[g]["mittel_bis_t12"])
            for i, t in enumerate(zeiten):
                erhalten[i] += int(t is not None)
        resultate[k] = {"laeufe": len(seeds), "zuteilungen_je_kind": erhalten,
                         "mittlere_wartemonate": {
                             g: {"min": min(x), "max": max(x), "mittel": round(sum(x)/len(x), 4)}
                             for g, x in gruppen.items()}}
    return resultate


def externe_referenz(ifo, zeiten):
    """Nur Abgrenzung gleich beschrifteter Zeitklassen. Keine Fehler- oder Gütewertung."""
    fordere(sum(ifo["prozent"]) == 100 and ifo["validierung"] is False, "Quelle prüfen")
    test = {}
    for k, reihe in zeiten.items():
        vergeben = [t for t in reihe if t is not None]
        klassen = [0]*5
        for t in vergeben:
            klassen[sum(t > grenze for grenze in (0, 3, 6, 12))] += 1
        test[k] = {"zugeteilt": len(vergeben), "offen": len(reihe)-len(vergeben),
                   "nur_zugeteilte_nach_klasse": klassen}
    return {"ifo": ifo, "kunstfall": test, "vergleichbar": False, "externer_fehler": None,
            "grund": "Erster Kitabesuch und zusätzlicher Betreuungsumfang haben andere Nenner und Ereignisse."}


def bericht(zweck="Vergabeprobe"):
    fordere(zweck == "Vergabeprobe", "Keine empirische Modellwahl oder politische Wirkung")
    f = f5.bericht()
    fordere(f["freigabe"] is f["extern_repliziert"] is False, "F5-Prüfstand")
    lade("forschung/p09/modell.py")
    v = lade("forschung/p09/vertrag.json")
    plan = lade("pilot/g7/plan.json")
    fordere(plan["paar"] == v["paar"] and plan["los"] == v["gemeinsam"]["losstart"], "P09-Version")
    pfade = [pruefe_paar(aussenpfad("W2", k), aussenpfad("W2", k)) for k in ("konstant", "bruch")]
    fordere(all(pfade[0]["jahre"][j] == pfade[1]["jahre"][j] for j in ("2026", "2027")),
            "Abweichende zeitgleiche Außenbedingungen")
    monate, standard = paar(v, plan, plan["diensttausch"]["hauptprobe"])
    gegen_p09(v, plan, monate)
    knapp, varianten = paar(v, plan, plan["diensttausch"]["knapp"])
    robust = {}
    for maximum in plan["diensttausch"]["gegenproben"]:
        m, _ = paar(v, plan, maximum)
        robust[str(maximum)] = {k: m[6][k] for k in WEGE}
    streuung = lose(v, plan)
    # Der Kontrollverlauf ist bekannt, gelangt jedoch nicht in die Modellregeln.
    kontrollen = lade("pilot/g7/pruefwerte.json")
    ziel = kontrollen["zuteilung_t_nach_kennung"]
    return {"fassung": plan["fassung"], "plan": plan, "sha256": STAND.copy(),
            "aussenpfade": [p["kennung"] for p in pfade], "kopplung": False,
            "monate": monate, "verteilungen": {k: profile(z, plan) for k, z in standard.items()},
            "knapp": {"monate": knapp, "erster_zugang": varianten,
                      "verteilungen": {k: profile(z, plan) for k, z in varianten.items()}},
            "diensttauschprobe": robust, "losprobe": streuung,
            "entwicklungstest": {"art": kontrollen["art"], "ziel": profile(ziel, plan),
                                  "fehler": {k: fehler(z, ziel, plan) for k, z in varianten.items()}},
            "referenz": externe_referenz(kontrollen["ifo"], standard),
            "empirische_parameter": None, "externe_validierung": None, "fachvotum": None,
            "uebernommenes_modell": None, "freigabe": False}


def pruefe(daten):
    fordere(json.dumps(daten, sort_keys=True, allow_nan=False)
            == json.dumps(bericht(), sort_keys=True, allow_nan=False),
            "Abweichung oder fremdes Ausgabefeld")
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    d = pruefe(bericht())
    if args.json:
        print(json.dumps(d, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False))
    else:
        print("G7 · Knappes Tauschangebot, bis T+12 gezählte Wartemonate pro Kind")
        for k, gruppe in d["knapp"]["verteilungen"].items():
            print(k, {name: x["mittel_bis_t12"] for name, x in gruppe.items()})
        print("Keine vergleichbaren unabhängigen Verlaufsdaten. Keine Modellentscheidung.")


if __name__ == "__main__":
    main()
