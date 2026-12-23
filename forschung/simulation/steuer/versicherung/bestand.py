"""Versicherungsstatus an den Bestandsgewichten von Lauf 5. Massen in Millionen."""
from collections import defaultdict
from dataclasses import dataclass, replace
from hashlib import sha256
from itertools import product
from math import fsum, prod

from ..regeln import Person, fordere

MINDEST, GRENZE, JAEG = 1497996, 6615000, 7380000
FREI, ARBEIT, RENTE, KUNST = 1.501569, 3.111526, .365465, .151159
ZIEL = 3540*5512.50/4987.50  # Regierungsantwort 2023, relativ zur KV-Grenze


@dataclass(frozen=True)
class Mitglied(Person):
    kv: str = "pflicht"
    rv: str = ""


def basis(a):
    return min(GRENZE, max(MINDEST, a.gewinn+max(0, a.kapital-5100)))/1200


def stufen(liste, anteile, start):
    """Gewichtetes Schichten nach Einkommen und Kapital. Grenzfälle aufteilen."""
    gruppen = defaultdict(list)
    for k, a, w in liste:
        grenzen = (MINDEST, 4494000, GRENZE, 9660000, 19320000, 30000000, 100000000)
        schicht = (sum(a.brutto >= g for g in grenzen), bool(a.kapital), a.gewinn >= 4494000,
                   a.gewinn >= MINDEST)
        gruppen[schicht].append((k, a, w))
    for teil in gruppen.values():
        masse = fsum(w for _, _, w in teil)
        mix = anteile(teil[0][1])
        fordere(min(mix.values()) >= 0 and abs(fsum(mix.values())-1) < 1e-10, "Statusanteile")
        # Die feste Permutation verhindert eine Bevorzugung der Quellreihenfolge.
        def schluessel(zeile):
            return sha256((start+str(zeile[0])).encode()).digest()
        grenzen = []
        links = 0.
        for name, q in mix.items():
            rechts = links + q*masse
            grenzen.append((name, links, rechts))
            links = rechts
        unten = 0.
        for k, a, w in sorted(teil, key=schluessel):
            oben = unten+w
            if oben == unten:
                yield k, a, w, grenzen[-1][0]
            else:
                for name, l, r in grenzen:
                    gewicht = min(oben, r)-max(unten, l)
                    if gewicht > 0:
                        yield k, a, gewicht, name
            unten = oben


def freiwillig(teil, ziel):
    """Mischung aus proportionaler und auf niedrige Basen konzentrierter Belegung."""
    masse = fsum(w for _, a, w, rv in teil)
    zufall = FREI/masse
    unten, rest = {}, FREI
    for i in sorted(range(len(teil)), key=lambda j: basis(teil[j][1])):
        w = teil[i][2]
        unten[i] = min(w, rest)
        rest -= unten[i]
    tief = fsum(unten[i]*basis(a) for i, (_, a, w, rv) in enumerate(teil))/FREI
    neutral = fsum(w*basis(a) for _, a, w, rv in teil)/masse
    fordere(tief <= ziel <= neutral, "Mittlere Bemessungsgrundlage nicht erreichbar")
    bindung = (neutral-ziel)/(neutral-tief)
    for i, (k, a, w, rv) in enumerate(teil):
        frei = bindung*unten[i]+(1-bindung)*w*zufall
        yield k, a, w, rv, frei


def status(daten, start="A", ziel=ZIEL):
    alle = [((h.id, i), a, h.w) for h in daten for i, a in enumerate(h.fall.erw)]
    selbst = [z for z in alle if z[1].gewinn]
    arbeit = [z for z in alle if z[1].lohn > JAEG and not z[1].rente]
    renten = [z for z in alle if z[1].rente >= MINDEST and z[1].lohn <= 667200]
    s = fsum(w for _, a, w in selbst)
    lohn = fsum(w for _, a, w in alle if a.lohn)
    hoch = fsum(w for _, a, w in arbeit)
    alt = fsum(w for _, a, w in renten)
    regel = (.37*s/3.6-KUNST)*.42
    gross = fsum(w for _, a, w in selbst if a.gewinn >= 4494000)
    land = fsum(w for _, a, w in selbst if a.gewinn >= MINDEST)
    def vorsorge(a):
        anteile = dict(kunst=KUNST/s, grv=(.37*s/3.6-KUNST-regel)/s,
                       werk=.48/3.6, land=.15*s/3.6/land if a.gewinn >= MINDEST else 0.,
                       regel=regel/gross if a.gewinn >= 4494000 else 0.)
        anteile["ohne"] = 1-fsum(anteile.values())
        return anteile
    auswahl = defaultdict(list)
    def merken(k, w, kv, rv=""):
        if w > 0:
            auswahl[k].append((w, kv, rv))
    frei = []
    for k, a, w, rv in stufen(selbst, vorsorge, start+"s"):
        if rv == "kunst":
            merken(k, w, "pflicht", rv)
        else:
            frei.append((k, a, w, rv))
    rest = list(freiwillig(frei, ziel))
    privat = .37*s/fsum(w-f for k, a, w, rv, f in rest if a.gewinn >= MINDEST)
    fordere(0 < privat < 1, "PKV-Anteil bei Selbständigen")
    for k, a, w, rv, f in rest:
        pkv = (w-f)*privat if a.gewinn >= MINDEST else 0.
        merken(k, f, "frei", rv)
        merken(k, pkv, "privat", rv)
        merken(k, w-f-pkv, "pflicht", rv)
    def beruf(a):
        return dict(frei=ARBEIT/hoch, privat=.08*lohn/hoch, pflicht=1-(ARBEIT+.08*lohn)/hoch)
    def rente(a):
        return dict(frei=RENTE/alt, pflicht=1-RENTE/alt)
    for gruppe, mix, suffix in ((arbeit, beruf, "a"), (renten, rente, "r")):
        for k, a, w, kv in stufen(gruppe, mix, start+suffix):
            merken(k, w, kv)
    return auswahl


def aufteilen(daten, start="A", ziel=ZIEL):
    auswahl = status(daten, start, ziel)
    def faelle(h, i, a):
        if (h.id, i) in auswahl:
            sub = auswahl[h.id, i]
            masse = fsum(w for w, _, _ in sub)
            fordere(abs(masse-h.w) < 1e-11 and masse > 0, "Aufteilung der Personen")
            return [(w/masse, Mitglied(**vars(a), kv=kv, rv=rv)) for w, kv, rv in sub]
        # Kein Lohn, keine Rente und Kapital über der modellierten Familiengrenze.
        kv = "frei" if a.kapital == a.brutto and a.kapital > 642000 else "pflicht"
        return [(1., Mitglied(**vars(a), kv=kv))]
    for h in daten:
        teile = product(*(faelle(h, i, a) for i, a in enumerate(h.fall.erw)))
        masse = 0.
        for j, t in enumerate(teile):
            fall = replace(h.fall, erw=tuple(a for _, a in t))
            w = h.w*prod(q for q, _ in t)
            masse += w
            yield replace(h, id=h.id+":"+str(j), w=w, fall=fall)
        fordere(abs(masse-h.w) < 1e-12, "Gewicht der Kernfamilie")


def kontrolle(daten, ziel=ZIEL):
    personen = [(a, h.w) for h in daten for a in h.fall.erw]
    def menge(test):
        return fsum(w for a, w in personen if test(a))
    s = menge(lambda a: a.gewinn)
    l = menge(lambda a: a.lohn)
    def zeile(merkmal, soll, ist):
        fordere(abs(ist-soll) < 1e-7, merkmal)
        return dict(merkmal=merkmal, ziel=soll, wert=ist)
    yield zeile("Selbständige Mio.", 3.664, s)
    yield zeile("Lohn Mio.", 42.061, l)
    yield zeile("Freiwillig GKV selbständig Mio.", FREI, menge(lambda a: a.gewinn and a.kv == "frei"))
    yield zeile("PKV selbständig Mio.", s*.37, menge(lambda a: a.gewinn and a.kv == "privat"))
    yield zeile("Freiwillig GKV Lohn Mio.", ARBEIT, menge(lambda a: a.lohn > JAEG and a.kv == "frei"))
    yield zeile("PKV Lohn Mio.", l*.08, menge(lambda a: a.lohn and a.kv == "privat"))
    yield zeile("Freiwillig GKV Rente Mio.", RENTE, menge(lambda a: a.rente and a.kv == "frei"))
    yield zeile("Kunst und Publizistik Mio.", KUNST, menge(lambda a: a.rv == "kunst"))
    yield zeile("GRV selbständig Mio.", s*.37/3.6, menge(lambda a: a.rv in ("kunst", "grv", "regel")))
    yield zeile("GRV Regelbeitrag Mio.", (s*.37/3.6-KUNST)*.42, menge(lambda a: a.rv == "regel"))
    for name, anteil in (("werk", .48), ("land", .15), ("ohne", 2.6)):
        yield zeile(name+" Mio.", s*anteil/3.6, menge(lambda a: a.rv == name))
    yield zeile("Freiwillig GKV selbständig Euro pro Monat", ziel,
                fsum(w*basis(a) for a, w in personen if a.gewinn and a.kv == "frei")/FREI)
