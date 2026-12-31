# DUM-E

A two-armed robot on wheels, designed to do everyday chores on one floor of a home and fold itself up small.

**Status: Design** (2026-12-30). Nothing is bought, built or tested. The sizes come from a 3D model and the strength figures from calculations.

![DUM-E standing](docs/images/robot.png)

## What it does

- Reaches the floor, counters and into the fridge with two arms.
- Holds things with clamping hands that turn without end, and swaps hands and tools by itself.
- Is meant to clean pans, tubs, toilets, windows, floors and litter boxes with 8 tools kept on its dock.
- Drives over carpet on air-filled tires.
- Folds itself up small to be stored or moved.

## How it works

1. **Base:** two driven wheels at the back, two swivel wheels at the front, with the battery low down.
2. **Lift and waist:** a post raises the shoulders 25 in, and the waist turns 90 degrees each way.
3. **Arms:** toothed locks are meant to hold each arm if the power is cut.
4. **Head and wrists:** cameras find things. A Raspberry Pi 5 on the robot handles everything that has to be fast.
5. **Home server:** only sends chores. The robot is meant to stay safe without it.

More detail: [the design](docs/design.md), [tools and chores](docs/tools.md), [wires](docs/wires.md).

## Main facts

| | |
|---|---|
| Weight | about 150 lb with wires, partly a guess |
| Folded size | about 24 in wide, 35.5 in long, 24 in tall |
| Lift per arm, fully stretched ahead | about 10 lb for short lifts, 4.5 lb all day |
| Head | turns 120 degrees each way |
| Battery | 36 V, about 594 Wh: 2.2 to 2.6 hours of chores, on paper |
| Chores | 22 of the 25 tried work on paper |
| Cost | not added up yet. Arm motors and locks about $1,500 to $2,800, battery about $1,200 to $1,500, partly guesses |

## Problems solved

These are solved on paper only.

- **Legs, then tracks:** the first versions walked on six legs, which made them costly and complicated. A stair-climbing base came next, with small tracks tried along the way. A low base on plain wheels won, because this robot will rarely change floors.
- **Arms falling when the power is cut:** springs could have thrown an empty arm upward, so they were replaced by a second shoulder motor and toothed locks.
- **Wires twisting apart:** each forearm got a slip ring (a small spinning connector), and the head's wires lie in a round can as a loose coil.
- **Folding with two arms:** 125 steps were checked one by one until no parts touched.

## What isn't done yet

- A final check of the whole design, and a safety check.
- Wires inside the base, plugs, and a pinch gap at the neck hinge.
- Strength of the forearm around the slip ring, and the maker's word that the ring can carry the motor signal.
- The lift's bending limit, which its maker has to confirm.
- Vacuuming thick carpet: the push needed is more than the arm can give.
- All of the robot's software.

## Tests

`python3 calc/frame.py --check` and `python3 calc/frame_strength.py --check` test the first frame's sums. The other scripts in [calc/](calc/) print their results. On the 3D model, exact overlap checks pass standing, folded and in all 125 fold steps; 29 of 31 other poses pass, and the last two must be blocked in software.

## Safety

This robot would be heavy and strong enough to hurt someone. **Have someone qualified check the design before anything is built**, especially the high-current battery wiring and the parts that carry weight. Don't treat any figure here as proof that a part will hold.

## Files here

| Path | What |
|---|---|
| [docs/](docs/) | Design notes and pictures |
| [model/](model/) | 3D model source, in the Partdown CAD language used by 3D Builds on claude.ai |
| [calc/](calc/) | Calculation scripts (Python, nothing to install) |
| [CHANGELOG.md](CHANGELOG.md) | What changed |

## License

[MIT](LICENSE). Product names and linked pages belong to their owners. The model has no downloaded parts in it.
