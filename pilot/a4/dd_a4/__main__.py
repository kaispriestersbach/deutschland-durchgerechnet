"""A4 prüft den öffentlichen Musterlauf. Keine geschützten Daten einlesen."""

import argparse
from pathlib import Path

from .kern import exportieren, laden, rechnen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lauf", type=Path)
    parser.add_argument("--ausgabe", type=Path, help="Neue JSON-Datei mit vollständigem Nachweis")
    args = parser.parse_args()
    try:
        text = exportieren(rechnen(laden(args.lauf)))
        if args.ausgabe:
            with args.ausgabe.open("xb") as ziel:
                ziel.write(text.encode("utf-8"))
        else:
            print(text, end="")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
