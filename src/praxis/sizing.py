"""How big nic has to be to set one page.

Run it with: uv run python -m praxis.sizing

Lengths are millimetres. The results are estimates: the stock comes from English
letter frequencies, not from a real text.
"""

import math
from dataclasses import dataclass

INCH = 25.4

FILLED = 0.82  # share of the page grid holding a letter; the rest is spaces
SPARES = 2.33  # standard deviations of extra stock, about 99% of pages per letter
MIN_STOCK = 2  # never fewer than two of any character
WALL = 2.0  # wall between two storage pockets
RIM = 10.0  # rim around the page tray
GAP = 10.0  # space between the page tray and the storage
STEP = 5  # deck sizes to try

# Letters per 100 letters of English.
LETTERS = {
    "a": 8.2, "b": 1.5, "c": 2.8, "d": 4.3, "e": 12.7, "f": 2.2, "g": 2.0,
    "h": 6.1, "i": 7.0, "j": 0.15, "k": 0.8, "l": 4.0, "m": 2.4, "n": 6.7,
    "o": 7.5, "p": 1.9, "q": 0.1, "r": 6.0, "s": 6.3, "t": 9.1, "u": 2.8,
    "v": 1.0, "w": 2.4, "x": 0.15, "y": 2.0, "z": 0.07,
}  # fmt: skip

# Weights per printed character. Lowercase gets 0.93 and capitals 0.03.
PUNCTUATION = {
    ".": 0.011, ",": 0.012, "'": 0.005, '"': 0.006, "-": 0.002,
    "?": 0.001, "!": 0.001, ";": 0.001, ":": 0.001,
}  # fmt: skip
DIGIT = 0.0003


@dataclass(frozen=True)
class Plan:
    """One page size at one letter size, and the machine it needs."""

    columns: int
    lines: int
    letters: int
    stock: int
    storage_cm2: float
    deck_mm: tuple[int, int]


def character_shares() -> dict[str, float]:
    """Each character's share of the printed characters. The shares add up to 1."""
    total = sum(LETTERS.values())
    weights = {c: n / total * 0.93 for c, n in LETTERS.items()}
    weights |= {c.upper(): n / total * 0.03 for c, n in LETTERS.items()}
    weights |= PUNCTUATION
    weights |= {d: DIGIT for d in "0123456789"}
    scale = sum(weights.values())
    return {c: w / scale for c, w in weights.items()}


def stock_for(letters: int) -> dict[str, int]:
    """Blocks to print of each character so that almost any page can be set."""
    stock = {}
    for character, share in character_shares().items():
        expected = letters * share
        needed = math.ceil(expected + SPARES * math.sqrt(expected))
        stock[character] = max(MIN_STOCK, needed)
    return stock


def pockets(deck_w: int, deck_h: int, tray_w: float, tray_h: float,
            pocket_w: float, pocket_h: float) -> int:  # fmt: skip
    """Storage pockets that fit in an L around a tray in the deck's corner."""
    beside_w = deck_w - tray_w - GAP
    below_h = deck_h - tray_h - GAP
    beside = int(beside_w // pocket_w) * int(deck_h // pocket_h) if beside_w > 0 else 0
    below = int(tray_w // pocket_w) * int(below_h // pocket_h) if below_h > 0 else 0
    return beside + below


def plan(page_w: float, page_h: float, cell_w: float, cell_h: float) -> Plan:
    """Size the storage and the squarest deck for a page of `cell`-sized letters."""
    columns, lines = int(page_w // cell_w), int(page_h // cell_h)
    letters = round(columns * lines * FILLED)
    stock = sum(stock_for(letters).values())
    pocket_w, pocket_h = cell_w + WALL, cell_h + WALL
    tray_w, tray_h = page_w + 2 * RIM, page_h + 2 * RIM

    sizes = range(150, 1000, STEP)
    fits = [
        (w, h)
        for w in sizes
        for h in sizes
        if w >= tray_w
        and h >= tray_h
        and pockets(w, h, tray_w, tray_h, pocket_w, pocket_h) >= stock
    ]
    deck = min(fits, key=lambda size: (max(size), size[0] * size[1]))
    return Plan(columns, lines, letters, stock, stock * pocket_w * pocket_h / 100, deck)


# The largest page nic is designed for: 6 inches across, 8 inches down.
PAGE = (6 * INCH, 8 * INCH)
CELLS = {"24 pt": (5.0, 9.0), "18 pt": (3.8, 6.8)}


def main() -> None:
    for name, cell in CELLS.items():
        p = plan(*PAGE, *cell)
        w, h = (side / INCH for side in p.deck_mm)
        print(f"{name}: {p.columns} letters x {p.lines} lines")
        print(f"  letters on the page  {p.letters}")
        print(f"  blocks with spares   {p.stock}")
        print(f"  storage              {p.storage_cm2:.0f} cm2")
        print(f"  deck                 {w:.1f} x {h:.1f} in")


if __name__ == "__main__":
    main()
