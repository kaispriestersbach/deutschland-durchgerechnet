"""P07 · Prüf- und Planungsunterlagen für 58 Messgrößen ohne Einzeldaten."""
import argparse
import csv
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path

if __package__:
    from . import pruefen, planung
else:
    import pruefen
    import planung


EINHEIT = {
    "Haushalt": "R1 R3 R4 R7", "Person": "R2 R5 R6 Z8 E5 E6 G1 G2 G3 G4 G5 G6 V1 V2",
    "Kind": "K5 K6 K7 K8 K9 K10", "Person und Tag": "Z1 Z2 Z3 Z4 Z5 Z6",
    "Pflegeperson": "Z7", "Job": "A1", "Schicht": "A2", "Personentag": "P1",
    "Fachkraftminute": "P2 P3", "beschäftigte Person": "A3 A4 E2",
    "erwachsene Person": "E1 E3", "Elternteil": "E4", "pädagogische Fachkraft": "P4",
}
ZUSATZ = {i: k for k, ids in EINHEIT.items() for i in ids.split()}
BELEGE = ("quelle_fassung", "fundstelle", "rohcodes", "vorperioden", "zielgruppe",
          "praezisionsgrund", "stichprobe", "ausgaberegel", "gruppe", "sprache", "modus", "ausfall")


def _hash(obj):
    return sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False,
                             allow_nan=False, separators=(",", ":")).encode()).hexdigest()


def karten():
    katalog = pruefen.lade("messblaetter.json")
    felder = pruefen.lade("../p03/katalog.json")
    pruefen.pruefe(katalog, pruefen.lade("../register.json"), felder,
                   pruefen.lade("../p04/versionen.json"))
    if {b["id"] for b in katalog["messblaetter"] if "einheit" not in b} != set(ZUSATZ):
        raise ValueError("Neue Beobachtungseinheit abgleichen")
    return {b["id"]: dict(blatt=b, beobachtung=b.get("einheit", ZUSATZ.get(b["id"])),
                          regel=katalog["fallzahlregeln"][b["planung"]],
                          ausfallcodes={k: katalog["ausfallcodes"][k] for k in ("A", b["ausfall"])},
                          pruefung=katalog["pruefprofile"][b["profil"]],
                          datenwege=[d for d in felder["felder"] if d["id"] in b["p03"]])
            for b in katalog["messblaetter"]}


def vorlage(karte):
    b = karte["blatt"]
    eingaben = dict.fromkeys(planung.beispiel(b)["beispiel"])
    if b["planung"] == "Anteil" and planung.anzahl_intervalle(b) == 1:
        eingaben["anteil"] = None
    return dict(id=b["id"], karte_sha256=_hash(karte), belege=dict.fromkeys(BELEGE),
                eingaben=eingaben, klassengrenzen_prozent=None)


def auswerten(karte, eingang):
    muster = vorlage(karte)
    if (set(eingang) != set(muster) or eingang["id"] != muster["id"]
            or eingang["karte_sha256"] != muster["karte_sha256"]
            or set(eingang["belege"]) != set(BELEGE) or set(eingang["eingaben"]) != set(muster["eingaben"])):
        raise ValueError("Fremde Version oder unvollständiges Schema")
    b = karte["blatt"]
    parameter = eingang["eingaben"]
    fehlt = []
    for k, wert in eingang["belege"].items():
        if wert is None:
            fehlt.append(k)
        elif not isinstance(wert, str) or not wert.strip():
            raise ValueError("Fundstellen als Text oder null angeben")
    offen = [k for k, wert in parameter.items() if wert is None and k != "anteil"]
    grenzen = eingang["klassengrenzen_prozent"]
    if "klassen" in parameter:
        if grenzen is None:
            offen.append("klassengrenzen_prozent")
        elif (not isinstance(grenzen, list) or type(parameter["klassen"]) is not int
              or len(grenzen) != parameter["klassen"]+1 or len(grenzen) < 3
              or any(type(x) not in (int, float) or not 0 <= x <= 100 for x in grenzen)
              or grenzen[0] != 0 or grenzen[-1] != 100
              or any(a >= b for a, b in zip(grenzen, grenzen[1:]))):
            raise ValueError("Lückenlose Klassen von 0 bis 100 Prozent vorgeben")
    elif grenzen is not None:
        raise ValueError("Keine neuen Klassen bei fester Auswertung")
    plan = None if offen else planung.plan(b, **parameter)
    return dict(id=b["id"], karte_sha256=muster["karte_sha256"], eingang_sha256=_hash(eingang),
                offene_parameter=offen, offene_belege=fehlt, rechenprobe=plan,
                nachweise_geprueft=False, mindestfallzahl=None, vergleich="gesperrt", wirkung="gesperrt")


def schreiben(ziel, daten):
    if ziel.exists():
        raise FileExistsError("Für eine neue Arbeitsmappe einen freien Ordner wählen")
    k = karten()
    if daten is None:
        daten = {i: vorlage(karte) for i, karte in k.items()}
    if not isinstance(daten, dict) or set(daten) != set(k):
        raise ValueError("Alle 58 Kennungen erforderlich")
    ergebnisse = {i: auswerten(karte, daten[i]) for i, karte in k.items()}
    tsv = StringIO()
    t = csv.writer(tsv, delimiter="\t", lineterminator="\n")
    t.writerow(("ID", "Name", "Beobachtung", "Messwert", "Population", "Nenner", "Zeitraum",
                "Formel oder Frage", "Richtung", "Messfehler", "Quelle", "P03", "Plan",
                "fehlende Parameter", "fehlende Nachweise", "Start je Gruppe, nur Rechenprobe"))
    for i, karte in k.items():
        b, d = karte["blatt"], ergebnisse[i]
        t.writerow((i, b["name"], karte["beobachtung"], b["messwert"], b["grundgesamtheit"],
                    b["nenner"], b["zeitraum"], b["formel"], b["richtung"], b["messfehler"],
                    b["referenz"], ", ".join(b["p03"]) or "offen", b["planung"],
                    ", ".join(d["offene_parameter"]), ", ".join(d["offene_belege"]),
                    (d["rechenprobe"] or {}).get("start_je_gruppe", "")))
    ziel.mkdir(parents=True)
    (ziel/"Uebersicht.tsv").write_text(tsv.getvalue(), encoding="utf-8")
    for name, obj in (("karten", k), ("eingaben", daten), ("pruefung", ergebnisse)):
        (ziel/(name+".json")).write_text(json.dumps(obj, indent=2, ensure_ascii=False,
                                                   allow_nan=False)+"\n", encoding="utf-8")


def eindeutig(paare):
    if len(dict(paare)) != len(paare):
        raise ValueError("Doppelter Schlüssel in Eingabedatei")
    return dict(paare)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", required=True, type=Path)
    parser.add_argument("--eingaben", type=Path)
    args = parser.parse_args()
    schreiben(args.ausgabe, None if args.eingaben is None else
              json.loads(args.eingaben.read_bytes(), object_pairs_hook=eindeutig))
