"""A4 mit B1 und den festgeschriebenen A1-Handwerten am selben Fall vergleichen."""
from hashlib import sha256
import json
from pathlib import Path
import sys


PILOT = Path(__file__).resolve().parent
BEISPIEL = PILOT / "a4/beispiele/v1/lauf.yaml"
sys.path.insert(0, str(PILOT / "a4"))
sys.path.insert(0, str(PILOT.parent))

from dd_a4 import exportieren, laden, rechnen, pruefe_schluessel
from pilot.b1.kern import brutto, wochenplan
from pilot.b1.faelle import bericht
from pilot.a1.pruefen import abgleichen
from pilot.b4.faelle import haushalte
from pilot.c1.pruefen import bericht as konten, pruefe as bilanztest


def identisch(ist, soll, feld):
    if type(ist) is not type(soll) or ist != soll:
        raise ValueError(f"{feld} weicht zwischen den Rechenwegen ab")


def haushaltsabgleich():
    """Prüfe alle Schlüssel und den Übergang von den Modellfällen zur Kontenrechnung."""
    faelle = haushalte()
    ids = [fall["id"] for fall in faelle]
    personen, jobs = [], []
    for fall in faelle:
        h = fall["id"]
        personen.extend({"id": f"{h}-P{i + 1}", "haushalt": h}
                         for i in range(fall["erwachsene"]))
        personen.extend({"id": f"{h}-K{i + 1}", "haushalt": h}
                         for i in range(len(fall["kinder"])))
        jobs.extend(fall["jobs"])
    pruefe_schluessel(ids, personen, jobs)
    ausgabe = bilanztest(konten())
    profile = ausgabe["haushalte"]
    identisch([p["id"] for p in profile], ids, "Ausgangsgruppe")
    for h, profil in zip(faelle, profile, strict=True):
        for key in ("monat", "rechtsdatum", "wissensgrenze", "status", "brutto_cent",
                    "kosten_cent", "kosten_summe_cent"):
            identisch(h[key], profil[key], f"{h['id']} / {key}")
        for key in ("netto_cent", "budget_nach_kosten_cent"):
            identisch(profil[key], None, f"{h['id']} / {key}")
    identisch(ausgabe["nettofreigabe"], False, "Freigabe der Nettorechnung")
    return {"haushalte": len(ids), "personen": len(personen), "jobs": len(jobs),
            "erfasste_regelpruefungen": sum(len(h["b2"]) for h in profile),
            "gesperrte_regelpruefungen": sum(p["gesperrt"] for h in profile for p in h["b2"]),
            "nettofreigabe": False, "sha256": ausgabe["sha256"]}


def abgleich():
    lauf = laden(BEISPIEL)
    ergebnis = rechnen(lauf)
    text = exportieren(ergebnis)
    identisch(text, exportieren(rechnen(laden(BEISPIEL))),
              "Wiederholung des Leerlaufs")

    faelle = bericht()
    for frage in ("L1", "K1"):
        abgleichen(frage + "-Muster", faelle[frage])
    identisch(faelle["pilotfreigabe"], False, "Freigabe")
    job = faelle["L1"]["basis"]
    woche = faelle["K1"]
    basis, = [v for v in woche["varianten"] if v["id"] == "basis"]
    tage = [woche["bedarf_mo_fr"]] * 5 + [woche["bedarf_sa_so"]] * 2
    angebot = [basis["mo_fr"]] * 5 + [[], []]
    for arm in ("basis", "reform"):
        x = getattr(lauf, arm)
        identisch(x.cent_pro_stunde, job["cent_pro_stunde"], "Stundenlohn")
        identisch(x.bezahlte_minuten, job["bezahlte_minuten"], "Arbeitszeit")
        identisch(x.bedarf, tage, "Bedarf")
        identisch(x.angebot, angebot, "Öffnung")
        geld = brutto(x.cent_pro_stunde, x.bezahlte_minuten)
        zeit = wochenplan(x.bedarf, x.angebot)
        identisch(geld, job["brutto_cent"], "Monatsbrutto im Referenzfall")
        for feld in ("offen", "passend", "luecke"):
            identisch(zeit[feld], basis[feld], feld)
        identisch(getattr(ergebnis.L1, arm), geld, f"Lohn im {arm}-Arm")
        identisch(getattr(ergebnis.K1, arm), zeit["luecke"], f"Betreuung im {arm}-Arm")
    for wert in (ergebnis.L1, ergebnis.K1):
        identisch(wert.differenz, 0, "Leerlauf")
    identisch(ergebnis.L1.zeitraum, faelle["L1"]["monat"], "Verdienstmonat")
    identisch(ergebnis.K1.zeitraum.split("/")[0], woche["montag"], "Beginn der Messwoche")
    identisch(ergebnis.fehlend.wert, None, "S1")
    identisch(ergebnis.nachweis.pilotfreigabe, False, "A4-Prüfstand")
    return {
        "umfang": "Leerlauf mit einem Job und einem Kind. Getrennte Prüfung der B4-Haushalte.",
        "b4_zu_c1": haushaltsabgleich(),
        "verdienstmonat": ergebnis.L1.zeitraum,
        "messwoche": ergebnis.K1.zeitraum,
        "informationsschluss": lauf.informationsschluss,
        "a4_export_sha256": sha256(text.encode("utf-8")).hexdigest(),
        "brutto_cent_je_monat": ergebnis.L1.basis,
        "luecke_minuten_je_woche": ergebnis.K1.basis,
        "differenz_cent": ergebnis.L1.differenz,
        "differenz_minuten": ergebnis.K1.differenz,
        "pilotfreigabe": False,
        "sha256": {
            path.relative_to(PILOT).as_posix(): sha256(path.read_bytes()).hexdigest()
            for path in (BEISPIEL, PILOT / "a1/referenzen.json", PILOT / "a4/uv.lock",
                         PILOT / "b1/kern.py", PILOT / "b1/faelle.py", Path(__file__).resolve())
        },
    }


if __name__ == "__main__":
    print(json.dumps(abgleich(), ensure_ascii=False, sort_keys=True, indent=2))
