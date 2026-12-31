# DUM-E cleaning tools, tool rack and door ramp

**Nothing is built.** Everything here was calculated or checked on the size model. Tool shapes and weights are stand-ins, so none of this shows that a tool cleans well or is safe.

Marks: **C** calculated. **G** guess. **CAD** exact check on the model, with the whole robot.

## Result

- **All 8 tools come off the rack cleanly**, with the whole robot in the model.
- **Every use pose passes except the vacuum at 8 lb of push.** That one has no arm position within the motor limits.
- **Chores done on paper: 22 of 25.** Two more (trash, sheets) depend on the home. The vacuum does not get a full pass.
- The robot parks folded at the rack with all four box lids shut or open, and clears the door ramp.

## 1. Taking tools off the rack (CAD, C)

Each row is one full sequence: the wrist comes down onto the tool, takes it, the lift alone raises it out, and the base backs away 2.4, 6.3 and 13.4 in. The arm does not move during any of this. The left arm stays folded in a clear pose.

| Tool, off the rack | Result | Exact checks | Tip, degrees | Most-used motor | Distance from rack | Changed |
|---|---|---|---|---|---|---|
| Litter scoop | Pass | 7 of 7 | 23 | 26 % | 8.8 in | Straighter wrist (0.1 degree, was 1.2) |
| Toilet brush | Pass | 9 of 9 | 18 | 25 % | 8.8 in | Straighter wrist; cup moved out 0.3 in |
| Tub brush | Pass | 7 of 7 | 21 | 26 % | 8.8 in | Straighter wrist |
| Squeegee | Pass | 7 of 7 | 20 | 26 % | 9.0 in | Straighter wrist |
| Pan brush | Pass | 7 of 7 | 23 | 25 % | 8.8 in | Straighter wrist |
| Mop | Pass | 7 of 7 | 20 | 32 % | 11.9 in | Robot stands farther back |
| Vacuum | Pass | 7 of 7 | 17 | 58 % | 12.0 in | Robot stands farther back |
| Mattress wedge | Pass | 9 of 9 | 19 | 34 % | 9.0 in | Both cups moved out 0.3 in: the hand used to hit the squeegee by 0.1 in |

- **Most-used motor** is the share of a motor's limit. Limits used, in Nm: swing 96, sideways shoulder 48, upper-arm twist 13.5, elbow 48, forearm twist 12.1, wrist 18.3. No shoulder goes past 95 degrees.
- **Tip** is how far the robot can lean before it falls on its wheels. The rule is 10 or more.
- Putting a tool back is the same path in reverse. It was not run separately.
- Only the right arm was run. The left arm is its mirror, but the rack is not: each tool has one place.

## 2. Using the tools (CAD, C)

| Use | Result | Tip, degrees | Most-used motor | Lift up | Changed |
|---|---|---|---|---|---|
| Pan, scrubbing | Pass | 16 | 46 % | 6 in | Found a pose that uses less of the motors |
| Pan, side of the pan | Pass | 22 | 29 % | 0 in | - |
| Tub, far end of the floor | Pass | 22 | 13 % | 0 in | - |
| Tub, near side | Pass | 23 | 15 % | 0 in | - |
| Tub, wall 55 in up | Pass | 21 | 30 % | 0 in | - |
| Toilet, bowl | Pass | 23 | 17 % | 0 in | - |
| Toilet, under the rim | Pass | 24 | 65 % | 0 in | - |
| Window, 78 in up | Pass | 14 | 40 % | 20 in | Blade held flatter; it used to go into the glass |
| Window, 49 in up | Pass | 18 | 22 % | 2 in | New check |
| Window, 20 in up | Pass | 23 | 68 % | 0 in | Blade held flatter |
| Mirror over a sink, 72 in up | Pass | 17 | 29 % | 9 in | Blade held flatter |
| Mirror over a sink, 44 in up | Pass | 20 | 60 % | 7 in | Blade held flatter |
| Litter, digging | Pass | 26 | 44 % | 0 in | - |
| Litter, emptying into a 12 in bin | Pass | 25 | 39 % | 0 in | New check |
| Litter, lifting out | Pass | 25 | 57 % | 0 in | Found a pose that uses less of the motors |
| Mop, push forward | Pass | 22 | 48 % | 0 in | Ball swivel and a wider gap in the head |
| Mop, push sideways | Pass | 22 | 63 % | 0 in | Ball swivel and a wider gap in the head |
| Mop, 20 in under a table | Pass | 23 | 43 % | 0 in | Ball swivel and a wider gap in the head |
| Vacuum, 8 lb push | **FAIL**, no pose | | | | No pose is within the motor limits |
| Vacuum, 8 lb pull | **FAIL**, no pose | | | | No pose is within the motor limits |
| Vacuum, 5 lb push | Pass | 17 | 77 % | 22 in | Lower push; slot and yoke of the stand-in head changed |
| Vacuum, 5 lb pull | Pass | 17 | 77 % | 22 in | Same pose rule as the push |
| Vacuum, head lifted | Pass | 14 | 35 % | 20 in | Slot of the stand-in head changed |
| Wedge, starting under the mattress | Pass | 22 | 53 % | 0 in | New pose |
| Wedge, all the way in, 10 lb push | Pass | 21 | 65 % | 0 in | New pose, within the motor limits |
| Wedge, all the way in, 20 lb push | Pass | 16 | 67 % | 2 in | New check |

- Bristles may press up to 0.4 in into the surface they clean, and the squeegee's soft lip up to 0.2 in. Everything else must be fully clear.
- Each row is one arm position, not a whole cleaning stroke.
- Pushes used (G): 8 lb scrubbing a pan, 3 lb in the tub, 2 lb on glass, toilet rim and mop, 3 lb digging litter.
- Mirror over a sink at 44 in took 5 tries and the window at 49 in took 4. Few arm positions fit there, so the robot has to stop accurately.
- **Pan with both hands (CAD): pass.** The right arm scrubs while the left hand is where a pan handle would be, with 2 lb on it. The left hand's most-used motor is at 63 %. The pan itself was not drawn. The left hand is just below the sink's rim, so the water must stay lower than that.

## 3. The vacuum: no full pass

- **What fits (CAD):** the pose is clear, and the vacuum comes off the rack.
- **What does not (C):** at 8 lb of push, the figure assumed for dense carpet, no arm position is within the motor limits. The best needs 120 % of the elbow. At 5 lb the best uses 77 %. A 2 lb sideways bump on top takes the upper-arm twist motor past its limit.
- **What would give real margin (C):** hold the stick 12 in lower. Then 5 lb uses 46 % and 8 lb uses 69 %. That was not checked in CAD, and the vacuum's place on the rack would have to change.
- A stronger twist motor alone does not fix it: 8 lb still needs 110 % of the elbow.
- The vacuum and its station are stand-in blocks. No real model has been chosen.

## 4. Door ramp

- **CAD: pass** in all 8 worst positions, going forward and backing up. The sill was 1 in high, with a ramp on each side.
- **Smallest gaps (C):** front feet 0.26 in, side feet 0.22 in, rear feet 0.46 in, belly 1.5 in.
- **Push needed (C, for a 157 lb robot):** 20 lb steady, 23 lb with 24 lb of trash. The wheels need a grip of 0.21. The robot leans about 3 degrees.
- **Two ramps are needed**, one each side, about 10 lb each (G).
- The ramp is 39 in wide, wider than many inside doorways, so the trim decides whether it fits. A door that swings over the ramp would hit it.

## 5. Parked at the rack

- **CAD: pass**, folded robot plus rack plus tools, with all four lids shut and with all four open. This was run again after the cups moved.
- The rack alone, the robot standing and the robot folded also pass.
- The rack is 59.8 in wide. The end towers are 46.3 in tall, and the vacuum's top sticks out above its tower, to about 50.5 in. The rack has the same outline on both sides, but the tools on each side differ.

## 6. The ten chores, scored again

Rules: 10 degrees or more from tipping, under 60 minutes, inside the motor limits, and a tool counts only if clear CAD poses exist for both picking it up and using it.

| Chore | Before | Now | Time (G) | What decides it |
|---|---|---|---|---|
| Litter | Partly | **Done** | 10 min | Dig, lift and empty all pass. Only one spot in the box was checked |
| Pans in the sink | Partly | **Done** | 15 min for 5 | Scrub passes, one-handed and with both hands. Baked-on food is untested |
| Bathroom sink and mirror | Partly | **Done** | 12 min | Squeegee passes at 44 and 72 in |
| Tub and shower | Partly | **Done** | 20 min | Floor and wall to 55 in pass. The long handle keeps the wrist out of the tub |
| Toilet | Partly | **Done** | 12 min | Bowl and rim pass. The lid must be lifted first |
| Mop | Not possible | **Done, up to 50 sq ft** | 12 min | One pad. More floor needs a pad change, which was not checked |
| Windows | Not possible | **Done** | 20 min for 4 | Passes at 20, 49 and 78 in |
| Trash out | Partly | **Partly** | 15 min | Ramp passes for a sill up to 1 in. Sill, trim, door swing and the way to the bin are unknown |
| Change the sheets | Partly | **Partly** | 27 min | Wedge passes at 20 lb of push. Corner weight and the hand's grip on the wedge are unknown |
| Vacuum | Not possible | **No full pass** | 24 min for 300 sq ft | Passes only up to 5 lb of straight push, with little spare |

**Sheets (C):** a 15 lb corner needs 6 to 13 lb of push, depending on friction. A 25 lb corner needs 10 to 22 lb. The arm can do that, but the wheels may start to slip near 21 lb (G).

Times are guesses (G) built on 20 s per grip and about 3 min to fetch and return a tool.

## 7. Weights and costs (all guesses)

| Item | Weight (G) | Cost (G) |
|---|---|---|
| Pan, tub, toilet brushes, squeegee, scoop | 0.9 to 1.1 lb each, 4.9 lb in all | $285 with the rack |
| Mop | 1.7 lb | $70 |
| Vacuum | 6.7 lb | $200 |
| Mattress wedge | 1.0 lb | $20 |
| Two door ramps | 10 lb each | $40, likely too low now that two are needed |
| Dock, rack, mop store, vacuum station | about 70 lb in the model | Dock and vacuum station not priced |

The total is $615, without the dock. None of this rides on the robot except the tool in use.

## 8. Still not checked

- Arm movement between poses. Only the straight lift and back-away path was checked.
- Driving through the home with a long tool, and turning near the rack.
- How closely the base must line up with the rack. The clear poses assume a perfect stop.
- Whether a tool locks onto the wrist, or stays put when bumped.
- Taking off and changing a mop pad. The plan is one pad per 50 sq ft (G).
- Splash on the bare wrist, and rinsing or drying the tools.
- Real scrubbing, sweeping and carpet forces. The pushes used are guesses.
- The hand's grip on the wedge, and the real force to lift a mattress corner.
- Lifting the toilet lid and pouring rinse water with the other arm.
- The charging contacts as a circuit. Only their place was drawn.

**Measure in the home first:** sill height, door trim width, which way the door swings, mattress corner lift, and vacuum push on the carpet.
