"""Command-line interface: dl3d-generate [names...] [--gif] [--out DIR]."""
from __future__ import annotations

import argparse
import logging
from pathlib import Path

from dl3d_diagrams import DIAGRAMS, build
from dl3d_render import render

log = logging.getLogger("dl3d")
DEFAULT_OUT = Path(".")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="dl3d-generate", description=__doc__)
    parser.add_argument("names", nargs="*", help=f"any of {sorted(DIAGRAMS)} (default: all)")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="output directory")
    parser.add_argument("--gif", action="store_true", help="also write rotating GIFs")
    parser.add_argument("--json", type=Path, metavar="FILE",
                        help="also export all scenes to a JSON file (for web viewers)")
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args(argv)

    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO,
                        format="%(levelname)s %(message)s")
    names = args.names or list(DIAGRAMS)
    unknown = sorted(set(names) - set(DIAGRAMS))
    if unknown:
        log.error("unknown diagram(s): %s", ", ".join(unknown))
        return 2

    if args.json:
        from dl3d_export import export_all

        log.info("wrote %s", export_all(args.json))

    for name in names:
        scene = build(name)
        png = render(scene, args.out)
        log.info("wrote %s", png)
        if args.gif:
            from dl3d_animate import animate

            log.info("wrote %s", animate(scene, args.out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
