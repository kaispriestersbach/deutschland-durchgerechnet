"""Inventur der beiden festgelegten Entwürfe. Kein Import von Mikrodaten."""
import argparse
import csv
import io
from collections import Counter, defaultdict
from pathlib import Path

ORT = Path(__file__).resolve().parent
R0 = ORT.parent / 'programmauftrag'
BASIS = ORT / 'basis'
PARTEIEN = ('afd', 'bsw', 'union', 'fdp', 'gruene', 'linke', 'spd')
WEGE = ('kredit', 'mix', 'netto', 'kopf')
TYPEN = ('Single', 'Eineltern12', 'Eineltern3', 'Paar', 'Familie12', 'Familie3')
DEZILE = tuple(f'D{i}' for i in range(1, 11))
REFERENZ = {'N77', 'N78', 'K-spd-034-003.1'}
ARTEN = ('Maßnahme', 'Erhalt', 'Ablehnung', 'Prüfung', 'Ziel')


def pruefe(ok, hinweis):
    if not ok:
        raise ValueError(hinweis)


def lies(pfad):
    with pfad.open(encoding='utf-8', newline='') as datei:
        return list(csv.DictReader(datei, delimiter=';'))


def eindeutig(zeilen, spalte):
    daten = {z[spalte]: z for z in zeilen}
    pruefe(len(daten) == len(zeilen), f'Doppelte Kennung in {spalte}')
    return daten


def tabelle(zeilen):
    text = io.StringIO()
    ausgabe = csv.DictWriter(text, fieldnames=list(zeilen[0]), delimiter=';', lineterminator='\n')
    ausgabe.writeheader()
    ausgabe.writerows(zeilen)
    return text.getvalue()


def auszug(lauf, regeln, r2):
    # Die unveröffentlichten Zweige sind für die reguläre Prüfung entbehrlich.
    steuer = [{k: z[k] for k in ('ID', 'Partei', 'Feld', 'Stand')} for z in lies(r2)]
    gruppen = []
    for quelle, name in [('simulation', 'Mittel'), ('gruppen', None)]:
        for z in lies(lauf / (quelle + '.csv')):
            if z['modell'] == 'reaktion' and z['jahr'] == '2026':
                gruppen.append(dict(Partei=z['partei'], Gruppe=name or z['gruppe'],
                                    Weg=z['weg'], Euro=z['nach']))
    return {'regeln.csv': lies(regeln), 'r2.csv': steuer, 'gruppen.csv': gruppen}


def inventur(quellen):
    felder = eindeutig(lies(R0 / 'anforderungen.csv'), 'Feld')
    register = eindeutig(lies(R0 / 'r0/konsens/register.csv'), 'ID')
    p1 = eindeutig(lies(R0 / 'r0/p1/positionen.csv'), 'Regel')
    steuer = eindeutig(quellen['r2.csv'], 'ID')
    pruefe(len(register) == 10309 and len(felder) == 35 and len(steuer) == 877, 'Bestandswechsel')
    pruefe(len(p1) == 262 and set(p1) == {i for i, z in register.items() if z['Priorität'] == 'P1'},
           'P1-Auswahl weicht ab')
    for i, z in steuer.items():
        pruefe((register[i]['Programm'], register[i]['Feld']) == (z['Partei'], z['Feld']), i)
    bindung = {}
    for z in quellen['regeln.csv']:
        for i in z['Bezug'].split():
            pruefe(i not in bindung and register[i]['Programm'] == z['Partei'], i)
            bindung[i] = z
    pruefe(len(quellen['regeln.csv']) == 25 and len(bindung) == 32 and REFERENZ <= bindung.keys(),
           'Verknüpfungen geändert')
    gruppiert = defaultdict(list)
    spur = []
    for i, z in register.items():
        feld, partei = z['Feld'], z['Programm']
        pruefe(partei in PARTEIEN and z['Art'] in ARTEN, i)
        gruppiert[feld, partei].append(i)
        art = 'Referenz' if i in REFERENZ else 'Teilregel' if i in bindung else 'ohne Einzelbezug'
        spur.append(dict(ID=i, Partei=partei, Feld=feld, Art=z['Art'], Priorität=z['Priorität'],
                         Lauf=art, Kanal=bindung.get(i, {}).get('Kanal', ''),
                         R2_Ausbau=steuer.get(i, {}).get('Stand', ''), Fragen=p1.get(i, {}).get('Fragen', ''),
                         Lesart=z['Lesart'], PDF=z['PDF']))
    matrix = []
    for feld, f in felder.items():
        for partei in PARTEIEN:
            ids = gruppiert[feld, partei]
            arten = Counter(register[i]['Art'] for i in ids)
            links = [i for i in ids if i in bindung]
            if feld == 'HA':
                stand = 'Szenario'
            elif feld == 'ST':
                stand = 'ifo + Teilregel' if links else 'ifo'
            elif feld in ('FA', 'SO', 'GE', 'WO'):
                stand = 'im ifo-Paket ungeklärt'
            elif links:
                stand = 'Referenz' if set(links) <= REFERENZ else 'Teilregel'
            else:
                stand = 'offen' if ids else 'keine eigene Position'
            matrix.append(dict(Feld=feld, Thema=f['Thema'], Partei=partei, Auftrag=f['Auftrag'],
                               Stand=stand, Positionen=len(ids), **{a: arten[a] for a in ARTEN},
                               P1=sum(i in p1 for i in ids), P1_Bezug=sum(i in p1 for i in links),
                               Bezug=' '.join(links), R2_im_Ausbau=sum(i in steuer for i in ids),
                               Messung=f['Messung']))
    pruefe(sum(z['Positionen'] for z in matrix) == len(register), 'Feld fehlt')
    fragen = []
    for q in lies(R0 / 'r0/konsens/fragen.csv'):
        if q['Priorität'] != 'P1':
            continue
        ids = [i for i, z in p1.items() if q['Frage'] in z['Fragen'].split()]
        fragen.append(dict(Frage=q['Frage'], Thema=q['Thema'], Bezugspunkte=len(ids),
                           Teilregel=' '.join(i for i in ids if i in bindung and i not in REFERENZ),
                           Referenz=' '.join(i for i in ids if i in REFERENZ),
                           Ohne_Einzelbezug=sum(i not in bindung for i in ids), Gegenprobe=q['Gegenprobe']))
    pruefe(len(fragen) == 18, 'P1-Fragen')
    return {'Felder.md': uebersicht(matrix), 'matrix.csv': tabelle(matrix), 'fragen.csv': tabelle(fragen),
            'spur.csv': tabelle(spur), 'finanzierung.csv': tabelle(finanzierung(quellen['gruppen.csv']))}


def uebersicht(matrix):
    codes = {'Teilregel': 'T', 'Referenz': 'R', 'ifo': 'I', 'ifo + Teilregel': 'I+T',
             'Szenario': 'S', 'im ifo-Paket ungeklärt': '?', 'offen': '·', 'keine eigene Position': '–'}
    zeilen = [
        '# Was fließt in den Vergleich ein?', '',
        '[Inventur](README.md) · [Daten und Messgrößen](matrix.csv) · [Einzelbezüge](spur.csv)', '',
        'Lauf 2621e0b. **T** steht für eine eigene Teilregel, **R** für eine explizite Referenz '
        'ohne zusätzlichen Impuls. **I** bezeichnet das ifo-Paket, **?** einen ungeklärten Anteil darin. '
        '**S** steht für gemeinsame Finanzierungsszenarien. **·** bedeutet offen, **–** keine eigene '
        'Position im Feld des Registers. Keine dieser Markierungen belegt vollständige Abdeckung.', '',
        'Die letzte Spalte zählt P1-Einträge mit Einzelbezug einschließlich Referenzen im Verhältnis '
        'zu allen P1-Einträgen des Feldes. 0/0 heißt, dass hier keine P1-Einträge vorliegen.', '',
        '| Feld | Thema | AfD | BSW | Union | FDP | Grüne | Linke | SPD | P1 |',
        '|---|---|---|---|---|---|---|---|---|---:|']
    for start in range(0, len(matrix), len(PARTEIEN)):
        block = matrix[start:start + len(PARTEIEN)]
        zaehler = sum(z['P1_Bezug'] for z in block)
        nenner = sum(z['P1'] for z in block)
        werte = [block[0]['Feld'], block[0]['Thema'], *(codes[z['Stand']] for z in block),
                 f'{zaehler}/{nenner}']
        zeilen.append('| ' + ' | '.join(werte) + ' |')
    return '\n'.join(zeilen) + '\n'


def finanzierung(zeilen):
    betraege = {(z['Partei'], z['Gruppe'], z['Weg']): z['Euro'] for z in zeilen}
    pruefe(len(betraege) == len(zeilen) == 7 * 17 * 4, 'Finanzierungswege fehlen oder doppelt')
    ergebnis = []
    for partei in PARTEIEN:
        for gruppe in ('Mittel',) + DEZILE + TYPEN:
            werte = {weg: betraege[partei, gruppe, weg] for weg in WEGE}
            zahlen = list(map(float, werte.values()))
            pruefe(all(abs(x) < 1e8 for x in zahlen), 'Ungültiger Gruppenwert')
            klein, gross = min(zahlen), max(zahlen)
            ergebnis.append(dict(Partei=partei, Gruppe=gruppe, **werte,
                                 Wechsel=int(klein < 0 < gross), Beidseits_100=int(klein < -100 and gross > 100)))
    return ergebnis


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--abgleich', nargs=3, type=Path, metavar=('LAUF', 'REGELN', 'R2'))
    parser.add_argument('--schreiben', action='store_true')
    args = parser.parse_args()
    if args.abgleich:
        quellen = auszug(*args.abgleich)
    else:
        quellen = {n: lies(BASIS / n) for n in ('regeln.csv', 'r2.csv', 'gruppen.csv')}
    daten = inventur(quellen)
    if args.abgleich:
        original = {(z['feld'], z['partei']): (int(z['positionen']), z['stand'], set(z['belege'].split()))
                    for z in lies(args.abgleich[0] / 'felder.csv')}
        neu = {(z['Feld'], z['Partei']): (int(z['Positionen']), z['Stand'], set(z['Bezug'].split()))
               for z in csv.DictReader(io.StringIO(daten['matrix.csv']), delimiter=';')}
        pruefe(neu == original, 'Feldmatrix weicht vom Lauf ab')
        daten.update({'basis/' + n: tabelle(t) for n, t in quellen.items()})
    for name, inhalt in daten.items():
        pfad = ORT / name
        if args.schreiben:
            pfad.write_bytes(inhalt.encode('utf-8'))
        else:
            pruefe(pfad.read_bytes() == inhalt.encode('utf-8'), f'Abweichung in {name}')
    print('10.309 Positionen, 245 Felder, 18 P1-Fragen, 119 Finanzierungsvergleiche.')


if __name__ == '__main__':
    main()
