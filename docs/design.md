# Design

Why praxis is shaped the way it is.

**What belongs in this file.** Arguments: what we chose, what it costs, and what we turned down.

**What belongs in [`interface-spec.md`](interface-spec.md).** Sizes, names and file formats.

## The idea everything follows from

nic only has to do the part people don't want to do: moving hundreds of small blocks, one at a time, while everyone sleeps. A person does the parts that need judgment or strength, and those happen to be the parts that are pleasant.

| The robot, overnight | A person, in the morning |
|---|---|
| Puts yesterday's letters away | Presses the page level |
| Sets tomorrow's page | Clamps, inks, prints, hangs the sheets |

Saving labor isn't the goal. The hours only have to be reasonable, and they should be good hours.

## Decisions

### 1. Every letter is the same width

**Decided.** Typewriter-style letters make the page a plain grid.

- **Buys:** a short layout script, one block shape, and a robot that only visits grid points.
- **Costs:** fewer words on a page, and a book that looks typed. (We like that it looks typed.)
- **Later:** titles drawn as ASCII art, using the same blocks.

### 2. A person finishes the page

**Decided.** nic drops each block into a hole with sloped sides. A person presses the whole page to one height with a flat plate.

- **Buys:** nic never has to push hard or hit an exact height.
- **Costs:** a few minutes of work before printing.

### 3. Storage is loose, and the page is snug

**The plan for version 1.** Blocks rest in loose pockets and get printed from tight holes.

A block that goes from pocket to tip to page and back never turns around, so nothing ever has to sort it. The software knows which letter is in which pocket.

What we turned down for now:

| Idea | Good at | Why not yet |
|---|---|---|
| Stacks in tubes | Saves the most space | About 190 tubes for a 1,000-letter page, each with its own spring or gate. Good for "e" and "t" someday |
| Loose buckets feeding tubes | Returning letters is easy: drop them in | A block can enter a tube four ways, and one is right. Beads don't have this problem |
| A tape of letters in order | The placer only moves forward | A second machine, and one wrong letter shifts everything after it |
| A rotating carousel | A small arm can reach everything | Only worth a motor if the arm can't reach the storage |

### 4. Storage wraps around one page tray

**The plan for version 1.** The tray sits in a corner of the deck, with storage in an L around it.

- The finished page slides out without passing over the stock.
- One tray spot is enough: nic empties yesterday's page before it sets the next one.
- Common letters go next to the tray. Rare ones go in the far corner. Chinese typists did something similar with their trays of type: they put characters that go together side by side, and [typed about three times faster](https://www.buzzfeednews.com/article/carolineodonovan/how-this-decades-old-technology-ushered-in-predictive-text).

### 5. The frame is sized for the largest page, once

**Decided:** 8 × 6 inches of type, about the writing area of a composition notebook.

Letter size barely matters to the frame. Smaller letters need more blocks, but each block takes less room, so 24 pt and 18 pt come out on nearly the same deck. The frame can be built before the letter size is settled.

### 6. nic is slow, and nearly blind

**The plan for version 1.** No cameras. The motors move in counted steps, and nic finds zero with switches at the start of each night.

- **Buys:** a simple, cheap, low-power machine. A full page swap leaves more than half a minute per move at 24 pt.
- **Costs:** if something bumps the arm, the count is wrong until the next time it finds zero. It should find zero again several times a night.

### 7. nic gets its own frame

**Decided.** Converting a 3D printer is a well-worn path, but then nobody can print with it, and most are too small for this deck.

## Open questions

Roughly in the order they block other work.

1. **Can suction hold a raised letter?** The tip has to seal around the letter's shape. Test by hand with a syringe and a soft silicone tip. If it fails, look at a small flat rim on the block, or a gripper.
2. **Do plastic letters print evenly?** Ink the test blocks and print them.
3. **What takes up the differences in height?** Either a rubber sheet under the plate, or small legs under each block that bend a little. Legs would avoid the rubber sheet, but they have to be tested for fatigue.
4. **How do blocks come out of snug holes?** A small suction tip pulls with roughly 35 to 100 grams of force, enough to lift a loose block and probably too little for a snug one. The plan is to push the whole page up from below with a board of pins before nic puts it away.
5. **What does the press look like?** Probably a roller press, as used for linocuts, with an adjustable height.
6. **Would a grid of rods beat letter blocks?** Rods pushed up like pixels could draw any page with nothing to store. The hard parts are moving that many rods and holding them up under a roller. Parked, not rejected.

## People who tried this first

- **Isidore Delcambre, 1869.** His typesetting machine dropped type down channels. [His patent](https://patents.google.com/patent/US97891) says letters could turn on the way down, so he kept the channels full enough that a new letter landed on the ones below. That is the tube problem.
- **Robert Nelson, 1892.** [His machine](https://patents.google.com/patent/US473405) cut a pattern of notches into each character's type, and each storage channel accepted only its own pattern. That is one way to sort returns with no software.
- **James Paige, 1872 to 1888.** The [Paige Compositor](https://en.wikipedia.org/wiki/Paige_Compositor) set type with a mechanical arm. It was too complex and always needed adjusting, and it took a good deal of Mark Twain's money with it.

Paige's machine had to be fast enough to earn its keep in a print shop. nic has one page and all night.
