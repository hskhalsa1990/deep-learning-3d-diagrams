import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _load_emulator():
    spec = importlib.util.spec_from_file_location(
        "sol_emulate", ROOT / "emulate.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_solidity_fixed_point_matches_expected_output():
    emu = _load_emulator()
    assert emu.run() == 940475              # 0.940475 at scale 1e6
    assert round(emu.run() / emu.S, 4) == 0.9405


def test_solidity_sigmoid_is_symmetric_around_half():
    emu = _load_emulator()
    assert emu.sigmoid(0) == 500000
    assert abs(emu.sigmoid(2 * emu.S) + emu.sigmoid(-2 * emu.S) - emu.S) <= 2
