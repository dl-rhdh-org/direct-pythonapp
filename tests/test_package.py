"""Smoke tests for direct-pythonapp."""

import importlib


def test_package_version() -> None:
    pkg = importlib.import_module("direct_pythonapp")
    assert pkg.__version__ == "0.1.0"


def test_main_runs(capsys) -> None:
    from direct_pythonapp.main import main

    main()
    out = capsys.readouterr().out
    assert "direct-pythonapp" in out
