"""Refuse to run at all without a compiler to run against.

Every test here compiles something. With no checkout the suite has nothing to
verify, and skipping would report success having compiled nothing -- the one
outcome worse than a red run, since the whole point is that the site never
shows code that does not compile.

Erroring in pytest_configure gives one clear message instead of a wall of
failures from tests that cannot do their job. See tests/README.md for how to
provide a checkout.
"""
from __future__ import annotations

import pytest

from docsnippets import REPO_ROOT, _invoke, resolve_compiler_dir


def pytest_configure(config):
    if resolve_compiler_dir() is None:
        raise pytest.UsageError(
            "no TurboPython checkout found -- init the vendor/tpy submodule "
            "(`git submodule update --init vendor/tpy`), or point $TPY_DIR at "
            "a checkout. See tests/README.md."
        )


def pytest_report_header(config) -> list[str]:
    # A green run under another compiler says nothing about the pinned one, so
    # the output has to say which it was.
    compiler = resolve_compiler_dir()
    version = _invoke(compiler, "tpy", ["--version"]).stdout.strip()
    if compiler != REPO_ROOT / "vendor" / "tpy":
        return [f"compiler: {version} from {compiler}, NOT the pinned one"]
    return [
        f"compiler: {version}, the one pinned as vendor/tpy",
        "to test another: make test TPY=/path/to/tpy-lang",
    ]
