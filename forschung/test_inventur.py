import csv
import subprocess
import sys
import unittest
from pathlib import Path

ORT = Path(__file__).resolve().parent / 'inventur'


def daten(name):
    with (ORT / name).open(encoding='utf-8', newline='') as datei:
        return list(csv.DictReader(datei, delimiter=';'))


class Inventur(unittest.TestCase):
    def test_reproduktion(self):
        subprocess.run([sys.executable, '-B', str(ORT / 'pruefen.py')], check=True, capture_output=True)

    def test_abgrenzung(self):
        zeilen = daten('spur.csv')
        self.assertEqual(5541, sum(z['Art'] == 'Maßnahme' for z in zeilen))
        self.assertEqual(246, sum(z['Priorität'] == 'P1' and z['Lauf'] == 'ohne Einzelbezug' for z in zeilen))
        spur = {z['ID']: z for z in zeilen}
        self.assertEqual('Referenz', spur['N77']['Lauf'])
        self.assertEqual('vermoegen', spur['N10']['Kanal'])
        for i in ('N72', 'afd-53.2', 'bsw-33.1'):
            self.assertEqual('ohne Einzelbezug', spur[i]['Lauf'])
        matrix = daten('matrix.csv')
        self.assertEqual(179, sum(z['Stand'] == 'offen' for z in matrix))
        self.assertEqual(28, sum(z['Stand'] == 'im ifo-Paket ungeklärt' for z in matrix))
        self.assertEqual(32, sum(len(z['Bezug'].split()) for z in matrix))

    def test_finanzierungswechsel(self):
        werte = daten('finanzierung.csv')
        for dezil, erwartet in [(True, (70, 38, 33)), (False, (42, 21, 20))]:
            gruppen = [z for z in werte if z['Gruppe'] != 'Mittel' and z['Gruppe'].startswith('D') == dezil]
            self.assertEqual(erwartet, (len(gruppen), sum(int(z['Wechsel']) for z in gruppen),
                                       sum(int(z['Beidseits_100']) for z in gruppen)))
        union = next(z for z in werte if z['Partei'] == 'union' and z['Gruppe'] == 'D1')
        self.assertEqual([190, -85, -374, -1363],
                         [round(float(union[k])) for k in ('kredit', 'mix', 'netto', 'kopf')])
