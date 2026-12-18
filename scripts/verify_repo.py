#!/usr/bin/env python3
"""One-command verification for the canonical CP algorithm layer.

The historical coursework archive is intentionally preserved. This harness is
strict about `algorithms/`, `tests/`, `scripts/`, and documentation consistency,
while reporting legacy draft health separately instead of hiding it.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANONICAL_DIRS = ("algorithms", "tests", "scripts")


def python_files_under(relative: str) -> list[Path]:
    return sorted((ROOT / relative).rglob("*.py"))


def compiles(path: Path) -> tuple[bool, str]:
    try:
        compile(path.read_text(encoding="utf-8"), str(path), "exec")
        return True, ""
    except Exception as exc:  # SyntaxError/UnicodeError/indentation inheritance
        return False, f"{type(exc).__name__}: {exc}"


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def main() -> int:
    failures: list[str] = []

    canonical_files = [path for group in CANONICAL_DIRS for path in python_files_under(group)]
    compile_errors = []
    for path in canonical_files:
        ok, error = compiles(path)
        if not ok:
            compile_errors.append((path, error))
    print(f"[1/5] canonical compile: {len(canonical_files) - len(compile_errors)}/{len(canonical_files)} files clean")
    for path, error in compile_errors:
        failures.append(f"canonical compile failed for {rel(path)}: {error}")

    sys.path.insert(0, str(ROOT))
    import algorithms  # noqa: PLC0415 - intentional local package import

    input_hits = []
    for path in python_files_under("algorithms"):
        source = path.read_text(encoding="utf-8")
        if re.search(r"\binput\s*\(", source):
            input_hits.append(path)
    print(f"[2/5] canonical input purity: {len(input_hits)} input() call sites")
    for path in input_hits:
        failures.append(f"canonical implementation contains input(): {rel(path)}")

    test_run = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    output = test_run.stdout
    ran_match = re.search(r"Ran (\d+) tests", output)
    ran = int(ran_match.group(1)) if ran_match else 0
    passed = test_run.returncode == 0 and "\nOK\n" in output
    print(f"[3/5] oracle-backed tests: {ran}/{ran} passed" if passed else f"[3/5] oracle-backed tests: FAILED after {ran} tests")
    if not passed:
        failures.append("canonical unittest suite failed")
        print("\n".join(output.splitlines()[-35:]))

    index_path = ROOT / "docs" / "ALGORITHM_INDEX.md"
    if not index_path.exists():
        failures.append("docs/ALGORITHM_INDEX.md is missing")
        indexed = []
    else:
        index_text = index_path.read_text(encoding="utf-8")
        indexed = [name for name in algorithms.__all__ if name in index_text]
    print(f"[4/5] algorithm index coverage: {len(indexed)}/{len(algorithms.__all__)} exports documented")
    missing = sorted(set(algorithms.__all__) - set(indexed))
    if missing:
        failures.append("exports missing from algorithm index: " + ", ".join(missing))

    canonical_set = {path.resolve() for path in canonical_files}
    all_python = sorted(
        path for path in ROOT.rglob("*.py") if ".git" not in path.parts and "__pycache__" not in path.parts
    )
    legacy_files = [path for path in all_python if path.resolve() not in canonical_set]
    legacy_bad = []
    legacy_input_count = 0
    for path in legacy_files:
        ok, error = compiles(path)
        if not ok:
            legacy_bad.append((path, error.splitlines()[0] if error else "compile error"))
        try:
            if re.search(r"\binput\s*\(", path.read_text(encoding="utf-8")):
                legacy_input_count += 1
        except UnicodeDecodeError:
            pass

    print(
        f"[5/5] legacy archive boundary: {len(legacy_files)} files; "
        f"{len(legacy_files) - len(legacy_bad)}/{len(legacy_files)} compile; "
        f"{len(legacy_bad)} incomplete drafts; {legacy_input_count} contain input()"
    )
    if legacy_bad:
        print("      incomplete historical drafts (reported, not hidden):")
        for path, error in legacy_bad[:12]:
            print(f"      - {rel(path)}: {error}")
        if len(legacy_bad) > 12:
            print(f"      ... {len(legacy_bad) - 12} more")

    if failures:
        print("\nRESULT: FAIL")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("\nRESULT: PASS — canonical layer verified; legacy archive boundary explicit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
