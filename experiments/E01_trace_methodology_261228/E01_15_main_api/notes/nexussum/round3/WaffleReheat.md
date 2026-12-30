This is a summary of earlier episodes, done with the same tools in other kitchens. All of them ended in success. Their tasks are not yours: a part of it may show how to do one part of yours. Layouts, appliances and all positions can differ. In each card, "before" says what the numbers of the code mean, so that you can put in your own.

### CloseBlenderLid: carry the lid by its knob, lower until it bears, release, clear the hand
Scene: Lid on the counter, knob up. In three kitchens 25-28 cm beside the jar, no driving; in two about 0.4 m left of the blender: first drive sideways (0.20-0.35 m) to between the two.
Key: Hold the lid level, centre it over the rim, lower slowly until the hand stops following, release, clear the hand. Success came only while the empty hand moved away, never at release.
1. Find the knob in the wrist picture from above, grip it from straight above.
   before: Open hand 10-14 cm above the knob. kx, ky: knob pixel projected onto knob-top height (0.970); 0.956: 1.4 cm below the top.
   code:
       print(robot.goto((kx,ky,1.0),pitch=90,yaw=0,speed=.15))
       m=robot.goto((kx,ky,0.956),pitch=90,yaw=0,speed=.08);print(m)
       g=robot.gripper('close');print(g)
   after: Holding, grip width 4.9-6.4 cm, even if the hand stopped 12-13 mm short.
   why: After driving, first estimates were 1.5-3 cm off. The lid is too wide to grasp by its rim.
2. Lift beside the jar to 8-12 cm above the rim, cross, then lower slowly over the rim centre.
   before: Rim centre (0.347, 0.067), rim z 1.365; centre from rim edge pixels or two views, hand within 1-3 mm of it.
   code:
       for z in (1.41,1.40,1.39,1.38,1.37):
           m=robot.goto((0.347,0.067,z),speed=0.04);print(m)
           if not m.ok or m.at[2]-z>0.006: break
   after: Hand stopped 2-4.5 cm above the rim (4-8 cm in the kitchens with driving): the lid bears.
   why: A blender measured from one side only had a wrong centre (up to 4 cm): correct by the pictures. 13 cm above the rim was out of reach in one kitchen.
3. Open, rise 5-12 cm; if still running, move back and sideways away from the jar, or robot.home().
   before: d: offsets toward the robot (-x) and away from the jar (here -y).
   code:
       print(robot.gripper('open'))
       print(robot.goto(by=(0,0,0.05),speed=.1))
       for d in [(-.08,-.12,0.0),(-.05,-.1,0),(0,-.15,0),(-.08,0,0.0)]:
           m=robot.goto(by=d,dry_run=True);print(d,m)
   after: Success during the rise or the move away.
   why: In one kitchen home() after only a 5 cm rise pressed on something and stopped.

### CloseFridge: closed hand outside the door, sweep by arm arc or by base, finish with a straight push
Scene: Side-by-side or French doors open about 90°, free edges toward the robot, one or both open. Arm arc where the hand has room outside the door; base sweep where arm moves hit joint limits or are blocked and the floor is free.
Key: Go round the free edge to the outer side and push past halfway. The arm alone gets only 44-60°, so finish straight forward, mostly with the base. Mirror y and yaw for a right door.
1. Arm way: closed hand round the free edge.
   before: Left hinge (0.6, 0.41), free edge x 0.21. Base 0.95 m before the hinge, 0.15 m inward, heading -5. Points: before the edge, 0.11 m outward of the hinge line; then 4 cm past it, 0.12 m outward.
   code:
       print(robot.goto((0.08,0.52,1.1),pitch=45,yaw=-45,roll=0))
       print(robot.goto((0.25,0.53,1.05),pitch=45,yaw=-60))
   after: Hand outside the door.
   why: Pitch 0 was blocked at 20° or fell short of 42°. From the inner side, back off 0.4 m first.
2. Sweep about the hinge with push_arc, or by goto points at radius 0.33 m, pitch 45, yaw turning from -60 to 0.
   before: Hand close outside the door near its edge. hinge: x, y, hand height; 65: degrees, negative for a right door.
   code:
       hinge = (0.61, 0.56, 1.05)
       pa = robot.push_arc(hinge, 65, axis='z')
   after: Stopped at 44-60°.
   why: Started too far from the door, it touches nothing.
3. Hand still on the door: drive forward, arm held.
   before: 0.18: about the distance from hand to fridge front.
   code:
       print(robot.drive(forward=0.18))
   after: Door flush, stopped 14 mm short.
   why: The base gives the reach the arm lacks.
4. Hand slid off or elbow straight: back off, face the fridge, push at mid-door.
   before: Left hinge (0.61, 0.56). Base goes 0.66 m before it, 0.21 m toward the closed side; hand 6 cm before the hinge's x, 0.26 m toward the free edge.
   code:
       print(robot.goto(by=(-0.08, 0, 0)))
       print(robot.drive(to=(-0.05, 0.35), heading=0))
       print(robot.goto((0.55, 0.30, 1.10), pitch=0, yaw=0))
       print(robot.goto(by=(0.06, 0, 0), roll=0))
   after: Success on the last push.
5. Base way, left door: arm bent and still, drive sideways past halfway, then forward.
   before: Free edge x 0.32, outer face y 0.26. Base 0.44 m short of the edge, 0.10 m outside; hand 8 cm past the edge, 17 cm outside, z 1.3, pitch 15, yaw 0 (or 1.15, 5, -40). -0.30: to 14 cm past the open door's face.
   code:
       if m.ok: print(robot.drive(0,-0.30,0))
       print(robot.drive(0,-0.12,0))
       print(robot.drive(0.12,-0.06,0))
       print(robot.drive(0.12,0,0))
   after: Door shut, stopped 11 mm short.
6. Second door open: open the gripper, back out until the hand is 9 cm short of the free edges, drive to 21 cm outside the other door, then sweep back and push.
   before: Right door, same arm pose. 0.17: hand 9 cm past the edge; 0.42: to 17 cm past the door's open position; then forward a little more than the 0.2 m to the front.
   code:
       print(robot.drive(0.17,-0.04,0)); print(robot.gripper('close'))
       d=robot.drive(0,0.42,0);print(d);print(robot.state().at)
       print(robot.drive(0.12,0.05,0));print(robot.state().at)
       print(robot.drive(0.14,0.0,0));print(robot.state().at)
   after: Success during the last drive.
   why: A gripper closed on the handle would pull the first door open. The arm way mirrored also worked, from 0.95 m before the hinges.

### CloseToasterOvenDoor: push up from the front edge, or hook under the door and lift, then push shut
Scene: Door open about level toward the robot, hinge about 0.2 m behind the handle. Two kitchens: pushed from the front edge. Three with a gap above the counter for closed fingers: hooked under the front edge (A, B) or, open from the right, the side edge (C).
Key: No grasp: closed gripper swings the door slowly about its hinge. The arm stalls partway: drive 10-12 cm closer, or go round and push the face.
1. From the front: back off 0.25 m, go to the edge at handle height, pitch 45, push along an arc.
   before: Hinge x 0.449, z 0.965; handle x 0.272, z 0.956. Points end 3 cm before the hinge, 18 cm above it.
   code:
       ('up1',   (0.26, -0.01, 1.04)),
       ('up2',   (0.33, -0.01, 1.12)),
       ('shut1', (0.42, -0.01, 1.15)),
       m = robot.goto(xyz, pitch=chosen_p, yaw=0, roll=0)
   after: Success, or blocked at about 45°.
   why: Without backing off, low points were unreachable at pitch 0-30.
2. If blocked: pull back, drive closer, repeat the arc to the hinge's x, 18 cm above it.
   before: Goto: 4 cm back, 8 cm lower than the hand.
   code:
       m0 = robot.goto((0.14, -0.06, 1.04), pitch=45, yaw=0, roll=0)
       d = robot.drive(forward=0.12)
   after: Success.
   why: The elbow had been too wide open to push.
3. A: slide under the front edge, lift in steps, drive with the hand held up.
   before: Base 0.94 m before the hinge, pitch 33. x 0.212: 3 cm past the handle, 1.5 cm above the counter. wp(a,r,o): door angle a, r from the hinge, o below the door; first wp(15,.225,.045), last wp(63,.22,.005).
   code:
       m=robot.goto((0.212,0,0.937),speed=0.15,**kw);print(m)
       for a,o in ((30,.035),(46,.022)):
           m=robot.goto(wp(a,.225,o),speed=.2,**kw);print(m)
       print(robot.drive(0.12,0,0))
   after: Success during the drive.
   why: Going less deep, or r at the handle's distance (3 cm more), lost the door. Flatter pitch could not reach this low.
4. B: slide under likewise, push_arc, back off, drive closer, push the upper part.
   before: Base 0.67 m before the hinge (0.36, z 0.985), pitch 42. Final push: 4 cm beyond the hinge, 16 cm above.
   code:
       p=robot.push_arc((0.36,0.016,0.985),85,axis='y',press=0.05)
       print(robot.goto((0.20,-0.01,1.14),pitch=50))
       print(robot.drive(0.1,0,0))
       m=robot.goto((0.40,-0.01,1.145),pitch=50,speed=0.15);print(m)
   after: Arc strained after 29° but the door stayed up; success on the push.
5. C: slide under from the side, swing up.
   before: Side edge y -0.03, hinge (.43, z .97). Hand 10 cm outside the edge, then 7 cm inside. a: degrees; then 20, 20, 12 more.
   code:
       print(robot.goto((.28,-.13,.95),pitch=15,yaw=90,roll=0))
       m=robot.goto((.275,0.045,.945)); print(m)
       for a in (20,25):
           m=robot.arc((.43,0,.97),a,axis='y',speed=.12); print(m)
   after: Blocked about 20° short of closed; door stayed up.
   why: Only 3 cm under at default speed left it flat.
6. C: hand out 13 cm sideways, round to the front, push the face just below the handle.
   before: Pushes to the hinge's x (.43), then 2.5 cm further.
   code:
       print(robot.goto((.16,-.05,1.065),pitch=5,yaw=45,roll=0))
       m=robot.goto((.27,0.0,1.065),pitch=2,yaw=28,roll=0); print(m)
       print(robot.goto((.43,.07,1.065)))
       print(robot.goto((.455,.075,1.065)))
   after: Success on the last push.
   why: Yaw 0 failed: too close, elbow fully bent.

### CoffeeSetupMug: grip the mug by rim, body or handle and set it under the spout
Scene: Five kitchens. Rim pinch (two): rim reachable from above, hand fits over the tray at pitch 60. Body grip (one): portafilter handle sticks out above the tray. Handle (two), handle toward the robot or to its right: A, spout only 2 cm above the mug; B, mug 9 cm wide (too wide to grip), portafilter handle above the tray, steam wand on the right.
Key: Keep the hand-to-mug offset of the grasp at the tray. Success came not at release but while backing off further or homing, so always retreat fully and home.
1. Drive the base back first.
   before: Mug 0.19-0.31 m ahead. Metres back, left, turn. Rim: also -0.32, -0.05. Body: to=(-0.25, 0.15), heading=-20. Handle A: 0.28 straight back; B: 0.47 (0.33 was not enough).
   code:
       print(robot.drive(-0.28,0.1,0))
   after: Mug 0.52-0.6 m ahead (B: handle 0.75 m).
   why: Too close, the needed poses were unreachable.
2. Rim: lower the half-open hand over the left (+y) wall, close, lift 5-7 cm.
   before: Rim centre (0.281, 0.133), height 1.013, radius 0.04. Target: centre x + 0.5 cm, y + 3.7 cm; 6 cm above, then 1.2-1.4 cm below the rim.
   code:
       print(robot.goto((0.286,0.170,1.07),pitch=60,yaw=0,roll=0,grip=0.5))
       mv=robot.goto((0.286,0.170,1.001),pitch=60,yaw=0,roll=0,speed=0.1);print(mv)
   after: Closed on about 0.8 cm.
   why: At roll 0 one finger goes inside the mug, one outside.
3. Rim: carry level over the tray, lower, open partly, draw off along the hand's tilt, back away, home.
   before: x, y: tray target + hand offset; z: pick height + 2.5 cm (4.5 in the other kitchen).
   code:
       mv=robot.goto((0.398,0.115,1.026),speed=0.05);print(mv)
       print(robot.gripper(0.4))
       print(robot.goto(by=(-0.035,0,0.0606),speed=0.1))
       print(robot.goto(by=(-0.15,0,0.08)))
       print(robot.home())
   after: Success 2-3 steps into homing.
4. Body: approach with open gripper at pitch 40, yaw -40, close, lift 7.5 cm; then turn flatter and more sideways, go in under the spout, lower 1.5 cm.
   before: Grasp from 11 cm back to the mug centre, 1 cm above mid-height, speed 0.12. Below: 11 cm before the spout, then spout (0.440, -0.105); 1.048: tray height + grip height above the mug's base.
   code:
       m1 = robot.goto((0.34, -0.05, 1.05), pitch=25, yaw=-50, roll=0, speed=0.12)
       m2 = robot.goto((0.440, -0.105, 1.048), pitch=25, yaw=-50, roll=0, speed=0.10)
   after: Open, back 12 cm along the yaw and 4 cm up, home: success while homing.
   why: Pitch 40, yaw -40 stopped 61 mm short, apparently on the portafilter handle; pitch 15 and 20 were unreachable.
5. Handle A: advance level on the handle's outer bar, close, lift 8.5 cm; turn to yaw 18 before the machine, slide in, lower 9 mm.
   before: H: bar from two views; y: 35°, roughly handle to mug; u: unit vector along it. g2: grasp point with the mug under the spout (g1: 12 cm before), offset rotated to y2 = 18, z grasp height + 7 cm: base just clears the tray.
   code:
       print(robot.goto(tuple(H-u*0.11+[0,0,0.02]),pitch=0,yaw=y,roll=0,grip=0.6))
       m=robot.goto(tuple(H+u*0.006),pitch=0,yaw=y,roll=0,speed=0.12);print(m)
       r=robot.goto(g2,pitch=0,yaw=y2,roll=0,speed=0.08);print(r)
   after: Mug under the spout.
   why: Grasp yaw 52 from farther right was blocked; tray reachable at yaw 15-25, not 0-10.
6. Handle B: narrow the fingers before the bar, push on, close, lift 10 cm. Drive the base 0.13 m forward with the mug between tray and portafilter handle heights, slide in, lower 1 cm.
   before: h: bar at mid-height; d: pointing direction at pitch 30, yaw 0; start 7 cm before h. y 0.066 centres the mug on the machine; last x just short of the steam wand.
   code:
       print(robot.gripper(0.22))
       mv=robot.goto(h+[0,-.003,0]+0.004*d,speed=0.08);print(mv)
       for x in (0.487,0.52):
           mv=robot.goto((x,0.066,1.046),speed=0.08);print(mv)
           if not mv.ok: break
   after: Grasp stopped 16 mm short but held; mug 4 cm short of the estimated spout was enough.
7. Handle: open partly, back out along the hand's direction, then farther back and up.
   before: A: t is the yaw in radians. B: open 0.25; back 9, 13, then 8 cm with 5 cm up.
   code:
       print(robot.gripper(0.45))
       print(robot.goto(by=(-0.16*math.cos(t),-0.16*math.sin(t),0.0),speed=0.15))
       print(robot.goto(by=(-0.08,0,0.03)))
   after: Success during the last move.
   why: The hand clearing the mug was most likely the last condition.

### NavigateKitchen: line up with the target, face it squarely, drive in
Scene: Start (0, 0), heading 0. The target's place decides the way: coffee machine on the counter ahead, 2.1 m left; dishwasher behind; sink in the opposite counter; sink in an island 2.6 m behind, reached by the aisle on its +y side.
Key: Success always came during the last approach drive, not when level side-on or 0.64 m from the counter edge. Goals that worked: 0.47 m from the coffee machine's centre, 0.6 m from the island sink's centre, 0.2 m before the opposite counter's edge.
1. Back off and turn left; for a target behind, turn 90 more.
   before: Metres forward, left, degrees left. Coffee machine: -0.3 and one turn.
   code:
       print(robot.drive(-0.5, 0, 90))
       print(robot.drive(0, 0, 90))
   after: Coffee machine and island sink can be measured from here.
2. Same counter: drive parallel until level, then face it while closing in.
   before: Base (-0.3, 0), heading 90. y: machine's centre; x 0.0: 0.47 m short of it.
   code:
       print(robot.drive(to=(-0.3, y), heading=90))
       print(robot.drive(to=(0.0, y), heading=0))
   after: Success.
3. Opposite counter: sidestep in front of the sink, locate it, drive in.
   before: Heading 180. yc: sink's middle; x -0.95: 0.2 m before the edge.
   code:
       print(robot.drive(to=(-0.95,yc),heading=180)); robot.look('all',tile=True)
   after: Success.
4. Island sink: shift into the aisle, drive until level while turning to it, go in.
   before: y 0.85: aisle line, 1.06 m from the sink's centre; x -2.65: its centre.
   code:
       d1 = robot.drive(to=(-0.505, 0.85), heading=-180)
           d2 = robot.drive(to=(-2.65, 0.85), heading=-90)
       print(robot.drive(0.45, 0, 0))
   after: Success.
5. Dishwasher, judged only from pictures: short drives toward it until the episode ends.
   before: Heading -180, dishwasher ahead, slightly right (negative left).
   code:
       print(robot.drive(forward=0.6, left=-0.1))
       print(robot.drive(forward=0.25, left=-0.15))
   after: Success in the second.

### OpenCabinet: two doors, arm arcs, then base turn about the hinge or push from inside
Scene: Four kitchens: upper cabinet, doors hinged at the outer edges, vertical handles 8-12 cm apart at the middle. Three used the base turn (needs free floor to swing); one pushed from inside instead.
Key: Arcs alone (50-65°) were not enough. Open both doors wider: turn the base about the same hinge by about 30° more, or push with the closed hand from inside. Success came while widening the second (right) door.
1. Grip the left handle from 0.66-0.7 m back.
   before: Heading 0, base near the handle's y. Handle x 0.406; targets 12 cm before it, then 1 cm past. Part open: the other handle is close.
   code:
       print(robot.goto((0.29, -0.005, 1.55), pitch=0, yaw=0, grip=0.6))
       print(robot.goto((0.415, -0.005, 1.55), pitch=0, yaw=0))
       g = robot.gripper('close')
   after: Holding about 2 cm.
   why: From 0.77 m the move was refused (arm almost straight).
2. Base turn: swing the door with two arcs, then the base.
   before: H_L: door's measured outer edge at grip height. Negative opens the left door, positive the right. a: largest second angle a dry run finds reachable (30 for 0.6 m doors, 35 for 0.45 m).
   code:
       H_L = (0.455, 0.450, 1.55)
       print('arc -30:', robot.arc(H_L, -30))
       print('arc', a, robot.arc(H_L, a))
       print('drive turn:', robot.drive(turn=-28, about=H_L[:2]))
   after: Hand yaw 60-65 after the arcs. The handle slipped out on the way; one door was about 85° open.
   why: The arm cannot reach much beyond 60-65°.
3. Open the gripper, back the base 25 cm off, home, park at the right handle; repeat mirrored.
   before: Base (-0.405, 0.392), heading -28. Last x: 0.69 m from the handle.
   code:
       print(robot.drive(to=(-0.65, 0.35)))
       print(robot.home())
       print(robot.drive(to=(-0.55, -0.10), heading=0))
       print(robot.drive(to=(-0.28, -0.10), heading=0))
   after: Success during the right door's base turn, even after its second arc stalled at 65°.
   why: Moving the hand away first was refused in two kitchens.
4. Push way: pull each door by two 25° arcs, right first; release, retreat 7 cm along the hand, drive clear. Then put the closed hand between the doors.
   before: Hinge x: door plane, 3 cm behind the handle. y 0.08: midway between the closed handles; x 0.14: inside the door edges.
   code:
       print(robot.goto((-0.10,0.08,1.56),pitch=0,yaw=0,roll=0,grip='close'))
       print(robot.goto((0.14,0.08,1.56),pitch=0,yaw=20,roll=0))
   after: Base about 0.86 m from the door plane.
   why: 25° more was out of reach.
5. Push the left door wider, then go back through the gap and push the right.
   before: Hinges y 0.575 and -0.42. Targets about 30 cm in front of the door plane, running towards the hinge; right door: mirrored, yaw -35, speed 0.15-0.2.
   code:
       for p,y in (((0.14,0.28,1.56),35),((0.10,0.44,1.56),35),((0.08,0.53,1.56),35)):
   after: Left nearly 90° open; success while pushing the right.

### OpenCabinet: single door, pull by the handle, then sweep it open from behind
Scene: One kitchen: upper door hinged on its right, handle near the left edge, another cabinet close to the hinge.
Key: The pull stalled at 60° without success. The closed gripper, set deep behind the door and swept round the hinge in 8° moves, succeeded past 68° (hand angle).
1. Pull the door by arcs of 30, 20, 15°, release, retreat, home.
   before: Base 0.7 m from the handle, handle held. H: hinge, x slightly deeper than the measured edge.
   code:
       H=(0.385,-0.46,1.54)
           m=robot.arc(H,30);print(m)
       print(robot.goto(by=(-0.05,0.03,-0.08)))
   after: Released, the door swung back to about 41°.
2. Take the closed gripper round the free edge, deep behind the door.
   before: Free edge (0.007, -0.033). From left of it to 14 cm deeper and 4 cm right of it.
   code:
       print(robot.goto((0.05,0.05,1.5),pitch=0,yaw=-90))
       print(robot.goto((0.15,-0.01,1.5),yaw=-95))
       m=robot.goto((0.15,-0.07,1.5),speed=0.1);print(m)
   after: Hand 0.47 m from the hinge.
   why: From near the edge, push_arc met nothing and a straight 22 cm push jammed.
3. Sweep round the hinge in 8° moves.
   before: r0, a0: hand's measured distance and angle round the hinge (0.47 m, 44°); a starts at a0.
   code:
           a+=8
           r=max(0.40,r0-0.002*(a-a0)); t=math.radians(a)
           q=(0.385-r*math.sin(t),-0.46+r*math.cos(t),1.5)
           try: m=robot.goto(q,pitch=0,yaw=-95-0.3*(a-a0))
   after: Success on the move from 68° to 76°.

### OpenDrawer: grip the bar handle, or hook it from above, and back the base straight away
Scene: Five kitchens, drawer under a counter, horizontal bar handle at z 0.74-0.76. The reachable hand pitch differed. In one, open-hand approaches with roll 90 failed three times (counter edge above the bar, bar a few cm from the drawer face): hook it, steps 4-5.
Key: Park square, 0.70-0.75 m behind the handle at its y (at 0.39-0.47 m the elbow blocked). Grip with roll 90 at speed 0.1-0.15, check holding, drive straight back with gripper closed until the episode ends; one pull of 15-25 cm was often not enough.
1. Way A: choose the pitch by dry runs, open the hand in front of the bar, move slowly onto it.
   before: hx, hy, hz: measured handle. Targets: 10 cm in front; then 1 cm short, 1 cm below.
   code:
       m1 = robot.goto((hx - 0.10, hy, hz), pitch=35, yaw=0, roll=90, grip='open')
       m = robot.goto((hx - 0.01, hy, hz - 0.01), pitch=35, yaw=0, roll=90, speed=0.1)
   after: Stops 2-4 cm short still held.
   why: Pitch 0-30 was often unreachable; 35, 42, 45 worked. Aiming 1.5 cm past the handle closed empty; then reopen and drive 4 cm closer.
2. Way B, tilted approach blocked by contact: back off, level the hand at handle height, go straight in.
   before: Handle (0.29, 0.587, 0.742). Targets with pitch: 16 cm before it; lowered; 7.5 cm before; at it.
   code:
       for q,pit in (((0.13,0.575,0.79),37),((0.13,0.587,0.745),8),((0.215,0.587,0.743),8),((0.292,0.587,0.743),8)):
           try: m=robot.goto(q,pitch=pit,yaw=0,roll=90,speed=0.15)
   after: Hand at the bar.
3. Close, pull if holding, repeat the pull.
   before: Fingers around the bar. -0.35: metres back.
   code:
       g = robot.gripper('close')
       if g.holding:
           d = robot.drive(forward=-0.35)
   after: Success during pull 1-3. With the base blocked after 25 cm, robot.goto(by=(-0.10, 0, 0)) finished it.
   why: A grip about 5 cm short of the bar slipped out.
4. Hook way: close the empty gripper, park about 0.64 m from the bar, go above the counter edge, slide down along the finger line behind the bar.
   before: Bar (0.222, 0.663, 0.76), drawer face x 0.262; x .248 is between. First point 16 cm before, 21 cm above the bar. pt(k): k metres back along the finger line; P=58.
   code:
       def pt(k,x=.250,z=.757): return (x-k*math.cos(math.radians(P)),.663,z+k*math.sin(math.radians(P)))
       print(robot.goto((0.06,.663,.97),pitch=P,yaw=0,roll=0))
       a=robot.goto(pt(.10,x=.248,z=.758),pitch=P,yaw=0,roll=0);print(a)
       b=robot.goto(pt(0,x=.248,z=.758),pitch=P,yaw=0,roll=0,speed=0.1);print(b)
   after: Fingertips behind the bar, between its posts.
5. Push the hook deeper, drive back twice, arm still.
   before: by: 4 mm towards the drawer, 12 mm down.
   code:
       print(robot.goto(by=(0.004,0,-0.012),speed=0.1))
       print(robot.drive(forward=-0.15,left=0,turn=0))
       print(robot.drive(forward=-0.3,left=0,turn=0))
   after: Success during the second drive.

### OpenStandMixerHead: push the free end up in an arc about the hinge with a closed hand
Scene: Five kitchens, mixer side-on: free end (nose) at +y, hinge at -y, hinge line along x. They differed in how the hand could get under the nose.
Key: Closed fingers under or beside the nose, then push_arc, axis='x', positive angle; no button needed. 80° ended the episode; 60-65° needed a further move.
1. Way A, from the front, pitched (both 80° successes): back up, come down in front of the head, slide under slowly.
   before: Lower front edge (0.271, 0.14, 1.155), 2 cm inside the free end. Points: 12 cm in front, 11 above; 4.5 cm in front; 2.7 cm below the edge.
   code:
       print(robot.drive(-0.12,0,0))
       print(robot.goto((0.15,0.14,1.27),pitch=35,yaw=0,roll=0,grip='close'))
       print(robot.goto((0.225,0.14,1.15),pitch=35))
       m=robot.goto((0.272,0.14,1.128),pitch=30,speed=0.12);print(m)
   after: Hand 2-5 cm below the edge.
   why: From the start a level hand mostly could not get under; further back, pitch 20-50 could.
2. Way B, level reach possible: slide in from the front without a base move. Way C, space beyond the nose free: slide in from there.
   before: B: under = 22 cm from the hinge towards the nose, 1 cm below it. C: nose (0.37, 0.04, 1.15); from 10 cm outside to 2 cm past it, 4 cm below.
   code:
       print('move under:', robot.goto(under, pitch=0, yaw=0))
       m1 = robot.goto((0.37, 0.14, 1.11), pitch=0, yaw=-90, roll=0, grip='close')
       m2 = robot.goto((0.37, 0.02, 1.11), pitch=0, yaw=-90, roll=0)
   after: 14-20 mm short; the push still worked, so do not stop on m1.ok.
3. Way D, hand stops 5-8 cm away beside the nose: move the base, then push from beside.
   before: Nose (0.34, 0.147, 1.20). Base 25 cm back, 15 left; hand 7 cm beyond the tip, 6 below.
   code:
       d = robot.drive(-0.25, 0.15, 0)
       m1 = robot.goto((0.340, 0.220, 1.140), pitch=30, yaw=0)
   after: 24 mm short but low enough.
   why: Sliding under was blocked.
4. Push up, preferably 80°.
   before: Center: x at the fingers, y 19-31 cm from the hand towards -y, z about the head's lower edge.
   code:
       print(robot.push_arc((0.27,-0.05,1.16),80,axis='x'))
   after: Success during the 80° push.
   why: Centers 7-15 cm off still raised the head.
5. No success: nudge towards the hinge, back off (C: backing off alone). If that fails (B), return and push past the hinge.
   before: by in metres. goto point: 6 cm to the nose side of the hinge, 25 cm above it.
   code:
       m1 = robot.goto(by=(0, -0.06, -0.02))
       m2 = robot.goto(by=(0, 0.15, 0.05))
       print(robot.goto((0.43, 0.06, 1.36), pitch=0, yaw=0, roll=0))
       print(robot.goto(by=(0.0, -0.10, 0.0)))
   after: Success while backing off (C, D) or during the last push (B).

### PickPlaceCounterToCabinet: low, flat object, gripped from above, base not moved
Scene: Ladle, banana, dish brush or sponge on the counter in arm's reach; cabinet or shelf already open, shelf z 1.41-1.48. The pitch reachable over the shelf differed.
Key: Rise in front of the shelf tilting the hand to 45 or less, enter 10-14 cm above the shelf, release 3-10 cm above it, withdraw far. Success came only during the withdrawal.
1. Hover, measure again, descend, close, lift 12-15 cm.
   before: bx, by, bz: measured centre; on_z: counter height; -39: re-measured grip yaw.
   code:
       m1 = robot.goto((bx, by, bz + 0.12), pitch=90, yaw=brush.grip_yaw, grip='open')
       brush2 = robot.measure(brush)
       m_down = robot.goto((bx, by, brush2.on_z), pitch=90, yaw=-39)
       g = robot.gripper('close')
   after: Holding.
   why: Re-measuring moved the centre 2.5 cm. The sponge slipped at z 0.935, held at 0.922 (counter 0.93).
2. Way A, tilted (ladle 45, banana 35): rise, go in, lower.
   before: Shelf z 1.43, edge x 0.38-0.41. x: 13-16 cm before the edge, then 10 behind; z: 12, 10, 3 cm above the shelf; last number: pitch.
   code:
       ("up", (0.25, -0.20, 1.55), 45),
       ("in", (0.50, -0.20, 1.53), 45),
       ("down", (0.50, -0.20, 1.46), 45),
   after: Object over the shelf.
   why: Choose the pitch by dry runs inside: ladle 70-90 and banana 45-60 were out of reach.
3. Way B, level (brush roll 90, sponge roll 0): straight in, lower.
   before: Shelf z 1.48. x: at the opening, then 18 cm in; z: 14, then 8 cm above the shelf.
   code:
       m1 = robot.goto((0.44, -0.20, 1.62), pitch=0, yaw=0, roll=90)
       m2 = robot.goto((0.62, -0.20, 1.62), pitch=0, yaw=0, roll=90)
       m3 = robot.goto((0.62, -0.20, 1.56), pitch=0, yaw=0, roll=90)
   after: 2 cm short was good enough.
   why: Entering at 8 cm was blocked.
4. Open and back out in front of the cabinet.
   before: x 0.36: 26 cm back at entry height.
   code:
       g = robot.gripper('open')
       m4 = robot.goto((0.36, -0.20, 1.62), pitch=0, yaw=0, roll=90)
   after: Success 22-26 steps after opening. The banana needed 15 cm more after the first 10.

### PickPlaceCounterToCabinet: tall upright bottle into a barely higher opening
Scene: 25.5 cm spray bottle on the counter (z 0.925); open cabinet, opening about 27 cm high (shelf z 1.407, edge x 0.403).
Key: Grip from the front, keep the bottle upright, slide in slowly at an exact height, 1 cm or less free above and below: hand z 1.494 worked, 1.566 and 1.484 were blocked. Success came while backing out.
1. Back the base off in line with the bottle, grip from the front, lift 5 cm.
   before: Bottle (0.377, -0.195). Base 63 cm short of it. Hand 12 cm before, then 1 cm past its centre, 8 cm above the counter; p = 30.
   code:
       print(robot.drive(to=(-0.25,-0.2),heading=0))
       print(robot.goto((0.26,-0.2,1.065),pitch=30,yaw=0,roll=0,grip='open'))
       m=robot.goto((.388,-.197,1.005),pitch=p,yaw=0,roll=0,speed=.12);print(m);break
       g=robot.gripper('close');print(g)
   after: Held.
   why: Low poses were out of reach from the start, as was pitch 0-20.
2. Pull back, raise in front of the cabinet, drive forward.
   before: Last pose 22 cm before the edge, 16 above the shelf.
   code:
       for q in [(.2,-.18,1.10),(.18,-.15,1.57)]:
       m=robot.goto(q,pitch=30,yaw=0,roll=0);print(m)
       print(robot.drive(forward=0.22))
   after: Blocked 6 cm early; good enough.
   why: Poses inside were out of reach before.
3. Set height and pitch before the opening, slide in by short slow moves.
   before: 1.4935: shelf + 8 cm grasp height + under 1 cm. 32.5: 30 plus lean correction. servo: slow goto repeated with the remaining error added, to 3 mm and 0.8 deg. x: to 12.5 cm behind the edge.
   code:
       ok=servo(.33,1.4935,32.5);print(ok)
       for x in(.365,.40,.44,.49,.53):
       m=robot.goto((x,-.13,1.494),pitch=32.5,yaw=0,roll=0,speed=.07);print(m)
       if not m.ok or m.blocked: break
   after: Inside without contact.
   why: Measure the shelf top exactly: 7 mm of error blocked an entry.
4. Lower 1 cm, open, back out along the hand axis, then further.
   before: c, s_: cosine, sine of 32.5 deg; last pose 15 cm before the edge.
   code:
       print(robot.goto((.528,-.13,1.487),speed=.05))
       print(robot.gripper('open'))
       print(robot.goto(by=(-.03*c,0,.03*s_),speed=.08))
       print(robot.goto(by=(-.09,0,.02),speed=.12))
       print(robot.goto((.25,-.13,1.53)))
   after: Success during the last retreat.

### PickPlaceCounterToStove: object from a plate into a pan
Scene: Object on a plate beside a pan on the stove. Stick, mushroom, carrot, garlic: no depth from the start, so drive sideways. Tomato (7.5 cm, gripper opens 8 cm): in reach, never any depth. Garlic: pan too far for a vertical gripper. Carrot: raised arm blocked.
Key: Locate well, grip from above, release low over the pan centre, take the hand well away. Success came never at release or lift, but 11-12 steps into home() or while the base drove back.
1. No depth: drive sideways towards the object, measure.
   before: -0.35: metres to the right.
   code:
       d = robot.drive(0, -0.35, 0)
       carrot = robot.measure('carrot')
       pan = robot.measure('pan')
   after: Centre, top, on_z, grip_yaw known.
   why: With depth on only 24-40% of the pan its centre was once 8 cm off: use the same pixel in two views.
2. Hover 10-12 cm above, correct x, y, go down, grip lightly, lift.
   before: cx, cy: object centre; hand open.
   code:
       m2 = robot.goto((cx, cy, carrot.on_z), pitch=90, yaw=carrot.grip_yaw)
       g = robot.gripper('light')
       m3 = robot.goto(by=(0, 0, 0.15))
   after: Holding.
3. Object nearly gripper-wide: locate it from pixels in two views, re-centre from close wrist pictures, descend slowly, close.
   before: Target at mid-height; yaw 40: across the narrowest width.
   code:
       m=robot.goto((0.324,0.4045,0.952),pitch=90,yaw=40,grip='open',speed=.08);print(m)
   after: 2 cm high, but held.
   why: Only millimetres to spare.
4. Pan in reach: carry over its centre, lower, open.
   before: px, py: pan centre.
   code:
       m4 = robot.goto((px, py, pan.top + 0.15), pitch=90, yaw=carrot.grip_yaw)
       m5 = robot.goto((px, py, pan.top + 0.04), pitch=90, yaw=carrot.grip_yaw)
       g2 = robot.gripper('open')
   after: Released.
5. Pan too far at pitch 90: drive in front of it, tilt the gripper, open.
   before: Pan (0.768, 0.105). above_pan, drop_pan: 0.12, 0.04 above its top. chosen_pitch 60: first of 60, 45, 30 reached in dry runs.
   code:
       d = robot.drive(to=(0.0, 0.10), heading=0)
       print("Move above:", robot.goto(above_pan, pitch=chosen_pitch, yaw=0))
       print("Move drop:", robot.goto(drop_pan, pitch=chosen_pitch, yaw=0))
   after: Over the pan centre.
6. Lift 15-18 cm, go home; if both are blocked, drive back instead.
   before: Hand empty. -0.25: metres back.
   code:
       print("Lift:", robot.goto(by=(0, 0, 0.15)))
       print("Home:", robot.home())
       d = robot.drive(-0.25, 0, 0)
   after: Success during home or the drive.
   why: Retrying blocked moves cost 120 steps.

### PickPlaceDrawerToCounter: long or half-hidden object from an open drawer
Scene: Object flat in the open drawer, partly under or beyond the counter's front edge (top z about 0.92). If a part in front of the edge can be gripped (cup handle, hinge end of tongs), grip there and pull back before lifting. If only the middle can be gripped and it is under the edge (rolling pin, spoon), draw the drawer out first.
Key: Grasp nearly vertically (pitch 80-90) clear of the counter edge, base far enough back and in line with the object. Reaches tilted under the edge (pitch 52, 68) were blocked and pushed the drawer in about 10 cm. Success came neither at release nor after a 10-15 cm lift, but while the empty arm then moved back or home.
1. Hand up out of the drawer, then base in line with the object, 0.4-0.6 m behind the grasp.
   before: Tongs: x -0.33 is 0.6 m behind the grasp, y -0.42 its y.
   code:
       print(robot.goto(by=(0,0,.15)))
       print(robot.drive(to=(-0.33,-0.42),heading=0))
   after: Base in line; measure again.
   why: From too close or off to the side, descents stopped 3-6 cm high or at wrist limits. The cup needed no drive.
2. Middle under the edge: pull the drawer out with closed fingers behind its front panel.
   before: Pin, base backed 0.3 m. x .262: 5 cm beyond the panel's inner edge; y near the handle's; .722: 5 cm below the panel top; .785: height where the descent stopped.
   code:
       print(robot.goto((.262,-.13,.90),pitch=88,yaw=0,roll=0,grip='close'))
       m=robot.goto((.262,-.13,.722),speed=.15);print(m)
       m=robot.goto(xyz=(.12,-.13,.785),speed=.12);print(m)
       print(robot.goto((.05,-.13,.785),speed=.12))
   after: Pin 11 cm nearer, middle clear of the edge. Raise the hand, measure again.
3. Go above the grip point, descend slowly along the object's yaw, close.
   before: Spoon, hand open. g: grip point, yaw: along the object; 0.76: 7 cm above; 0.692: drawer-bottom height.
   code:
       print(robot.goto((g[0],g[1],0.76),pitch=88,yaw=yaw,roll=0))
       print(robot.goto((g[0],g[1],0.692),speed=0.12))
       G=robot.gripper('close');print(G)
   after: Holding. Whisk, tongs: fingers 0.5 cm above the floor, tongs 2 cm from the hinge end. Pin: mid-height.
4. If the object still reaches under the counter, pull back before lifting.
   before: Tongs held, head 12 cm under the counter; 14 cm back in all. Cup: 12 cm back, 2 cm up, then lift.
   code:
       print(robot.goto(by=(0,0,.035),speed=0.12))
       print(robot.goto(by=(-.09,0,.03),speed=0.12))
   after: Object clear of the edge; lift 20 cm.
5. Carry high to a free spot 11-13 cm past the edge, lower slowly.
   before: Pin held, counter edge x .34. z: 13 cm, then 2 cm above the counter; higher for what hangs below the hand (cup: 7 cm).
   code:
       print(robot.goto((.42,.03,1.05)))
       m=robot.goto((.45,.03,.942),speed=.08);print(m)
   after: Object just above the counter.
   why: If the spot is out of reach, raise in front of the edge, then drive forward (spoon: 0.19 m).
6. Open, lift 10 cm, send the arm home.
   before: Object at the counter.
   code:
       print(robot.gripper(.8))
       print(robot.goto(by=(0,0,.1)))
       print(robot.home())
   after: Success during the move home (tongs: while moving 20 cm back, 8 cm up).
   why: Waiting after the lift did not end the episode.

### PickPlaceSinkToCounter: object from sink to plate
Scene: Object open in the sink, plate on the counter (z 0.92-0.94). Low objects (orange, steak, mango, broccoli) 0.46-0.7 m ahead, or an upright 15 cm milk carton. Plate 0.55-0.68 m to the right, or left beyond the carton's reach: drive sideways. Broccoli's plate, 0.57 m left, was within reach.
Key: Vertical grasp: low objects near the sink floor with a light grip, the carton near its top with the hand turned 45°. Lift to z 1.05 or more, release low over the plate. Success never came at release or the rise, but 6-18 steps into home().
1. Low object: hover open 10 cm above its top, measure again, descend, grip lightly.
   before: ox, oy, yaw, o2: new measurement; on_z: surface under the object. Grasp 5 mm above it (orange), 1 cm (broccoli), at on_z (thin steak, 2.5 cm high mango).
   code:
       grasp_z = o2.on_z + 0.005
       m2 = robot.goto((ox, oy, grasp_z), pitch=90, yaw=yaw)
       g = robot.gripper('light')
   after: Holding, 5-7 cm wide.
   why: Measuring again turned the mango's yaw by 10°. The 0.7 cm steak gave no depth from above; use the measurement from home.
2. Carton: hover 13 cm above the top at measured grip yaw + 45°, centre by wrist picture, descend, close fully.
   before: tx, ty: carton centre from the wrist picture; 0.76: 6 cm below the top; yaw -3: grip yaw -48 + 45.
   code:
       m2 = robot.goto((tx, ty, 0.76), pitch=90, yaw=-3)
       g = robot.gripper('close')
   after: Descent blocked 1.7 cm below the top, but the grip held.
   why: At the measured yaw the hand was blocked 6 cm above the top and closed empty.
3. Lift straight up; if BLOCKED, pull back toward the robot while rising.
   before: 1.05: about 11 cm above the plate. Second line, steak blocked at z 0.84: x 0.58 is 8 cm nearer the base, y and yaw unchanged.
   code:
       m3 = robot.goto((ox, oy, 1.05), pitch=90, yaw=yaw)
       m_lift = robot.goto((0.58, -0.172, 1.06), pitch=90, yaw=-61)
   after: Clear of the sink, still holding.
   why: If the hand ends tilted, a goto at z 1.1, pitch=90, roll=0 sets it upright. Carton: draw 13 cm in at z 1.15 before driving.
4. Plate out of reach: drive sideways, object held high.
   before: Heading 0. dy: plate y minus base y; 0.35-0.45 m was enough.
   code:
       dr = robot.drive(0, dy, 0)
   after: Plate 0.32-0.48 m ahead.
5. Locate the plate from its pixel on a known height.
   before: cx, cy: centre of the plate in the right picture (left picture if it is on the left); 0.953: counter height + 1 cm.
   code:
       plate_spot = robot.to_world('right', (cx, cy), z=0.953)
   after: Plate centre px, py, pz known.
   why: measure() on the plate often lacked depth or was 10 cm off.
6. Hover 12 cm above the plate, lower to 2.4-4.5 cm, open, rise to 15 cm, home.
   before: Low object held. Carton: hover 22.5 cm, release 14 cm above the plate, speed 0.10, as it hangs 13.4 cm below the grasp.
   code:
       print('Move over plate:', robot.goto((px, py, pz + 0.12), pitch=90))
       print('Lower:', robot.goto((px, py, pz + 0.03), pitch=90))
       print('Open:', robot.gripper('open'))
       print('Lift:', robot.goto((px, py, pz + 0.15), pitch=90))
       print('Home:', robot.home())
   after: Success during home().

### PickPlaceToasterToCounter: toast to plate, hand pitch by free space
Scene: Toast sticks out of the toaster, plate nearer the robot. A: free above: pitch 90. B: pitch 90 blocked, front free: pitch 20. C: cabinet above, toast's long side pointing away from the robot: 5 cm above the rim, pitch 60 (C1); only 1 cm, narrow gripper, pitch 50 (C2).
Key: Free the toast fully before moving sideways, release low over the plate, then retreat well clear: success came only 5-18 steps into the move after the first rise or retreat.
1. A: locate the toast top from 12 cm above, grip 2.5 cm below it, lift straight up.
   before: tx, ty, tz: toast top, from the same point in the right and wrist pictures.
   code:
       m2 = robot.goto((tx, ty, tz - 0.025), pitch=90, yaw=0)
       g = robot.gripper('close')
       m3 = robot.goto((tx, ty, tz + 0.12), pitch=90, yaw=0)
   after: Holding about 2.1 cm.
   why: From home the two views disagreed by 30-41 mm, from above by 3 mm.
2. B: open hand level in front, forward around the toast, close, lift.
   before: Toast point (0.531, -0.164, 1.165), toaster top z 1.127. Start 13 cm short, end 2 cm short, lift to 12 cm above the toaster.
   code:
       m1 = robot.goto((0.40, -0.155, 1.18), pitch=20, yaw=0, grip='open')
       m2 = robot.goto((0.51, -0.155, 1.18), pitch=20, yaw=0)
       g = robot.gripper('close')
       m3 = robot.goto((0.51, -0.155, 1.25), pitch=20, yaw=0)
   after: Holding 1.9-2.5 cm.
   why: At pitch 55 the lift stopped 53 mm short and the toast slipped out.
3. A, B: carry over the plate, lower, open, rise 12-15 cm, home.
   before: px, py: plate centre. B: 28, then 9 cm above the plate (other kitchen 5); p: 75. A: pitch 90 throughout, 12 cm above the plate, as toast hangs 10 cm below the grasp.
   code:
       m_over = robot.goto((px, py, 1.22), pitch=45, yaw=0)
       m_down = robot.goto((px, py, 1.03), pitch=p, yaw=0)
       g_open = robot.gripper('open')
       m_lift = robot.goto(by=(0, 0, 0.12))
       h = robot.home()
   after: Success during homing.
   why: B: pitch 45 was out of reach that low.
4. C1: grip near mid-length, 2 cm above the rim, lift 9 cm, back out 20 cm.
   before: Pitch 60. Toast x 0.56-0.68, rim z 1.105.
   code:
       m=robot.goto((0.615,-0.140,1.122),speed=0.12);print(m)
       g=robot.gripper('close');print(g)
       m=robot.goto(by=(0,0,0.09),speed=0.12);print(m)
       m=robot.goto((0.40,-0.14,1.27),pitch=50,yaw=0);print(m)
   after: Toast clear.
   why: Tilting to 45 over the toaster was blocked.
5. C2: pinch the front of the top edge, lift slowly, level the hand while rising, then 4 cm up and 16 cm back at pitch 20.
   before: Near top corner (0.546, 0.044, 1.121); hand 2 cm above the top, grip=0.29 (0.38 stopped 15 mm too high). Grasp 2.5 cm past the corner, 1.5 cm below the top.
   code:
       m=robot.goto((0.57,0.042,1.107),pitch=50,yaw=0,speed=0.1);print(m)
       g=robot.gripper('close');print(g)
       m=robot.goto(by=(0,0,0.05),speed=0.08);print(m)
       for z,p in ((1.165,40),(1.18,32),(1.20,24),(1.215,20)):
           m=robot.goto((0.56,0.043,z),pitch=p,yaw=0,speed=0.12);print(m)
   after: Toast freed.
   why: At pitch 50 the hand stuck under the cabinet.
6. C: back the base up, turn the toast on its side, lower, open, back out, home.
   before: C2: plate top z 0.944, centre x 0.330; release 4 cm above, 2 cm short. C1: turn first (pitch 41.6, yaw 48, roll 59), drive back 0.15 m, release 7 cm above.
   code:
       print(robot.drive(forward=-0.2))
       m=robot.goto((0.312,-0.158,0.988),pitch=35,yaw=0,roll=90,speed=0.12);print(m)
       print(robot.gripper(0.6))
       print(robot.goto(by=(-0.10,0,0.07)))
       print(robot.home())
   after: Success 10-18 steps after the retreat.
   why: Low poses were out of reach before. Toast sticks out ahead of the fingers, so aim short.

### SlideDishwasherRack: pull the rack out, or push a partly extended one in
Scene: Pull, front edge at x 0.31-0.36: A door open, hand down, base 0.69 m before the edge; B door part-way down, rail reachable above it, hand at 45°, base left of the door; C counter overhangs the wire. Push, rack front at x 0.20-0.23: D door half open, 16 cm gap to the rack, base pushes; E door open, arm pushes.
Key: Pull: grip the edge, move slowly straight back at constant height, base still. If the grip slips, hook closed fingers behind the wire. B: do not lower the door first (moved 2°, cost 120 steps). Push: closed hand at about rim height near mid-width, straight in until the episode ends; the first push was not enough. Success came during the motion.
1. A: open hand from 6 cm above the edge to 3 cm below it, close, pull 35 cm.
   before: Edge middle (0.309, -0.500, 0.599).
   code:
       m1 = robot.goto((0.280, -0.500, 0.57), pitch=85, yaw=90)
       g = robot.gripper('close')
       m2 = robot.goto(by=(-0.35, 0, 0), speed=0.15)
   after: Success.
2. B: go in diagonally, close, pull 23 cm.
   before: Rail x 0.31, z 0.645; start 6 cm nearer and higher.
   code:
       m=robot.goto((.25,-.36,.71),pitch=45,yaw=0,roll=90,grip=0.55);print(m)
       m=robot.goto((.314,-.36,.645),pitch=45,yaw=0,roll=90);print(m)
       g=robot.gripper('close');print(g)
       print(robot.goto((.08,-.36,.65),speed=.2)); print(robot.state())
   after: Success.
   why: Roll 90 puts one finger above and behind the rail, the other below and in front.
3. C: pinch the wire (pitch 30, roll 90) and pull in 10 cm stages; when it slips, hook from behind with closed fingers.
   before: Slipped 8 cm out, clear of the counter. Wire re-measured at x 0.28, z 0.717. Points: 2 cm behind, 5 above; 3 behind, 3 below.
   code:
       print(robot.goto((.298,-.46,.77),pitch=78,yaw=0,roll=0))
       m=robot.goto((.312,-.46,.685),speed=.15);print(m)
       m=robot.goto(by=(-.15,0,0),speed=.15);print(m)
   after: Success 7 steps into the pull.
   why: A hook does not depend on grip.
4. D: base 0.73 m behind the gap, closed fingers down into it, then short forward drives, arm held.
   before: x .115: 8 cm past the door edge; z .635: rim height; rim 9 cm ahead. f: metres; then three more of .04.
   code:
       m=robot.goto((.115,-.42,.635),speed=.12);print(m)
       for f in (.12,.08,.06):
       d=robot.drive(forward=f);print(d,robot.state().at)
   after: Success after about 0.31 m.
   why: Pitch 50 at rim height needs the hand 0.66-0.78 m ahead of the base.
5. E: base back 0.25 m; push hand-down, back off 9 cm, push deeper tilting to 45 in the same move.
   before: Rack front x 0.226, rim z 0.560; start 7 cm in front.
   code:
       m1 = robot.goto((0.16, -0.40, 0.55), pitch=90, yaw=0, roll=0, grip='close')
       m2 = robot.goto((0.45, -0.40, 0.55), pitch=90, yaw=0, roll=0)
       m0 = robot.goto((0.26, -0.40, 0.55), pitch=90, yaw=0, roll=0)
       m = robot.goto((0.50, -0.40, 0.55), pitch=45, yaw=0, roll=0)
   after: First push blocked at x 0.348; success in the tilted push.
   why: Pitch 90 cannot reach x 0.50; pitch 45 can, but not 0.35, so make no stop there.

### TurnOffStove: grip the knob, turn by yaw (from above) or roll (upright front)
Scene: A) Two kitchens, knobs reachable from above, bar 35° or 77° counter-clockwise of off. B) Two kitchens, upright front, knobs at z 0.84-0.85: level hand. C) Upright front, z 0.815, reachable only at pitch 40.
Key: Grip with room left to turn, then turn in place: A lowers yaw to 0 or slightly past; B raises roll from 35 or 90 to 175-180; C raises roll from -20 to 35, twice. Success comes during the turn, knob held.
1. A: descend from 8-14 cm above, grip, lower yaw
   before: (0.253, 0.212): knob centre; z 0.935: 1 cm above the knob; yaw 77: bar's angle.
   code:
       m=robot.goto((0.253,0.212,0.935),pitch=90,yaw=77,roll=0,grip=0.5,speed=0.12);print(m)
       g=robot.gripper('close');print(g)
           for y in (50,25,0,-8):
               print(robot.goto(m.at if y==99 else (0.253,0.212,0.935),pitch=90,yaw=y,roll=0))
   after: Success between yaw 28 and 0.
   why: Fingers must close across the bar.
2. B, C: back the base until dry runs reach the knob
   before: -0.08: metres backwards. End 0.47 m from the knob (B) or 0.65 m (C).
   code:
       d = robot.drive(-0.08, 0, 0)
   after: 
   why: B failed at 0.33-0.39 m, C at 0.35-0.55.
3. B: grip level, raise roll in stages
   before: Hand 7 cm in front. 0.215: knob face; y, z: centre; roll 35: knob's angle in the wrist picture.
   code:
       m2 = robot.goto((0.215, y, z), pitch=0, yaw=0, roll=35)
       g = robot.gripper('close')
           for r in [90, 135, 175]:
               m = robot.goto(roll=r)
   after: Success between roll 126 and 180.
   why: Carry on if the finger gap shrinks or a joint limit is reported. Turning at pitch 60 blocked.
4. C: grip along the 40° line, turn, release, back out; repeat
   before: x, y, z: knob; pre: 6 cm back along the line, open hand, roll -20.
   code:
       m1 = robot.goto((x - 0.01, y, z), pitch=40, yaw=0, roll=-20)
       g = robot.gripper('close')
       m2 = robot.goto(roll=35)
       robot.gripper('open')
       robot.goto(pre, pitch=40, yaw=0, roll=-20)
   after: Second turn succeeded.
   why: From grips at roll 0 turns blocked.

### TurnOnElectricKettle: press the lever from the side, under the handle
Scene: Five kitchens, no driving. Lever: small tab low on the right side (-y), handle usually 3-6 cm above it. Reachable hand angles differed.
Key: Triangulate the lever from two views. Slip the closed gripper under the handle, press slowly straight down to 1.5-3 cm below the lever. Choose the angle by dry runs of staging and pressed poses: yaw 90 with pitch 0, 40 or 45; or diagonal, pitch 30 yaw 45 or pitch 45 yaw 60. Yaw 0 failed.
1. Yaw 90: stage outside, move in, press
   before: lx, ly, lz: lever. Stage 10 cm outside, 1.2 cm above (pitch 40-45: 10-15 cm outside, 11-15 cm above); then 8 mm short; then 3 cm below.
   code:
       m1 = robot.goto((lx, -0.22, lz + 0.012), pitch=0, yaw=90, grip='close')
       m2 = robot.goto((lx, ly - 0.008, lz + 0.012), pitch=0, yaw=90, speed=0.1)
       m3 = robot.goto((lx, ly - 0.008, lz - 0.030), pitch=0, yaw=90, speed=0.1)
   after: Success during the press. If it stops short, push again to 4 cm below.
   why: The handle blocks a straight descent.
2. Or diagonal: the same
   before: Closed hand staged 4 cm back in x and y, 3 cm above.
   code:
       m2 = robot.goto((lx - 0.006, ly - 0.006, lz + 0.015), pitch=30, yaw=45, speed=0.1)
       m3 = robot.goto((lx - 0.006, ly - 0.006, lz - 0.025), pitch=30, yaw=45, speed=0.05)
   after: Success during the press.

### TurnOnMicrowave: press start with the closed gripper, then back well away
Scene: Keypad facing the robot. Start's place on it differed: find it in the pictures, triangulate from two views. In one kitchen level poses failed dry runs: back up 0.20 m and keep pitch 10.
Key: Push straight in, aiming 1.5-2 cm behind the button, then pull straight back 16-22 cm. Success came only during the retreat; 10 cm was not enough in one kitchen.
1. Line up, press slowly, pull back
   before: Closed hand 10-16 cm in front. sy, sz: button; its x is 0.325. Targets: 4.5 cm in front, 2 cm beyond, 20 cm in front.
   code:
       robot.goto((0.28, sy, sz), pitch=0, yaw=0, roll=0)
       robot.goto((0.345, sy, sz), pitch=0, yaw=0, roll=0, speed=0.08)
       robot.goto((0.12, sy, sz), pitch=0, yaw=0, roll=0)
   after: Success about 15 steps into the retreat.
   why: The press stops 26-35 mm short; that shows contact.

### TurnOnSinkFaucet: push the lever sideways from the gap, or grip, arc and pull it
Scene: Five kitchens, short upright lever, moved to -y. Push from the gap between body and lever: A) gap 3.5 cm; B) 6 cm; C) lever tilted 50° toward the robot, spout close. Grip with free space on the lever's right (-y): D) one grip; E) thin rod that slipped.
Key: Push: closed fingers in the gap, then 6-8 cm in -y, 1 cm down. Grip: arc toward the robot about the lever's foot, then pull 5-6 cm right, still gripping. Success came during the sideways move. In C gripped pulls slipped; in D closed-hand pushes were blocked.
1. A: enter from the front, push
   before: Base 0.70 m short of the lever. P: in the gap, 2 cm from the lever, mid-height; y: 30. Closed hand 13 cm back along its pointing direction.
   code:
       A=dict(pitch=20,yaw=y,roll=90)
       m=robot.goto(tuple(P),speed=0.15,**A);print(m)
       print(robot.goto(by=(0,-0.06,-0.01),speed=0.15,**A))
   after: Success.
   why: Roll 90 keeps the hand clear of the spout.
2. B: lower in from above, push
   before: Closed hand moved over the outside, then over the gap, then into it at lever-tip height.
   code:
       A=dict(pitch=42,yaw=90,roll=0)
       print(robot.goto(by=(0,-0.08,-0.012),speed=.12,**A))
   after: Success.
   why: Pitch 60 was blocked 5.4 cm too high.
3. C: enter from the front beside the lever, sweep
   before: Tip (0.779, -0.144, 1.042). P: 2-3 cm beyond it, 3 cm to +y, 1-2 cm below; Q: 7.5 cm further in -y.
   code:
       C=dict(pitch=22,yaw=25,roll=-78)
       P=(0.803,-0.110,1.028);Q=(0.803,-0.185,1.018)
       m=robot.goto(P,**C);print(m)
       if m.at[1]>-0.125: print(robot.goto(Q,**C))
   after: Success.
   why: The check confirms the hand is on the +y side of the tip.
4. D, E: grip from the right, arc toward the robot
   before: Open hand 6.5 cm right. target: lever, 3-4 cm above its foot; pivot: foot; ang -75 (D) or -60, then -20 (E).
   code:
       m2 = robot.goto(target, pitch=20, yaw=90, roll=0, speed=0.1)
       g = robot.gripper('close')
       a1 = robot.arc(pivot, ang, axis='y', speed=0.08)
   after: Roll about -75, near a joint limit.
5. D: pull 5 cm right with less roll
   before: Still gripping, first moved 3 cm nearer and lower at these angles.
   code:
       m2 = robot.goto((0.625, -0.095, 0.970), pitch=15, yaw=75, roll=-50, speed=0.1)
   after: Success.
   why: The pull at roll -76 was unreachable.
6. E: regrip at roll 0, arc again, pull
   before: Open hand back on the tilted lever, pitch 20, yaw 90.
   code:
       g1 = robot.gripper('close')
       a1 = robot.arc(pivot, -50, axis='y', speed=0.12)
       m1 = robot.goto(by=(0.0, -0.06, -0.01), speed=0.15)
   after: Success.
   why: Pulling near the joint limit, or after a regrip without a fresh arc, slipped.
