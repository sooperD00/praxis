"""Turn a text file into small letterpress pages, and count the blocks to 3D-print.

    uv run python -m praxis.pages_and_blocks books/my-book/text.md

The settings live in a header at the top of the text file, between two lines of ---
Below the header, a line that is only --- starts a new page.

The report prints to the screen and is saved next to the text file (text-pages.txt).
"""

import io
import re
import sys
import textwrap
from collections import Counter
from pathlib import Path

Page = list[str]  # one string per line of type

SETTINGS = {
    # name: default          what it means
    "title": "",  # printed on the title page
    "author": "",  # printed on the title page
    "title_page": "no",  # yes or no
    "width": "12",  # letters per line
    "height": "6",  # lines per tray
    "trays": "1",  # pages you set at the same time
    "spares": "0",  # extra blocks of every character
    "gap": "1",  # blank lines between paragraphs
    "case": "lower",  # lower, upper or keep
}

# Typewriter versions of the characters that word processors like to swap in.
PLAIN = {
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u2013": "-",
    "\u2014": "--",
    "\u2026": "...",
    "\u00a0": " ",
}


# ---------- read the file ----------


def read_file(path: Path) -> tuple[dict[str, str], str, list[str]]:
    """Return (settings, body text, notes about the header)."""
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    settings, notes = dict(SETTINGS), list[str]()

    if not lines or lines[0].strip() != "---":
        notes.append("No header found, so I used the default settings.")
        return settings, "\n".join(lines), notes

    end = next((i for i, line in enumerate(lines[1:], 1) if line.strip() == "---"), 0)
    if not end:
        sys.exit(
            "The header starts with --- but never ends. Add a second --- line below it."
        )

    for line in lines[1:end]:
        name, colon, value = line.partition(":")
        name = name.strip().lower()
        if not colon or name.startswith("#"):
            continue
        value = re.sub(r"(^|\s+)#\s.*$", "", value).strip().strip("\"'")
        if name in SETTINGS:
            settings[name] = value or SETTINGS[name]
        else:
            notes.append(
                f"Header line '{name}' isn't a setting I know, so I skipped it."
            )
    return settings, "\n".join(lines[end + 1 :]), notes


def whole_number(settings: dict[str, str], name: str, smallest: int) -> int:
    try:
        number = int(settings[name])
    except ValueError:
        number = smallest - 1
    if number < smallest:
        sys.exit(
            f"'{name}' in the header must be a whole number, {smallest} or more. "
            f"It says '{settings[name]}'."
        )
    return number


def one_of(settings: dict[str, str], name: str, choices: tuple[str, ...]) -> str:
    value = settings[name].lower()
    if value not in choices:
        sys.exit(
            f"'{name}' in the header must be {' or '.join(choices)}. It says '{value}'."
        )
    return value


def clean(text: str, case: str) -> str:
    """Drop the markdown marks and use only characters a typewriter would have."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # [words](link) -> words
    text = re.sub(r"^#{1,6}\s+", "", text, flags=re.MULTILINE)  # headings
    text = re.sub(r"[*`]|(?<!\w)_+|_+(?!\w)", "", text)  # *bold*, _italic_, `code`
    for fancy, plain in PLAIN.items():
        text = text.replace(fancy, plain)
    return {"lower": text.lower(), "upper": text.upper(), "keep": text}[case]


# ---------- lay out the pages ----------


def wrap(text: str, width: int) -> Page:
    lines = textwrap.wrap(text, width, break_long_words=False)
    too_long = [line for line in lines if len(line) > width]
    if too_long:
        words = ", ".join(f"{word} ({len(word)})" for word in too_long)
        sys.exit(
            f"Too long for a line of {width}: {words}\n"
            "Make 'width' bigger in the header, or put a hyphen in the word."
        )
    return lines


def make_pages(body: str, width: int, height: int, gap: int) -> list[Page]:
    """Return a list of pages. Each page is a list of lines."""
    pages: list[Page] = []
    for section in re.split(r"^[ \t]*---[ \t]*$", body, flags=re.MULTILINE):
        lines: Page = []
        for paragraph in re.split(r"\n\s*\n", section.strip()):
            if lines:
                lines += [""] * gap
            lines += wrap(paragraph, width)
        while lines:
            if not lines[0]:  # never start a page with a blank line
                lines.pop(0)
                continue
            pages.append(lines[:height])
            lines = lines[height:]
    return pages


def make_title_page(title: str, author: str, width: int, height: int) -> Page:
    lines = wrap(title, width)
    if author:
        lines += ["", *wrap(author, width)]
    if len(lines) > height:
        sys.exit(f"The title page needs {len(lines)} lines and the tray has {height}.")
    top = (height - len(lines)) // 2
    return [""] * top + [line.center(width).rstrip() for line in lines]


# ---------- count the blocks ----------


def count_blocks(pages: list[Page], trays: int) -> dict[str, tuple[int, str]]:
    """Return {character: (how many blocks, which pages needed that many)}.

    Blocks go back in storage after each printing, so the most of any character
    we ever need is the most used in one printing.
    """
    most: dict[str, tuple[int, str]] = {}
    for start in range(0, len(pages), trays):
        batch = pages[start : start + trays]
        last = start + len(batch)
        where = f"page {last}" if len(batch) == 1 else f"pages {start + 1}-{last}"
        for char, n in Counter("".join(map("".join, batch))).items():
            if char != " " and n > most.get(char, (0, ""))[0]:
                most[char] = (n, where)
    return most


# ---------- write the report ----------


def draw_page(number: int, page: Page, width: int, height: int) -> str:
    """The page as it reads, beside the tray as you set it (mirrored)."""
    edge = "+" + "-" * (width + 2) + "+"
    rows = [f"page {number}".ljust(width + 7) + "set the tray", f"{edge}   {edge}"]
    for text in page + [""] * (height - len(page)):
        line = text.ljust(width)
        rows.append(f"| {line} |   | {line[::-1].replace(' ', '_')} |")
    return "\n".join([*rows, f"{edge}   {edge}"])


def make_report(path: Path) -> str:
    settings, body, notes = read_file(path)
    width = whole_number(settings, "width", 1)
    height = whole_number(settings, "height", 1)
    trays = whole_number(settings, "trays", 1)
    spares = whole_number(settings, "spares", 0)
    gap = whole_number(settings, "gap", 0)
    case = one_of(settings, "case", ("lower", "upper", "keep"))
    title_page = one_of(settings, "title_page", ("yes", "no"))

    pages = make_pages(clean(body, case), width, height, gap)
    if title_page == "yes" and settings["title"]:
        title, author = clean(settings["title"], case), clean(settings["author"], case)
        pages.insert(0, make_title_page(title, author, width, height))
    if not pages:
        sys.exit("There's no text below the header yet.")

    blocks = count_blocks(pages, trays)
    in_order = sorted(blocks, key=lambda char: (not char.isalpha(), char))
    to_print = sum(n + spares for n, _ in blocks.values())
    to_place = sum(len(line.replace(" ", "")) for page in pages for line in page)

    report = [
        settings["title"] or path.name,
        "",
        f"pages            {len(pages)}",
        f"tray             {width} wide x {height} tall",
        f"trays at a time  {trays}",
        f"blocks to print  {to_print}",
        f"kinds of block   {len(blocks)}",
        f"blocks to place  {to_place}  (the whole book, start to finish)",
        "",
        *notes,
        *([""] if notes else []),
        "block  print  set by",
        "-----  -----  ------",
        *(f"  {c}    {blocks[c][0] + spares:>4}   {blocks[c][1]}" for c in in_order),
        "",
        "Left: how the page reads.  Right: the tray, face up, mirrored.  "
        "_ is an empty hole.",
        "",
        "\n\n".join(draw_page(n, p, width, height) for n, p in enumerate(pages, 1)),
    ]
    return "\n".join(report) + "\n"


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(
            "Tell me which text file to use:  "
            "uv run python -m praxis.pages_and_blocks books/my-book/text.md"
        )
    path = Path(sys.argv[1])
    if not path.is_file():
        sys.exit(f"I can't find {path}")

    report = make_report(path)
    saved = path.with_name(path.stem + "-pages.txt")
    saved.write_text(report, encoding="utf-8")
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(errors="replace")
    print(report)
    print(f"Saved to {saved}")


if __name__ == "__main__":
    main()
