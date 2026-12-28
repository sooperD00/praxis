"""Page layout and block counts, on small made-up texts."""

from pathlib import Path

import pytest

from praxis.pages_and_blocks import (
    clean,
    count_blocks,
    draw_page,
    make_pages,
    make_report,
)


def report_for(tmp_path: Path, text: str) -> str:
    path = tmp_path / "text.md"
    path.write_text(text, encoding="utf-8")
    return make_report(path)


def test_text_wraps_and_a_full_tray_starts_a_new_page() -> None:
    assert make_pages("one two three four", width=7, height=2, gap=1) == [
        ["one two", "three"],
        ["four"],
    ]


def test_a_line_of_dashes_starts_a_new_page() -> None:
    assert make_pages("one\n\n---\n\ntwo", width=7, height=4, gap=1) == [
        ["one"],
        ["two"],
    ]


def test_a_page_never_starts_with_a_blank_line() -> None:
    assert make_pages("a\n\nb", width=5, height=1, gap=1) == [["a"], ["b"]]


def test_word_processor_characters_become_typewriter_ones() -> None:
    fancy = "\u201cHe said *so*,\u201d she_wrote _this_ \u2014 ok\u2026"
    assert clean(fancy, "lower") == '"he said so," she_wrote this -- ok...'


def test_blocks_are_reused_so_the_busiest_page_sets_the_count() -> None:
    pages = [["eel"], ["eee"], ["tea"]]
    one_at_a_time = count_blocks(pages, trays=1)
    assert one_at_a_time["e"] == (3, "page 2")
    assert one_at_a_time["t"] == (1, "page 3")
    assert count_blocks(pages, trays=3)["e"] == (6, "pages 1-3")


def test_spaces_need_no_block() -> None:
    assert " " not in count_blocks([["a b"]], trays=1)


def test_the_tray_is_drawn_mirrored() -> None:
    drawing = draw_page(1, ["but"], width=4, height=1)
    assert "| but  |   | _tub |" in drawing


def test_spares_are_added_for_every_character(tmp_path: Path) -> None:
    text = "---\nspares: 2\n---\nabba\n"
    assert "blocks to print  8" in report_for(tmp_path, text)


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("---\nwidth: ten\n---\nhi\n", "must be a whole number"),
        ("---\nwidth: 5\n---\nhi there wonderful\n", "Too long for a line of 5"),
        ("---\nwidth: 5\nhi\n", "never ends"),
        ("---\nwidth: 5\n---\n\n", "no text below the header"),
    ],
)
def test_mistakes_get_a_plain_explanation(
    tmp_path: Path, text: str, message: str
) -> None:
    with pytest.raises(SystemExit, match=message):
        report_for(tmp_path, text)
