# Wires: route, slack and holders

Design only: no wire has been bought or tested. Someone qualified should check this before anything is wired. Marks: **S** a page that was opened, **R** a search summary, **C** calculated, **G** guess, **CAD** checked on the 3D model.

## Wire bundles (all sizes G)

16 AWG power 3.0 mm, 20 AWG 1.8, CAN pair 3.0, slim USB 3.5, lock leads 3.0, thin pair 2.0. A 12 AWG lead (4.5 mm) is split into two 16 AWG before any moving joint.

| Bundle | Leads | Route |
|---|---|---|
| Each arm | 4 x 36 V, 2 x 24 V, CAN, USB, stop pair | battery box, fold hinge, lift chain, waist, shoulder beam, down the arm |
| Lock permit | 1 pair, to a lock board in the shoulder box (not drawn) | same route; the board would drive 9 pawls an arm |
| Head | 2 x 20 AWG, USB, stop pair, servo bus | same route, then mast, neck, head |
| Waist motor | 2 x 16 AWG, CAN | fold hinge, lift chain |
| Front edge switch | 1 pair | fold hinge only |
| Base only | battery, fuses, charger, drive, sensors, low stop buttons, fold motors | crosses no lift or arm joint |

Leads at each joint: lift and waist 27, swing 11, shoulder 10, roll 8, elbow 5, forearm and wrist 4.

## Every moving crossing

Bend rule used: 10 x wire diameter or more passes, 7.5 to 10 x is tight, under 7.5 x fails (S for the limits, C for the bends). Twist: up to 180 deg/m is inside the igus figure, up to 360 only inside the LAPP figure, above that fails (S). The worst lead is always the 3.5 mm USB. The swing, roll, elbow and wrist ranges are the model's joint limits (CAD).

| Joint | Range | How the wire moves | Free length and slack (C) | Bend or twist (C) | Verdict |
|---|---|---|---|---|---|
| Fold hinge | 0 to 85 deg | open loop each side | 8.3 in (210 mm) drawn; needs 8.0 in leaning, 4.4 in upright | tightest 29 mm: USB 8.3 x, power 9.7 x | **tight** |
| Lift | 25.2 in (640 mm) | chain | chain about 19.2 in (487 mm), the same at every height | 28 mm at mid-chain: USB 8.0 x, power 9.3 x | **tight** |
| Waist | +/-90 | leads twist, no coil | about 16.7 in (425 mm) free, clamped at both ends | 212 deg/m (igus figure is 180) | **tight:** LAPP cable only. Leads fill about 38 % of the sleeve |
| Swing | -110 to 95 | flat coil, 2.0 to 2.6 turns | 21 in (535 mm) in the coil | USB 8.5 x, power 9.8 x | **tight:** also only about 1 mm spare in depth, where igus asks for 10 % |
| Shoulder | +/-95 | flat coil, 1.5 to 2.0 turns, 2 layers | 17.5 in (445 mm) | USB 8.5 x, power 9.8 x | **tight** |
| Roll | +/-120 | flat coil, 2.5 to 3.2 turns | 28 in (710 mm) | USB 9.1 x, power 10.5 x | **tight** (USB only) |
| Elbow | 0 to 162 | flat coil, 1.75 to 2.2 turns | 16.3 in (414 mm) | USB 7.9 x, power 9.2 x | **tight** |
| Forearm | no end stop | [slip ring](#slip-ring-in-the-forearm) | none needed | no twist | **pass** on paper; the maker must confirm the ring suits |
| Wrist | +/-90 | plain bend past the pivot | about 0.8 in (21 mm) of slack at the ends | 13 x | **pass** |
| Mast fold | 180 deg | open loop beside the hinge, 5 thin leads | 6.4 in (163 mm) drawn; about 1.3 in of slack at most | tightest 31 mm: USB 8.9 x, others over 15 x | **tight** (USB only) |
| Head turn | +/-120 | flat coil in a round can, 2.1 to 2.9 turns | 22 in (560 mm) in the coil; 266 deg of turn, 240 needed | USB 7.9 x | **tight** |
| Head tip | -40 to 70 | twist inside the hollow bearing | 6.2 in (158 mm) free, clamped at mid-range | 348 deg/m | **tight:** LAPP cable only |


## Lift chain

Chosen size: **igus series 06, 30 mm wide: 37 x 15 mm outside, 30 x 10.5 mm inside** (S). The bend radius drawn is 28 mm, which igus lists for this series (S, series 06 sheets below); 71 mm over all (S).

- **Fit:** the loop is 71 mm deep in a 74 mm space, so 0.9 mm is left in front, at the lift housing, and 2.5 mm behind, at the guide (C). Centred left to right. The collar slot did not need to change.
- **igus asks for 10 mm more height** than the loop itself for a chain lying flat (S). There is only about 3 mm here. The chain hangs upright in a guide, so this may be fine, but ask igus.
- The next radius, 38 mm, would give USB 10.9 x but needs 91 mm (S), about 17 mm more than there is.
- Leads fill about 55 % of the chain. Their weight is about 0.4 kg/m (G); the limit is 0.48 kg/m (S).
- **Keep the USB leads in the middle or outer layer.** In the inner layer they would bend at about 24.5 mm, 7.0 x, which fails (C). Power leads there would be at about 8.1 x.
- At the top cap the two side bundles must cross to the far half of the chain, or the inner leads would turn at about 3 mm. Crossed, the tightest is about 16 mm (C).
- **How it is drawn:** the model's two chain lengths slide past each other, which a real chain does not do. So one is drawn hollow and the other slightly small inside it. Separate copies were also checked with the whole chain solid, at full size and true length: lift 0, 150, 320, 640 and 10 fold steps, **no overlaps** (CAD).

## Head turn: round wire can

Without it, the head's wires hang straight and twist, which only allows +/-47 degrees. With it the head keeps +/-120. Sum: [head_coil.py](../calc/head_coil.py).

- **What it is:** a round flat tray on the head's turning motor, 3.7 in (94 mm) across and 0.7 in (18 mm) tall, with a lid that turns with the head (`neck_can.part`, `neck_can_lid.part`). The wires lie inside as a loose flat coil instead of twisting.
- **Wire in the can (C):** 560 mm, 2.1 to 2.9 turns, gives 266 degrees of turn; the head needs 240, so 11 % spare. With 420 mm it would be about 242, which leaves nothing spare.
- **Bend (C):** tightest at the drum, 26 mm inside, about 27.8 mm at the USB lead's middle: 7.9 x. **Tight.**
- **Depth:** 13.5 mm of room; the leads side by side need about 12 mm (G).
- **Path:** in through a spout under the front, out through a doorway in the drum and a 9 mm hole in the neck's clamp.
- **Head height:** as before, because the mast is 14 mm shorter. **Weight:** about 80 g (0.2 lb), a guess.
- **Folding (CAD):** at a 180 degree mast fold the can hits the cable guide by 0.7 mm. The mast now stops at 178, which leaves 7 mm.
- **Checks (CAD, exact):** standing and folded pass; head turned -120 to 120 with tips -40 to 70, 21 of 21; other work poses 29 of 31, the same two failures as before; all 125 fold steps pass.
- **Not done:** wires, clamps and screws in the can are not drawn, and no real wire has been coiled in it. Try that before relying on it.


![The can cut open](images/head_can_cut.png)

## Slip ring in the forearm

Wires twisted straight through the forearm would see 1,000 degrees per metre, about 3 times the best cable's limit. So there is one [Moflon MUSB1222-S08](https://www.moflon.com/pdf/musb1222.pdf) per forearm, in the tail of the hollow twist shaft. Its body turns with the hand; its thin end stays still. The joint has no end stop now.

- **Maker's sheet (S):** 22 mm body, 44 mm flange, 33 mm long plus a 9 mm still end; 2 USB 2.0 channels and 8 wires of 2 A; 250 rpm; 10 million life; turning drag 0.1 Nm, plus 0.03 for every 6 rings; dust and splash rating IP51. No weight and no CAN given.
- **Fit (CAD):** needs a pocket 46 mm wide and 9.5 mm deep behind the shaft and a 16 mm hole for the leads. Without the pocket the check fails (2.4 mm overlap), so the check does see it. Turned at 15 angles, -200 to 400 degrees, plus 72 hand and elbow combinations: the only touches are hand to hand, and hand to its own shoulder with the elbow at 150 and the wrist at 90.
- **Power (C):** 2 wires for CAN leave 3 pairs, 6 A at 24 V. The nod motor is sold as [3.0 A rated, 8.3 A peak, with 1.2 and 4 A in brackets](https://aifitlab.com/products/damiao-dm-j3507-2ec-motor) (R; the brackets are not explained, I read them as supply current). With the hand motor that is about 2 A at work and up to about 7 A if both strain at once. **Cap the motors in software,** or fuse at 6 A.
- **Ask the maker before buying:** CAN through the 2 A wires; weight; price; leads without USB plugs, because the plugs will not pass the 11 mm duct; what "10 million" counts (turns, I assume).
- **Strength not checked:** the pocket takes material out where the forearm's bridge meets the bearing tube, leaving a 3 mm wall there. Check it before building.
- **Not drawn:** a small tab that keeps the still end from turning, screws, the fuse.
- **New need:** without an end stop the robot must know which way the hand faces after power-up. Add a home sensor on the twist shaft.
- **Fallback:** without a slip ring, limit the twist to +/-54 degrees.

![The forearm cut open: the slip ring, gold, sits in the tail of the hollow shaft](images/slip_ring_cut.png)

## Holders drawn

- **Swing:** fixed drum in the shoulder beam, coil room shared with the arm's turntable, covered channel from the junction box.
- **Shoulder:** can on the shoulder's outer side, hollow drum through the side plate, covered channel up to it.
- **Roll:** can round the twist motor, drum on the upper arm, two slots into the arm.
- **Elbow:** can in the forearm's side, with its lid and drum held by a fixed bridge from the back of the upper arm.
- **Arm runs:** cover strip down the back of the upper arm, sunk covered channel in the forearm, clamps below and above the wrist, strap over the wrist leads.
- **Waist:** slot through the bearing, clamp ring on the beam above, 13 in (330 mm) smooth sleeve below, clamp at the sleeve's foot.
- **Lift and fold:** real-size chain; two covered channels up to its fixed end; a clamp each side below the fold hinge; above it a clamp slanting 30 degrees, with a cover over the turn into the channel.
- **Head:** clamp behind the junction box, loop beside the mast hinge, yoke at the mast's foot, way through the post, clamp on its front, clamp on the neck, covered channel along the fork, hollow bearing into the head. The left clamp and left yoke arm are empty and only match the right.
- **Mast pinch point:** a fixed side guard each side of the hinge. It keeps the loop off the gears and covers the sides of the gap. The gap is still open from above and behind.

Clamps inside the coil rooms and channels are noted in the part files but not all drawn. Not drawn at all: connectors, the lock board, end stops for the leads. Suggested unplug points: shoulder box (each arm), neck (head), foot of the lift, storage boxes, battery. The hand changer's contacts are not designed.

**Added weight:** about 3.8 lb in all (C from G sizes and wire weights), so up to about 150 lb if the 146 lb left the wires out. The model's stated weights were not changed.

## Overlap checks (CAD, exact)

| Check | Result |
|---|---|
| Standing; folded | **pass, pass** |
| Fold, all 125 steps | **all pass** |
| Lift 0, 150, 320, 640 | **all pass** |
| Head turned -120 to 120, tipped -40 to 70 (21 mixes) | **all pass** (parts only, not the leads) |
| 31 other work poses | **29 pass**; the 2 that fail are blocked in software |
| Waist +/-90 at 150 mm; swing -110 and 95 with the lift up | **all pass** |
| Whole chain solid at real size: 4 lifts and 10 fold steps | **all pass** |

Two arm poses fail and must be blocked in software: arms swung to 95 with the lift low, and the waist at 90 with the lift fully down.

The check only compares one part with another. It cannot see a clash inside one part, or a loose wire.
**Not checked:** real wires in the loops (the sums only avoid the housing, second swing motors, bearing knobs and storage box, seen from the side); whether the camera leaves a 12 mm way through the head; the post with a hole through its foot; the fixed corners where leads enter and leave the coils; motion between the poses above; the strength of the thinned shoulder and elbow plates and the shoulder beam; whether the parts can be made and put together.

## Pinch and rub points

| Place | Guard | State |
|---|---|---|
| Swing gears and lock teeth | leads stay inside the drum and turntable | drawn |
| Elbow crook, lock teeth | leads run on the other side and down the back of the arm | drawn |
| Fold hinge, lock sector, lean guard | lower clamps stand behind the sector | drawn; loop clear by sums only |
| Storage lids and boxes | duct in front of the box; lids checked open | drawn |
| Lift chain and post | side channels, smooth sleeve; chain and sleeve clear the lift housing by about 0.9 mm | drawn, **close** |
| Mast hinge | side guards, yoke | drawn; **still open above and behind** |
| Head turning motor | leads go up in front of it into the round can | drawn |
| Wheels, moving feet | leads should stay above the floor plate | **route in the base not drawn** |
| Edges of every slot | need grommets or rounded edges | **not drawn** |

## What should fail first

1. **Head leads**, if the coil in the can is too short or gets pulled tight.
2. **USB in the coils:** the tightest bend everywhere. A thinner cable made for robots would help most.
3. **Layers rubbing** in the shoulder coil and chain; igus asks for separators above 10,000 cycles a year.
4. **Overshoot:** the coils have no spare turns drawn past the joint limits. Each joint needs a hard stop that acts before its coil is tight or against the wall. The model has limits but no such stops checked.
5. **Snag:** the fold and mast loops are open. A plug that pulls apart, or a cloth cover, should give way before a wire does.
6. **Stall:** wires carry full motor current without moving. Fuses must suit the thin 16 AWG leads, not only the 20 A arm feed. Two leads sharing current need care if one breaks.

## Before anything is built

**A qualified person must check** the 36 V battery wiring, fuses, wire sizes and split leads, the stop circuit and lock wiring (a broken lead must stop the robot and leave the locks shut), and heat in the closed coils. Then bench test one coil and one twist with the real cable for the expected number of cycles.

## Sources (S)

- igus CF9, bend 5 x d in a chain: https://docs.rs-online.com/2251/0900766b815fcff7.pdf
- igus CF310.UL, 7.5 x at 5 million strokes: https://igus.eu/product/1102
- igus CFROBOT9, 10 x when twisted, 180 deg/m: https://www.igus.com/ContentData/Products/Downloads/2_EU_Data_sheet_chainflex_CFROBOT9.pdf
- LAPP OELFLEX ROBOT F1, 10 x moving, 4 x fixed, 360 deg/m: https://products.lappgroup.com/online-catalogue/power-and-control-cables/robotics/torsion-articulated-robot-certified/oelflex-robot-f1.html
- igus chain filling rules: https://www.igus.eu/energy-chain/wiki/filling-rule
- igus series 06, 30 wide (06.30.038.0): 37 x 15 outside, 30 x 10.5 inside, 0.48 kg/m, radii 18 to 38, 91 mm over all at radius 38: https://docs.rs-online.com/03aa/A700000016054511.pdf
- igus E06/Z06, same 15 mm height: radius 28 is 71 mm over all, and 10 mm extra height: https://www.igus.com/us/pdf/se06.pdf
- MOFLON MUSB1221 slip ring: https://moflon.com/pdf/musb1221.pdf
