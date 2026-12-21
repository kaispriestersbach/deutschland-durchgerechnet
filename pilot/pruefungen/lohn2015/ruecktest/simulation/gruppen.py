"""F1 · Gekreuzte Kunstprofile mit gepaarten Verläufen und festen Ausgangsgruppen."""
from dataclasses import asdict, dataclass
from itertools import product
from math import sqrt
from statistics import mean, stdev

from . import haushalte, recht
from .modell import (B, FORMEN, MECHANISCH, OHNE, VOR, ZIEL, Job, Person, Regel,
                     brutto, schocks, verlauf, zuteilung)
from .robustheit import schaetzen

# Zwei mögliche betriebliche Reaktionen auf die Reform, einzeln und gemeinsam.
PFADE = {"anhebung": MECHANISCH,
         "zeit": Regel(kuerzung=10),
         "austritt": Regel(zusatzaustritt=70),
         "beides": Regel(kuerzung=10, zusatzaustritt=70)}
MISCHUNGEN = (0, 25, 50, 75, 100)
SATZ = (760, 800, 822, 844)
FELDER = ("brutto_cent", "stunden", "beschaeftigt_pp", "mehr_jobs_pp",
          "gewinn_prozent", "gleich_prozent", "verlust_prozent")


@dataclass(frozen=True)
class Profil:
    person: Person
    paar: str
    form: str
    jobs: int


def profile(regionen):
    """Pro Region und Zweig acht Ausgangslagen je Form. Alle sind bereits in B betroffen."""
    for r, zweig, satz in product(range(regionen), ("A", "B"), SATZ):
        paar = f"gruppe/{r}/{zweig}/{satz}"
        betrieb = f"{r}-{zweig}"
        for form, anzahl in product(FORMEN, (1, 2)):
            haupt = Job("H", betrieb, form, satz, FORMEN[form],
                        tarif=860 if zweig == "B" and satz == 822 else 0)
            neben = (Job("N", betrieb+"N", "kurz", 960, 12),) if anzahl == 2 else ()
            p = Person(f"{paar}/{form}/{anzahl}", r, zweig, ((haupt,) + neben,) * len(VOR))
            if zuteilung(p) != ("betroffen", (r, zweig, form)):
                raise ArithmeticError("Ausgangsgruppe geändert")
            yield Profil(p, paar, form, anzahl)


def differenz(ohne, mit):
    """Reform minus Gegenwelt am Zieltermin, auch bei Austritt oder Wiedereinstieg."""
    delta = brutto(mit) - brutto(ohne)
    return (delta, sum(j.zeit for j in mit) - sum(j.zeit for j in ohne),
            100 * (bool(mit) - bool(ohne)), 100 * ((len(mit) > 1) - (len(ohne) > 1)),
            100 * (delta > 0), 100 * (delta == 0), 100 * (delta < 0))


def ziele(profil, seed, umfeld, abrechnungen=None):
    pfade = {k: tuple(verlauf(profil.person, seed, regel, umfeld, paar=profil.paar))
             for k, regel in {"ohne": OHNE, **PFADE}.items()}
    if abrechnungen is not None:
        abrechnungen.append(recht.speichere(pfade))
    return {k: v[-1] for k, v in pfade.items()}


def summen(panel, seed, regionen, konten=None, abrechnungen=None):
    """Sechs disjunkte Zellen. Die Einstufung ändert sich nach B nie."""
    umfeld = schocks(seed, regionen)
    zellen = {(f, j): {k: [0]*len(FELDER) for k in PFADE}
              for f, j in product(FORMEN, (1, 2))}
    for p in panel:
        zelle = zellen[p.form, p.jobs]
        jobs = ziele(p, seed, umfeld, abrechnungen)
        if konten is not None:
            konten.append({k: haushalte.zustand(v) for k, v in jobs.items()})
        for k in PFADE:
            delta = differenz(jobs["ohne"], jobs[k])
            for i, wert in enumerate(delta):
                zelle[k][i] += wert
    return zellen


def mischen(frei, eng, anteil):
    """Szenariogewicht in Prozent. Keine aus einem Familienmerkmal gelernte Quote."""
    if type(anteil) is not int or not 0 <= anteil <= 100:
        raise ValueError("Anteil außerhalb 0 bis 100")
    return ((100-anteil)*frei + anteil*eng) / 100


def kennzahl(serie):
    return {"mittel": mean(serie), "mcse": stdev(serie)/sqrt(len(serie))}


def nullpunkt(frei, eng):
    """Ein eindeutiger Anteil mit Mittelwert null, sonst kein bestimmbarer Punkt."""
    if frei == eng or frei * eng > 0:
        return None
    return 100 * frei / (frei - eng)


def familien(frei, eng):
    """Gleicher Jobmix, nur die angenommene Häufigkeit von Zeitkonflikten variiert."""
    if len(frei) != len(eng) or len(frei) < 2:
        raise ValueError("Für jede Familienrechnung sind dieselben Läufe erforderlich")
    serien = {q: [mischen(b, az, q) for b, az in zip(frei, eng)] for q in MISCHUNGEN}
    return {
        "mittel_cent": {str(q): kennzahl(werte) for q, werte in serien.items()},
        "abstand_cent": {f"{a}-{b}": kennzahl([x-y for x, y in zip(serien[a], serien[b])])
                         for a, b in product(MISCHUNGEN, repeat=2)}}


def auswerten(laeufe, n_pro_zelle):
    """Zuerst innerhalb jedes Laufs aggregieren. Nur die Läufe liefern Wiederholungen."""
    zellen = set(product(FORMEN, (1, 2)))
    if (len(laeufe) < 2 or n_pro_zelle <= 0
            or any(set(lauf) != zellen for lauf in laeufe)):
        raise ValueError("Unvollständiger Versuchsplan")
    gruppen = {}
    roh = {}
    for form, jobs in product(("alle", *FORMEN), (0, 1, 2)):
        keys = sorted((f, j) for f, j in zellen
                      if (form == "alle" or f == form) and (jobs == 0 or j == jobs))
        n = len(keys) * n_pro_zelle
        name = f"{form}_{jobs}"
        serien = {k: {feld: [sum(lauf[key][k][i] for key in keys)/n for lauf in laeufe]
                      for i, feld in enumerate(FELDER)} for k in PFADE}
        for werte in serien.values():
            if any(abs(a+b+c-100) > 1e-8 for a, b, c in zip(
                    werte["gewinn_prozent"], werte["gleich_prozent"], werte["verlust_prozent"])):
                raise ArithmeticError("Unvollständige Verteilung")
        roh[name] = {k: werte["brutto_cent"] for k, werte in serien.items()}
        s = roh[name]
        # Faktorielle Zerlegung der mittleren Bruttodifferenz pro Lauf.
        wechsel = [az-a-z+b for az, a, z, b in zip(
            s["beides"], s["austritt"], s["zeit"], s["anhebung"])]
        gruppen[name] = dict(n=n, form=form, jobs=jobs, wechselwirkung_cent=kennzahl(wechsel),
                             nullpunkt_prozent=nullpunkt(mean(s["anhebung"]), mean(s["beides"])),
                             pfade={k: {f: kennzahl(x) for f, x in werte.items()}
                                    for k, werte in serien.items()},
                             familien=familien(s["anhebung"], s["beides"]))

    # Effektdifferenzen auf denselben Losen, keine Subtraktion von Standardfehlern.
    kontraste = {}
    for links, rechts in (("voll_0", "kurz_0"), ("teil_0", "kurz_0"), ("alle_2", "alle_1")):
        kontraste[links+"-"+rechts] = {
            k: kennzahl([a-b for a, b in zip(roh[links][k], roh[rechts][k])]) for k in PFADE}
    return gruppen, kontraste


def gegenproben():
    """Der Schätzer sieht nur Änderungen und Gruppierung, keine Ursachen."""
    def paar(delta, risiko):
        return [((840,)*3, risiko, (delta,)*3), ((860,)*3, risiko, (0,)*3)]

    def messung(regionen):
        return {k: v[1] for k, v in schaetzen(regionen).items()}

    # Zwei gleich große Gruppen mit entgegengesetzten Wirkungen.
    links, rechts = paar(2500, 0), paar(-2500, 1)
    aufhebung = [messung([z]*24)["monat"] for z in (links, rechts, links+rechts)]
    # Zwei mögliche Welten mit exakt denselben beobachteten Änderungen.
    def welt(wirkung, krise):
        effekte = [wirkung if r < 3 else 0 for r in range(24)]
        daten = [paar(e + (krise if r < 3 else 0), 0) for r, e in enumerate(effekte)]
        return mean(effekte), daten

    w1, a = welt(-28000, 0)
    w2, b = welt(0, -28000)
    werte = messung(a)
    if (aufhebung != [2500, -2500, 0] or a != b or w1 == w2
            or werte["monat"] != w1 or werte["regionaler_median"] != w2):
        raise ArithmeticError("Gegenprobe zur Identifikation fehlgeschlagen")
    return dict(gruppe_a_cent=aufhebung[0], gruppe_b_cent=aufhebung[1],
                gemeinsam_cent=aufhebung[2], regional_cent=werte,
                wirkung_lokale_reform_cent=w1, wirkung_lokale_krise_cent=w2)


def gruppenversuch(seed=2015, regionen=24, wiederholungen=32, *, mit_haushalten=False, mit_recht=False):
    if any(type(n) is not int or n < 2 for n in (regionen, wiederholungen)):
        raise ValueError("Mindestens zwei Kunstregionen und zwei Läufe erforderlich")
    panel = tuple(profile(regionen))
    konten = [[] if mit_haushalten else None for _ in range(wiederholungen)]
    abrechnungen = [[] if mit_recht else None for _ in range(wiederholungen)]
    laeufe = [summen(panel, seed+nr, regionen, lauf, abrechnungen[nr])
              for nr, lauf in enumerate(konten)]
    gruppen, kontraste = auswerten(laeufe, regionen * 2 * len(SATZ))
    bericht = dict(status="Kunstprofile", empirisch=None, freigabe=False, seed=seed,
                regionen=regionen, laeufe=wiederholungen, n=len(panel), basis=B, ziel=ZIEL,
                regeln={k: asdict(r) for k, r in PFADE.items()},
                gruppen=gruppen, kontraste_cent=kontraste, gegenproben=gegenproben())
    if mit_haushalten:
        basis = [haushalte.zustand(p.person.vor[-1]) for p in panel]
        bericht["haushalte"] = haushalte.auswerten(basis, konten, PFADE)
    if mit_recht:
        bericht["recht"] = recht.auswerten(abrechnungen, PFADE, len(panel))
    return bericht


if __name__ == "__main__":
    import json
    print(json.dumps(gruppenversuch(), ensure_ascii=False, indent=2))
