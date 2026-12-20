"""Reproduzierbares Prüfarchiv ausschließlich aus der expliziten Paketliste."""
import argparse
import json
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import sys
from zipfile import ZipFile, ZipInfo

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from p11.pruefen import ROOT, abgleichen, fordere, lade, manifest

INDEX = "forschung/p11/paket.json"


def export():
    paket = lade("p11/paket.json")
    abgleichen(paket, manifest())
    content = BytesIO()
    # Gleiche Reihenfolge, Zeitstempel und Unix-Dateirechte auf allen Plattformen.
    with ZipFile(content, "w") as archive:
        for name in sorted([INDEX, *paket["dateien"]]):
            raw = (ROOT / name).read_bytes()
            if name != INDEX:
                fordere(sha256(raw).hexdigest() == paket["dateien"][name]["sha256"], name)
            else:
                abgleichen(json.loads(raw), paket)
            entry = ZipInfo(name, (2026, 12, 20, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, raw)
    return content.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ziel", type=Path)
    args = parser.parse_args()
    data = export()
    with args.ziel.open("xb") as file:
        file.write(data)
    print(f"{sha256(data).hexdigest()}  {args.ziel.name}")


if __name__ == "__main__":
    main()
