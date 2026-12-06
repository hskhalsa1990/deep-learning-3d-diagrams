"""Run every example whose toolchain is installed and check the output is 0.9405.

Usage: python run_examples.py [--strict]

Languages whose compiler or interpreter is missing are reported as SKIP.
With --strict, missing toolchains count as failures (used in CI images that have them).
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
FLAT = {'bash/forward.sh': 'forward_bash.sh', 'shell/forward.sh': 'forward_shell.sh', 'perl/forward.pl': 'forward_perl.pl', 'prolog/forward.pl': 'forward_prolog.pl', 'matlab/forward.m': 'forward_matlab.m', 'objc/forward.m': 'forward_objc.m'}

EXPECTED = "0.9405"

# name -> (command template, required executable). {src} is the source file path.
RUNNERS = {
    "python/forward_numpy.py": (["python3", "{src}"], "python3"),
    "javascript/forward.js": (["node", "{src}"], "node"),
    "c/forward.c": (["sh", "-c", "gcc -std=c99 {src} -o {out} -lm && {out}"], "gcc"),
    "cpp/forward.cpp": (["sh", "-c", "g++ -std=c++17 {src} -o {out} && {out}"], "g++"),
    "perl/forward.pl": (["perl", "{src}"], "perl"),
    "bash/forward.sh": (["bash", "{src}"], "bash"),
    "shell/forward.sh": (["sh", "{src}"], "sh"),
    "awk/forward.awk": (["awk", "-f", "{src}"], "awk"),
    "bc/forward.bc": (["bc", "-l", "{src}"], "bc"),
    "sql/forward.sql": (["python3", "-c",
        "import sqlite3,math,sys;c=sqlite3.connect(':memory:');c.create_function('exp',1,math.exp);"
        "print(c.execute(open(sys.argv[1]).read()).fetchone()[0])", "{src}"], "python3"),
    "typescript/forward.ts": (["sh", "-c", "tsc --target es2020 --outDir {out}d {src} && node {out}d/forward.js"], "tsc"),
    "assembly/forward.s": (["sh", "-c", "gcc {harness} {src} -o {out} -lm && {out}"], "gcc"),
}


def run_one(rel: str, cmd: list[str], tmp: Path) -> tuple[str, str]:
    src = HERE / FLAT.get(rel, Path(rel).name)
    out = tmp / (Path(rel).stem + "_bin")
    harness = HERE / "harness_forward.c"
    argv = [part.format(src=src, out=out, harness=harness) for part in cmd]
    proc = subprocess.run(argv, capture_output=True, text=True, timeout=120, cwd=tmp)
    if proc.returncode != 0:
        return "FAIL", proc.stderr.strip() or f"exit {proc.returncode}"
    got = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else ""
    if got.startswith("."):          # bc prints ".9405"
        got = "0" + got
    return ("PASS", got) if got == EXPECTED else ("FAIL", f"got {got!r}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--strict", action="store_true", help="treat missing toolchains as failures")
    args = ap.parse_args(argv)

    counts = {"PASS": 0, "FAIL": 0, "SKIP": 0}
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        for rel, (cmd, tool) in RUNNERS.items():
            if shutil.which(tool) is None:
                status, detail = ("FAIL" if args.strict else "SKIP"), f"{tool} not installed"
            else:
                status, detail = run_one(rel, cmd, tmp)
            counts[status] += 1
            print(f"{status:4}  {rel:28} {detail}")
    print(f"\n{counts['PASS']} passed, {counts['FAIL']} failed, {counts['SKIP']} skipped")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
