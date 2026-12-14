from __future__ import annotations

import pytest

from yt_dlp.jsinterp import JSInterpreter


@pytest.mark.parametrize(
    ("expr", "expected"),
    [
        ("(-1) >>> 1", 2147483647),
        ("(-1) >>> 0", 4294967295),
        ("(-16) >>> 2", 1073741820),
        ("16 >>> 2", 4),
        ("(-1) >>> 32", 4294967295),
        ("10 > (-1) >>> 24", False),
        ("256 > (-1) >>> 24", True),
        ("+'42'", 42),
        ("+'3.5'", 3.5),
        ("+'0'", 0),
        ("+''", 0),
    ],
)
def test_jsinterp_unsigned_right_shift_and_unary_plus(expr: str, expected: int | float | bool) -> None:
    jsi = JSInterpreter(f"function f() {{ return {expr}; }}")
    assert jsi.call_function("f") == expected
