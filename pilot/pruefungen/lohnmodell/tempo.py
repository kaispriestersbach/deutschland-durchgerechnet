"""Reaktion D. Zeitvariable Gewichtung der in C simulierten Anhebung."""
from dataclasses import dataclass, asdict
from hashlib import sha256
import json
from statistics import mean

from .zeitpfade import AUSGABE, eingaben, speichern, c, t, r

FENSTER = {"2015": ("welle15", "welle16"), "2022": ("okt", "nov", "dez")}


@dataclass(frozen=True)
class Verlauf:
    wert: float
    art: str = "sofort"

    def __post_init__(self):
        if not 0 <= self.wert <= 1 or self.art not in ("sofort", "aufbau", "rueckgang"):
            raise ValueError("Unzulässiges Zeitprofil")

    def __call__(self, monat):
        if monat < 1:
            return 0.
        if self.art == "aufbau":
            return 1-(1-self.wert)**monat
        if self.art == "rueckgang":
            # Stressprobe nach dem letzten beobachteten Monat, Halbierung bis T+12.
            return self.wert * 2**(-max(0, monat-3)/10)
        return self.wert


def gewichte(plan, modus="feld"):
    out = dict(okt={1:1.}, nov={2:1.}, dez={3:1.})
    for name, jahr, start in (("welle15", "2015", 0), ("welle16", "2016", 12)):
        kum = plan["feld"][jahr]
        if kum[0] != 0 or kum[-1] != 1000 or sorted(kum) != kum:
            raise ValueError("Feldverlauf")
        if modus == "juni":
            out[name] = {start+6:1.}
        elif modus in ("feld", "kontakt", "versatz"):
            out[name] = {i+start+int(modus == "kontakt"): (y-x)/1000
                         for i, (x, y) in enumerate(zip(kum, kum[1:]), 1) if y>x}
        else:
            raise ValueError("Unbekannte Zeitzuordnung")
    return out


def zeilen(pfad, gew, modus, form=""):
    """Geld und Zeit als lineare Funktionen der Gewichte q(t)."""
    zeile = []
    for i, anteil in gew.items():
        if modus == "versatz":
            geld = pfad["versatz"][f"{i}_geld"]
            zeit = pfad["versatz"][f"{i}_zeit"]
            j = i+1
        else:
            geld = zeit = pfad["studie"][str(i)+form]
            j = i
        w, h = geld["voll"]
        wb, hb = geld["B"]
        zeile.append((i, j, anteil*(w+h), anteil*zeit["voll"][1],
                      anteil*(wb+hb), anteil*zeit["B"][1]))
    return zeile


def messen(zeile, profil):
    if profil is None:
        y = sum(x[4] for x in zeile)
        h = sum(x[5] for x in zeile)
    else:
        y = sum(profil(i)*v for i, _, v, _, _, _ in zeile)
        h = sum(profil(j)*v for _, j, _, v, _, _ in zeile)
    return dict(lohn=y-h, monat=y, zeit=h)


def fit(lernen, art):
    """Eingaben pro Studienfenster: Zeile, Stundenlohnkontrast und Gewicht."""
    if not lernen:
        raise ValueError("Keine Lohnwerte")
    def verlust(x):
        profil = Verlauf(x, art)
        return sum(a*(messen(z, profil)["lohn"]-ziel)**2 for z, ziel, a in lernen)
    # Gesamtes Intervall prüfen, dann um den besten Gitterwert verfeinern.
    lo, hi = 0., 1.
    for _ in range(4):
        schritt = (hi-lo)/100
        x = min((min(1., lo+i*schritt) for i in range(101)), key=verlust)
        lo, hi = max(0., x-schritt), min(1., x+schritt)
    return Verlauf(x, art)


def zeitprofile(zeile, lohn, q):
    a = [(z, lohn["welle15"], .5) for z in zeile["welle15"]]
    b = [(z, lohn["welle16"], .5) for z in zeile["welle16"]]
    o = [(z, lohn["okt"], 1.) for z in zeile["okt"]]
    gemeinsam = fit(a+b+o, "aufbau")
    sofort = fit(o, "sofort")
    alt = dict(B=None, C=Verlauf(q), gemeinsam=gemeinsam, neu_konstant=fit(a+b+o, "sofort"))
    return {"2015": dict(alt, D=fit(a+b, "aufbau"), konstant=fit(a+b, "sofort"),
                         frueh=fit(a, "aufbau"), spaet=fit(b, "aufbau")),
            "2022": dict(alt, D=sofort, konstant=sofort, halbiert=Verlauf(sofort.wert, "rueckgang"),
                         aufbau=fit(o, "aufbau"))}


def kohorte(pfad, profile):
    laeufe = [x["monat"] for x in pfad["kohorte"]]
    out = []
    for i, monat in enumerate(zip(*laeufe), 1):
        voll, zeit, b, erwerb = map(mean, zip(*monat))
        wirkung = {k: v(i)*voll if v else b for k, v in profile.items()}
        out.append(dict(t=i, q=profile["D"](i), beschaeftigt=erwerb, euro=wirkung,
                        stunden_D=zeit*profile["D"](i)))
    return out


def szenario(d, modus, lohn):
    gew = gewichte(d["plan"], modus)
    zeile, pruefung = {}, {}
    for jah, namen in FENSTER.items():
        art = modus if jah == "2015" else "feld"
        for name in namen:
            zeile[name] = [zeilen(p["lernen"], gew[name], art) for p in d[jah].values()]
            pruefung[name] = {k: zeilen(p["test"], gew[name], art) for k, p in d[jah].items()}
    profile = zeitprofile(zeile, lohn, d["plan"]["c_q"])
    out = dict(gewichte=gew, parameter={}, fenster={}, kohorte={})
    for jah, namen in FENSTER.items():
        regeln = profile[jah]
        out["parameter"][jah] = {k: asdict(p) for k, p in regeln.items() if p}
        out["kohorte"][jah] = {k: kohorte(v["test"], regeln) for k, v in d[jah].items()}
        for name in namen:
            out["fenster"][name] = {k: {key: messen(z, p) for key, p in regeln.items()}
                                     for k, z in pruefung[name].items()}
    if modus == "feld":
        out["formen"] = {name: {art: {k: messen(zeilen(p["test"], gew[name], modus, "_"+art),
                                                  profile[jah]["D"]) for k, p in d[jah].items()}
                                  for art in ("mini","sv")} for jah, namen in FENSTER.items() for name in namen}
        # Beide Zielwerte um je einen Standardfehler verschieben, keine Intervalle.
        out["empfindlichkeit"] = []
        for u, v in ((-1,-1), (-1,1), (1,-1), (1,1)):
            neu = dict(lohn, welle15=lohn["welle15"]+2.11*u, welle16=lohn["welle16"]+2.68*v)
            p = zeitprofile(zeile, neu, d["plan"]["c_q"])["2015"]["D"]
            out["empfindlichkeit"].append(dict(zeichen=[u,v], rate=p.wert, q13=p(13)))
    return out


def bilanz(out, ziel):
    summen, fehler = {}, {}
    for name, z in out["fenster"].items():
        summen[name], fehler[name] = {}, {}
        for k in z["bonin"]:
            summen[name][k] = {g: mean(v[k][g] for v in z.values()) for g in ("lohn", "zeit", "monat")}
            fehler[name][k] = {g: mean(abs(v[k][g]-wert) for v in z.values())
                               for g, wert in ziel[name].items()}
    mae = {}
    for k in ("B","C","neu_konstant","gemeinsam","konstant","D"):
        mae[k] = {}
        for g in ("lohn","monat"):
            je = {jah: mean(fehler[name][k][g] for name in namen) for jah, namen in FENSTER.items()}
            mae[k][g] = dict(reformen_gleich=mean(je.values()), einzeln=je,
                             fenster_gleich=mean(x[k][g] for x in fehler.values()))
    out.update(mittel=summen, fehler=fehler, mae=mae)


def auswerten(d):
    plan, alt, _, _ = eingaben()
    if plan != d["plan"]:
        raise ValueError("Pfade neu berechnen")
    z = c.pruefwerte(alt, json.loads(r.DATEN.read_bytes()), t.studie())
    ziel = {key:z[name] for key, name in zip(("welle15","welle16","okt","nov","dez"),
                                             ("juni15","juni16","okt","nov","dez"))}
    lohn = {k:ziel[k]["lohn"] for k in ("welle15","welle16","okt")}
    out = dict(plan=plan, ziel=ziel, freigabe=False, empirisch_t12=None)
    for modus in ("feld","juni","kontakt","versatz"):
        out[modus] = szenario(d, modus, lohn)
        bilanz(out[modus], ziel)
    return out


if __name__ == "__main__":
    roh = (AUSGABE/"Pfade.json").read_bytes()
    speichern("Ergebnisse.json", dict(auswerten(json.loads(roh)), pfade_sha256=sha256(roh).hexdigest()))
