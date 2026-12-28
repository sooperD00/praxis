# Interface spec

The sizes and file formats that parts of praxis have to agree on.

**What belongs in this file.** Numbers, names and formats. Anything that changes when a part or a script changes.

**What belongs in [`design.md`](design.md).** Why. If you are about to write the word *because*, it goes in the other file.

Every number has a status, so nobody mistakes a guess for a fact:

| Status | Means |
|---|---|
| **measured** | Someone put calipers on the real thing |
| **designed** | A script or print file uses it; nobody has measured the result |
| **estimate** | Calculated from assumptions |
| **open** | Not decided |

Nothing is **measured** yet.

## Conventions

| Topic | Rule |
|---|---|
| Length | Millimetres. Page sizes are also given in inches |
| Tray view | From above, letters facing up |
| Lines | Line 1 is the top line of the page, and the top line of the tray |
| Letters in a line | Reversed. The first letter of a line goes in the last hole |
| Letter faces | Mirrored too, so a "b" on a block looks like a "d" |
| Space | An empty hole. No block |

## Letter block

| Part | Value | Status |
|---|---|---|
| Grid cell on the page | 5 wide × 9 tall | designed |
| Block body | 4.8 × 8.8 | designed |
| Letter | About 24 pt, Courier Prime, same width for every character | designed |
| Smaller letter, later | 3.8 × 6.8 cell, about 18 pt | estimate |
| Height, peg tip to letter face | See the block script | open |
| Material | PLA, 0.4 mm nozzle | designed |

## Peg

A plus sign when seen from below. Its crossbar sits off center, so the block goes in only one way.

| Part | Value | Status |
|---|---|---|
| Across × tall | 3.4 × 6.8 | designed |
| Arm thickness | 1.2 | designed |
| Length | Plate thickness + 1 | designed |
| Slope on the peg's tip | 0.3 to 0.4 | designed |

> These come from the design brief for the test chip. When `type_blocks.py` joins the repo, check them against its constants. The script wins.

## Test chip

Ten "e" blocks, and a 4 mm plate with five through-holes.

| Hole | Gap on each side | Face can lean (estimate) | Tops level? | Survives a shake? | Survives sticky ink? |
|---|---|---|---|---|---|
| 1 | 0.05 | | | | |
| 2 | 0.10 | 0.5 | | | |
| 3 | 0.15 | | | | |
| 4 | 0.20 | | | | |
| 5 | 0.25 | 1.3 | | | |

If neighboring holes pass, pick the middle one.

## Page tray

| Part | Value | Status |
|---|---|---|
| Hole | Same shape as the peg, with the gap the test chip picks | open |
| Rim | 10 on every side | estimate |
| First book, set by hand | 12 letters × 6 lines (the layout script's default) | designed |
| Largest page | 30 letters × 22 lines, 6 × 8 in of type | estimate |

The first book's tray has two sizes on record. The script's default is 6 lines. An earlier plan, eight small pages folded from one letter-size sheet, used 10. **Open.**

**How far off nic can be.** At 5 mm spacing, the plate between two peg holes is about 1.3 mm wide. If half of it slopes into each hole, a hole can catch a peg that is about 0.65 mm off. The slope on the peg's own tip adds about 0.35 mm, so the total is about 1 mm. (Estimate. It assumes hole 3 and a block that isn't twisted.)

Everything that can put a block in the wrong spot has to fit inside that 1 mm: play in the storage pocket, plus error in the frame.

## Storage pocket

| Part | Value | Status |
|---|---|---|
| Holds | The block's body, not its peg | designed |
| Spacing | 7 × 11 | estimate |
| Opening | Looser than the page tray, tight enough to stay inside the 1 mm above | open |

The size estimate leaves 2 mm of wall around a 5 × 9 opening. A looser pocket at the same spacing means a thinner wall, not a bigger machine.

## nic's deck

For the largest page. `src/praxis/sizing.py` calculates these.

| Part | 24 pt | 18 pt | Status |
|---|---|---|---|
| Letters on the page | 541 | 951 | estimate |
| Blocks to print, with spares | 905 | 1,410 | estimate |
| Deck | 345 × 335 | 345 × 340 | estimate |
| Moves in a night, one page away and one page set | 1,082 | 1,902 | estimate |
| Time per move in a 10-hour night | 33 s | 19 s | estimate |

The whole machine is about 24 × 24 × 16 in. That is a looser estimate than the deck.

## Control board

Leading choice: [Jackpot3](https://docs.v1e.com/electronics/jackpot3/), running FluidNC. Not bought. **Open.**

| nic needs | The board has |
|---|---|
| 3 or 4 motors | 6 motor drivers |
| Pump on/off, air valve on/off | 4 switched outputs, 5 V or 24 V, 1 A each |
| Switches to find zero | 7 inputs |

## Text file

What `src/praxis/pages_and_blocks.py` reads: a header between two lines of `---`, then the text. A line that is only `---` starts a new page.

| Setting | Default | Means |
|---|---|---|
| `title` | none | Printed on the title page |
| `author` | none | Printed on the title page |
| `title_page` | `no` | `yes` or `no` |
| `width` | `12` | Letters per line |
| `height` | `6` | Lines per tray |
| `trays` | `1` | Pages set at the same time |
| `spares` | `0` | Extra blocks of every character |
| `gap` | `1` | Blank lines between paragraphs |
| `case` | `lower` | `lower`, `upper` or `keep` |

It writes `<name>-pages.txt` next to the text.

## Move list

What the layout software will hand to nic. Not built. **Open.** A starting point:

| Field | Example | Means |
|---|---|---|
| `step` | `17` | Order, starting at 1 |
| `block` | `e` | The character on the block |
| `from` | `store:4,12` | Column 4, row 12 of storage |
| `to` | `page:9,3` | Column 9, row 3 of the page tray |

Putting letters away uses the same format with `from` and `to` swapped.
