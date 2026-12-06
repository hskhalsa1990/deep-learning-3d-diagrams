"""Run the test suite without pytest: python run_tests.py

Calls every test_* function in the test_*.py files directly.
Parametrised tests run once per parameter. Use pytest when it is available.
"""
from __future__ import annotations

import importlib
import inspect
import sys
import tempfile
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT)]


def _install_pytest_stub() -> None:
    """Provide just enough of pytest (mark.parametrize, raises) when it is missing."""
    try:
        import pytest  # noqa: F401
        return
    except ImportError:
        pass
    import types

    stub = types.ModuleType("pytest")

    class _Mark:
        @staticmethod
        def parametrize(name, values):
            def deco(fn):
                fn._params = (name, values)
                return fn
            return deco

    class _Raises:
        def __init__(self, exc):
            self.exc = exc

        def __enter__(self):
            return self

        def __exit__(self, et, ev, tb):
            if et is None:
                raise AssertionError(f"expected {self.exc.__name__}")
            return issubclass(et, self.exc)

    stub.mark = _Mark()
    stub.raises = _Raises
    stub.fixture = lambda *a, **k: (lambda fn: fn)
    sys.modules["pytest"] = stub


_install_pytest_stub()

MODULES = ["test_diagrams", "test_examples", "test_ml_pipeline"]


def main() -> int:
    failed = passed = 0
    for mod_name in MODULES:
        mod = importlib.import_module(mod_name)
        for name, fn in inspect.getmembers(mod, inspect.isfunction):
            if not name.startswith("test_"):
                continue
            try:
                params = getattr(fn, "_params", None)
                if params:
                    for val in params[1]:
                        fn(val)
                        passed += 1
                elif "tmp_path" in inspect.signature(fn).parameters:
                    fn(Path(tempfile.mkdtemp()))
                    passed += 1
                else:
                    fn()
                    passed += 1
            except Exception:
                failed += 1
                print(f"FAIL {mod_name}::{name}")
                traceback.print_exc()
    print(f"\n{passed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
