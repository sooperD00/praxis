# praxis

A garage press for small-run books, and nic, the robot that will set the type overnight.

> Status: early. The first test blocks are 3D-printed. The first book will be set by hand. nic exists on paper.

## Why

I want to print a book with my own hands, in my garage, a few dozen copies at a time.

The dream behind it is a writers' co-op. Members share the cost of the machine, take turns at the press, and get a place to write and hang out. Writing needs breaks, and rolling ink is a good one.

Aristotle had two words for this. *Poiesis* is making, where the point is the thing you end up with. *Praxis* is doing, where the point is the doing. The book is poiesis. The afternoon at the press is praxis. (Scholars still argue about how strictly he meant it.)

## How it works

1. **Software lays out the page.** It wraps the text onto a grid, mirrors it, and counts the letters each page needs.
2. **The letters are 3D-printed blocks.** Each one stands on an off-center + peg, so it fits its hole only one way.
3. **nic works the night shift.** It puts yesterday's letters back in storage, then sets tomorrow's page.
4. **A person prints in the morning.** Press the letters level, clamp the tray, roll the ink, pull the copies, hang them to dry.

Every letter is the same width, like a typewriter's. That makes the page a plain grid, which keeps the software short and the robot simple. It also looks good.

## Where things stand

| Part | State |
|---|---|
| Letter blocks | A test chip is printed: ten "e" blocks and a strip of five holes, each a little looser than the last |
| Page layout | A first script turns a text file into pages and block counts |
| First book | A small one, set by hand on a small tray |
| Press | Not designed yet |
| nic | Sized on paper; no parts bought |
| Supplies | One can of very black ink |

Two questions decide what happens next, and both can be answered by hand:

- Can a suction tip hold a raised letter?
- Do the plastic letters print evenly?

## nic

Printers call the notch that shows which way up a letter goes the *nick*.

nic is a pick-and-place machine: a small frame that moves a suction tip over a flat deck, lifts one block at a time, and sets it down where the software says. Circuit-board factories use fast ones with cameras. nic has all night, so it can be slow and nearly blind.

- **The page tray sits in a corner**, so a finished page slides out in the morning.
- **Letter storage wraps around the tray in an L.** The pockets are loose, so a block is easy to put back, and it never loses track of which way is up.
- **The holes in the page tray are snug.** nic drops each block in place, and a person presses the whole page level. (Suction is too weak to pull a snug block back out, so the plan is to push the page up from below before nic puts it away.)

The biggest page nic is designed for is 8 × 6 inches of type:

| | 24 pt | 18 pt |
|---|---|---|
| Letters across × lines | 30 × 22 | 40 × 29 |
| Letters on the page | ~540 | ~950 |
| Blocks to print, with spares | ~900 | ~1,400 |
| Deck, storage and tray together | ~14 × 14 in | ~14 × 14 in |

Smaller letters need more blocks, but each block takes less room, so the machine stays the same size. (These are estimates from English letter frequencies. Run `uv run python -m praxis.sizing` to see them, and read [the script](src/praxis/sizing.py) for the assumptions.)

## Repo structure

`[x]` is here, `[ ]` is planned.

```text
praxis/
├── [x] README.md
├── [x] devlog.md
├── type/                         # the letters
│   ├── [ ] type_blocks.py        # makes a printable block for any letter
│   ├── [ ] fonts/                # Courier Prime and its license
│   └── [ ] test-chip/            # the "e" blocks and the fit strip
├── press/                        # trays, clamp, roller press
├── nic/                          # frame, wiring, parts list, board config
├── books/                        # texts to print, one folder per book
├── src/praxis/                   # the software
│   ├── [ ] pages_and_blocks.py   # text in, pages and block counts out
│   ├── [x] sizing.py             # how big nic has to be
│   └── [ ] moves.py              # nic's list of moves for the night
├── tests/
└── docs/
    ├── [ ] interface-spec.md     # sizes, file formats, the move list
    ├── [ ] design.md             # why it's shaped this way
    ├── [ ] field-guide.md        # print-shop and robot words
    ├── [ ] shop-safety.md        # oily rags, power, small helpers
    ├── [x] process/              # how-to steps for recurring tasks
    ├── [x] templates/            # shapes to fill in
    └── [x] learn/                # background notes
```

## Quick start

```bash
make setup   # install dependencies into .venv
make check   # lint, format check, type check, tests
```

Run `make` to list every target.

## License

Not chosen yet.
