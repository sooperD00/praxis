# Field guide

Words from the print shop and the robot shop that turn up in this repo. Decisions live in [`design.md`](design.md). This file explains the words they use.

## Type

Used by: `type/`, `src/praxis/pages_and_blocks.py`.

| Word | Means | Here |
|---|---|---|
| **Sort** | One piece of type, with one character on it | One printed block |
| **Nick** | A groove in a sort's side that shows which way up it goes | The off-center peg does this job. It's also where nic's name comes from |
| **Relief printing** | Ink sits on the raised parts, and the paper touches only those | Letterpress, woodcut and linocut are all relief |
| **Letterpress** | Relief printing from type | What praxis does |
| **Type-high** | The standard height of type. In the US, 0.918 inch | praxis doesn't need it unless its letters go in someone else's press |
| **Set** | To put type in order for a page | nic's second job of the night |
| **Distribute** | To put type back in storage after printing | nic's first job, and the one that sank a lot of early machines |
| **Fixed-width** | Every character takes the same space, as on a typewriter | Why the page is a grid |

## Paper

| Word | Means |
|---|---|
| **Folio** | A sheet folded once: two pages on each side |
| **Quarto** | A sheet folded twice: four pages on each side |
| **Impression** | One press of paper onto inked type, or the dent it leaves |

A printed sheet comes off the press as a mirror image of the type. That's why the tray is set backwards.

## The robot

Used by: `nic/`, `src/praxis/sizing.py`.

| Word | Means | Here |
|---|---|---|
| **Pick-and-place machine** | A machine that moves small parts from storage to exact spots | What nic is. Most of them build circuit boards |
| **Gantry** | The moving frame: rails, belts and motors that carry the head left-right and front-back | nic's arm |
| **Deck** | The flat area the head can reach | Holds the storage and the page tray |
| **Stepper motor** | A motor that turns in small fixed steps, often 200 to a turn | Moves nic. The board counts steps to know where the head is |
| **Homing** | Driving to a switch at a known spot, to set the count to zero | What nic does before the first move |
| **Driver** | A small chip that powers a stepper's coils in order | Built into the control board |
| **Switched output** | A connection the board can turn on and off, meant for a fan or heater | Runs the pump and the air valve |
| **Solenoid valve** | A valve opened by an electromagnet | Lets air into the hose so the block drops. Turning off the pump isn't enough, since the hose holds its suction for a moment |
| **G-code** | Plain-text commands for machines, one per line, such as "go to this spot" | What the software sends the board |
| **FluidNC** | Free firmware for boards like this, set up with a text file | The leading choice for nic |

## Two kinds of stepper

A stepper *motor* moves in steps. The *steppers* that make computer chips are named for something else: "step and repeat," exposing one small area of a wafer, moving over, and exposing the next.

Printers had the phrase first. Two US patents titled "Step and repeat machine" were granted on March 9, 1915 ([one](https://patents.google.com/patent/US1131630), [two](https://patents.google.com/patent/US1131631)), both for making printing plates. The second has a lens, a plate on a moving carriage, and a separate plate for each color, lined up so the colors land in the right place. It also has a crank, a dial with holes, and a spring-loaded pin, so the operator could turn a shaft by exact fractions. In 1911, when that patent was filed, the stepper motor was a person.
