# Calculation scripts

Python 3, nothing to install. Run them from this folder, for example `python3 tipping.py`. They only print; nothing here controls a robot.

The masses in some scripts come from earlier stages of the design (117 lb and up, before the current shoulder motors and tools brought it to about 146 lb), so treat their output as working sums, not final figures.

| Script | What it works out |
|---|---|
| `frame.py`, `frame_strength.py` | First, non-folding frame: cut list, overlaps, rough strength. Both have `--check` |
| `selffold_calc.py`, `hinge.py`, `bolts2.py` | Fold loads, hinge, plates and bolts |
| `arm_masses.py`, `arm_system.py`, `arm_twomotor.py`, `arm_reach_load.py`, `arm_strength.py` | Arm weights, motor loads, what each arm can hold |
| `lock_design.py`, `power_brake.py`, `power_drop.py` | Joint locks, and how far a hand drops if the power is cut |
| `tipping.py`, `fold2.py`, `arm_tip.py`, `skids.py`, `shove.py`, `recover2.py` | Tipping, small side feet, shoves, catching a tip |
| `power_misc.py` | Battery hours, spring energy, gear stress |
| `head_coil.py` | Wire coil in the can under the head |
