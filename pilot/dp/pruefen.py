"""D-P · Prüfauftrag und formale Sperren für die Implementierung. Kein Fachvotum."""
import argparse
from datetime import date
from hashlib import sha256
import json
from io import BytesIO
from zipfile import BadZipFile, ZipFile
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
D2 = ROOT / "pilot/d2/bestand.json"
TEILE = ("D2", "L1", "K1", "B2", "C1", "B3", "C2", "C3")
SCHWERE = ("kritisch", "erheblich", "hinweis")
KANDIDAT = "10fa69ad86354eedc069ea5fcc1d4b1e7b173637"


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"D-P · {grund}")


def eindeutig(paare):
    ergebnis = dict(paare)
    fordere(len(paare) == len(ergebnis), "Doppelter JSON-Schlüssel")
    return ergebnis


def lesen(pfad):
    return json.loads(pfad.read_text(encoding="utf-8"), object_pairs_hook=eindeutig)


def texte(zeile, felder):
    for k in felder.split():
        fordere(type(zeile.get(k)) is str and zeile[k].strip(), f"{k} fehlt")


def datum(wert):
    fordere(type(wert) is str and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", wert), "Datumsformat")
    return date.fromisoformat(wert)


def stand():
    plan = lesen(HERE / "auftrag-0.3.1.json")
    d2 = lesen(D2)
    p11 = lesen(ROOT / "forschung/p11/paket.json")
    fordere(plan["gegenstand"] == "Implementierung" and plan["fassung"] == "DP.2", "Prüfart")
    fordere(plan["externe_prueftage_geplant"] == 8 and plan["pilotwochen"] == [14, 15]
            and [(t["tag"], t["teil"]) for t in plan["tage"]] == list(enumerate(TEILE, 1)),
            "Acht separate externe Prüftage")
    for t in plan["tage"]:
        texte(t, "ziel nachweis")
    fordere(sha256(D2.read_bytes()).hexdigest() == plan["bestand_sha256"], "D2-Bestand geändert")
    fordere(d2["quellstand"] == plan["kandidat"] == KANDIDAT
            and d2["dp_freigabe"] is False and d2["d1_abgeschlossen"] is False,
            "D2-Status geändert. Auftrag neu versionieren")
    fordere(plan["uebergabe"] is plan["votum"] is plan["geleistete_prueftage"] is None
            and plan["pruefende"] == plan["protokoll"] == [] and plan["freigabe"] is False,
            "Vorbereitung darf keine Besetzung, Durchführung oder Freigabe behaupten")
    return {"auftrag": plan, "status": "offen", "d2": {
        "fassung": d2["fassung"], "status": d2["status"], "quellstand": d2["quellstand"],
        "bestand_sha256": sha256(D2.read_bytes()).hexdigest(), "dp_freigabe": False},
        "p11_design": {"status": p11["status"], "paket_sha256": p11["paket_sha256"]},
        "implementierungsvotum": None, "freigabe": False}


def vorlage():
    return {"art": "D-P", "uebergabe": {
        "revision": None, "paket_sha256": None, "bestand_sha256": None, "d2_freigabe": None,
        "datum": None, "leitung": None, "mitwirkende": [], "beleg": None},
        "pruefende": [], "protokoll": []}


def version(uebergabe):
    texte(uebergabe, "revision paket_sha256 bestand_sha256 leitung beleg")
    for k, n in (("revision", 40), ("paket_sha256", 64), ("bestand_sha256", 64)):
        fordere(re.fullmatch("[0-9a-f]{%d}" % n, uebergabe[k]), f"Ungültig · {k}")
    fordere(uebergabe["d2_freigabe"] is True and uebergabe["revision"] not in (
                KANDIDAT, "7ff7ac7e5c1d18ec93013d765853d545861a33e9", "4c78a4371dfcb99709c71abc7e18928196e52eca",
                "35334628a1290466aa95bd1e2aa0ab74f1a53140"),
            "D2-Übergabe fehlt oder technischer Kandidat statt Prüffassung")
    return uebergabe["revision"] + "/" + uebergabe["paket_sha256"]


def paketbindung(anker, paket):
    """Prüft die getrennt bekannte Kennung vor dem Lesen. Keine Ausführung im ZIP."""
    version(anker)
    fordere(sha256(paket).hexdigest() == anker["paket_sha256"], "Paketkennung")
    name = "pilot/d2/bestand.json"
    with ZipFile(BytesIO(paket)) as archiv:
        fordere(archiv.namelist().count(name) == 1, "D2-Bestand nicht eindeutig")
        bestand = archiv.read(name)
    fordere(sha256(bestand).hexdigest() == anker["bestand_sha256"], "Bestandskennung")
    d2 = json.loads(bestand, object_pairs_hook=eindeutig)
    fordere(d2["quellstand"] == anker["revision"] and d2["dp_freigabe"] is True
            and d2["d1_abgeschlossen"] is True, "Keine abgeschlossene D2-Übergabe")


def unabhaengig(uebergabe, personen):
    beteiligte = uebergabe["mitwirkende"]
    fordere(type(beteiligte) is list and beteiligte
            and all(type(k) is str and k.strip() for k in beteiligte), "Beteiligte fehlen")
    besetzt = {}
    for u in personen:
        texte(u, "kennung fachgebiet erklaerung interessenpruefung")
        k = u["kennung"]
        fordere(k not in besetzt and k != uebergabe["leitung"] and k not in beteiligte,
                "Doppelrolle oder Mitwirkung")
        fordere(u["unabhaengig"] is True and u["konflikte"] == "geklärt",
                "Unabhängigkeit oder Interessen ungeklärt")
        besetzt[k] = datum(u["datum"])
    return besetzt


def fortsetzung(alt, neu):
    """Prüft eine neue Kopie gegen die extern aufbewahrte Vorfassung."""
    for feld in ("art", "uebergabe"):
        fordere(alt[feld] == neu[feld], "Versionswechsel erfordert eigene Akte")
    for feld in ("pruefende", "protokoll"):
        fordere(neu[feld][:len(alt[feld])] == alt[feld], "Frühere Einträge oder Voten verändert")


def auswerten(akte, anker):
    """Nur formale Auswertung eines separat übergebenen externen Nachweises."""
    fordere(akte["art"] == "D-P", "Designvotum ist kein Implementierungsvotum")
    fordere(akte["uebergabe"] == anker, "Abweichung vom getrennten Übergabebeleg")
    fassung = version(anker)
    personen = unabhaengig(anker, akte["pruefende"])
    zuletzt = datum(anker["datum"])
    gesehen, befunde, retests = set(), {}, {}
    belege = {teil: set() for teil in TEILE}
    offen_seit = {}
    voten = {teil: [] for teil in TEILE}
    gegenstimmen = []
    for nr, z in enumerate(akte["protokoll"]):
        texte(z, "id art version von beleg")
        fordere(z["id"] not in gesehen, "Doppelte Kennung")
        gesehen.add(z["id"])
        fordere(z["version"] == fassung, "Fremde Prüffassung")
        tag, wer = datum(z["datum"]), z["von"]
        fordere(tag >= zuletzt, "Zeitfolge")
        zuletzt = tag
        teil = z["teil"]
        fordere(teil in TEILE, "Prüfbereich")
        art = z["art"]
        if art == "gegenstimme":
            texte(z, "wortlaut bezug")
            fordere(befunde.get(z["bezug"], {}).get("teil") == teil
                    or any(v["id"] == z["bezug"] for v in voten[teil]),
                    "Gegenstimme ohne Bezug")
            gegenstimmen.append(z["id"])
            offen_seit[teil] = nr
            continue
        fordere(wer in personen and personen[wer] <= tag, "Unabhängigkeit vor Prüfung fehlt")
        if art == "probe":
            texte(z, "herleitung soll ist fundstelle")
            fordere(z["ergebnis"] in ("bestätigt", "abweichend", "ungeprüft"), "Probenstatus")
            if z["ergebnis"] == "bestätigt":
                belege[teil].add(wer)
            else:
                belege[teil].discard(wer)
                offen_seit[teil] = nr
                if z["ergebnis"] == "abweichend":
                    fordere(befunde.get(z.get("bezug"), {}).get("teil") == teil,
                            "Abweichung zuerst als Befund festhalten")
        elif art == "befund":
            texte(z, "aussage folgen fundstelle soll ist schritte abhilfe verantwortlich nachpruefung")
            fordere(z["schwere"] in SCHWERE and datum(z["frist"]) >= tag, "Schwere oder Frist")
            folge = z["folgeteile"]
            fordere(type(folge) is list and set(folge) <= set(TEILE), "Folgeteile")
            befunde[z["id"]] = z
            for t in [teil] + folge:
                offen_seit[t] = nr
        elif art == "nachpruefung":
            texte(z, "bezug korrektur methode soll ist")
            b = befunde.get(z["bezug"])
            fordere(b is not None and b["teil"] == teil, "Fremder Befund")
            fordere(wer != b["verantwortlich"] and (b["schwere"] != "kritisch" or wer != b["von"]),
                    "Nachprüfung erfordert eine andere unbeteiligte Person")
            fordere(z["ergebnis"] in ("bestätigt", "offen", "gescheitert"), "Reteststatus")
            retests[b["id"]] = z
            for t in [teil] + b["folgeteile"]:
                offen_seit[t] = nr
        elif art == "votum":
            texte(z, "begruendung reichweite ausgeschlossen unsicherheit wiederpruefung")
            fordere(z["urteil"] in ("empfohlen", "eingeschränkt", "gesperrt", "ungeprüft"),
                    "Votum ohne zulässigen Status")
            fordere(z["urteil"] in ("gesperrt", "ungeprüft") or wer in belege[teil],
                    "Eigene bestätigte Probe fehlt")
            voten[teil].append(z)
            offen_seit.pop(teil, None)
        else:
            raise ValueError("D-P · Unbekannte Eintragsart")

    offene = [b for b in befunde.values() if retests.get(b["id"], {}).get("ergebnis") != "bestätigt"]
    offene.sort(key=lambda b: (SCHWERE.index(b["schwere"]), b["frist"], b["id"]))
    sperren = {t for t in TEILE if not voten[t] or t in offen_seit
               or voten[t][-1]["urteil"] in ("gesperrt", "ungeprüft")}
    for b in offene:
        sperren.update([b["teil"]] + b["folgeteile"])
    return {"status": "Nur formale Prüfung", "freigabe": False, "gesperrt": sorted(sperren),
            "offene_auflagen": [b["id"] for b in offene],
            "gegenstimmen": gegenstimmen,
            "erneutes_votum_noetig": sorted(offen_seit),
            "ohne_votum": [t for t in TEILE if not voten[t]],
            "teile": {t: {"voten": [v["id"] for v in voten[t]],
                          "urteile": [v["urteil"] for v in voten[t]],
                          "offene_befunde": [b["id"] for b in offene
                                              if t == b["teil"] or t in b["folgeteile"]]}
                      for t in TEILE}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    gruppe = parser.add_mutually_exclusive_group()
    gruppe.add_argument("--json", action="store_true", help="Stand der Vorbereitung")
    gruppe.add_argument("--vorlage", action="store_true", help="Leeres externes Protokoll")
    gruppe.add_argument("--akte", type=Path, help="Externe Kopie formal prüfen")
    parser.add_argument("--anker", type=Path, help="Unabhängig hinterlegter Übergabebeleg")
    parser.add_argument("--paket", type=Path, help="Übergebenes D2-ZIP")
    parser.add_argument("--vorher", type=Path, help="Geschützte Vorfassung derselben Akte")
    args = parser.parse_args()
    if len({bool(args.akte), bool(args.anker), bool(args.paket)}) > 1 or (args.vorher and not args.akte):
        parser.error("--akte, --paket und --anker gehören zusammen. --vorher ergänzt diesen Vergleich.")
    try:
        if args.akte:
            akte = lesen(args.akte)
            if args.vorher:
                fortsetzung(lesen(args.vorher), akte)
            anker = lesen(args.anker)
            paketbindung(anker, args.paket.read_bytes())
            ergebnis = auswerten(akte, anker)
        elif args.vorlage:
            ergebnis = vorlage()
        else:
            ergebnis = stand()
            if not args.json:
                print("D-P · acht externe Tage vorgesehen. Kein eingefrorener Prüfstand, "
                      "keine Prüfbesetzung und kein Implementierungsvotum.")
                return
        print(json.dumps(ergebnis, ensure_ascii=False, indent=2))
    except (OSError, KeyError, ValueError, TypeError, BadZipFile) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
