"""Version 1 ist auf das synthetische Ausgangspaar begrenzt."""

from typing import Annotated, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .schluessel import pruefe_schluessel


class Modell(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True,
                              revalidate_instances="always", hide_input_in_errors=True)


class Versioniert(Modell):
    schema_version: Literal["1"]


class Massnahme(Versioniert):
    kennung: Literal["A1-BESTAND"]
    programmversion: Literal["A1 v1, keine Parteizuschreibung"]
    quelle: Literal["pilot/a1/referenzen.json"]
    fundstelle: Literal["L1.basis und K1.varianten[basis]"]
    beginn: Literal["2026-01-01"]
    umfang: Literal["Eine erwachsene Person, ein Job und ein Kind im selben Modellhaushalt"]
    ausnahmen: Literal["Keine weiteren Jobs oder Betreuungsangebote"]
    interpretation: Literal["Bestand unverändert, Wege im Bedarf, verfügbare Zeit statt Anwesenheit"]
    pruefstatus: Literal["Nur synthetische Rechenprobe"]
    wirkungsparameter: None


class Person(Modell):
    id: Literal["P1", "P2"]
    haushalt: Literal["H1"]
    rolle: Literal["erwerbsperson", "kind"]


class Job(Modell):
    id: Literal["J1"]
    person: Literal["P1", "P2"]


Minute = Annotated[int, Field(ge=0, le=1440)]
Fenster = Annotated[list[Minute], Field(min_length=2, max_length=2)]
Woche = Annotated[list[list[Fenster]], Field(min_length=7, max_length=7)]


class Arm(Modell):
    massnahme: Literal["A1-BESTAND"]
    job: Literal["J1"]
    kind: Literal["P1", "P2"]
    satz_einheit: Literal["Cent/Stunde"]
    zeit_einheit: Literal["Minuten"]
    cent_pro_stunde: int = Field(ge=0)
    bezahlte_minuten: int = Field(ge=0, le=44640)
    bedarf: Woche
    angebot: Woche

    @model_validator(mode="after")
    def pruefe(self) -> Self:
        for tag in self.bedarf + self.angebot:
            if any(start >= ende for start, ende in tag):
                raise ValueError("Zeitfenster muss positive Dauer haben")
        if self.cent_pro_stunde * self.bezahlte_minuten % 60:
            raise ValueError("Bruchteile eines Cent sind ungeklärt")
        return self


class Lauf(Versioniert):
    kennung: Literal["A4-LEER-01"]
    datenart: Literal["synthetisch"]
    vertrag: Literal["P09-01"]
    informationsschluss: Literal["2025-02-22"]
    preisjahr: Literal[2025]
    preisindex: Literal[100]
    aussenpfad: Literal["P09 konstant"]
    variante: Literal["statisch"]
    zufallsstart: None
    haushalte: list[Literal["H1"]] = Field(min_length=1, max_length=1)
    personen: list[Person] = Field(min_length=2, max_length=2)
    jobs: list[Job] = Field(min_length=1, max_length=1)
    massnahme: Massnahme
    basis: Arm
    reform: Arm

    @model_validator(mode="after")
    def pruefe(self) -> Self:
        pruefe_schluessel(self.haushalte, [p.model_dump() for p in self.personen],
                           [j.model_dump() for j in self.jobs])
        rollen = {p.id: p.rolle for p in self.personen}
        if rollen != {"P1": "erwerbsperson", "P2": "kind"}:
            raise ValueError("Personenschlüssel doppelt oder falsche Rolle")
        for arm in (self.basis, self.reform):
            job = self.jobs[0]
            if job.id != arm.job or rollen[job.person] != "erwerbsperson" or rollen[arm.kind] != "kind":
                raise ValueError("Job, Person und Kind unvereinbar")
        if self.basis != self.reform:
            raise ValueError("Leerlauf erfordert identische Eingaben in Basis und Reform")
        return self


class FehlenderWert(Versioniert):
    kennung: Literal["S1"]
    wert: None
    grund: Literal["Keine geprüfte Übertragung von Geld oder Minuten auf Lebenszufriedenheit"]
    quelle: Literal["forschung/p12/entscheidung.json"]
    fundstelle: Literal["sozial"]
    naechster_schritt: Literal["Zielgruppe und Vergleich unabhängig prüfen"]


Hash = Annotated[str, Field(pattern=r"^[a-f0-9]{64}$")]


class Nachweis(Versioniert):
    lauf: Lauf
    lauf_sha256: Hash
    dateien_sha256: dict[str, Hash]
    codeversion: Literal["0.1.0"]
    python: str
    pakete: dict[str, str]
    vertragsfassung: Literal[1]
    pruefstand: Literal["A1 v1 Handsoll und P10 v1 GELD/ZEIT, Abweichung 0"]
    pilotfreigabe: Literal[False]
    externes_votum: None
    freigabedatum: None


class Vergleich(Modell):
    lieferant: str
    einheit: str
    uebergabe: str
    zeitraum: str
    quelle: str
    formel: str
    basis: int
    reform: int
    differenz: int

    @model_validator(mode="after")
    def pruefe(self) -> Self:
        if self.basis != self.reform or self.differenz != 0:
            raise ValueError("Leerlauf verletzt die Nulldifferenz")
        return self


class Ergebnis(Versioniert):
    art: Literal["Synthetischer Leerlauf ohne Wirkungsprognose"]
    unsicherheit: Literal["Exakte Rechnung unter festen Vorgaben, keine empirische Inferenz"]
    L1: Vergleich
    K1: Vergleich
    fehlend: FehlenderWert
    nachweis: Nachweis
