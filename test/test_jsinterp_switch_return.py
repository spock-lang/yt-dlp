from __future__ import annotations

from yt_dlp.jsinterp import JSInterpreter


def test_switch_case_return_int_does_not_crash() -> None:
    jsi = JSInterpreter("""
    function f(x) {
        switch (x) {
            case 1: return 42;
            case 2: return 99;
        }
        return 0;
    }
    """)
    assert jsi.call_function("f", 1) == 42
    assert jsi.call_function("f", 2) == 99
    assert jsi.call_function("f", 3) == 0


def test_switch_case_return_two_char_string_does_not_truncate() -> None:
    """Returning a 2-element iterable like "ok" from a switch case unpacks into
    ("o", "k") when interpret_statement returns ret instead of (ret, True),
    silently corrupting the return value from "ok" to "o"."""
    jsi = JSInterpreter("""
    function f(x) {
        switch (x) {
            case 1: return "ok";
            default: return "no";
        }
    }
    """)
    assert jsi.call_function("f", 1) == "ok"
    assert jsi.call_function("f", 2) == "no"


def test_switch_case_return_list_does_not_corrupt() -> None:
    jsi = JSInterpreter("""
    function f(x) {
        switch (x) {
            case 1: return [10, 20];
        }
        return [];
    }
    """)
    assert jsi.call_function("f", 1) == [10, 20]
