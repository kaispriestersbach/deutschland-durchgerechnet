"""Anträge im Ausgangsrecht und bei den Reformen. Beträge in Cent pro Jahr."""
from dataclasses import dataclass

from ..regeln import Haushalt, bedarf, fordere


@dataclass(frozen=True)
class Bezug:
    verschiebung: float = 0.
    bindung: float = .5
    wg_basis: float = .18
    wg_anstieg: float = .60

    def __post_init__(self):
        fordere(-1 <= self.verschiebung <= 1 and 0 <= self.bindung <= 1, "Bezugsvariante")
        fordere(0 <= self.wg_basis <= 1 and 0 <= self.wg_anstieg <= 1-self.wg_basis,
                "Unplausible Wohngeldkurve")

    def quoten(self, f, m, hilfen):
        """Bedingt auf positive Beträge nach der Vorrangprüfung. Keine Parteikonstante."""
        bg, gs, wg, kiz = (v/1200 for v in hilfen)
        n, k = len(f.erw), len(f.alter)
        def anteil(x, wert):
            return min(1., max(0., wert+self.verschiebung)) if x else 0.
        q = 0.
        if bg:
            h = Haushalt(n, f.alter, f.warm)
            luecke = min(1., bg*100/bedarf(h, m.p("hilfe")))
            bonus = .06*(n == 2 or k > 0) + .05*(k > 0 and min(f.alter) <= 3)
            q = anteil(bg, .33+.45*luecke+.15*luecke**2+bonus)
            # Ein Jahr ohne andere Einkünfte und Rücklagen ist nicht tragfähig.
            if f.brutto == 0 and f.geld < f.warm*12:
                q = 1.
        return (q, anteil(gs, .10+.76*min(1., gs/700)),
                anteil(wg, self.wg_basis+self.wg_anstieg*wg/(wg+220)),
                anteil(kiz, .16+.49*kiz/(kiz+450)+.03*(k >= 3)))

    def __call__(self, f, m, hilfen):
        """Intervalle für einen gemeinsamen Rang. Marginale Quoten bleiben exakt erhalten."""
        bg, gs, wg, kiz = hilfen
        fordere(min(hilfen) >= 0 and not (bg and (gs or wg or kiz)) and not (gs and kiz),
                "Unzulässige Kombination")
        if not any(hilfen):
            yield 0., 1., (False,)*4
            return
        q = self.quoten(f, m, hilfen)
        if sum(x > 0 for x in hilfen) == 1:
            if max(q):
                yield 0., max(q), tuple(bool(x) for x in hilfen)
            if max(q) < 1:
                yield max(q), 1., (False,)*4
            return
        # WG und KiZ. Nur bei der getrennten AfD-Studienannahme auch GS und WG.
        i, j = sorted((i for i, x in enumerate(hilfen) if x), key=lambda i: -hilfen[i])
        beide = self.bindung*min(q[i], q[j])+(1-self.bindung)*q[i]*q[j]
        a = 0.
        for b, bezug in ((beide, (i, j)), (q[i], (i,)), (min(1., q[i]+q[j]-beide), (j,)), (1., ())):
            fordere(a <= b+1e-14, "Negative Intervallbreite")
            if b > a:
                yield a, b, tuple(t in bezug for t in range(4))
                a = b


STANDARD = Bezug()
VOLL = Bezug(1.)


def weiterleiten(modell, f, m, hilfen):
    """Grenzfall einer automatischen Überleitung beim Wechsel des Leistungssystems."""
    from ..bestand import referenz
    from ..vergleich import NULL

    alt = referenz(f)[1]
    wechsel = ((any(alt[:2]) and any(hilfen[2:])) or (any(alt[2:]) and any(hilfen[:2])))
    if not wechsel:
        yield from modell(f, m, hilfen)
        return
    for u, v, bisher in modell(f, NULL, alt):
        if any(bisher):
            yield u, v, tuple(bool(x) for x in hilfen)
        else:
            for a, b, bezug in modell(f, m, hilfen):
                if min(b, v) > max(a, u):
                    yield max(a, u), min(b, v), bezug
