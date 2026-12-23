"""Sechster Steuerlauf. Beiträge, Steuerabzug, Transferansprüche und feste Dezile."""
import argparse
import json
from collections import defaultdict
from dataclasses import replace
from math import fsum
from pathlib import Path

from ..bandbreiten.pruefen import bilanz, spanne
from ..bestand import ORT as STEUER, lesen
from ..bezug.kontrolle import vorgaben
from ..pruefen import tabelle, zuordnung
from ..regeln import FELDER, Paket, fordere, rechnen
from ..spitze.modell import antragsmodell
from ..ueberleitung.abgleich import modell, pruefe_haushalte
from ..ueberleitung.steuer import steuerklassen
from ..vergleich import (ALLE, DEZILE, PARTEIEN, Zeile, lauf, raenge, referenzzeilen,
                         summen, teilen)
from .beitraege import PaketSV, Regel
from .bestand import aufteilen, kontrolle
from .modell import varianten

ORT = Path(__file__).resolve().parent
ALT = dict(linke="zonen_geteilt", afd="pruefung", bsw="kg360")


def basis(daten, q, praemie=100):
    m = PaketSV(Paket(), Regel(praemie=praemie))
    for h in daten:
        for a, b, konto, ag in teilen(h, m, rechnen(h.fall, m), "standard", bezugsmodell=q):
            yield Zeile(h, h.w*(b-a), a, b, konto, ag, h.fall.brutto+sum(konto))


def volle_raenge(roh):
    """Erhalte jedes Antragsintervall auch bei Rundung der letzten Dezilgrenze."""
    def key(z):
        return z.h.id, z.unten, z.oben
    original = {key(z): z.w for z in roh}
    ergebnis = list(raenge(roh))
    anteile = defaultdict(float)
    for z in ergebnis:
        anteile[key(z)] += z.w
    fordere(len(original) == len(roh) and anteile.keys() == original.keys(),
            "Verlorenes Antragsintervall")
    for z in ergebnis:
        w, gesamt = original[key(z)], anteile[key(z)]
        fordere(gesamt > 0 and abs(w-gesamt) < 1e-10, "Dezilgewicht")
        yield z if w == gesamt else replace(z, w=z.w*(w/gesamt))


def alte_raenge(roh, alt):
    """Schnitt der Antragsintervalle. Alte Dezilanteile bei Bindungen beibehalten."""
    nach_id = defaultdict(list)
    for y in alt:
        nach_id[y.h.id].append(y)
    for z in roh:
        masse = 0.
        for y in nach_id[z.h.id.rsplit(":", 1)[0]]:
            a, b = max(z.unten, y.unten), min(z.oben, y.oben)
            if b > a:
                w = z.h.w*(b-a)*y.w/(y.h.w*(y.oben-y.unten))
                masse += w
                yield replace(z, unten=a, oben=b, w=w, dezil=y.dezil)
        fordere(abs(masse-z.w) < 1e-10, "Gewicht beim Festhalten der Ränge")


def komponenten(zeilen, werte, m):
    vor = PaketSV(Paket())
    for z, r in zip(zeilen, werte):
        f = z.h.fall
        k = len(f.alter)+f.volljaehrig
        paare = [(vor.konto(a, k), m.konto(a, k)) for a in f.erw]
        for name in ("rv_selbst", "auf_kapital", "privat_eigen", "privat_ag"):
            r[name] = sum(getattr(a, name)-getattr(b, name) for a, b in paare)/100
        for i, phase in enumerate(("vor", "nach")):
            r["rv_"+phase] = sum(t[i].rv_selbst for t in paare)/100
            r["kapital_"+phase] = sum(t[i].auf_kapital for t in paare)/100
        r["sv_rest"] = r["sv"]-r["rv_selbst"]-r["auf_kapital"]-r["privat_eigen"]
        r["steuer"] = sum(r[k] for k in FELDER[:4])
        r["transfer"] = sum(r[k] for k in FELDER[5:])
        fordere(abs(r["sv"]-sum(a.eigen-b.eigen for a, b in paare)/100) < 1e-6,
                "Beitragskonto")


def gruppen(p, zeilen, werte):
    """Vier disjunkte Gruppen. Überlappung auf Ebene der Kernfamilie."""
    teile = defaultdict(list)
    for z, r in zip(zeilen, werte):
        a = z.h.fall.erw
        gewinn, kapital = int(any(i.gewinn for i in a)), int(any(i.kapital for i in a))
        for g in ("Gesamt", "D10") if z.dezil == "D10" else ("Gesamt",):
            teile[g, gewinn, kapital].append((z.w, r))
    for (g, gewinn, kapital), teil in sorted(teile.items()):
        masse = fsum(w for w, _ in teil)
        def mittel(k):
            return fsum(w*r[k] for w, r in teil)/masse
        yield dict(partei=p, gruppe=g, gewinn=gewinn, kapital=kapital, gewicht_mio=masse,
                   **{k: mittel(k) for k in ("saldo", "sv", "rv_selbst", "auf_kapital", "privat_eigen",
                                            "sv_rest", "steuer", "transfer", "rv_vor", "kapital_vor",
                                            "rv_nach", "kapital_nach")})


def schritte(p, g, umfang, haupt, ergebnis):
    """Jeweils vollständige Neuveranlagung. Interaktionen beim späteren Schritt."""
    wechsel = kapital = 0.
    if p in ("linke", "bsw"):
        wechsel = ergebnis[p, "nur_wechsel"][g]["saldo"]-umfang
    if p == "gruene":
        kapital = ergebnis[p, "kapital_1000_bestand"][g]["saldo"]-umfang
    rente = haupt-umfang-wechsel-kapital
    fordere(p in ("linke", "bsw", "gruene", "spd") or abs(rente) < 1e-6,
            "Unveränderte Reichweite")
    return dict(pkv_wechsel=wechsel, neue_kapitalregel=kapital, rente_selbst=rente)


def nachpruefen(teil, q, ziele):
    neu = list(vorgaben(teil, q, basis=PaketSV(Paket())))
    fordere(len(neu) == len(ziele), "Anzahl der Kontrollgrößen")
    for r, s in zip(ziele, neu):
        fordere(r["merkmal"] == s["merkmal"] and r["ziel"] == s["ziel"], "Kontrollgröße")
        yield dict(**r, mit_versicherung=s["wert"], differenz=s["wert"]-r["ziel"])


def rechnen_alle(daten, q, ziele_alt):
    pakete = list(varianten(daten))
    alt = list(volle_raenge(list(referenzzeilen(daten, q))))
    ergebnis, fest, ziele, familien = {}, {}, [], []
    for name, praemie in (("normal", 100), ("tief", 80), ("hoch", 120), ("tausch", 100)):
        if name in ("normal", "tausch"):
            teil = list(aufteilen(daten, start="B" if name == "tausch" else "A"))
            fordere(len(teil) == len({h.id for h in teil}), "Mehrdeutige Versicherungsfälle")
            ziele.extend(dict(basis=name, profile=len(teil), **r) for r in kontrolle(teil))
        roh = list(basis(teil, q, praemie))
        zeilen = list(volle_raenge(roh))
        for d in DEZILE:
            masse = fsum(z.w*(len(z.h.fall.erw)+len(z.h.fall.alter)) for z in zeilen if z.dezil == d)
            fordere(abs(masse-8.3513) < 1e-6, "Personengewicht "+d)
        if name == "normal":
            konstant = list(alte_raenge(roh, alt))
            kontrolldaten = list(nachpruefen(teil, q, ziele_alt))
        for p, v in pakete:
            if v.basis != name:
                continue
            werte = list(lauf(zeilen, v.paket, bezugsmodell=q))
            if v.art == "haupt":
                komponenten(zeilen, werte, v.paket)
                familien.extend(gruppen(p, zeilen, werte))
            ergebnis[p, v.code] = summen(zeilen, werte)
            if v.vorher and v.code.rsplit("_", 1)[0] == ALT.get(p, "standard"):
                fest[p] = summen(konstant, list(lauf(konstant, v.paket, bezugsmodell=q)))
    fordere(len(ergebnis) == len(pakete) and fest.keys() == PARTEIEN.keys(), "Pakete")
    return pakete, ergebnis, fest, ziele, familien, kontrolldaten


def auswerten(pakete, ergebnis, fest):
    alt = {(r["partei"], r["gruppe"]): r for r in
           lesen("simulation/steuer/bandbreiten/ergebnisse/bandbreiten.csv")}
    ifo = {(r["Partei"], r["Gruppe"]): int(r["statisch"]) for r in lesen("simulation/gruppen.csv")}
    szenarien, banden, wege, vergleich = [], [], [], []
    for p in PARTEIEN:
        auswahl = [v for k, v in pakete if k == p]
        for g in ALLE:
            ref, stand = ifo[p, g], alt[p, g]
            bisher = float(stand["haupt"])
            fordere(ref == int(stand["ifo"]), "ifo-Stand")
            gruppe = []
            for v in auswahl:
                x = ergebnis[p, v.code][g]
                fordere(abs(fsum(x[k] for k in FELDER)-x["saldo"]) < 1e-6
                        and abs(x["saldo"]-x["ag"]+x["staat"]) < 1e-6, "Konten "+p+g)
                gruppe.append(dict(partei=p, gruppe=g, szenario=v.code, art=v.art, titel=v.titel,
                                   bisher=bisher, saldo=x["saldo"], ifo=ref, abstand=x["saldo"]-ref,
                                   delta=x["saldo"]-bisher, umfang=int(v.vorher), basis=v.basis,
                                   gewicht=x["gewicht"], netto=x["netto"], sv=x["sv"]))
                if v.art == "haupt":
                    neu = x
                if v.vorher and v.code.rsplit("_", 1)[0] == ALT.get(p, "standard"):
                    umfang = x["saldo"]
            szenarien.extend(gruppe)
            a = spanne(dict(partei=p, gruppe=g, saldo=neu["saldo"], ifo=ref), gruppe)
            gleich = [r["saldo"] for r in gruppe if r["umfang"]]
            fordere(len(gleich) == int(stand["szenarien"])
                    and all(abs(x[k]-neu[k]) < 1e-6 for x in gruppe if x["basis"] == "normal"
                            for k in ("gewicht", "netto")), "Ausgangslage "+p+g)
            banden.append(dict(**a, umfang=umfang, abstand_umfang=umfang-ref,
                               min_umfang=min(gleich), max_umfang=max(gleich),
                               min_bisher=float(stand["minimum"]), max_bisher=float(stand["maximum"])))
            fix = fest[p][g]["saldo"]
            fordere(g in DEZILE or abs(fix-umfang) < 1e-6, "Rangwechsel außerhalb der Dezile "+p+g)
            wege.append(dict(partei=p, gruppe=g, bisher=bisher, fest=fix, umfang=umfang,
                             haupt=neu["saldo"], bestand=fix-bisher, rang=umfang-fix,
                             reform=neu["saldo"]-umfang, ifo=ref,
                             **schritte(p, g, umfang, neu["saldo"], ergebnis)))
            # Gegenkonto enthält auch private Versicherungen und Versorgungswerke.
            vergleich.append(dict(partei=p, gruppe=g, ifo=ref, abstand=a["abstand"],
                                  **{("gegenkonto" if k == "staat" else k): v for k, v in neu.items()}))
    zahlen = list(bilanz(banden))
    for r in zahlen:
        name = r["gruppe"]
        gruppen = {"Alle": ALLE, "Zehntel": DEZILE}.get(name, (name,))
        r["mae_umfang"] = fsum(abs(a["abstand_umfang"]) for a in banden
                               if a["gruppe"] in gruppen)/r["n"]
    return dict(bandbreiten=banden, bilanz=zahlen, szenarien=szenarien, vergleich=vergleich, wege=wege)


def berechnen():
    zuordnung()
    daten, hh, teile, _ = modell()
    q = antragsmodell()
    list(pruefe_haushalte(hh, daten, teile))
    ziele = list(vorgaben(daten, q))
    fordere(len(daten) == len({h.id for h in daten}) == 20097
            and len(ziele) == 52 and all(abs(r["wert"]-r["ziel"]) < 1e-7 for r in ziele)
            and len(list(steuerklassen(daten))) == 13, "Kalibrierung")
    del hh, teile
    pakete, ergebnis, fest, sv, familien, kontrollen = rechnen_alle(daten, q, ziele)
    return dict(**auswerten(pakete, ergebnis, fest), versicherung=sv, kalibrierung=kontrollen,
                familien=familien)


def ansicht(tabellen, ziel):
    ziel.mkdir(exist_ok=True, parents=True)
    for k, r in tabellen.items():
        (ziel/(k+".csv")).write_text(tabelle(r), encoding="utf-8")
    for datei, name in (("Methode.md", "Methode.md"), ("README.md", "Ergebnisse.md")):
        text = (ORT/datei).read_text(encoding="utf-8").split("## Reproduktion")[0]
        (ziel/name).write_text(text.replace("(ergebnisse/", "(").rstrip()+"\n", encoding="utf-8")
    html = (ORT/"ansicht.html").read_text(encoding="utf-8")
    daten = {k: tabellen[k] for k in ("bandbreiten", "szenarien", "bilanz", "wege", "vergleich", "familien")}
    fordere(html.count("/*DATEN*/") == 1, "Platzhalter")
    (ziel/"index.html").write_text(html.replace("/*DATEN*/", json.dumps(
        dict(daten, parteien=PARTEIEN), allow_nan=False)), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    parser.add_argument("--lokal", action="store_true")
    parser.add_argument("--ziel", type=Path,
                        default=STEUER.parents[2]/"output/forschung/simulation/steuer/versicherung")
    args = parser.parse_args()
    tabellen = berechnen()
    for name, werte in tabellen.items():
        datei = ORT/"ergebnisse"/(name+".csv")
        s = tabelle(werte)
        if args.schreiben:
            datei.parent.mkdir(exist_ok=True, parents=True)
            datei.write_text(s, encoding="utf-8")
        fordere(datei.read_text(encoding="utf-8") == s, "Neue Ergebnisse in "+name)
    if args.lokal:
        ansicht(tabellen, args.ziel)
    print("Sozialversicherung für sieben Programme geprüft.", {k: len(v) for k, v in tabellen.items()})


if __name__ == "__main__":
    main()
