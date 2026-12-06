"""Fail if any registered diagram is missing its PNG or GIF. Usage: python check_artifacts.py"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from dl3d_diagrams import DIAGRAMS  # noqa: E402


def main() -> int:
    missing = [
        f"{name}: {path}"
        for name in DIAGRAMS
        for path in (ROOT / f"diagram_{name}.png", ROOT / f"diagram_{name}.gif")
        if not path.exists() or path.stat().st_size == 0
    ]
    for item in missing:
        print("MISSING", item)
    print(f"{len(DIAGRAMS)} diagrams checked, {len(missing)} missing")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
