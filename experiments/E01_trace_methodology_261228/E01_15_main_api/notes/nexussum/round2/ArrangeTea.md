This is a summary of earlier episodes, done with the same tools in other kitchens. All of them ended in success. Their tasks are not yours: a part of it may show how to do one part of yours. Layouts, appliances and all positions can differ. In each card, "before" says what the numbers of the code mean, so that you can put in your own.

### CloseBlenderLid: carry the lid by its knob, lower until it bears, release, clear the hand
Scene: Five kitchens, lid on the counter, knob up. In three it lay 25-28 cm beside the jar, all in reach: no driving. In two it lay about 0.4 m left of the blender and could not be measured from the start pose: drive sideways first.
Key: Hold the lid level by the knob, centre it over the rim, lower slowly until the hand stops following, release, then clear the hand. Success never came at release, only while the empty hand moved away.
1. Only if the lid is about 0.4 m away: drive sideways to a point between blender and lid.
   before: Base at (0, 0), heading 0, hand empty. 0.35: metres left (blender y 0.13, lid y 0.55); 0.20 in the other kitchen.
   code:
       d = robot.drive(0, 0.35, 0)
   after: Lid and blender both in reach.
2. Find the knob in the wrist picture from above, then grip it from straight above.
   before: Open hand 10-14 cm above the knob, pointing down. kx, ky: knob pixel projected onto knob-top height (0.970); 1.0: 3 cm above the top; 0.956: 1.4 cm below it.
   code:
       print(robot.goto((kx,ky,1.0),pitch=90,yaw=0,speed=.15))
       m=robot.goto((kx,ky,0.956),pitch=90,yaw=0,speed=.08);print(m)
       g=robot.gripper('close');print(g)
   after: Holding, grip width 4.9-6.4 cm, even where the hand stopped 12-13 mm short.
   why: After driving, first estimates were 1.5-3 cm off. The lid is too wide to grasp by its rim.
3. Lift above rim height beside the jar, then carry across.
   before: Lid held. x 0.18-0.2: 15 cm nearer the base than the jar; z 1.45-1.47: 8-10 cm above the rim (1.365); (0.347, 0.067): rim centre.
   code:
       for p in [(0.2,-0.18,1.2),(0.18,-0.17,1.46),(0.2,0.067,1.47),(0.347,0.067,1.445)]:
           m=robot.goto(p,speed=0.2);print(m)
   after: Lid level above the jar.
   why: Lifting straight up 11-12 cm above the rim and crossing directly also worked. Check reach: in one kitchen 13 cm above the rim was out of reach over the jar, 8 cm was not.
4. Centre the lid over the rim, then lower slowly until the hand stops following.
   before: Rim centre from edge pixels or the same point in the left and right pictures, or two wrist views 7 cm apart; hand within 1-3 mm of it. z list: from 4.5 cm above the rim to about rim height.
   code:
       for z in (1.41,1.40,1.39,1.38,1.37):
           m=robot.goto((0.347,0.067,z),speed=0.04);print(m)
           if not m.ok or m.at[2]-z>0.006: break
   after: Hand stopped 2-4.5 cm above the rim (BLOCKED 4-8 cm above the measured top in the kitchens with driving): the lid bears on the jar.
   why: Where the blender was measured from one side only, its centre was wrong: shift by what the pictures show (3 cm in x; 2.5 cm in x and 4 cm in y).
5. Open the gripper and rise straight up.
   before: Lid on the rim. 0.05: metres up; 12 cm also worked.
   code:
       print(robot.gripper('open'))
       print(robot.goto(by=(0,0,0.05),speed=.1))
   after: Hand empty, usually still running; one kitchen succeeded during a 12 cm rise.
6. If still running, move the hand back and sideways away from the jar, or send it home.
   before: d: offsets toward the robot (-x) and away from the jar (here -y); the first reachable one is used.
   code:
       for d in [(-.08,-.12,0.0),(-.05,-.1,0),(0,-.15,0),(-.08,0,0.0)]:
           m=robot.goto(by=d,dry_run=True);print(d,m)
           if m.ok:
               print(robot.goto(by=d));break
   after: Success during this move. In both kitchens with driving it came during robot.home().
   why: In one kitchen home() after only a 5 cm rise pressed on something and stopped.

### CloseFridge: sweep the door by an arm arc about its hinge, finish with a straight push
Scene: Side-by-side or French doors open about 90°, free edges toward the robot; one or both open. Room for the hand outside each door.
Key: Put the closed hand round the free edge onto the outer side and sweep about the hinge. The arm alone gets only 44-60° (elbow straight, joint limit or out of reach), so finish with a straight push: drive the base if the hand is still on the door; if it slid off or the elbow is straight, first move the base in front of the fridge.
1. Bring the closed hand round the free edge to the outer side.
   before: Left hinge (0.6, 0.41), free edge x 0.21. Base 0.95 m in front of the hinge, 0.15 m inward, heading -5. Points: in front of the edge, 0.11 m outward of the hinge line; then 4 cm past the edge, 0.12 m outward.
   code:
       print(robot.goto((0.08,0.52,1.1),pitch=45,yaw=-45,roll=0))
       print(robot.goto((0.25,0.53,1.05),pitch=45,yaw=-60))
   after: Hand outside the door.
   why: Pitch 0 from other bases was blocked at 20° or fell short of 42°. If the robot starts on the inner side, back off 0.4 m and go round the edge.
2. Sweep by points on an arc.
   before: Q(a, r, off) = (0.6 - r*cos a, 0.41 - r*sin a, 1.05) for off = 0; r 0.33 m: push radius; a: closing angle (0 = open 90°). Right door: mirror y and yaw.
   code:
       yw=lambda a:-60+a*60/90
       for a in (12,30,45,60,75):
           q=Q(a,0.33,0.0)
           try:m=robot.goto(q,pitch=45,yaw=yw(a))
           except Exception as e: print(e);break
   after: Reached 60°; 75° was out of reach.
3. Or sweep with push_arc.
   before: Hand close outside the door near its free edge. hinge: measured x, y, with z at hand height; 65: degrees, negative for a right door.
   code:
       hinge = (0.61, 0.56, 1.05)
       pa = robot.push_arc(hinge, 65, axis='z')
   after: Stopped at 44-60°.
   why: Started too far from the door, it touches nothing.
4. Hand still on the door: drive forward with the arm held.
   before: 0.18: about the distance in metres from hand to fridge front.
   code:
       print(robot.drive(forward=0.18))
   after: Stopped 14 mm short against resistance, door flush; a right door succeeded with 0.19.
   why: The base gives the reach the arm lacks.
5. Hand slid off: back off, face the fridge, push at mid-door.
   before: Left hinge (0.61, 0.56). Base 0.66 m in front of it, 0.21 m toward the closed side; hand 6 cm before the hinge's x, 0.26 m toward the free edge; then 6 cm more.
   code:
       print(robot.goto(by=(-0.08, 0, 0)))
       print(robot.drive(to=(-0.05, 0.35), heading=0))
       print(robot.goto((0.55, 0.30, 1.10), pitch=0, yaw=0))
       print(robot.goto(by=(0.06, 0, 0), roll=0))
   after: Success during the last push. With a straight elbow, driving forward with the hand held 0.55 m ahead until blocked also worked.
6. Second door open: back off to 0.95 m before the hinges, cross in front of the free edges, repeat mirrored.
   before: Right hinge (0.6, -0.45). Hand goal: 3 cm past the edge, 0.135 m outward.
   code:
       print(robot.drive(to=(-0.35,-0.29),heading=5))
       print(robot.goto((0.24,-0.585,1.05),pitch=45,yaw=60))
   after: Hand outside the right door.

### CloseFridge: hold the arm still and push the doors with the base
Scene: Two doors open about 90°, floor space to back off and pass in front. Two kitchens shut a left door this way, two a right door. Use it where arm moves hit joint limits or are blocked.
Key: Hold the closed hand outside the door, just past the free edge, arm bent. Drive sideways until the door is past halfway, then forward to the fridge front.
1. Place base and closed hand outside the left door.
   before: Free edge x 0.32, outer face y 0.26. Base 0.44 m short of the edge, 0.10 m outside; hand 8 cm past the edge, 17 cm outside. z=1.3, p=15, y=0 (yaw), chosen by dry runs.
   code:
       print(robot.drive(to=(-0.12,0.36),heading=0))
       m=robot.goto((0.40,0.43,z),pitch=p,yaw=y);print(m)
   after: Hand outside the door. z 1.15, pitch 5, yaw -40 worked elsewhere.
2. Drive sideways past halfway, then forward.
   before: -0.30 takes the hand 14 cm past the open door's face; 0.18 m more sideways to where the free edge ends when shut; 0.24 m forward to the fridge front.
   code:
       if m.ok: print(robot.drive(0,-0.30,0))
       print(robot.drive(0,-0.12,0))
       print(robot.drive(0.12,-0.06,0))
       print(robot.drive(0.12,0,0))
   after: Stopped 11 mm short against resistance, door shut.
3. Open the gripper, back out, drive right past the right door.
   before: -0.36: hand 9 cm short of the right free edge; -0.70: hand y 21 cm outside that door.
   code:
       print(robot.gripper(0.7))
       print(robot.drive(-0.36,0,0))
       s=robot.state()
       print(robot.drive(0,-0.70-s.at[1],0)); print(robot.state())
   after: Hand right of the right door, same arm pose.
   why: A gripper closed on the handle would pull the door open again.
4. Go in beside the right door, sweep left, push forward.
   before: 0.17: hand 9 cm past the edge; 0.42: to 17 cm past the door's open position; 0.12 + 0.14: a little more than the 0.2 m to the fridge front.
   code:
       print(robot.drive(0.17,-0.04,0)); print(robot.gripper('close'))
       d=robot.drive(0,0.42,0);print(d);print(robot.state().at)
       print(robot.drive(0.12,0.05,0));print(robot.state().at)
       print(robot.drive(0.14,0.0,0));print(robot.state().at)
   after: Over halfway shut after the sweep; success during the last drive.
   why: In a French-door kitchen the left door was shut by push_arc (58°) plus a forward drive, the right by this way: 0.28 left, 0.26 forward.

### CloseToasterOvenDoor: push up and forward in an arc from the front, pitch 45
Scene: Two kitchens, door open about level towards the robot, hinge 18-22 cm behind handle or front edge. With the base 0.71 m before the hinge the arc went through; from 0.70 m in the other it blocked until the base drove closer.
Key: No grasp: push the closed gripper from the front edge up and forward to above the hinge. If blocked, pull back, drive 0.12 m closer, push again.
1. Close the gripper, back off, go to the front edge.
   before: Base at x 0; -0.25: metres back. Then goto 9 cm and 3 cm before the handle, at its height, pitch 45.
   code:
       g = robot.gripper('close')
       d = robot.drive(forward=-0.25)
   after: Hand at the edge; stopping 2-6 cm short did no harm.
   why: Without backing off, low points were unreachable at pitch 0-30; a top-down handle grasp blocked and slipped.
2. Push along an arc about the hinge.
   before: Hinge x 0.449, z 0.965; handle x 0.272, z 0.956. Points end 3 cm before the hinge, 18 cm above it.
   code:
       ('up1',   (0.26, -0.01, 1.04)),
       ('up2',   (0.33, -0.01, 1.12)),
       ('shut1', (0.42, -0.01, 1.15)),
       m = robot.goto(xyz, pitch=chosen_p, yaw=0, roll=0)
   after: Success, or blocked with the door at about 45°.
3. If blocked: pull back, drive closer, repeat the arc up to the hinge's x, 18 cm above it.
   before: Hand at (0.178, -0.057, 1.117); goto is 4 cm back, 8 cm lower.
   code:
       m0 = robot.goto((0.14, -0.06, 1.04), pitch=45, yaw=0, roll=0)
       d = robot.drive(forward=0.12)
   after: Success on the repeated arc.
   why: The elbow had been too wide open to push.

### CloseToasterOvenDoor: hook under the door, lift, then push shut
Scene: Three kitchens, door about level, gap above the counter (z 0.92) fits closed fingers. A, B: entered under the front edge. C: 5 cm gap open from the right, entered under the side edge.
Key: Slide closed fingers deep under the door and swing it slowly around the hinge. The arm stalls near the top: drive 10-12 cm closer (A, B) or go round and push the face (C).
1. A, B: from the front, slide slowly under the edge.
   before: A: base 0.94 m before the hinge, pitch 33, hand first 8 cm before the handle and 3.5 cm below it. x 0.212: 3 cm past the handle; z: 1.5 cm above the counter.
   code:
       m=robot.goto((0.212,0,0.937),speed=0.15,**kw);print(m)
   after: Fingers under the door. B: base 0.67 m before the hinge, pitch 42.
   why: Pitch 0 (A) and 15-30 (B) could not reach this low; going less deep lost the door.
2. A: lift in steps, then drive with the hand held up.
   before: wp(a,r,o): point at door angle a, r from the hinge (3 cm less than the handle), o below the door plane. First wp(15,.225,.045). 0.12: just over the 10 cm from hand to hinge.
   code:
       for a,o in ((30,.035),(46,.022)):
           m=robot.goto(wp(a,.225,o),speed=.2,**kw);print(m)
       m=robot.goto(wp(63,.22,.005),speed=.2,**kw);print(m)
       print(robot.drive(0.12,0,0))
   after: Success during the drive.
   why: r at the handle's distance lost the door.
3. B: swing with push_arc, back off, drive closer, push the upper part.
   before: Hinge (0.36, z 0.985); 85: degrees. Final push: 4 cm beyond the hinge, 16 cm above it.
   code:
       p=robot.push_arc((0.36,0.016,0.985),85,axis='y',press=0.05)
       print(robot.goto((0.20,-0.01,1.14),pitch=50))
       print(robot.drive(0.1,0,0))
       m=robot.goto((0.40,-0.01,1.145),pitch=50,speed=0.15);print(m)
   after: Arc strained after 29° but the door stayed up; success on the push.
4. C: from the side, slide under and swing up.
   before: Base 0.15 m back. Side edge y -0.03, hinge (.43, z .97). First goto: 10 cm outside the edge; second: 7 cm inside. a: degrees, repeated with 20, 20, 12.
   code:
       print(robot.goto((.28,-.13,.95),pitch=15,yaw=90,roll=0))
       m=robot.goto((.275,0.045,.945)); print(m)
       for a in (20,25):
           m=robot.arc((.43,0,.97),a,axis='y',speed=.12); print(m)
   after: Blocked about 20° short of closed; door stayed up.
   why: Only 3 cm under at default speed left it flat.
5. C: hand out sideways, round to the front, push the face.
   before: by: 13 cm right. Pushes just below the handle, to the hinge's x (.43), then 2.5 cm further.
   code:
       print(robot.goto(by=(-.02,-.13,-.02)))
       print(robot.goto((.16,-.05,1.065),pitch=5,yaw=45,roll=0))
       m=robot.goto((.27,0.0,1.065),pitch=2,yaw=28,roll=0); print(m)
           print(robot.goto((.43,.07,1.065)))
       print(robot.goto((.455,.075,1.065)))
   after: Success on the last push.
   why: Squaring up at yaw 0 failed: too close, elbow fully bent.

### CoffeeSetupMug: pinch the mug's rim wall from above, or grip its body to pass a portafilter handle
Scene: Three kitchens, mug upright in front of the machine. Rim pinch (two kitchens): rim reachable from above and the hand fits over the tray at pitch 60. Body grip (one kitchen): portafilter handle sticks out above the tray. For a very low spout or a mug too wide to grip, see the handle card.
Key: Keep the hand-to-mug offset of the grasp at the tray. Success came not at release but during the final homing move, so always retreat and home.
1. Drive the base back and sideways.
   before: Base at (0, 0), mug 0.19 to 0.31 m ahead. Metres back, metres left (rim: -0.32, -0.05 in the other kitchen). Body grip: to=(-0.25, 0.15), heading=-20.
   code:
       print(robot.drive(-0.28,0.1,0))
   after: Mug 0.52 to 0.6 m ahead; grasp and tray reachable.
   why: From the start pose the needed poses were unreachable.
2. Rim: lower the half-open hand slowly over the left (+y) wall, close, lift 5 to 7 cm.
   before: Rim centre (0.281, 0.133), height 1.013, radius 0.04. x: centre + 0.5 cm; y: centre + 3.7 cm; z: 6 cm above, then 1.2 to 1.4 cm below the rim.
   code:
       print(robot.goto((0.286,0.170,1.07),pitch=60,yaw=0,roll=0,grip=0.5))
       mv=robot.goto((0.286,0.170,1.001),pitch=60,yaw=0,roll=0,speed=0.1);print(mv)
   after: Closed on about 0.8 cm.
   why: At roll 0 one finger goes inside the mug, one outside.
3. Rim: carry level over the tray, lower, open partly, draw off along the hand's tilt, back away, home.
   before: x, y: tray target + hand offset; z: pick height + 2.5 cm (tray height; 4.5 in the other kitchen). Retreat 7 cm along 60°, then 15 cm back, 8 cm up.
   code:
       mv=robot.goto((0.398,0.115,1.026),speed=0.05);print(mv)
       print(robot.gripper(0.4))
       print(robot.goto(by=(-0.035,0,0.0606),speed=0.1))
       print(robot.goto(by=(-0.15,0,0.08)))
       print(robot.home())
   after: Success 2 to 3 steps into homing.
4. Body: approach along the yaw with open gripper, close, lift 7.5 cm.
   before: y, p: yaw -40, pitch 40; mug_c: mug centre; u: unit vector along yaw; pre: 11 cm back along the hand's direction; 0.980: 1 cm above mug mid-height.
   code:
       m1 = robot.goto(pre, pitch=p, yaw=y, roll=0, grip='open')
       m2 = robot.goto((*mug_c, 0.980), pitch=p, yaw=y, roll=0, speed=0.12)
       g = robot.gripper('close')
   after: Stopped 17 mm short, but held at 6.7 cm width.
5. Body: turn the hand flatter and more sideways clear of the machine, go in under the spout, lower 1.5 cm.
   before: First point 11 cm before the spout, back along yaw -50; (0.440, -0.105): spout; 1.048: tray height + grip height above the mug's base.
   code:
       m1 = robot.goto((0.34, -0.05, 1.05), pitch=25, yaw=-50, roll=0, speed=0.12)
       m2 = robot.goto((0.440, -0.105, 1.048), pitch=25, yaw=-50, roll=0, speed=0.10)
   after: Mug under the spout. Then open, back 12 cm along the yaw and 4 cm up, home: success 16 steps into homing.
   why: Pitch 40, yaw -40 stopped 61 mm short, apparently on the portafilter handle; pitch 15 and 20 were unreachable.

### CoffeeSetupMug: carry the mug by its handle in under the spout
Scene: Two kitchens, handle toward the robot or to its right. A: spout only 2 cm above the mug at tray height; level hand, arm carries the mug in. B: body 9 cm wide (too wide for the gripper), portafilter handle above the tray, steam wand on the right; pitch 30, yaw 0, base helps carry.
Key: Grip the handle's outer bar, slide the mug in upright just above tray height. Success came neither at release nor after a 15 to 22 cm retreat, but on backing off further.
1. Back the base off straight.
   before: Mug about 0.28 m ahead. A: 0.28 m back. B: 0.47 m in two drives, handle then 0.75 m ahead.
   code:
       print(robot.drive(forward=-0.28,left=0,turn=0))
   after: Grasp reachable.
   why: Too close, the grasp poses were refused; in B 0.33 m was not enough.
2. A: line up behind the handle, advance slowly, close, lift 8.5 cm.
   before: H: bar, triangulated from two views; y: 35°, roughly from handle to mug; u: unit vector along it. Start 11 cm short, end 6 mm past.
   code:
       print(robot.goto(tuple(H-u*0.11+[0,0,0.02]),pitch=0,yaw=y,roll=0,grip=0.6))
       m=robot.goto(tuple(H+u*0.006),pitch=0,yaw=y,roll=0,speed=0.12);print(m)
   after: Holding about 1.8 cm.
   why: Yaw 52 from farther right was blocked by contact.
3. A: turn to yaw 18 before the machine, slide in, lower 9 mm.
   before: g1, g2: grasp points putting the mug centre 12 cm before and then under the spout (offset rotated to y2 = 18); z: grasp height + 7 cm, base just clears the tray.
   code:
       r=robot.goto(g1,pitch=0,yaw=y2,roll=0,speed=0.12);print(r)
       r=robot.goto(g2,pitch=0,yaw=y2,roll=0,speed=0.08);print(r)
   after: Mug under the spout.
   why: Tray reachable at yaw 15 to 25, not 0 to 10.
4. B: narrow the fingers before the bar, push on, close, lift 10 cm.
   before: h: bar at mid-height; d: pointing direction at pitch 30, yaw 0. Start 7 cm before h.
   code:
       print(robot.gripper(0.22))
       print(robot.goto(h+[0,.0,0]-0.03*d,speed=0.08))
       mv=robot.goto(h+[0,-.003,0]+0.004*d,speed=0.08);print(mv)
   after: Stopped 16 mm short, but the grip held.
5. B: at a height between tray and portafilter handle, drive the base 0.13 m forward, then slide in with short moves and lower 1 cm.
   before: y 0.066 centres the mug (8 cm left of the hand) on the machine; last x just short of the steam wand.
   code:
       for x in (0.487,0.52):
           mv=robot.goto((x,0.066,1.046),speed=0.08);print(mv)
           if not mv.ok: break
   after: Mug on the tray; 4 cm short of the estimated spout was enough.
6. Open partly, back out along the hand's direction, then farther back and up.
   before: A: 0.45 open; t: yaw in radians; 16 cm, then 8 cm back and 3 cm up. B: 0.25 open; 9 cm, 13 cm, then 8 cm back and 5 cm up.
   code:
       print(robot.gripper(0.45))
       print(robot.goto(by=(-0.16*math.cos(t),-0.16*math.sin(t),0.0),speed=0.15))
       print(robot.goto(by=(-0.08,0,0.03)))
   after: Success during the last move.
   why: The hand clearing the mug was most likely the last condition.

### NavigateKitchen: line up with the target, face it squarely, drive in
Scene: Start at (0, 0), heading 0. The target's place decides the way: coffee machine on the counter ahead, 2.1 m left; dishwasher behind; sink in the opposite counter; sink in an island 2.6 m behind, reached by the aisle on its +y side.
Key: Success always came during the last approach drive, not on being level side-on or facing from too far (0.64 m from the counter edge). Goals that worked: 0.47 m from the coffee machine's centre, 0.6 m from the island sink's centre, 0.2 m before the opposite counter's edge.
1. Back off and turn left; for a target behind, turn 90 more.
   before: Metres forward, metres left, degrees left. Coffee machine: -0.3 and one turn.
   code:
       print(robot.drive(-0.5, 0, 90))
       print(robot.drive(0, 0, 90))
   after: Heading 180.
   why: Coffee machine and island sink could be measured from here.
2. Same counter: drive parallel until level, then face it while closing in.
   before: Base at (-0.3, 0), heading 90. y: machine's centre; x 0.0: 0.47 m short of it.
   code:
       print(robot.drive(to=(-0.3, y), heading=90))
       print(robot.drive(to=(0.0, y), heading=0))
   after: Success in the last drive.
3. Opposite counter: sidestep in front of the sink, locate it, drive in.
   before: Heading 180. yc: sink's middle; x -0.95: 0.2 m before the edge.
   code:
       print(robot.drive(to=(-0.95,yc),heading=180)); robot.look('all',tile=True)
   after: Success in this drive.
4. Island sink: shift into the aisle, drive until level while turning to it, go in.
   before: y 0.85: aisle line, 1.06 m from the sink's centre; x -2.65: its centre; 0.45: metres forward.
   code:
       d1 = robot.drive(to=(-0.505, 0.85), heading=-180)
           d2 = robot.drive(to=(-2.65, 0.85), heading=-90)
       print(robot.drive(0.45, 0, 0))
   after: Success in the last drive.
5. Dishwasher, judged only from pictures: short drives toward it until the episode ends.
   before: Heading -180, dishwasher ahead, slightly right. Negative left is right.
   code:
       print(robot.drive(forward=0.6, left=-0.1))
       print(robot.drive(forward=0.25, left=-0.15))
   after: Success 12 steps into the second.

### OpenCabinet: two doors, handle held, arm arcs then base turn about the hinge
Scene: Three kitchens: upper cabinet, two doors hinged at the outer edges, vertical handles 8-12 cm apart at the middle. Floor free for the base to swing. Door width decides the second arc: 0.6 m doors allowed 30°+30°, 0.45 m doors 30°+35°.
Key: Swing each door about its measured hinge: arm to 60-65°, then turn the base about the same hinge by about 30° more. Do both doors; success came during the base turn on the second (right) door. Arcs alone were not enough.
1. Grip the left handle from about 0.7 m back.
   before: Base 0.68-0.7 m from the handle, heading 0, near its y. Handle x 0.406; targets are 12 cm in front of it, then 1 cm past it. Gripper part open (0.6): the other handle is close.
   code:
       print(robot.goto((0.29, -0.005, 1.55), pitch=0, yaw=0, grip=0.6))
       print(robot.goto((0.415, -0.005, 1.55), pitch=0, yaw=0))
       g = robot.gripper('close')
   after: Holding something about 2 cm wide.
   why: From 0.77 m the move was refused (arm almost straight).
2. Swing the left door with two arcs, then the base.
   before: H_L: door's measured outer edge x, y, at grip height z. Negative opens the left door. a: largest second angle that a dry run finds reachable (-35 here).
   code:
       H_L = (0.455, 0.450, 1.55)
       print('arc -30:', robot.arc(H_L, -30))
       print('arc', a, robot.arc(H_L, a))
       print('drive turn:', robot.drive(turn=-28, about=H_L[:2]))
   after: Hand yaw about -60 to -65 after the arcs, base heading about -30 after the turn. The handle slipped out on the way; one door measured was about 85° open.
   why: The arm cannot reach much beyond 60-65°.
3. Back the base off, home the arm, park at the right handle.
   before: Base at (-0.405, 0.392), heading -28. First drive: 25 cm back; second: clear of the cabinet at the right handle's y; third: 0.69 m from the handle.
   code:
       print(robot.gripper('open'))
       print(robot.drive(to=(-0.65, 0.35)))
       print(robot.home())
       print(robot.drive(to=(-0.55, -0.10), heading=0))
       print(robot.drive(to=(-0.28, -0.10), heading=0))
   after: Base in front of the right handle, arm home.
   why: Moving the hand away first was refused in two kitchens (arm almost straight).
4. Grip the right handle likewise; two arcs, then the base turn.
   before: Right handle held. H_R: right door's measured outer edge. Positive opens the right door; a was 35.
   code:
       H_R = (0.455, -0.553, 1.55)
       print('arc 30:', robot.arc(H_R, 30))
       print('arc', a, robot.arc(H_R, a))
       print(robot.drive(turn=28, about=H_R[:2]))
   after: Success during the base turn.
   why: A second arc of 40° stalled at 65° in one kitchen; the base turn still worked.

### OpenCabinet: two doors, pull each 50°, then push both wider from inside
Scene: One kitchen: wall cabinet above a counter, two doors hinged at the outer sides, handles 9 cm apart at the middle. Alternative to the base turn.
Key: Pulling both doors to 50° was not enough; pushing them wider from inside with the closed hand was. Success came during the push on the right door, with the left nearly 90° open.
1. Pull the right door 50° in two arcs.
   before: Base 0.66 m back from the handle, handle held. hR: hinge; x the door plane (3 cm behind the handle), y the outer edge.
   code:
       hR=(0.43,-0.42,1.56)
       print(robot.arc(hR,25)); print(robot.state().holding)
       print(robot.arc(hR,25)); print(robot.state())
   after: Yaw 50, still holding.
   why: 25° more was out of reach.
2. Release, retreat 7 cm along the hand's direction, drive clear.
   before: Hand at yaw 50. Drive: 15 cm back, 15 cm left.
   code:
       print(robot.gripper(0.9))
       d=np.array([math.cos(math.radians(50)),math.sin(math.radians(50)),0])
       print(robot.goto(by=tuple(-0.07*d),speed=0.15))
       print(robot.drive(-0.15,0.15,0))
   after: Hand free. Park at the left handle at the first distance and pull that door by two -25° arcs.
3. Put the closed hand between the doors.
   before: Left handle released, hand 7 cm back. Drive: 17 cm back, 12 cm right. y 0.08: midway between the closed handles; x 0.14: inside the door edges.
   code:
       print(robot.drive(-0.17,-0.12,0))
       print(robot.goto((-0.10,0.08,1.56),pitch=0,yaw=0,roll=0,grip='close'))
       print(robot.goto((0.14,0.08,1.56),pitch=0,yaw=20,roll=0))
   after: Base about 0.86 m from the door plane.
4. Push the left door wider, then the right.
   before: Left hinge y 0.575, right -0.42. Targets lie about 30 cm in front of the door plane and run towards each hinge, yaw 35 left, -35 right; the first two of the second line go back through the gap.
   code:
       for p,y in (((0.14,0.28,1.56),35),((0.10,0.44,1.56),35),((0.08,0.53,1.56),35)):
       for p,y,s in (((0.13,0.30,1.56),10,.25),((0.14,-0.10,1.56),-30,.25),((0.12,-0.24,1.56),-35,.2),((0.09,-0.38,1.56),-35,.15),((0.08,-0.44,1.56),-35,.15)):
           m=robot.goto(p,pitch=0,yaw=y,roll=0,speed=s);print(m)
           if m.blocked: break
   after: Success while pushing the right door.

### OpenCabinet: single door, pull by the handle, then sweep it open from behind
Scene: One kitchen: single upper door hinged on its right, handle near the left edge, another cabinet close to the hinge.
Key: The pull stalled at 60° without success. The closed gripper, set well behind the door, then swept round the hinge in 8° moves; success came past 68° (hand angle).
1. Pull the door, release, home the arm.
   before: Base 0.7 m from the handle, handle held. H: hinge, x slightly deeper than the measured edge. After the 30° arc, a = 20, 15. Retreat: 5 cm back, 3 cm left, 8 cm down.
   code:
       H=(0.385,-0.46,1.54)
           m=robot.arc(H,30);print(m)
               m=robot.arc(H,a);print(m)
       print(robot.goto(by=(-0.05,0.03,-0.08)))
   after: Stalled at yaw 60; once released, the door swung back to about 41°.
2. Take the closed gripper round the free edge, deep behind the door.
   before: Free edge at (-0.013, -0.047), later (0.007, -0.033). Points: 25 cm left of it; 8 cm deeper than it; back off left; then 14 cm deeper and 4 cm right of it.
   code:
       print(robot.goto((-0.03,0.2,1.35),pitch=0,yaw=-80,roll=0,grip='close'))
       print(robot.goto((0.07,0.0,1.52),yaw=-85))
       print(robot.goto((0.05,0.05,1.5),pitch=0,yaw=-90))
       print(robot.goto((0.15,-0.01,1.5),yaw=-95))
       m=robot.goto((0.15,-0.07,1.5),speed=0.1);print(m)
   after: Hand 0.47 m from the hinge.
   why: From near the edge, push_arc met nothing and a straight 22 cm push jammed.
3. Sweep round the hinge in 8° moves.
   before: r0, a0: hand's measured distance and angle round the hinge (0.47 m, 44°); a starts at a0. Hinge (0.385, -0.46).
   code:
           a+=8
           r=max(0.40,r0-0.002*(a-a0)); t=math.radians(a)
           q=(0.385-r*math.sin(t),-0.46+r*math.cos(t),1.5)
           try: m=robot.goto(q,pitch=0,yaw=-95-0.3*(a-a0))
   after: Success on the move from 68° to 76°.
   why: Short moves got through where the long push failed.

### OpenDrawer: grip the bar handle, or hook it from above, and back the base straight away
Scene: Five kitchens, drawer under a counter, horizontal bar handle at z 0.74 to 0.76. They differed in the hand pitch that reached the bar. In one, open-hand approaches with roll 90 failed three times (counter edge above the bar, bar only a few cm from the drawer face): hook it, steps 5-6.
Key: Park square, 0.70 to 0.75 m behind the handle at its y. Grip with roll 90 at speed 0.1 to 0.15, check holding, then drive straight back, gripper closed, until the episode ends; one pull of 15 to 25 cm was often not enough.
1. Park, then find a reachable pitch by dry runs and bring the open hand in front of the bar.
   before: hx, hy, hz: measured handle; hx - 0.10: 10 cm in front.
   code:
       m1 = robot.goto((hx - 0.10, hy, hz), pitch=35, yaw=0, roll=90, grip='open')
   after: Hand in front of the bar; 23 mm off was good enough.
   why: From 0.39 to 0.47 m the elbow was fully bent and moves were blocked. Pitch 0 to 30 was often unreachable; 35, 42 and 45 worked.
2. Way A, tilted approach not blocked: move slowly onto the bar.
   before: Target: 1 cm short of and 1 cm below the handle.
   code:
       m = robot.goto((hx - 0.01, hy, hz - 0.01), pitch=35, yaw=0, roll=90, speed=0.1)
   after: Stops 2 to 4 cm short still held.
   why: Aiming 1.5 cm past the handle was blocked and closed empty. If it closes empty, reopen and drive 4 cm closer.
3. Way B, tilted approach (pitch 30 to 37) blocked by contact: back off, level the hand at handle height, go straight in.
   before: Handle (0.29, 0.587, 0.742). Targets with pitch: 16 cm before it; lowered to its height; 7.5 cm before; at it.
   code:
       for q,pit in (((0.13,0.575,0.79),37),((0.13,0.587,0.745),8),((0.215,0.587,0.743),8),((0.292,0.587,0.743),8)):
           try: m=robot.goto(q,pitch=pit,yaw=0,roll=90,speed=0.15)
   after: Hand at the bar, not blocked.
4. Close, pull only if holding, and repeat the pull until the episode ends.
   before: Fingers around the bar. -0.35: metres straight back.
   code:
       g = robot.gripper('close')
       if g.holding:
           d = robot.drive(forward=-0.35)
   after: Holding 2.1 to 4.2 cm; success during the first to third pull, once after about 31 cm. When the base was blocked after 25 cm, robot.goto(by=(-0.10, 0, 0)) finished it.
   why: A grip about 5 cm short of the bar slipped out.
5. Hook way: close the empty gripper, park about 0.64 m from the bar, go above the counter edge, slide down along the finger direction behind the bar.
   before: Bar centre (0.222, 0.663, 0.76), drawer face x 0.262; x .248 lies between. First point 16 cm before, 21 cm above the bar. pt(k): k metres back along the finger line; P=58.
   code:
       def pt(k,x=.250,z=.757): return (x-k*math.cos(math.radians(P)),.663,z+k*math.sin(math.radians(P)))
       print(robot.goto((0.06,.663,.97),pitch=P,yaw=0,roll=0))
       a=robot.goto(pt(.10,x=.248,z=.758),pitch=P,yaw=0,roll=0);print(a)
       b=robot.goto(pt(0,x=.248,z=.758),pitch=P,yaw=0,roll=0,speed=0.1);print(b)
   after: Fingertips behind the bar, between its posts.
6. Push the hook deeper, then drive back twice, arm still.
   before: by: 4 mm towards the drawer, 12 mm down. Drives: metres back.
   code:
       print(robot.goto(by=(0.004,0,-0.012),speed=0.1))
       print(robot.drive(forward=-0.15,left=0,turn=0))
       print(robot.drive(forward=-0.3,left=0,turn=0))
   after: Success during the second drive.

### OpenStandMixerHead: push the free end up in an arc about the hinge with a closed hand
Scene: Five kitchens, mixer side-on: free end (nose) to the left (+y), hinge at the right (-y), hinge line along x. They differed in how the hand could get under the nose.
Key: Closed fingers under or beside the nose, then push_arc about the hinge, axis='x', positive angle. No button needed. 80° arcs ended the episode; 60-65° arcs needed a further move (steps 5-6).
1. Way A, from the front, pitched (both 80° successes): back the base 12 cm, come down in front of the head, slide slowly under its edge.
   before: Lower front edge (0.271, 0.14, 1.155), 2 cm inside the free end. Points: 12 cm in front, 11 cm above; 4.5 cm in front at edge height; 2.7 cm below the edge.
   code:
       print(robot.drive(-0.12,0,0))
       print(robot.goto((0.15,0.14,1.27),pitch=35,yaw=0,roll=0,grip='close'))
       print(robot.goto((0.225,0.14,1.15),pitch=35))
       m=robot.goto((0.272,0.14,1.128),pitch=30,speed=0.12);print(m)
   after: Hand about 2 cm (other kitchen 4-5 cm) below the edge.
   why: From the start a level hand mostly could not get under the head; further back, pitches of 20-50° could.
2. Way B, level reach from the front possible: slide in without a base move. Way C, space beyond the nose free: slide in from there.
   before: Closed hand. B: hinge (0.456, 0.003, 1.113); target 22 cm from it towards the nose, 1 cm below it; come from 12 cm nearer the robot. C: nose (0.37, 0.04, 1.15); from 10 cm outside to 2 cm past it, 4 cm below; yaw -90 points to -y.
   code:
       print('move under:', robot.goto(under, pitch=0, yaw=0))
       m1 = robot.goto((0.37, 0.14, 1.11), pitch=0, yaw=-90, roll=0, grip='close')
       m2 = robot.goto((0.37, 0.02, 1.11), pitch=0, yaw=-90, roll=0)
   after: 14 to 20 mm short; the push still worked, so do not stop on m1.ok.
   why: In B a try 8 cm higher touched nothing.
3. Way D, hand stops 5-8 cm away beside the nose: move the base 25 cm back and 15 cm left, then go beside the nose.
   before: Closed hand. Nose (0.34, 0.147, 1.20). Point: 7 cm beyond its tip, 6 cm below.
   code:
       d = robot.drive(-0.25, 0.15, 0)
       m1 = robot.goto((0.340, 0.220, 1.140), pitch=30, yaw=0)
   after: 24 mm short but low enough; sliding under was blocked, pushing from beside worked.
4. Push the head up; prefer 80°.
   before: Center: x at the fingers, y 19 cm (others 21-31) from the hand towards -y, z about the head's lower edge.
   code:
       print(robot.push_arc((0.27,-0.05,1.16),80,axis='x'))
   after: Success during the push in both 80° kitchens.
   why: An estimated hinge will do: centers 7-15 cm off still raised the head.
5. If the arc ends without success, nudge towards the hinge, then back off.
   before: Hand at the arc's end. by: 6 cm to -y, 2 cm down; then 15 cm to +y, 5 cm up.
   code:
       m1 = robot.goto(by=(0, -0.06, -0.02))
       m2 = robot.goto(by=(0, 0.15, 0.05))
   after: D: success while backing off. C: backing off alone (10 cm to +y, 5 cm up) was enough.
6. If backing off does not end it (B), return and push straight past the hinge.
   before: First target: 6 cm to the nose side of the hinge, 25 cm above it. by: 10 cm along -y.
   code:
       print(robot.goto((0.43, 0.06, 1.36), pitch=0, yaw=0, roll=0))
       print(robot.goto(by=(0.0, -0.10, 0.0)))
   after: Success during the push.

### PickPlaceCounterToCabinet: low, flat object, gripped from above, base not moved
Scene: Ladle, banana, dish brush or sponge on the counter (z 0.93) in arm's reach; cabinet or shelf above already open, shelf z 1.41-1.48. The hand pitch reachable over the shelf differed.
Key: Rise in front of the shelf while tilting the hand to 45 or less, enter 10-14 cm above the shelf, release 3-10 cm above it, then withdraw far. Success came only during the withdrawal, never at the release.
1. Hover, measure again, descend, close, lift 12-15 cm.
   before: bx, by, bz: measured centre; 0.12: metres above it; on_z: counter height; yaw -39: re-measured grip yaw.
   code:
       m1 = robot.goto((bx, by, bz + 0.12), pitch=90, yaw=brush.grip_yaw, grip='open')
       brush2 = robot.measure(brush)
       m_down = robot.goto((bx, by, brush2.on_z), pitch=90, yaw=-39)
       g = robot.gripper('close')
   after: Holding. The sponge slipped out at z 0.935; it held after a grasp at 0.922 with centre and yaw from the wrist picture.
   why: Re-measuring moved the brush centre 2.5 cm.
2. Way A, tilted hand (ladle 45, banana 35): rise in front, go in, lower.
   before: Shelf z 1.43, edge x 0.38-0.41. x: 13-16 cm before the edge, then 10 cm behind it; z: 12, 10, 3 cm above the shelf; last number: pitch.
   code:
       ("up", (0.25, -0.20, 1.55), 45),
       ("in", (0.50, -0.20, 1.53), 45),
       ("down", (0.50, -0.20, 1.46), 45),
   after: Object over the shelf.
   why: Choose the pitch by dry runs inside: for the ladle 90 and 70 were out of reach; for the banana 45 and 60 were, 0 and 30 worked.
3. Way B, level hand (brush, sponge): straight in, then lower.
   before: Shelf z 1.48. x: at the opening, then 18 cm further in; z: 14, then 8 cm above the shelf. Roll 90 for the brush, 0 for the sponge.
   code:
       m1 = robot.goto((0.44, -0.20, 1.62), pitch=0, yaw=0, roll=90)
       m2 = robot.goto((0.62, -0.20, 1.62), pitch=0, yaw=0, roll=90)
       m3 = robot.goto((0.62, -0.20, 1.56), pitch=0, yaw=0, roll=90)
   after: Lowering stopped 2 cm short; releasing there was good enough.
   why: The brush's entry at 8 cm above the shelf was blocked.
4. Open and back out in front of the cabinet.
   before: x 0.36: 26 cm back; z 1.62: entry height.
   code:
       g = robot.gripper('open')
       m4 = robot.goto((0.36, -0.20, 1.62), pitch=0, yaw=0, roll=90)
   after: Success during this move, about 22-26 steps after opening. The banana needed a second retreat (15 cm) after the first 10 cm.
   why: Releasing alone does not end the episode.

### PickPlaceCounterToCabinet: tall upright bottle into a barely higher opening
Scene: 25.5 cm spray bottle on the counter (z 0.925); open cabinet with an opening about 27 cm high (shelf z 1.407, edge x 0.403, lip z 1.675).
Key: Grip from the front, keep the bottle upright and slide it in slowly at an exact height, with 1 cm or less free above and below. Hand z 1.494 worked; 1.566 and 1.484 were blocked. Success came while backing out after the release.
1. Back the base off in line with the bottle, then grip it from the front.
   before: Bottle at (0.377, -0.195). x -0.25: 63 cm short of it. Hand first 12 cm before the bottle, then 1 cm past its centre, 8 cm above the counter; p = 30.
   code:
       print(robot.drive(to=(-0.25,-0.2),heading=0))
       print(robot.goto((0.26,-0.2,1.065),pitch=30,yaw=0,roll=0,grip='open'))
       m=robot.goto((.388,-.197,1.005),pitch=p,yaw=0,roll=0,speed=.12);print(m);break
       g=robot.gripper('close');print(g)
   after: Held 8 cm above its base; lift 5 cm.
   why: From the start position low poses were out of reach; at grasp height pitch 0-20 was too.
2. Pull back, raise in front of the cabinet, drive forward.
   before: Poses: 19 cm back, then 22 cm before the shelf edge and 16 cm above the shelf.
   code:
       for q in [(.2,-.18,1.10),(.18,-.15,1.57)]:
       m=robot.goto(q,pitch=30,yaw=0,roll=0);print(m)
       print(robot.drive(forward=0.22))
   after: Drive blocked 6 cm early; insertion worked from there.
   why: Before the drive, poses inside were out of reach.
3. Set height and pitch before the opening, then slide in by short slow moves.
   before: 1.4935: shelf + 8 cm grasp height + under 1 cm clearance. 32.5: 30 plus lean correction. servo: slow goto repeated with the remaining error added, to 3 mm and 0.8 deg. x: from 4 cm before the edge to 12.5 cm behind it.
   code:
       ok=servo(.33,1.4935,32.5);print(ok)
       for x in(.365,.40,.44,.49,.53):
       m=robot.goto((x,-.13,1.494),pitch=32.5,yaw=0,roll=0,speed=.07);print(m)
       if not m.ok or m.blocked: break
   after: Inside without contact.
   why: Measure the shelf top exactly: 7 mm of error had blocked an entry.
4. Lower 1 cm, open, back out along the hand axis, then further.
   before: c, s_: cosine and sine of 32.5 deg; last pose 15 cm before the edge.
   code:
       print(robot.goto((.528,-.13,1.487),speed=.05))
       print(robot.gripper('open'))
       print(robot.goto(by=(-.03*c,0,.03*s_),speed=.08))
       print(robot.goto(by=(-.09,0,.02),speed=.12))
       print(robot.goto((.25,-.13,1.53)))
   after: Success during the last retreat.

### PickPlaceCounterToStove: object from a plate into a pan
Scene: Object on a plate beside a pan on the stove. Stick, mushroom, carrot, garlic: no depth from the start pose, so the base drove sideways. Tomato (7.5 cm, gripper opening 8 cm): in reach without driving, but never any depth. Garlic: pan too far ahead for a vertical gripper. Carrot: raised arm blocked around the pan.
Key: Locate the object well, grip from above, release low over the pan centre, then take the hand well away. Success never came at the release or lift, but 11-12 steps into home(), or while the base drove back.
1. Small object without depth: drive sideways towards it, then measure.
   before: Second number: metres sideways, negative right. The base ended between carrot and pan, 0.4 m apart; one position served both.
   code:
       d = robot.drive(0, -0.35, 0)
       carrot = robot.measure('carrot')
       pan = robot.measure('pan')
   after: Centre, top, on_z (surface under it) and grip_yaw known.
   why: If depth covers little of the pan (24-40%), its centre is unreliable (8 cm off once): use the same pixel in two views.
2. Hover 10-12 cm above, correct x, y (measure again or wrist picture), go down, grip lightly, lift 15 cm.
   before: cx, cy: object centre; hand open above it.
   code:
       m2 = robot.goto((cx, cy, carrot.on_z), pitch=90, yaw=carrot.grip_yaw)
       g = robot.gripper('light')
       m3 = robot.goto(by=(0, 0, 0.15))
   after: Holding.
3. Object nearly as wide as the gripper: place it from pixels in two views, re-centre from close wrist pictures, descend slowly.
   before: z: 7 cm above, then at mid-height. yaw 40: fingers across the narrowest width.
   code:
       m=robot.goto((0.323,0.404,1.02),pitch=90,yaw=40,grip='open',speed=.1);print(m)
       m=robot.goto((0.324,0.4045,0.952),pitch=90,yaw=40,grip='open',speed=.08);print(m)
       g=robot.gripper('close');print(g)
   after: Stopped 2 cm high, but the grip held.
   why: Only millimetres to spare.
4. Pan in reach: carry over its centre, lower, open.
   before: px, py: pan centre; metres above the pan's top.
   code:
       m4 = robot.goto((px, py, pan.top + 0.15), pitch=90, yaw=carrot.grip_yaw)
       m5 = robot.goto((px, py, pan.top + 0.04), pitch=90, yaw=carrot.grip_yaw)
       g2 = robot.gripper('open')
   after: Released. The tomato was released 4.5 cm above the pan surface.
5. Pan too far: drive in front of it and tilt the gripper.
   before: Garlic held, pan at (0.768, 0.105). above_pan, drop_pan: 0.12 and 0.04 above its top. chosen_pitch 60: first of 60, 45, 30 that dry runs reached.
   code:
       d = robot.drive(to=(0.0, 0.10), heading=0)
       print("Move above:", robot.goto(above_pan, pitch=chosen_pitch, yaw=0))
       print("Move drop:", robot.goto(drop_pan, pitch=chosen_pitch, yaw=0))
   after: Over the pan centre; open.
   why: At pitch 90 both points were out of reach.
6. Lift 15-18 cm and send the arm home.
   before: Hand open and empty.
   code:
       print("Lift:", robot.goto(by=(0, 0, 0.15)))
       print("Home:", robot.home())
   after: Success 11-12 steps into home.
7. If lift and home are blocked, drive the base back.
   before: -0.25: metres backwards.
   code:
       d = robot.drive(-0.25, 0, 0)
   after: Success during this call.
   why: Blocked lift, homings and pull-back had cost 120 steps.

### PickPlaceDrawerToCounter: long or half-hidden object from an open drawer
Scene: Drawer already open, object flat in it, partly under or beyond the counter's front edge (counter top z about 0.92). What decides the way: a part in front of the edge can be gripped (cup handle, hinge end of tongs): grip it there, then pull back before lifting. Only the middle can be gripped and it is under the edge (rolling pin, spoon): draw the drawer out first. The whisk came within reach only because a slipped grasp left it 11 cm nearer.
Key: Grasp nearly vertically (pitch 80-90) at a point clear of the counter edge, with the base far enough back and in line with the object. Tilted reaches under the edge (pitch 52, 68) were blocked and pushed the drawer in about 10 cm. Success came neither at release nor after a 10-15 cm lift, but while the empty arm then moved back or home.
1. Hand out of the drawer, then base back and in line with the object.
   before: Tongs: hand empty in the drawer. x -0.33: 0.6 m behind the grasp; y -0.42: y of the grasp. Whisk: base ended 42 cm behind it, same y; measure again after driving.
   code:
       print(robot.goto(by=(0,0,.15)))
       print(robot.drive(to=(-0.33,0.0),heading=0))
       print(robot.drive(to=(-0.33,-0.42),heading=0))
   after: Hand clear, base in line.
   why: From too close or off to the side, descents stopped 3-6 cm high or at wrist limits. The cup needed no drive.
2. Middle under the edge: pull the drawer out with closed fingers behind its front panel.
   before: Pin: base first backed 0.3 m. x .262: 5 cm beyond the panel's inner edge; y -.13: near the handle's y; .722: below the panel top (0.77). .12, .05: 23 cm of pull; .785: height where the descent stopped.
   code:
       print(robot.goto((.262,-.13,.90),pitch=88,yaw=0,roll=0,grip='close'))
       m=robot.goto((.262,-.13,.722),speed=.15);print(m)
       m=robot.goto(xyz=(.12,-.13,.785),speed=.12);print(m)
       print(robot.goto((.05,-.13,.785),speed=.12))
       print(robot.goto(by=(.035,0,.05)))
   after: Pin 11 cm nearer, its middle clear of the edge; measure again.
   why: Spoon: driving back 0.25 m with the hand down in the drawer drew it out about 16 cm, unplanned.
3. Go above the grip point, descend slowly along the object's yaw, close.
   before: Spoon, hand open. P: far, middle and near points on it from the wrist picture; 0.76: 7 cm above; 0.692: drawer-bottom height.
   code:
       d=P[0]-P[2];yaw=math.degrees(math.atan2(d[1],d[0]));g=P[1];print(yaw,g)
       print(robot.goto((g[0],g[1],0.76),pitch=88,yaw=yaw,roll=0))
       print(robot.goto((g[0],g[1],0.692),speed=0.12))
       G=robot.gripper('close');print(G)
   after: Holding. Whisk and tongs: fingers 0.5 cm above the drawer floor, tongs 2 cm from the hinge end. Cup: handle, 13 cm nearer than the cup centre, 1 cm below its height. Pin: mid-height.
4. If the object still reaches under the counter, pull back before lifting.
   before: Tongs held, head 12 cm under the counter. by: 3.5 cm up, 9 cm back and 3 cm up, later 20 cm up (14 cm back in all). Cup: 12 cm back, 2 cm up, then lift.
   code:
       print(robot.goto(by=(0,0,.035),speed=0.12))
       print(robot.goto(by=(-.09,0,.03),speed=0.12))
       m=robot.goto(by=(0,0,.20),speed=.15);print(m)
   after: Object above the counter, still held.
   why: To clear the counter edge.
5. Carry high to a free spot 11-13 cm past the edge and lower slowly.
   before: Pin held, counter edge x .34. 1.05: about 13 cm above the counter; .942: 2 cm above it. Keep the hand higher for what hangs below it (cup: 7 cm above).
   code:
       print(robot.goto((.42,.03,1.05)))
       print(robot.goto((.45,.03,.965),speed=.15))
       m=robot.goto((.45,.03,.942),speed=.08);print(m)
   after: Object just above the counter.
   why: If the spot is out of reach, raise in front of the edge first, then drive forward (spoon: 0.12 + 0.07 m).
6. Open, lift straight up, send the arm home.
   before: Object at the counter. .8: gripper opening; .1: 10 cm up.
   code:
       print(robot.gripper(.8))
       print(robot.goto(by=(0,0,.1)))
       print(robot.home())
   after: Success during the move home. Tongs: during a move 20 cm back and 8 cm up instead.
   why: Waiting after the lift did not end the episode.

### PickPlaceSinkToCounter: object from sink to plate
Scene: Object in the open in the sink, plate on the counter (z 0.92-0.94). Low objects (orange, steak, mango, broccoli) lay on the sink floor 0.46-0.7 m ahead; a 15 cm milk carton stood upright. Plate 0.55-0.68 m to the right, or beyond the carton's reach to the left: drive the base. Broccoli: plate 0.57 m to the left, within reach, no drive.
Key: Vertical grasp, low objects close to the sink floor with a light grip, the carton near its top with the hand turned 45°. Lift to z 1.05 or more, drive sideways if needed, release low over the plate. Success never came at release or the straight rise, but 6-18 steps into home(): always finish with it.
1. Low object: hover open above it, measure again, descend, grip lightly.
   before: mx, my, mango.top, gyaw: measured centre, top, grip yaw; 0.10: 10 cm above the top. o2, ox, oy, yaw: new measurement; on_z: surface under the object. Grasp 5 mm above it (orange), 1 cm (broccoli), at on_z (thin steak, 2.5 cm high mango).
   code:
       m1 = robot.goto((mx, my, mango.top + 0.10), pitch=90, yaw=gyaw, grip='open')
       grasp_z = o2.on_z + 0.005
       m2 = robot.goto((ox, oy, grasp_z), pitch=90, yaw=yaw)
       g = robot.gripper('light')
   after: Holding, 5-7 cm wide.
   why: The second measurement turned the mango's yaw by 10°. The 0.7 cm steak gave no depth from above; the measurement from home worked.
2. Tall carton: turn the hand 45° from the measured grip yaw, centre by wrist picture, descend, close fully.
   before: cx, cy: carton centre; 0.95: 13 cm above its top (0.822); yaw -3: grip_yaw (-48) + 45. (230, 355): carton's wrist pixel; tx, ty: x, y of spot; 0.76: 6 cm below the top.
   code:
       m1 = robot.goto((cx + 0.015, cy - 0.015, 0.95), pitch=90, yaw=-3, grip='open')
       spot = robot.to_world('wrist', (230, 355), z=0.82)
       m2 = robot.goto((tx, ty, 0.76), pitch=90, yaw=-3)
       g = robot.gripper('close')
   after: Descent blocked 1.7 cm below the top, but the grip held.
   why: At the measured yaw the hand was blocked 6 cm above the top and closed empty.
3. Lift straight up; if BLOCKED, pull back toward the robot while rising.
   before: Object held. 1.05: about 11 cm above the plate. Second line, steak blocked at z 0.84: 0.58 is 8 cm nearer the base than the hand, y and yaw unchanged, 1.06 is 14 cm above the counter.
   code:
       m3 = robot.goto((ox, oy, 1.05), pitch=90, yaw=yaw)
       m_lift = robot.goto((0.58, -0.172, 1.06), pitch=90, yaw=-61)
   after: Clear of the sink, still holding.
   why: Broccoli's blocked lift ended tilted above the counter; a goto halfway to the plate at z 1.1, pitch=90, roll=0 set it upright. Carton: lifted to 1.08, then drawn 13 cm in at z 1.15 before driving.
4. Plate out of reach: drive sideways with the object held high.
   before: Base heading 0. dy: plate y minus base y. Drives of 0.35-0.45 m were enough.
   code:
       dy = py - robot.state().base[1]
       dr = robot.drive(0, dy, 0)
   after: Plate 0.32-0.48 m ahead, object held.
5. Locate the plate from its pixel on a known height.
   before: cx, cy: centre of the plate's mask in the right picture (left picture for a plate on the left); 0.953: counter height by the plate's edge plus 1 cm.
   code:
       plate_spot = robot.to_world('right', (cx, cy), z=0.953)
       px, py, pz = plate_spot.xyz
   after: Plate centre known.
   why: measure() on the plate often lacked depth or was 10 cm off; for the orange it worked once the base stood beside the plate.
6. Move over the plate, then lower.
   before: Low object held: hover 12 cm above the plate spot, release at 3 cm (others 2.4-4.5 cm).
   code:
       print('Move over plate:', robot.goto((px, py, pz + 0.12), pitch=90))
       print('Lower:', robot.goto((px, py, pz + 0.03), pitch=90))
   after: Object just above or on the plate.
   why: Carton: hover 22.5 cm, release with the hand 14 cm above the plate, lowered at speed 0.10, because it hangs 13.4 cm below the grasp.
7. Open, rise straight up, send the arm home.
   before: Object at the plate. 0.15: 15 cm above the plate spot (carton: rise 16.5 cm).
   code:
       print('Open:', robot.gripper('open'))
       print('Lift:', robot.goto((px, py, pz + 0.15), pitch=90))
       print('Home:', robot.home())
   after: Success during home().

### PickPlaceToasterToCounter: straight down if free above, nearly level hand if blocked
Scene: Toast stuck out of the toaster; plate nearer the robot; no base drive. A: space above free, pitch 90. B (two kitchens, one with a cabinet above): pitch 90 blocked, pitch 20 from the front.
Key: Lift fully before moving sideways, release low over the plate, then retreat well clear: success came only 5-11 steps into the move home, not at release or during the rise.
1. A: locate the toast top from 12 cm above, grip, lift straight up.
   before: Pixels: same toast point in both pictures. tz: toast top; grip 2.5 cm below it, lift to 12 cm above.
   code:
       sp = robot.to_world('right', (269, 223), pair=('wrist', (261, 223)))
       m2 = robot.goto((tx, ty, tz - 0.025), pitch=90, yaw=0)
       g = robot.gripper('close')
       m3 = robot.goto((tx, ty, tz + 0.12), pitch=90, yaw=0)
   after: Holding about 2.1 cm width.
   why: From home the two views disagreed by 30-41 mm, from above by 3 mm.
2. A: carry at lift height, lower, open, rise 15 cm, home.
   before: px, py: plate centre; pz: plate surface.
   code:
       m2 = robot.goto((px, py, pz + 0.12), pitch=90, yaw=0)
       g = robot.gripper('open')
       h = robot.home()
   after: Success on the way home.
   why: Toast hangs about 10 cm below the grasp.
3. B: open hand level in front, forward around the toast, close, lift.
   before: Toast point (0.531, -0.164, 1.165), toaster top z 1.127. Start 13 cm short, end 2 cm short; lift to 12 cm above the toaster.
   code:
       m1 = robot.goto((0.40, -0.155, 1.18), pitch=20, yaw=0, grip='open')
       m2 = robot.goto((0.51, -0.155, 1.18), pitch=20, yaw=0)
       g = robot.gripper('close')
       m3 = robot.goto((0.51, -0.155, 1.25), pitch=20, yaw=0)
   after: Holding 1.9-2.5 cm width.
   why: At pitch 55 the lift stopped 53 mm short and the toast slipped out.
4. B: carry over the plate, lower with a steep hand, open, rise, home.
   before: px, py: plate centre; z 1.22 and 1.03: 28 and 9 cm above the plate (5 cm in the other kitchen). p: 75.
   code:
       m_over = robot.goto((px, py, 1.22), pitch=45, yaw=0)
       m_down = robot.goto((px, py, 1.03), pitch=p, yaw=0)
       g_open = robot.gripper('open')
       m_lift = robot.goto(by=(0, 0, 0.12))
       h = robot.home()
   after: Success during homing.
   why: Pitch 45 was out of reach that low.

### PickPlaceToasterToCounter: cabinet over the toaster, tilted grasp, base backed up
Scene: Pitch 90 blocked by a cabinet; toast's long side points away from the robot (yaw 0 closes across its thickness). A: toast 5 cm above the rim, pitch 60. B: only 1 cm, pitch 50, narrow gripper.
Key: Lift as far as the cabinet allows, then back out (A) or level the hand while rising (B). Turn the toast on its side, back the base up to reach low, release. Success came only as the empty hand moved on after a first 10-12 cm retreat.
1. A: come down over the toast, close, lift, back out 20 cm.
   before: Toast x 0.56-0.68, rim z 1.105. Grip near mid-length, 2 cm above the rim.
   code:
       m=robot.goto((0.615,-0.140,1.122),speed=0.12);print(m)
       g=robot.gripper('close');print(g)
       m=robot.goto(by=(0,0,0.09),speed=0.12);print(m)
       m=robot.goto((0.40,-0.14,1.27),pitch=50,yaw=0);print(m)
   after: Toast clear of the toaster.
   why: Tilting to 45 over the toaster was blocked.
2. B: pinch the front of the top edge, lift slowly.
   before: Near top corner (0.546, 0.044, 1.121). Points: 2 cm above the top; 2.5 cm past the corner, 1.5 cm below the top.
   code:
       print(robot.goto((0.555,0.042,1.145),pitch=50,yaw=0,grip=0.29))
       m=robot.goto((0.57,0.042,1.107),pitch=50,yaw=0,speed=0.1);print(m)
       g=robot.gripper('close');print(g)
       m=robot.goto(by=(0,0,0.05),speed=0.08);print(m)
   after: Toast up 4 cm, not yet out.
   why: With grip=0.38 the hand stopped 15 mm too high.
3. B: level the hand while rising, then 4 cm higher and back 16 cm at pitch 20.
   before: Hand stuck under the cabinet at z 1.158.
   code:
       for z,p in ((1.165,40),(1.18,32),(1.20,24),(1.215,20)):
           m=robot.goto((0.56,0.043,z),pitch=p,yaw=0,speed=0.12);print(m)
   after: Toast freed.
   why: At pitch 50 every rise was blocked.
4. Back the base up, turn the toast on its side, lower, open. A: turn first (pitch 41.6, yaw 48, roll 59), drive back 0.15 m, release 7 cm above the plate.
   before: B: plate top z 0.944, centre x 0.330. ok = (90, 35): roll, pitch. Points: 18 cm above the plate; 4 cm above, 2 cm short of the centre.
   code:
       print(robot.drive(forward=-0.2))
       print(robot.goto((0.26,-0.159,1.12),pitch=ok[1],yaw=0,roll=ok[0]))
       m=robot.goto((0.312,-0.158,0.988),pitch=35,yaw=0,roll=90,speed=0.12);print(m)
       print(robot.gripper(0.6))
   after: Toast released.
   why: Low poses were out of reach before. Toast sticks out ahead of the fingers, so aim short.
5. Back out, then keep moving away.
   before: by: 10 cm back, 7 cm up. A: 12 cm back, then 8 cm sideways and 12 cm up.
   code:
       print(robot.goto(by=(-0.10,0,0.07)))
       print(robot.home())
   after: Success 10-18 steps later.

### SlideDishwasherRack: pull the rack out by its front edge
Scene: Front edge along y at x 0.31-0.36, z 0.60-0.72. A: door open, hand down; base centred 0.69 m before the edge. B: door part-way down, rail reachable above it, hand at 45°; base left of the door. C: counter edge overhangs the wire; no drive.
Key: Grip the edge and pull slowly, straight towards the robot at constant height, base still; success came during the pull. If the grip slips, hook closed fingers behind the wire. B: do not lower the door first (moved 2°, cost 120 steps).
1. A: open hand down over the edge, lower, close, pull 35 cm.
   before: Edge middle (0.309, -0.500, 0.599). Points: 6 cm above; 3 cm below edge height.
   code:
       m2 = robot.goto((0.309, -0.500, 0.66), pitch=90, yaw=90)
       m1 = robot.goto((0.280, -0.500, 0.57), pitch=85, yaw=90)
       g = robot.gripper('close')
       m2 = robot.goto(by=(-0.35, 0, 0), speed=0.15)
   after: Success during the pull.
2. B: go in diagonally, close, pull 23 cm.
   before: Rail at x 0.31, z 0.645. First point 6 cm nearer and higher.
   code:
       m=robot.goto((.25,-.36,.71),pitch=45,yaw=0,roll=90,grip=0.55);print(m)
       m=robot.goto((.314,-.36,.645),pitch=45,yaw=0,roll=90);print(m)
       g=robot.gripper('close');print(g)
       print(robot.goto((.08,-.36,.65),speed=.2)); print(robot.state())
   after: Success during the pull.
   why: Roll 90 puts one finger above and behind the rail, the other below and in front.
3. C: pinch the wire, pull in 10 cm stages.
   before: T: point near the wire's middle; d: forward and 30° down.
   code:
       print(robot.goto(T-d*.12,pitch=30,yaw=0,roll=90,grip=.7))
       m=robot.goto(T+d*.012,speed=.12);print(m)
       g=robot.gripper('close');print(g)
   after: Slipped in stage two, but 8 cm out, clear of the counter edge.
4. C: lift clear with closed fingers, re-measure, hook from behind, pull.
   before: Wire at x 0.28, z 0.717. Points: 2 cm behind, 5 above; 3 behind, 3 below.
   code:
       print(robot.goto((.298,-.46,.77),pitch=78,yaw=0,roll=0))
       m=robot.goto((.312,-.46,.685),speed=.15);print(m)
       m=robot.goto(by=(-.15,0,0),speed=.15);print(m)
   after: Success 7 steps into the pull.
   why: A hook does not depend on grip.

### SlideDishwasherRack: push a partly extended rack in
Scene: Rack front at x 0.20-0.23. D: door half open, 16 cm gap between its top edge and the rack; the base pushes. E: door open; the arm pushes.
Key: Push with the closed hand at about rim height near mid-width, straight in (+x), until the episode ends; the first push was not enough in either kitchen.
1. D: face the rack middle, base 0.73 m behind the gap; closed fingers down into the gap.
   before: x .115: 8 cm past the door edge; z .85: 19 cm above it; z .635: rim height.
   code:
       print(robot.goto((.11,-.42,.85),pitch=50,yaw=0,roll=0,grip='close'))
       m=robot.goto((.115,-.42,.635),speed=.12);print(m)
   after: Fingers between door and rack.
   why: At rim height pitch 50 needs the hand 0.66-0.78 m ahead of the base.
2. D: drive forward in short pushes, arm held.
   before: Rim 9 cm ahead of the hand. f: metres; second loop follows the first.
   code:
       for f in (.12,.08,.06):
       for f in (.04,.04,.04):
       d=robot.drive(forward=f);print(d,robot.state().at)
   after: Success after about 0.31 m.
   why: The arm cannot hold low pitches close in.
3. E: base back 0.25 m and in front of the rack; push hand-down, back off 9 cm, push deeper tilting to 45 in the same move.
   before: Rack front x 0.226, rim z 0.560. x 0.16: 7 cm in front; x 0.50: 27 cm past the starting front.
   code:
       m1 = robot.goto((0.16, -0.40, 0.55), pitch=90, yaw=0, roll=0, grip='close')
       m2 = robot.goto((0.45, -0.40, 0.55), pitch=90, yaw=0, roll=0)
       m0 = robot.goto((0.26, -0.40, 0.55), pitch=90, yaw=0, roll=0)
       m = robot.goto((0.50, -0.40, 0.55), pitch=45, yaw=0, roll=0)
   after: First push blocked at x 0.348; success during the tilted push.
   why: Pitch 90 cannot reach x 0.50; pitch 45 can, but not 0.35, so make no stop there.

### TurnOffStove: knobs reachable from above, turn by yaw
Scene: Two kitchens, knob row at z about 0.92. The knob's bar stood about 35° or 77° counter-clockwise of off.
Key: Point straight down, match yaw to the bar's angle from off, close, then turn clockwise by lowering yaw to 0 or slightly past. Success came during the turn, before release.
1. From 8 to 14 cm above, descend slowly with yaw at the bar's angle, then close.
   before: Open hand above the knob. (0.253, 0.212): knob centre; z 0.935: 1 cm above the measured knob point (6 mm also worked); yaw 77: the bar's angle.
   code:
       m=robot.goto((0.253,0.212,0.935),pitch=90,yaw=77,roll=0,grip=0.5,speed=0.12);print(m)
       g=robot.gripper('close');print(g)
   after: Holding 2.1 to 3.8 cm.
   why: The fingers close across the bar.
2. Lower yaw in place.
   before: Knob held at yaw 77. y: yaw targets; 0 is the estimated off angle.
   code:
       if g.holding:
           for y in (50,25,0,-8):
               print(robot.goto(m.at if y==99 else (0.253,0.212,0.935),pitch=90,yaw=y,roll=0))
   after: Success between yaw 28 and 0. In the other kitchen one move from 32 towards -5 was enough.

### TurnOffStove: knobs on an upright front, turn by increasing roll
Scene: Three kitchens, base heading 0. Knobs at z 0.84-0.85 (two kitchens): level hand, one long turn. Knob at z 0.815, reachable only with the hand pitched down about 40°: repeated short turns.
Key: Grip at a low roll to leave room, then increase roll in place. Level: from roll 35 or 90 towards 175-180. Pitch 40: from -20 to 35, release, return, repeat. Success came during a turn, with the knob held.
1. Back the base until dry runs reach the knob.
   before: Level: base 0.39 m short of the knob; -0.08 m is backwards. Pitch 40: x is the knob, bx the base, 0.65 the wanted distance.
   code:
       d = robot.drive(-0.08, 0, 0)
       print("drive:", robot.drive((x - 0.65) - bx, 0, 0))
   after: Level: 0.47 m from the knob, 0.23 m to its side. Pitch 40: 0.65 m.
   why: Level failed at 0.33 and 0.39 m; at 0.57 m it worked in one kitchen only after the arm first went to the knob at pitch 60. Pitch 40 failed at 0.35 to 0.55 m, passed at 0.65 and 0.70.
2. Level hand: approach at low roll and grip.
   before: y, z: knob centre; x 0.145: 7 cm in front; 0.215: knob face; roll 35: the knob's angle in the wrist picture (90 in the other kitchen).
   code:
       m1 = robot.goto((0.145, y, z), pitch=0, yaw=0, roll=35, grip=0.5)
       m2 = robot.goto((0.215, y, z), pitch=0, yaw=0, roll=35)
       g = robot.gripper('close')
   after: Holding 3.1 to 3.7 cm.
   why: Turning at pitch 60 blocked after 4-10°. Gripping at roll 195 and turning down, then up to 207, did not succeed.
3. Level hand: increase roll in stages.
   before: Knob held at roll 35. r: roll targets.
   code:
       if g.holding:
           for r in [90, 135, 175]:
               m = robot.goto(roll=r)
   after: Success on the way from 126-132 to 175-180.
   why: Carry on if the finger gap shrinks or a move reports a joint limit (at 126 in one kitchen); the next move still succeeded.
4. Pitch 40: go in along the pitch line at roll -20 and grip.
   before: x, y, z: measured knob; pre: 6 cm back along the 40° line; x - 0.01: 1 cm short of the knob.
   code:
       pre = (x - 0.046, y, z + 0.039)
       print("pre:", robot.goto(pre, pitch=40, yaw=0, roll=-20, grip='open'))
       m1 = robot.goto((x - 0.01, y, z), pitch=40, yaw=0, roll=-20)
       g = robot.gripper('close')
   after: Holding about 4.0 cm.
   why: From grips at roll 0, turns blocked at -6 and +8.
5. Pitch 40: turn, release, back out; then approach, grip and turn again.
   before: Knob held at roll -20; 35: target roll; pre as before.
   code:
       m2 = robot.goto(roll=35)
       robot.gripper('open')
       robot.goto(pre, pitch=40, yaw=0, roll=-20)
   after: The first turn did not end the episode; the second did.

### TurnOnElectricKettle: press the lever from the side, under the handle
Scene: Five kitchens, kettle within reach without driving. The lever is a small tab low on the right side (-y), 2 to 5 cm above the counter, usually with the handle 3 to 6 cm above it. Lever position and reachable hand angles differed.
Key: Triangulate the lever from two views. With closed gripper slip in under the handle, then press slowly straight down to 1.5-3 cm below the lever. Choose the angle by dry runs of staging and pressed poses: yaw 90 with pitch 0, 40 or 45; or diagonal, pitch 30 yaw 45 or pitch 45 yaw 60. Yaw 0 failed at pitch 20 to 60.
1. Stage outside the lever at the pressing angle.
   before: lx, ly, lz: measured lever. Line 1, yaw 90: 10 cm outside, 1.2 cm above (pitch 40-45: 10-15 cm outside, 11-15 cm above). Line 2, diagonal: 4 cm back in x and y, 3 cm above.
   code:
       m1 = robot.goto((lx, -0.22, lz + 0.012), pitch=0, yaw=90, grip='close')
       m1 = robot.goto((lx - 0.04, ly - 0.04, lz + 0.03), pitch=30, yaw=45, grip='close')
   after: Closed hand clear of kettle and handle.
   why: The handle blocks a straight descent.
2. Move in to 1-3 cm above the lever, then press down.
   before: Hand staged. Lines 1-2: yaw 90, 8 mm short of the lever, then 3 cm below it. Lines 3-4: diagonal, 6 mm short, then 2.5 cm below.
   code:
       m2 = robot.goto((lx, ly - 0.008, lz + 0.012), pitch=0, yaw=90, speed=0.1)
       m3 = robot.goto((lx, ly - 0.008, lz - 0.030), pitch=0, yaw=90, speed=0.1)
       m2 = robot.goto((lx - 0.006, ly - 0.006, lz + 0.015), pitch=30, yaw=45, speed=0.1)
       m3 = robot.goto((lx - 0.006, ly - 0.006, lz - 0.025), pitch=30, yaw=45, speed=0.05)
   after: Success during the press in four kitchens. In the fifth a press aimed 2 cm below stopped 1 cm short; pushing again to 4 cm below succeeded.

### TurnOnMicrowave: press start with the closed gripper, then back well away
Scene: Keypad facing the robot at z 1.17 to 1.23. Start's place on the keypad differed (bottom left, bottom right, upper right, below 9): find it in the pictures and triangulate from two views. Usually no driving was needed; in one kitchen level poses 5 and 15 cm in front failed dry runs, so the base backed up first.
Key: Push straight in, aiming 1.5 to 2 cm behind the button, then pull straight back 16 to 22 cm. Success came only during the retreat, never at the press; 10 cm back was not enough in one kitchen.
1. Only if level poses fail dry runs: back up, and pitch the hand 10° near the panel.
   before: -0.20: metres backwards. (0.28, -0.206, 1.185): 6 cm in front of that kitchen's button.
   code:
       d = robot.drive(forward=-0.20)
       m1 = robot.goto((0.28, -0.206, 1.185), pitch=10, yaw=0, roll=0)
   after: Within 7 mm of target. Press and retreat as below, keeping pitch 10.
   why: At pitch 0 a wrist joint limit left the hand 23 mm off.
2. Bring the closed gripper in front of the button, then line up closer.
   before: sx, sy, sz: measured button, sx 0.325. -0.12: 12 cm in front (10-16 worked); 0.28: 4.5 cm in front.
   code:
       m = robot.goto((sx - 0.12, sy, sz), pitch=0, yaw=0, roll=0, grip='close')
       robot.goto((0.28, sy, sz), pitch=0, yaw=0, roll=0)
   after: Within 5 mm of the button's y and z.
3. Press slowly, then pull straight back.
   before: 0.345: 2 cm beyond the button's x; 0.12: about 20 cm in front of it.
   code:
       robot.goto((0.345, sy, sz), pitch=0, yaw=0, roll=0, speed=0.08)
       robot.goto((0.12, sy, sz), pitch=0, yaw=0, roll=0)
   after: Press stopped 26 to 35 mm short, often pushing the base; success about 15 steps into the retreat.
   why: Stopping short is expected: it shows contact.

### TurnOnSinkFaucet: push the lever sideways with closed fingers from the gap beside the faucet body
Scene: Three kitchens, robot facing +x, short upright lever on the -y side of the faucet body. The gap decides the way in: A) about 3.5 cm: from the front; B) about 6 cm: from above; C) spout close beside a lever already tilted about 50° toward the robot: from the front.
Key: Put the closed fingers between body and lever, then move 6-8 cm in -y and about 1 cm down. No grip needed. All succeeded during this push. In C, gripped outward pulls slipped off.
1. A: enter from the front, push
   before: Base 0.70 m short of the lever, level in y. P: in the gap, 2 cm from the lever, mid-lever height. d: pointing direction at yaw 30, pitch 20. Closed hand at q=P-0.13*d.
   code:
       A=dict(pitch=20,yaw=y,roll=90)
       m=robot.goto(tuple(P),speed=0.15,**A);print(m)
       print(robot.goto(by=(0,-0.06,-0.01),speed=0.15,**A))
   after: Success during the push.
   why: Roll 90 turns the hand's width vertical, clear of the spout.
2. B: lower in from above, push
   before: Lever tip (0.67, -0.051, 1.029), pipe y 0.01. Closed hand staged 17 cm out in -y, 14 cm above the tip. Waypoints: over the outside, over the gap, in the gap at tip height.
   code:
       A=dict(pitch=42,yaw=90,roll=0)
       for q,s in [((0.672,-0.075,1.12),.25),((0.672,-0.028,1.075),.2),((0.672,-0.026,1.025),.12)]:
           m=robot.goto(q,speed=s,**A);print(m);ok=ok and m.ok
       print(robot.goto(by=(0,-0.08,-0.012),speed=.12,**A))
   after: Success during the push.
   why: Pitch 60 was blocked 5.4 cm too high.
3. C: enter beside the tilted lever, check y, sweep
   before: Lever tip (0.779, -0.144, 1.042); closed hand in front. P: 2-3 cm beyond the tip, 3 cm to its +y side, 1-2 cm below. Q: 7.5 cm from P in -y.
   code:
       C=dict(pitch=22,yaw=25,roll=-78)
       P=(0.803,-0.110,1.028);Q=(0.803,-0.185,1.018)
       m=robot.goto(P,**C);print(m)
       if m.at[1]>-0.125: print(robot.goto(Q,**C))
   after: P missed by 17 mm, but on the right side of the tip; success during the sweep.
   why: Yaw 20, roll -90 was blocked; these are about the angles the hand already had.

### TurnOnSinkFaucet: grip the lever, arc it toward the robot, then pull it sideways
Scene: Two kitchens: small upright lever 5-7 cm high, free space on its right (-y). D: one grip was enough. E: a thin rod slipped out and was gripped again.
Key: Grip from the right, arc toward the robot about the lever's foot, then pull 5-6 cm right, still gripping. Both succeeded during the pull, not the arc. In E, a pull after a regrip without a fresh arc slipped.
1. Grip from the right
   before: Base driven until the lever is in reach. stage: 6.5 cm right of the lever (9 cm was out of reach in E). target: lever, 3-4 cm above its foot.
   code:
       m1 = robot.goto(stage, pitch=20, yaw=90, roll=0, grip='open')
       m2 = robot.goto(target, pitch=20, yaw=90, roll=0, speed=0.1)
       g = robot.gripper('close')
   after: Lever held.
   why: In D, closed-hand pushes were blocked.
2. Arc toward the robot
   before: pivot: lever's foot. D: ang -75. E: -60, then -20.
   code:
       a1 = robot.arc(pivot, ang, axis='y', speed=0.08)
   after: Roll about -75, near a joint limit; no success yet.
   why: -90 was unreachable in D.
3. D: draw nearer and down with less roll, pull right
   before: Hand at (0.654, -0.045, 1.003), gripping. Targets: 3 cm nearer and lower; then 5 cm right.
   code:
       m1 = robot.goto((0.625, -0.045, 0.970), pitch=15, yaw=75, roll=-50, speed=0.1)
       m2 = robot.goto((0.625, -0.095, 0.970), pitch=15, yaw=75, roll=-50, speed=0.1)
   after: Success during the second move.
   why: A similar pull at roll -76 was unreachable.
4. E: regrip at roll 0, arc again, pull right
   before: Open hand moved from 5 cm right onto the tilted lever, 3.3 cm nearer than the pivot and 2.3 cm above it, pitch 20, yaw 90, roll 0.
   code:
       g1 = robot.gripper('close')
       a1 = robot.arc(pivot, -50, axis='y', speed=0.12)
       m1 = robot.goto(by=(0.0, -0.06, -0.01), speed=0.15)
   after: Success during the pull.
   why: Pulling on from the first grip near the joint limit lost the lever.
