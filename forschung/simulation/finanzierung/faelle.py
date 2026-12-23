"""Ein gemeinsamer Antragsrang und dieselbe Eigentümerzuordnung für alle Pakete."""
from collections import defaultdict
from functools import lru_cache

from ...programmauftrag.r2.kalibrierung.proben import bestand as eigentum
from ...programmauftrag.r2.kalibrierung.verteilung import rand
from ...programmauftrag.r2.tarife import vermoegen
from ..bestand import tarifwerte, uebertragen
from ..modell import summe
from ..steuer.bestand import bestand, schwellen
from ..steuer.kopplung import haushalte
from ..steuer.regeln import FELDER, IFO, PROGRAMM, Paket, auszahlen, fordere, rechnen
from ..steuer.vergleich import PARTEIEN, raenge, referenzzeilen

SPITZEN = ("mittel", "flach", "konzentriert")
LESARTEN = (PROGRAMM, IFO)
VERMOEGEN = ("V0-20", "V20-40", "V40-60", "V60-80", "V80-90", "V90-100")


def spitzenfaelle(daten, umgekehrt=False):
    """Erhalte die Masse der PHF-Eigentümer. Nur das oberste Band kann steuerpflichtig sein."""
    punkte = {s: rand("Nettovermögen", s) for s in SPITZEN}
    oben = sorted((h for h in daten if h.rang == 5), key=lambda h: (h.fall.brutto, h.id),
                  reverse=umgekehrt)
    masse = sum(h.w for h in oben)
    ziel = 40.683 * .1
    fordere(masse >= ziel, "Zu wenige Einheiten für Eigentümer")
    # Zusätzliche Kernfamilien in einem Haushalt tragen hier keine zweite Abgabe.
    grenzen = [(masse-ziel, {})]
    for i, z in enumerate(punkte["mittel"]):
        if z.gruppe != 5:
            continue
        lagen = {s: list(eigentum(punkte[s][i], True)) for s in SPITZEN}
        for j, (q, _, _) in enumerate(lagen["mittel"]):
            lasten = {(p, s): -vermoegen(*lagen[s][j][1:], p, tarifwerte())/100
                      for p in ("bsw", "linke") for s in SPITZEN}
            grenzen.append((grenzen[-1][0]+40.683*z.masse*q, lasten))
    fordere(abs(grenzen[-1][0]-masse) < 1e-9, "Eigentümerrand")
    teile = defaultdict(list)
    start = 0.
    for h in oben:
        ende = start+h.w
        links = 0.
        for rechts, lasten in grenzen:
            breite = min(rechts, ende)-max(links, start)
            if breite > 0:
                teile[h.id].append((breite/h.w, lasten))
            links = rechts
        start = ende
    return teile


@lru_cache(maxsize=1)
def gemeinsame_faelle(mit_deckung=False):
    # In den eingefrorenen Finanzierungsrechnungen gilt die Summierung vor #104 (6084419).
    return verbinden(bestand(summieren=sum), mit_deckung)


def verbinden(daten, mit_deckung, modell=None):
    """Ein gemeinsamer Antragsrang, wahlweise mit den Bezugsintervallen aus #104."""
    kanten = spitzenfaelle(daten)
    pakete = {(p, a): Paket(p, a) for p in PARTEIEN for a in LESARTEN}
    if mit_deckung:
        pakete["gruene", "angleichung"] = Paket("gruene", PROGRAMM, kapital_tarif=True)
    konten = {k: [] for k in pakete}
    zeilen, merkmale = [], []
    # Alle Schwellen auf derselben Achse schneiden, bevor wir Gewinner zählen
    # oder Umlagen am verfügbaren Geld kappen. Eine Kopie erhält nur Teilgewicht.
    nach_id = defaultdict(list)
    for z in raenge(list(referenzzeilen(daten, modell)), summieren=sum):
        nach_id[z.h.id].append(z)
    for profil in daten:
        f = profil.fall
        reformen = {k: rechnen(f, m) for k, m in pakete.items()}
        if modell is None:
            grenzen = {k: schwellen(r[1]) for k, r in reformen.items()}
            gemeinsam = {x for werte in grenzen.values() for x in werte}
        else:
            intervalle = {k: list(modell(f, pakete[k], r[1])) for k, r in reformen.items()}
            gemeinsam = {b for werte in intervalle.values() for _, b, _ in werte}
        gewicht = 0.
        for z in nach_id[profil.id]:
            schnitt = sorted({z.unten, z.oben, *(x for x in gemeinsam if z.unten < x < z.oben)})
            for a, b in zip(schnitt, schnitt[1:]):
                deltas = {}
                for k, m in pakete.items():
                    if modell is None:
                        bezug = tuple(a < x for x in grenzen[k])
                    else:
                        bezug = next(q for u, v, q in intervalle[k] if u <= a and b <= v)
                    konto, ag = auszahlen(f, m, reformen[k], bezug)
                    deltas[k] = tuple((v-u)/100 for v, u in zip(konto, z.konto)) + ((ag-z.ag)/100,)
                for anteil, lasten in kanten.get(profil.id, [(1., {})]):
                    w = z.w * (b-a)/(z.oben-z.unten) * anteil
                    gewicht += w
                    zeilen.append(dict(id=profil.id, mio=w, netto=z.netto/100, dezil=z.dezil))
                    merkmale.append(dict(skala=f.skala, kinder=len(f.alter), typ=f.typ,
                                          band=VERMOEGEN[profil.rang], lasten=lasten,
                                          bezug=any(z.konto[7:11]), d=z.dezil))
                    if mit_deckung:
                        merkmale[-1].update(lohn_basis=sum(a.lohn for a in f.erw)/100,
                                            anlage_basis=sum(a.kapital for a in f.erw)/100)
                    for k, v in deltas.items():
                        konten[k].append(v)
        fordere(abs(gewicht-profil.w) < 1e-9, "Profilgewicht "+profil.id)
    hh = haushalte(daten, zeilen)
    for h, extra in zip(hh, merkmale):
        h.update(extra)
    for p in ("bsw", "linke"):
        for s in SPITZEN:
            # Für die reine Summenkontrolle genügen alle PHF-Ränge in einer Zelle.
            # Einzelne neu kalibrierte Gewichte sind kleiner als die Rundungsgrenze.
            kontrolle = hh if modell is None else [dict(w=sum(h["w"] for h in hh), brutto=0.)]
            alt = summe(kontrolle, uebertragen(p, s, kontrolle))
            neu = summe(hh, abgabe(hh, p, s))
            fordere(abs(alt+neu) < 1e-7, "Vermögensteueraufkommen")
    return hh, konten


def abgabe(hh, p, spitze):
    return [h["lasten"].get((p, spitze), 0.) for h in hh]


def steuerkonto(hh, konten, p, lesart):
    werte = konten[p, lesart]
    netto = [sum(z[:-1]) for z in werte]
    posten = {feld: summe(hh, spalte) for feld, spalte in zip((*FELDER, "ag"), zip(*werte))}
    return netto, posten
