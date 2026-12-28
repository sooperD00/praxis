"""The numbers the README quotes, checked against the script."""

import pytest

from praxis.sizing import CELLS, INCH, PAGE, character_shares, plan, stock_for


def test_character_shares_add_up_to_one() -> None:
    assert sum(character_shares().values()) == pytest.approx(1)


def test_stock_covers_the_page_and_keeps_two_of_everything() -> None:
    stock = stock_for(541)
    assert sum(stock.values()) > 541
    assert min(stock.values()) == 2


@pytest.mark.parametrize(
    ("size", "grid", "letters", "stock"),
    [
        ("24 pt", (30, 22), 540, 900),
        ("18 pt", (40, 29), 950, 1400),
    ],
)
def test_largest_page(
    size: str, grid: tuple[int, int], letters: int, stock: int
) -> None:
    p = plan(*PAGE, *CELLS[size])
    assert (p.columns, p.lines) == grid
    assert p.letters == pytest.approx(letters, abs=10)
    assert p.stock == pytest.approx(stock, abs=50)


def test_letter_size_barely_changes_the_deck() -> None:
    decks = [plan(*PAGE, *cell).deck_mm for cell in CELLS.values()]
    for deck in decks:
        assert max(deck) / INCH == pytest.approx(14, abs=0.5)
