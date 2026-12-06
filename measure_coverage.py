"""Line coverage without third-party tools (stdlib trace + ast).

Usage: python measure_coverage.py [--min 60]

Runs every test in the test_*.py files while tracing executed lines, then
reports the share of statement lines executed per source file. Exits 1 if the
total is below --min. Works where `coverage` cannot be installed.
"""
from __future__ import annotations

import ast
import argparse
import importlib
import inspect
import io
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT)]
import run_tests  # noqa: E402  (installs a pytest stub when pytest is missing)
SOURCES = sorted(list(ROOT.glob("dl3d_*.py")) + list(ROOT.glob("ml_*.py")))
MODULES = ["test_diagrams", "test_examples", "test_ml_pipeline"]


def _statement_lines(path: Path) -> set[int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    lines = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.stmt) and not isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                lines.add(node.lineno)
                continue
            lines.add(node.lineno)
    # module docstrings and `from __future__` are not counted
    return {l for l in lines if l > 0}


def _run_tests() -> None:
    for mod_name in MODULES:
        importlib.import_module(mod_name)
    from pathlib import Path as _P
    for mod_name in MODULES:
        mod = importlib.import_module(mod_name)
        for name, fn in inspect.getmembers(mod, inspect.isfunction):
            if not name.startswith("test_"):
                continue
            params = getattr(fn, "_params", None)
            try:
                if params:
                    for v in params[1]:
                        fn(v)
                elif "tmp_path" in inspect.signature(fn).parameters:
                    fn(_P(tempfile.mkdtemp()))
                else:
                    fn()
            except Exception:
                pass


def measure() -> dict[str, tuple[int, int]]:
    """Record executed lines of our own source files with sys.settrace."""
    watched = {str(p.resolve()) for p in SOURCES}
    executed: dict[str, set[int]] = {}

    def local(frame, event, arg):
        if event == "line":
            executed.setdefault(frame.f_code.co_filename, set()).add(frame.f_lineno)
        return local

    def global_(frame, event, arg):
        if frame.f_code.co_filename in watched:
            return local
        return None

    sys.settrace(global_)
    try:
        with redirect_stdout(io.StringIO()):
            _run_tests()
    finally:
        sys.settrace(None)

    report = {}
    for path in SOURCES:
        stmts = _statement_lines(path)
        got = stmts & executed.get(str(path.resolve()), set())
        report[str(path.relative_to(ROOT))] = (len(got), len(stmts))
    return report


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--min", type=float, default=60.0)
    args = ap.parse_args(argv)
    report = measure()
    total_hit = total = 0
    for name, (hit, n) in report.items():
        pct = 100.0 * hit / n if n else 100.0
        print(f"{pct:6.1f}%  {hit:4}/{n:<4}  {name}")
        total_hit += hit
        total += n
    overall = 100.0 * total_hit / total if total else 0.0
    print(f"\nTOTAL {overall:.1f}% ({total_hit}/{total} statements)")
    return 0 if overall >= args.min else 1


if __name__ == "__main__":
    raise SystemExit(main())
