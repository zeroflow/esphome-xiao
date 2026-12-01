#!/usr/bin/env python3
"""Validate esphome-xiao packages.

Runs `esphome config` over every test config under tests/ and checks the
directives embedded as comments in each file:

    # expect: valid | invalid
    # expect-error: <substring of esphome output>       (invalid, repeatable)
    # assert-present: <substring of validated config>   (valid, repeatable)
    # assert-absent: <substring of validated config>    (valid, repeatable)

tests/remote/*.yaml only run with --remote-ref; "@@REF@@" in them is replaced
by that ref (the repo must already be pushed at that ref).

Also fails if a top-level package under boards/, buses/ or addons/ is not
mentioned in backticks in README.md.
"""

from __future__ import annotations

import argparse
import fnmatch
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE_DIRS = ("boards", "buses", "addons")
DIRECTIVE = re.compile(r"^\s*#\s*(expect|expect-error|assert-present|assert-absent):\s*(.*?)\s*$")


@dataclass
class Directives:
    expect: str
    errors: list[str] = field(default_factory=list)
    present: list[str] = field(default_factory=list)
    absent: list[str] = field(default_factory=list)


def parse_directives(text: str) -> Directives:
    expect = None
    lists: dict[str, list[str]] = {"expect-error": [], "assert-present": [], "assert-absent": []}
    for line in text.splitlines():
        m = DIRECTIVE.match(line)
        if not m:
            continue
        key, value = m.groups()
        if key == "expect":
            expect = value
        else:
            lists[key].append(value)
    if expect not in ("valid", "invalid"):
        raise ValueError(f"missing or bad '# expect:' directive (got {expect!r})")
    return Directives(expect, lists["expect-error"], lists["assert-present"], lists["assert-absent"])


def evaluate(d: Directives, returncode: int, output: str) -> list[str]:
    if d.expect == "valid":
        if returncode != 0:
            return [f"expected valid, esphome exited {returncode}"]
        msgs = [f"assert-present not found: {s!r}" for s in d.present if s not in output]
        msgs += [f"assert-absent found: {s!r}" for s in d.absent if s in output]
        return msgs
    if returncode == 0:
        return ["expected invalid, but config validated"]
    return [f"expect-error not in output: {s!r}" for s in d.errors if s not in output]


def matrix_gaps(readme_text: str, package_paths: list[str]) -> list[str]:
    return [p for p in package_paths if f"`{p}`" not in readme_text]


def _cases(remote_ref: str | None, only: str | None) -> list[Path]:
    dirs = ["valid", "invalid"] + (["remote"] if remote_ref else [])
    cases = [p for d in dirs for p in sorted((ROOT / "tests" / d).glob("*.yaml"))]
    if only:
        cases = [p for p in cases if fnmatch.fnmatch(p.name, only)]
    return cases


def _run_case(path: Path, esphome: str, remote_ref: str | None) -> list[str]:
    text = path.read_text(encoding="utf-8")
    try:
        d = parse_directives(text)
    except ValueError as e:
        return [str(e)]
    target = path
    if remote_ref and "@@REF@@" in text:
        target = path.with_name(f".rendered-{path.name}")
        target.write_text(text.replace("@@REF@@", remote_ref), encoding="utf-8")
    try:
        proc = subprocess.run(
            [esphome, "config", target.name],
            cwd=target.parent,
            capture_output=True,
            text=True,
        )
    finally:
        if target != path:
            target.unlink()
    msgs = evaluate(d, proc.returncode, proc.stdout + proc.stderr)
    if msgs:
        tail = (proc.stdout + proc.stderr).strip().splitlines()[-15:]
        msgs.append("esphome output (tail):\n      " + "\n      ".join(tail))
    return msgs


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--esphome", default="esphome", help="esphome executable")
    ap.add_argument("--remote-ref", help="git ref for tests/remote (must be pushed)")
    ap.add_argument("--only", help="glob on test file names")
    args = ap.parse_args(argv)
    if "/" in args.esphome:  # cases run with cwd = test dir
        args.esphome = str(Path(args.esphome).resolve())

    failed = 0
    for case in _cases(args.remote_ref, args.only):
        msgs = _run_case(case, args.esphome, args.remote_ref)
        rel = case.relative_to(ROOT)
        print(f"{'FAIL' if msgs else 'PASS'} {rel}")
        for m in msgs:
            print(f"    {m}")
        failed += bool(msgs)

    packages = [str(p.relative_to(ROOT)) for d in PACKAGE_DIRS for p in sorted((ROOT / d).glob("*.yaml"))]
    gaps = matrix_gaps((ROOT / "README.md").read_text(encoding="utf-8"), packages)
    for g in gaps:
        print(f"FAIL README.md: package not in support matrix: {g}")
    failed += len(gaps)

    print(f"{'FAILED' if failed else 'OK'}: {failed} failure(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
