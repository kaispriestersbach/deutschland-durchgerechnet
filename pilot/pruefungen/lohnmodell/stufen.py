"""Q.4. Einmaliger Bedarf je Reform und durchgehender Beschäftigung im Betrieb."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .robustpfade import Lauf, Probe, Stand


@dataclass(frozen=True)
class Stufenprobe(Probe):
    monate: int = 1
    mini_grenze: int | None = None  # Obergrenze für das reguläre Minijobangebot in Cent

    def __post_init__(self):
        if self.mini_grenze is None:
            object.__setattr__(self, "mini_grenze", self.grenze)
        if type(self.monate) is not int or self.monate < 1:
            raise ValueError("Positive ganze Zahl von Umsetzungsmonaten erforderlich")
        if not self.fortschreiben or self.einmal or self.nur_zeit_fort or self.nur_lohn_fort:
            raise ValueError("Q.4 braucht vollständige Fortschreibung und die eigene Stundenregel")
        if self.mini_grenze not in (45000, self.grenze) or (
                self.neue_grenze and self.mini_grenze != self.grenze):
            raise ValueError("Widersprüchliche Angebotsgrenzen")


@dataclass
class Stufenstand(Stand):
    beginn: np.ndarray
    stufe: np.ndarray
    ausgang: np.ndarray
    ziel: np.ndarray
    erledigt: np.ndarray
    rate: np.ndarray
    verworfen: np.ndarray


class Stufenlauf(Lauf):
    reformstand = Stufenstand

    def paar(self, proben):
        if not proben or not all(isinstance(p, Stufenprobe) for p in proben):
            raise ValueError("Q.4 erwartet Stufenproben")
        return super().paar(proben)

    def stundenregel(self, z, s, neu, extern, umbau, kuerzung, eta, h, w, satz, limit):
        # Bei einer internen Neufestlegung entfällt nur der Rest. Die Sperre
        # gegen einen zweiten Bedarf bleibt bis zur nächsten Betriebsphase.
        k = s["monate"]
        aktiv = neu < 3
        gesperrt = z.gekuerzt & ~extern
        beginn = kuerzung & ~gesperrt
        fest = gesperrt | beginn | umbau
        weiter = aktiv & ~extern & ~umbau & (neu == z.status)
        if isinstance(z, Stufenstand):
            offen = (z.stufe > 0) & (z.erledigt < z.ziel)
            weiter = weiter & offen
            stufe = np.where(weiter, z.stufe+1, beginn.astype(int))
            ausgang = np.where(weiter, z.ausgang, np.where(beginn,h,0.))
            ziel_alt = np.where(weiter, z.ziel, 0.)
            vorher = np.where(weiter, z.erledigt, 0.)
            verworfen = np.where(offen & ~weiter, z.ziel-z.erledigt, 0.)
        else:
            stufe = beginn.astype(int)
            ausgang = np.where(beginn,h,0.)
            ziel_alt = vorher = 0.
            verworfen = np.zeros_like(ausgang)

        # Ziel in Monatsstunden, beim ersten Eingriff unveränderlich festgelegt.
        endzeit = h*(w/satz)**eta
        ziel = np.where(beginn, h-endzeit, ziel_alt)
        # Erst den separaten Deckel anwenden. Jede schon erreichte Verkürzung
        # zählt gegen das Ziel, spätere Aufstockungen öffnen kein neues Budget.
        vor_rate = np.where(limit, np.minimum(h,s["grenze"]/satz), h)
        erreicht = np.minimum(ziel, np.maximum(vorher, ausgang-vor_rate))
        faellig = ziel*(stufe/k)
        rate = np.maximum(0., faellig-erreicht)
        bezahlt = vor_rate-rate
        # Exakt dieselbe Gleitkommarundung wie die historische Einmalprobe.
        bezahlt = np.where(beginn & (k == 1), np.minimum(vor_rate,endzeit), bezahlt)
        erledigt = np.maximum(erreicht, faellig)
        if (np.any(stufe > k) or np.any(rate > ziel/k+1e-9)
                or np.any(erledigt > ziel+1e-9) or np.any(aktiv & (bezahlt <= 0))):
            raise ArithmeticError("Ungültige Stufenrechnung")
        info = dict(beginn=beginn, stufe=stufe, ausgang=ausgang, ziel=ziel,
                    erledigt=erledigt, rate=rate, verworfen=verworfen)
        # Das historische Feld zählt erneute Bedarfe, keine Raten.
        wiederholt = z.wiederholt | (~extern & z.gekuerzt & (stufe == 1))
        return bezahlt, fest, wiederholt, info
