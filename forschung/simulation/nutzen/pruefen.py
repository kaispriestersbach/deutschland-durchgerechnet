"""Sieben Pakete auf der unveränderten Ausgaben- und Finanzierungsbasis."""
import argparse
from collections import defaultdict

from ..ausgaben import modell as ausgaben
from ..ausgaben.pruefen import ergaenzen
from ..deckung import modell as deckung
from ..finanzierung.faelle import gemeinsame_faelle, steuerkonto
from ..finanzierung.pruefen import lesen, wechsel
from ..finanzierung.rechnung import STANDARD, gruppen, nach_finanzierung, nahe, paket
from ..modell import JAHRE, WEGE, finanzieren, summe, verteilung
from ..steuer.pruefen import tabelle
from ..steuer.regeln import PROGRAMM, fordere
from ..steuer.vergleich import PARTEIEN
from .modell import KANAELE, ORT, TAGE, anwenden, entlastung, essen, merkmale


def einordnung(z):
    if z["art"] != "leistung":
        return {"depot": "gebundene Vorsorge", "ausland": "Ausland",
                "lohn": "bereits im Geldkonto", "geld": "bereits im Geldkonto"}[z["art"]]
    return {"mittag": "bisherige Essensbeiträge", "ticket": "Standardabos",
            "netz": "Strompreis", "heim": "Heimpopulation fehlt",
            "pass": "Verdrängung privater Ausgaben offen", "verein": "Mitnahme offen",
            "solar": "Mitnahme und Ertrag offen", "wohnen": "Mietdifferenz offen",
            "ktf": "Empfänger und Verdrängung offen", "sprache": "private Ersatzkosten offen",
            "bildung": "Infrastruktur", "digital": "Infrastruktur", "sport": "Infrastruktur",
            "forschung": "Forschung"}[z["posten"]]


def mittel(hh, ix, v):
    return sum(hh[i]["w"]*v[i] for i in ix)/sum(hh[i]["w"] for i in ix)


def varianten(hh, p, z, essen_alt, gradient):
    zentral = entlastung(hh, p, z, essen_alt)
    # Nur die jeweils bezeichnete Annahme ändern. Im engen Fall nur tägliche Schulessen.
    weit = entlastung(hh, p, z, essen_alt, 1., 1.)
    anders = entlastung(hh, p, z, gradient, schluessel="personen")
    return dict(**zentral, schule_taeglich=[x*.27/TAGE for x in zentral["schule"]],
                schule_einkommen=anders["schule"], ticket_personen=anders["ticket"],
                ticket_deckel=weit["ticket"], netz_voll=weit["netz"])


def rechnung():
    aus = defaultdict(list)
    titel, deck = deckung.mittel(), deckung.register()
    faelle, konten = gemeinsame_faelle(mit_deckung=True)
    hh = merkmale(ergaenzen(faelle))
    ids = gruppen(hh)
    basis = verteilung(hh, [0.]*len(hh))
    tarif = steuerkonto(hh, konten, "gruene", "angleichung")
    alt = ausgaben.ORT/"ergebnisse"
    jahre = {(r["partei"], int(r["jahr"]), r["weg"]): r for r in lesen(alt/"jahre.csv")}
    vorher = {(r["partei"], int(r["jahr"]), r["weg"], r["gruppe"]): float(r["nach"])
              for r in lesen(alt/"gruppen.csv")}
    fordere(STANDARD.reaktion == 0, "Additive Gegenproben erfordern statische Finanzierung")
    mahlzeiten = essen(hh), essen(hh, gradient=True)
    for p in PARTEIEN:
        steuer = steuerkonto(hh, konten, p, PROGRAMM)
        schulden = defaultdict(float)
        for jahr in JAHRE:
            start = paket(hh, p, jahr, steuer)
            gedeckt, _ = deckung.anwenden(hh, p, jahr, start, steuer, tarif, titel, deck)
            z = ausgaben.posten(p, jahr)
            ausgabe = ausgaben.anwenden(hh, gedeckt, z)
            v = varianten(hh, p, z, *mahlzeiten)
            e = anwenden(hh, ausgabe, {k: v[k] for k in KANAELE})
            info = dict(partei=p, jahr=jahr)
            summen = {k: summe(hh, v[k]) for k in KANAELE}
            for row in z:
                k = row["posten"]
                wert = summen["kita"]+summen["schule"] if k == "mittag" else summen.get(k, 0.)
                aus["konten"].append(dict(**info, posten=k, art=row["art"], aufwand=row["mehr"],
                                          zuordnung=einordnung(row), erspart=wert))
            nahe(sum(summen.values()), e["erspart"], "Beträge")
            proben = {g: {k: mittel(hh, ix, x) for k, x in v.items()} for g, ix in ids.items()}
            werte = defaultdict(dict)
            for weg in WEGE:
                key = p, jahr, weg
                a = jahre[key]
                schuld = schulden[weg]
                null = finanzieren(hh, ausgabe, STANDARD, weg, schuld*STANDARD.zins)
                f, r = nach_finanzierung(hh, p, jahr, e, weg, schuld, basis)
                schulden[weg] = r["schuld"]
                fordere(null["last"] == f["last"], "Veränderte Belastung")
                for k in ("direkt", "zins", "luecke", "umlage", "ausfall", "saldo", "schuld",
                          "arm_fix", "arm_rel", "kinder_fix", "gini"):
                    nahe(r[k], float(a[k]), "Abgleich "+k)
                nahe(summe(hh, null["ende"]), float(a["haushalte"]), "Nullfall")
                nahe(r["haushalte"]-e["erspart"], float(a["haushalte"]), "Budget")
                for g, ix in ids.items():
                    altwert = mittel(hh, ix, null["ende"])
                    nahe(altwert, vorher[key+(g,)], "Nullfall "+g)
                    nach = mittel(hh, ix, f["ende"])
                    m = proben[g]
                    delta = sum(m[k] for k in KANAELE)
                    nahe(nach-altwert, delta, "Änderung "+g)
                    aus["gruppen"].append(dict(**info, weg=weg, gruppe=g, alt=altwert,
                        delta=delta, nach=nach, **m,
                        eng=altwert+m["kita"]+m["schule_taeglich"]+m["ticket"],
                        weit=altwert+m["kita"]+m["schule"]+m["netz_voll"]+m["ticket_deckel"],
                        umverteilt=altwert+m["kita"]+m["schule_einkommen"]+m["netz"]+m["ticket_personen"],
                        kippt=wechsel((altwert, nach))))
                    werte[g][weg] = nach
                    if g == "Gesamt":
                        aus["jahre"].append(dict(**r, ausland=e["ausland"], sonstige=e["sonstige"],
                            **summen, erspart=e["erspart"], alt=altwert, nach=nach, delta=delta))
            for g, mittelwerte in werte.items():
                aus["wechsel"].append(dict(**info, gruppe=g, **mittelwerte,
                    vorher=wechsel([vorher[p, jahr, w, g] for w in WEGE]),
                    jetzt=wechsel(mittelwerte.values())))
        print(p, "geprüft", flush=True)
    fordere(len(aus["jahre"]) == 112 and len(aus["gruppen"]) == 2912, "Unvollständige Läufe")
    return aus


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    for name, rows in rechnung().items():
        pfad = ORT/"ergebnisse"/(name+".csv")
        daten = tabelle(rows).encode("utf-8")
        if args.schreiben:
            pfad.write_bytes(daten)
        fordere(pfad.read_bytes() == daten, str(pfad))
        print(name, len(rows))
