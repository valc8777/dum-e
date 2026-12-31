# The design in more detail

Design only. Everything is calculated or measured on the 3D model; nothing has been built, bought or tested.

## Arms

- **Two mirrored arms** on person-like shoulders. Each has a sideways swing, a shoulder, an upper-arm twist, an elbow, a forearm twist, a wrist nod and a clamping hand.
- **Shoulder motors:** the up-and-down swing uses two Damiao DM-J6248P motors side by side (30 Nm all day, 97 Nm for a moment each, by the maker's figures).
- **Lift per arm at full stretch, straight ahead:** about 10 lb for short lifts, 4.5 lb all day. Straight out to the side it can be as low as 2.5 lb, so the robot should turn its waist to face heavy things.
- **Locks:** toothed locks meant to close without power on the swing, sideways, twist and elbow joints. On paper a hand holding 12 lb drops 1.3 to 1.7 in when the power is cut, if the locks close in 16 ms. That has to be bench-tested first.
- **Forearm twist and wrist nod** use worm gears, meant to hold without power.

## Hands

- **Clamping hand:** one screw with opposite threads pulls both jaws together. It opens 5 in.
- **Squeeze:** the strong setting is enough to injure a hand. The default should be a low limit, about 10 lb, and strong grip should never be used to hand things to people.
- **Fine-finger hand:** [Aero Hand Open](https://chestnut-robotics.github.io/aero-hand-open/) is planned for delicate work.
- The robot is meant to swap hands and tools by itself. The electrical contacts for that aren't designed.

## Body

- **Base:** aluminum rail frame, two driven 6 in rear wheels, two swivel front wheels, a covered bottom, a sealed tray with a grippy mat.
- **Lift:** 25 in of travel. The maker must confirm how much sideways bending it can take.
- **Waist:** turns 90 degrees each way.
- **Head:** a depth camera, a 2 in screen and microphones with a real off switch. Turns 120 degrees each way and tips 40 up, 70 down.
- **Folding:** the arms tuck in, the lift lowers, the head post swings back, and the lift tips forward over the tray. All 125 steps are clear on the model.

## Power

- **Battery:** 36 V, about 594 Wh, planned from six ready-made, certified e-bike modules. On paper, 2.2 to 2.6 hours of chores.
- **Motors at two voltages:** shoulders and elbows from 36 V, the rest from 24 V converters.
- **Charging:** at the dock, or with a two-prong plug it can plug in itself.
- **Stop buttons:** one on the mast, one on each back corner. Stopping is meant to close the arm locks first, then cut motor power.

## Seeing and thinking

- A Raspberry Pi 5 with an AI card does everything that must be fast. A home server only sends chores, so the robot must stay safe with the server or Wi-Fi off.
- The head camera finds things to about 0.6 to 1 in, which isn't enough for the last few inches. A close-range depth camera on each wrist covers that.
- A flat laser scanner, low front and rear sensors and stair-edge sensors watch the floor. The stair-edge sensors can't stop it in time at the planned 1 mph, so its speed must drop near edges.

## What software must forbid

- Arms swung all the way in, or both upper arms twisted fully inward.
- Arms swung to their end or crossed while low.
- Waist turned fully with the lift all the way down.
- Both hands turning at once while the arms are close together.
- A hand bent fully toward its own shoulder with the elbow folded tight.
- Loads held far out to the side with the waist turned: this is where it's closest to tipping, 5.4 degrees with 4.7 lb in each hand and the lift up.
- Folding with the hands not turned back to straight, or with anything in the tray.

## Found by trying to break it, still open

- The lift is not yet confirmed for the bending it would see.
- The tipping limits above depend on software alone.
- The stop circuit needs two switches that check each other.
- The dock needs a guide, because the robot can't park accurately enough by itself.
- Joint covers that keep fingers out of the elbow and fold hinge aren't fully drawn.
