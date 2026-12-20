"""Nur hier kennt der Vergleich die Namen und die Aufrufe von GETTSIM."""
from importlib.metadata import version

SV = "sozialversicherung__"
ZIELE = {
    "Mini": SV + "geringfügig_beschäftigt",
    "Midi": SV + "in_gleitzone",
    "RV": SV + "rente__beitrag__betrag_versicherter_m",
    "AV": SV + "arbeitslosen__beitrag__betrag_versicherter_m",
    "KV": SV + "kranken__beitrag__betrag_versicherter_regulärer_beitragssatz_m",
    "PV": SV + "pflege__beitrag__betrag_versicherter_regulärer_beitragssatz_m",
    "ESt": "einkommensteuer__betrag_ohne_kinderfreibetrag_y_sn",
    "KG": "kindergeld__betrag_m",
    "BG": "bürgergeld__anrechnungsfreies_einkommen_m",
    "WG": "wohngeld__basisbetrag_m_wthh",
}


def eingabe(regel, wert):
    if regel == "ESt":
        return {
            "einkommensteuer__gesamteinkommen_y_sn": float(wert),
            "familie__anzahl_personen_sn": 1,
            "einkommensteuer__dem_progressionsvorbehalt_unterliegende_leistungen_y_sn": 0.0,
            "einkommensteuer__besonderer_steuersatz_ohne_kinderfreibetrag": 0.0,
        }
    if regel == "KG":
        return {"kindergeld__anzahl_ansprüche": int(wert)}
    if regel == "WG":
        return {"wohngeld__anzahl_personen_wthh": 1, "wohngeld__miete_m_wthh": 500.0,
                "wohngeld__einkommen_m_wthh": float(wert)}
    if regel == "PV":
        return {"einnahmen__bruttolohn_m": 3200.0,
                SV + "pflege__beitrag__anzahl_kinder_bis_24": int(wert),
                SV + "pflege__beitrag__zahlt_zusatzbetrag_kinderlos": int(wert) == 0}
    werte = {"einnahmen__bruttolohn_m": float(wert)}
    if regel == "BG":
        werte.update({
            "einkommensteuer__einkünfte__aus_selbstständiger_arbeit__betrag_m": 0.0,
            SV + "arbeitslosen__kurzarbeitergeld_m": 0.0,
            SV + "arbeitslosen__insolvenzgeld_m": 0.0,
            "familie__anzahl_kinder_bis_17_bg": 0, "einkommensteuer__anzahl_kinderfreibeträge": 0,
        })
    if regel == "RV":
        werte[SV + "rente__beitrag__versicherungsfrei_wegen_alters"] = False
        werte[SV + "rente__verzichtet_auf_versicherungsfreiheit_wegen_geringfügiger_beschäftigung"] = True
    if regel == "AV":
        werte[SV + "rente__altersrente__älter_als_regelaltersgrenze"] = False
    return werte


def gettsim_lauf(regel, datum, eingaben):
    """Liste von Dezimalstrings hinein, ein Bool oder eine Zahl je Zeile heraus."""
    for paket in ("gettsim", "ttsim-backend"):
        if version(paket) != "1.4.0":
            raise ValueError(f"{paket} 1.4.0 gemäß P02 erforderlich")
    import gettsim
    ziel = ZIELE[regel]
    zeilen = [eingabe(regel, wert) for wert in eingaben]
    daten = {key: [z[key] for z in zeilen] for key in zeilen[0]}
    daten["p_id"] = list(range(len(zeilen)))
    # Die expliziten Eingaben ersetzen bewusst vorgelagerte Rechnungsteile.
    return gettsim.main(
        main_target="results__qname", policy_date_str=datum, rounding=True,
        backend="numpy", include_warn_nodes=False, include_fail_nodes=True,
        input_data=gettsim.InputData.qname(daten),
        tt_targets=gettsim.TTTargets.qname([ziel]),
    )[ziel].tolist()
