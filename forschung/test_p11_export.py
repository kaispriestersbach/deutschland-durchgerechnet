"""Exakt die angekündigten Dateien, reproduzierbar und ohne lokale Zusätze."""
import hashlib
from io import BytesIO
import json
import unittest
from zipfile import ZipFile

from p11.export import INDEX, export
from p11.pruefen import manifest


class TestArchiv(unittest.TestCase):
    def test_inhalt_und_wiederholung(self):
        data = export()
        self.assertEqual(export(), data)
        with ZipFile(BytesIO(data)) as archive:
            paket = json.loads(archive.read(INDEX))
            self.assertEqual(paket, manifest())
            self.assertEqual(archive.namelist(), sorted([INDEX, *paket["dateien"]]))
            for name, file in paket["dateien"].items():
                self.assertEqual(hashlib.sha256(archive.read(name)).hexdigest(), file["sha256"])
                self.assertNotIn("..", name.split("/"))
                self.assertFalse(name.startswith("/"))
