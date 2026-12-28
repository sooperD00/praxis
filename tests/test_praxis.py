"""Placeholder so `make check` has a test to run; replace it with real tests."""

import pytest

from praxis import main


def test_main_prints_greeting(capsys: pytest.CaptureFixture[str]) -> None:
    main()
    assert capsys.readouterr().out == "Hello from praxis!\n"
