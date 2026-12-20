"""Reproduziert die begrenzte GETTSIM-Prüfung in P02 mit rein künstlichen Jobs."""

from importlib.metadata import version

import gettsim


def pruefe(stichtag, lohn_cent, grenze_euro, grundfreibetrag, kindergeld, wohngeld_b):
    # Sollwerte für Lohn und Verdienstgrenze aus den Geringfügigkeits-Richtlinien.
    # Die weiteren Parameter sind Beobachtungen aus diesem Paket, keine Rechtsprüfung.
    regeln = gettsim.main(main_target="policy_environment", policy_date_str=stichtag)
    sv = regeln["sozialversicherung"]
    tarif = regeln["einkommensteuer"]["raw_parameter_einkommensteuertarif"]
    werte = (
        sv["mindestlohn"].value,
        sv["rente"]["beitrag"]["beitragssatz"].value,
        tarif.value["intervals"][0]["interval"],
        regeln["kindergeld"]["satz_m"].value,
        regeln["wohngeld"]["koeffizienten_berechnungsformel"].value[1]["b"],
    )
    soll = (lohn_cent / 100, 0.186, f"(-inf, {grundfreibetrag})", kindergeld, wohngeld_b)
    if werte != soll:
        raise ValueError(f"{stichtag} · beobachtet {werte}, erwartet {soll}")

    # Unabhängige Kontrollrechnung in Cent mit Aufrundung auf volle Euro.
    if (lohn_cent * 130 + 299) // 300 != grenze_euro:
        raise ValueError("Referenzwerte für Lohn und Grenze widersprechen sich")

    ziel = "sozialversicherung__geringfügig_beschäftigt"
    verdienste = [(grenze_euro * 100 + cent) / 100 for cent in (-1, 0, 1)]
    ergebnis = gettsim.main(
        main_target="results__qname",
        policy_date_str=stichtag,
        input_data=gettsim.InputData.qname(
            {"p_id": [0, 1, 2], "einnahmen__bruttolohn_m": verdienste}
        ),
        tt_targets=gettsim.TTTargets.qname([ziel]),
    )[ziel].tolist()
    if ergebnis != [True, True, False]:
        raise ValueError(f"{stichtag} · Grenztest fehlgeschlagen {ergebnis}")
    print(f"{stichtag} · {verdienste} EUR → {ergebnis}")
    print(f"  Parameter {werte} · Tarifquelle {tarif.reference}")


if __name__ == "__main__":
    for paket in ("gettsim", "ttsim-backend"):
        if version(paket) != "1.4.0":
            raise RuntimeError(f"Unerwartete Version von {paket}. Siehe requirements.txt.")
    pruefe("2024-07-01", 1241, 538, 11784, 250, 0.0004991)
    pruefe("2025-02-22", 1282, 556, 12096, 255, 0.0004797)
