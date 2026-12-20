"""Die Zitationssuche liefert Arbeitsmaterial, keine Voten."""
import csv
import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from pilot.literatur import abgleich as z


def run_cli(*args):
    out = io.StringIO()
    with redirect_stdout(out), patch.object(sys, "argv", ["abgleich", *map(str, args)]):
        z.main()
    return out.getvalue()


class LiteratureTest(unittest.TestCase):
    def test_denominators(self):
        report, extra = z.current()
        self.assertFalse(report["freigabe"])
        self.assertEqual((468, 580, 603), (report["ursprung"], len(extra), len(report["fundstellen"])))
        self.assertEqual(1042, sum(len(r["herkunft"]) for r in report["fundstellen"].values()))
        self.assertEqual(24, len(report["titel_in_beiden"]))
        self.assertEqual(14, len(report["abdeckung"]))
        self.assertTrue(all(r["titel"] for r in report["fundstellen"].values()))
        self.assertEqual(70, sum(k.startswith("W") for k in report["fundstellen"]))

    def test_discrepancies(self):
        rows = z.current()[0]["abdeckung"]
        self.assertIsNone(rows["Q38"]["openalex"])
        self.assertIsNone(rows["N02"]["crossref"])
        self.assertEqual(0, rows["Q37"]["crossref"])
        self.assertEqual(13, rows["Q35"]["zitiert_von"])
        self.assertEqual([10, 10], rows["Q35"]["cites"])
        self.assertEqual(4, len(rows["Q35"]["nur_id"]))

    def test_matching(self):
        self.assertEqual("10.1234/abc", z.normalize(" https://doi.org/10.1234/AbC "))
        with self.assertRaises(ValueError):
            z.normalize("https://example.org")
        rows = z.current()[0]["fundstellen"]
        self.assertEqual("EL-049", rows["10.1111/labr.12117"]["id"])
        self.assertEqual("Z-0360", rows["10.1515/ger-2025-0062"]["id"])
        merged = rows["10.1016/j.econlet.2026.112852"]
        self.assertEqual({"crossref", "referenzen"}, {r[1] for r in merged["herkunft"]})
        self.assertNotIn("W7127123273", rows)

    def test_failures(self):
        data = z.snapshot()
        with self.assertRaises(ValueError):
            z.compare(data, {})
        data["Q25"]["cites"]["treffer"][1] = data["Q25"]["cites"]["treffer"][0]
        with self.assertRaises(ValueError):
            z.inventory(data)

    def test_synthetic_ballots(self):
        sheet = list(csv.reader(io.StringIO(run_cli("--bogen"))))
        self.assertEqual(581, len(sheet))
        self.assertTrue(all(len(r) == 9 and not any(r[4:]) for r in sheet[1:]))
        with TemporaryDirectory() as d:
            a, b, reports = [Path(d) / f for f in ("a", "b", "reports")]
            for role, file in zip("AB", (a, b)):
                with file.open("w", encoding="utf-8", newline="") as out:
                    writer = csv.writer(out)
                    writer.writerow(sheet[0])
                    for i, row in enumerate(sheet[1:]):
                        vote = "weiter" if i == 0 or i == 1 and role == "A" else "ausschluss"
                        writer.writerow(row[:4] + [vote, "Test", "Test", role, "2026-12-20T09:00+01:00"])
            args = ["--titel", a, b]
            r = json.loads(run_cli(*args))
            self.assertEqual(["Z-0002"], r["titel"]["an_D"])
            self.assertFalse(r["freigabe"])
            rows = list(csv.reader(io.StringIO(run_cli(*args, "--bogen"))))
            self.assertEqual(2, len(rows))
            self.assertEqual(["ZB0001", "Z-0001"], rows[1][:2])
            rows[1][2] = "Test"
            with reports.open("w", encoding="utf-8", newline="") as out:
                csv.writer(out).writerows(rows)
            form = run_cli(*args, "--berichte", reports, "--bogen")
            self.assertEqual(z.FULL, next(csv.reader(io.StringIO(form))))
            with self.assertRaises(ValueError):
                run_cli("--berichte", reports)
