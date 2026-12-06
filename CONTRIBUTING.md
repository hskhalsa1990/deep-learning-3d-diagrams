# Contributing

1. `pip install -e ".[dev]"`
2. Make your change and add a test in a `test_*.py` file.
3. Run `ruff check .` and `python -m pytest`.
4. Open a pull request. CI must pass before merge.

Diagram changes: add a `build_<name>()` in `dl3d_diagrams.py`, register it in
`DIAGRAMS`, then regenerate with `dl3d-generate <name> --gif`.
