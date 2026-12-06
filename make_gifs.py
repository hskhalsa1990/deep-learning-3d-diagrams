"""Write rotating GIFs for every diagram: python make_gifs.py [names...]"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from dl3d_diagrams import DIAGRAMS, build  # noqa: E402
from dl3d_animate import animate  # noqa: E402


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*")
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args(argv)
    for name in args.names or list(DIAGRAMS):
        print("wrote", animate(build(name), args.out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
