This is a summary of earlier episodes, done with the same tools in other kitchens. The steps are those of episodes that ended in success. Where others failed in the same scene, "Decided" says what made the difference and "Evidence" what shows it. Their tasks are not yours: a part of it may show how to do one part of yours. Layouts, appliances and all positions can differ. In each card, "before" says what the numbers of the code mean, so that you can put in your own.

### CloseBlenderLid: grip the knob from above, centre over the measured rim, lower until stopped, release, move away
Scene: 5 kitchens, lid on the counter, knob up. In 3 it lay 24-28 cm beside the jar: no base drive. In 2 it lay about 0.4 m left of the blender: drive 0.20-0.35 m sideways first until both are reachable.
Key: Centre the lid over the rim, not over a guessed blender centre (3-5 cm off). Lower slowly until the hand stops, release, then always move the hand away: success came only 17-22 steps after release or while the hand moved clear.
Decided: 2 kitchens: lid centred over the jar. Certain in one (5.5 cm too far forward failed), most likely in the other (1.5-2 cm off was too much). Measure the rim before grasping from two views: left and right cameras, or two straight-down wrist views a few cm apart; not one side-camera pixel or base plus guessed depth. If BLOCKED 1.5-2 cm higher than a seated lid should be, do not release, nudge or press: lift, measure again, re-centre.
Evidence: Kitchen 1: success rested at z 1.388; failure BLOCKED at 1.407 twice. Kitchen 2: success released unblocked at 1.389, within 3 mm of the rim centre; failure released blocked at 1.404 (home() blocked after release may also have tilted its lid).
1. Find the knob in the wrist picture from 10-14 cm above, descend slowly, close.
   before: kx, ky: knob centre from its wrist pixel projected to knob-top height (0.970). 1.0: 3 cm above the top; 0.956: 1.4 cm below.
   code:
                   m=robot.goto((kx,ky,0.956),pitch=90,yaw=0,speed=.08);print(m)
                   g=robot.gripper('close');print(g)
   after: Holding, grip 4.9-6.4 cm wide.
   why: First estimates were 1.5-3 cm off.
2. Lift beside the jar to 7-12 cm above the rim, cross over, correct the position there.
   before: rim: centre fitted to edge pixels in two cameras; 1.445: 8 cm above it. servo: helper repeating goto with the measured error added, until within 3 mm.
   code:
                   servo((*T,1.445),n=3)
   after: Within 2 mm of the rim centre.
   why: The first move stopped 5 mm low. The 2 driven kitchens shifted the lid by eye from pictures, 2.5-3 cm.
3. Lower in 1 cm steps until the hand stops following.
   before: Lid over rim centre (0.347, 0.067), rim z 1.365.
   code:
                   for z in (1.41,1.40,1.39,1.38,1.37):
                       m=robot.goto((0.347,0.067,z),speed=0.04);print(m)
                       if not m.ok or m.at[2]-z>0.006: break
   after: Hand at rest 2.1-4.4 cm above the rim.
4. Open, rise straight up 5-12 cm, then move back and away from the jar.
   before: d: offsets toward the robot (-x) and away from the jar (here -y), e.g. (-.08,-.12,0); use the first whose dry run is ok.
   code:
                   print(robot.gripper('open'))
                   print(robot.goto(by=(0,0,0.05),speed=.1))
                           print(robot.goto(by=d));break
   after: SUCCESS during the rise, this move or home().
   why: home() from straight above the jar can press on something and stop.

### CloseFridge: swing the door from its outer side with arm or base, then push it shut with the base
Scene: Side-by-side or French doors open about 90° toward the robot, one or both to close. Arm sweep (4 kitchens) if the arm reaches round the hinge; base push (3 kitchens) if arm moves hit a joint limit or overstretch and there is floor to back off and pass in front. If the robot starts on a door's inner side, drive round the free edge first.
Key: Closed hand round the free edge to the door's outer side, swing it past halfway (arm reaches 44-60°), then push straight toward the fridge, best with the base. The arc alone never shut a door.
Decided: Not certain: sweep with a few goto points to about 60°, then drive forward 0.18-0.19 m. Do not rely on push_arc to close: slow, can stop short. Do not count a door as closed after a strained push; push on with the base.
Evidence: One kitchen. Right door: success took 81 steps; the failure's push_arc did not succeed in 170. Left door: success drove the hand to x 0.577; the failure's stopped at 0.496.
1. Arm sweep: bring the closed hand round the free edge.
   before: Left door, hinge (0.6, 0.41), free edge x 0.21. Base 0.95 m in front of the hinge, 0.15 m inward, heading -5. Second point: 4 cm past the edge, 0.12 m outward.
   code:
               print(robot.goto((0.08,0.52,1.1),pitch=45,yaw=-45,roll=0))
               print(robot.goto((0.25,0.53,1.05),pitch=45,yaw=-60))
   after: Hand outside the door.
   why: Pitch 45 reached much further than pitch 0.
2. Sweep about the hinge, then drive forward with the arm held.
   before: Q(a, r, 0) = (0.6 - r*cos a, 0.41 - r*sin a, 1.05); a: closing angle, r: push radius. yw(a) = -60+a*60/90. Right door: mirror. 0.18: about hand to fridge front.
   code:
               for a in (12,30,45,60,75):
                   q=Q(a,0.33,0.0)
                   try:m=robot.goto(q,pitch=45,yaw=yw(a))
               print(robot.drive(forward=0.18))
   after: 75° out of reach; drive stopped 14 mm short, door flush.
   why: The base gives the reach the arm lacks.
3. Alternative sweep: push_arc, then drive 0.35 m forward in line with the hinge.
   before: Hinge (0.70, 0.42), hand height 1.1; hand 5 cm in from the free edge, 8 cm outside the door. 88: degrees (negative for a right door).
   code:
               r=robot.push_arc((0.70,0.42,1.1),88,axis='z',push=(0,-1,0),press=0.04)
   after: Stops at 44-60°. One kitchen instead moved the base to 0.66 m before the hinge and pushed mid-door 6 cm past the hinge's x by hand.
   why: A start too far from the door touched nothing.
4. Base push: put the hand outside the door, arm bent.
   before: Base 0.44 m short of the free edge, 0.10 m outside the face. Hand 8 cm past the edge, 17 cm outside; z=1.3 (1.08-1.3 worked), p=15, y=0.
   code:
               m=robot.goto((0.40,0.43,z),pitch=p,yaw=y);print(m)
   after: Hand within 1 cm.
   why: From further back, z 0.92-0.95 was blocked.
5. Drive sideways, then forward, arm held.
   before: Left door: base goes right (mirror for a right door). In all 0.48 m sideways, 0.24 m forward.
   code:
               if m.ok: print(robot.drive(0,-0.30,0))
               print(robot.drive(0,-0.12,0))
               print(robot.drive(0.12,-0.06,0))
               print(robot.drive(0.12,0,0))
   after: Shut. Right doors: 0.28-0.42 sideways, 0.26 forward.
6. Second door: open the gripper, back out, cross in front with the arm pose kept, drive in, close the gripper, push mirrored.
   before: -0.36: hand 9 cm short of the other door's edge. Cross until 21 cm outside its face, then 0.17 forward.
   code:
               print(robot.gripper(0.7))
               print(robot.drive(-0.36,0,0))
   after: Hand 8-9 cm past the edge.
   why: A gripper closed on the handle would pull the door open again.

### CloseToasterOvenDoor: raise the door with closed fingers from under its front or side edge, then push it over the hinge
Scene: Door hinged at the bottom, open about level, few cm free beneath. Front edge (4 kitchens): base 0.94 m from the hinge: way 1; about 0.7 m: way 2. Side edge (1 kitchen), where the 5 cm gap is reachable from the side: way 3.
Key: No grasp. Ways 1 and 2: fixed pitch 33-50°, under the front edge, up and forward around the hinge, ending 14-18 cm above it. Way 3: swing to about 20° short of closed, then push the face.
Decided: Not certain. Front edge (2 kitchens): do not grip handle or edge and swing it; when a result says the elbow is straight, drive closer instead of repeating far-back pushes. Side edge (1 kitchen): raise only part way with the elbow bent, keep about 100 steps for the face push; no driving with the arm stretched.
Evidence: Kitchen A: success at pitch 33°; failure when pitch had to turn 31° to 96°, arm blocked, handle lost. B: a 0.12 m drive after blocked pushes closed it in 31 steps; failures lost edge grips and spent 96 and 137 steps on far-back arcs. Side-edge kitchen: success freed the hand with 178 steps left; failure, base 15 cm further back, spent 172 steps on a long arc, elbow straight at 57°.
1. Ways 1, 2: close the gripper, back off, go in front of the edge, then under it.
   before: fx, fy, fz: middle of the front edge. Pitch: one whose dry runs pass for all points (45; 33 or 38 from further back).
   code:
           ('pre',   (fx - 0.06, fy, fz - 0.02)),
           ('under', (fx + 0.00, fy, fz - 0.02)),
   after: Even 1-6 cm short, lifting worked.
2. Way 1: hook 2-3 cm past the handle, lift in small arc steps, drive with the hand held.
   before: wp(a,r,o): a door angle, r distance from hinge (3 cm less than the handle's), o offset below the door plane. kw: pitch=33,yaw=0,roll=0. 0.12: 2 cm more than hand to hinge.
   code:
           m=robot.goto(wp(15,.225,.045),speed=.15,**kw);print(m)
           for a,o in ((30,.035),(46,.022)):
               m=robot.goto(wp(a,.225,o),speed=.2,**kw);print(m)
           m=robot.goto(wp(63,.22,.005),speed=.2,**kw);print(m)
           print(robot.drive(0.12,0,0))
   after: Shut during the drive.
   why: Hooking 2 cm less deep at the handle's radius lost the door.
3. Way 2: push up and forward. If blocked (2 of 3 kitchens), pull back 4 cm, drive to about 0.58 m from the hinge, push again at pitch 45.
   before: Hinge (x 0.42, z 0.97). Points 8, 14 and 18 cm above it, the last at its x.
   code:
           d = robot.drive(forward=0.12)
           ('p1', (0.26, -0.06, 1.05)),
           ('p2', (0.35, -0.06, 1.11)),
           ('p3', (0.42, -0.06, 1.15)),
   after: Shut during p3.
   why: From further back the elbow was too open to press.
4. Way 3: fingers sideways under the side edge, swing up in pieces of 20, 25, 20, 20° until blocked.
   before: Right edge y -0.03, underside z 0.975; goto ends 7 cm inside. (.43,0,.97): on the hinge line; a: degrees.
   code:
           print(robot.goto((.28,-.13,.95),pitch=15,yaw=90,roll=0))
           m=robot.goto((.275,0.045,.945)); print(m)
           m=robot.arc((.43,0,.97),a,axis='y',speed=.12); print(m)
   after: Door stays up.
   why: Only 3 cm under left the door flat.
5. Way 3: take the hand out sideways, go to the front, push the face at a slant.
   before: z 1.065: 10 cm above the hinge, below the handle. Last x: 2.5 cm past the hinge.
   code:
           print(robot.goto((.16,-.05,1.065),pitch=5,yaw=45,roll=0))
           m=robot.goto((.27,0.0,1.065),pitch=2,yaw=28,roll=0); print(m)
           print(robot.goto((.43,.07,1.065)))
           print(robot.goto((.455,.075,1.065)))
   after: Shut.
   why: At yaw 0 too close to the base, elbow fully bent.

### CoffeeSetupMug: rim grip with a 60° tilted hand, if nothing hangs low over the tray
Scene: Two kitchens, upright mug just in front of the machine. With a portafilter handle or low spout over the tray, use the flat-hand card.
Key: Hold the rim wall opposite the mug handle at pitch 60, yaw 0. Shift by the mug-to-tray offset, lower, open partly. Success came during homing, not at release.
Decided: Grasp already tilted 60°: a straight-down hand hits the machine before the mug is over the tray. A reachable dry run does not prove clearance. After BLOCKED keep the grip and back out; never go on to release. Not certain: lift height or base distance may also have caused one block.
Evidence: 2 kitchens: pitch 60 arrived in both; pitch 90 stopped twice about 10 cm short, pitch 81 stopped 108 mm short.
1. Back the base until the mug is 0.5-0.6 m ahead, then grip the wall and lift 5-7 cm.
   before: Rim centre (0.194, -0.023, 1.014), left edge y 0.014. x: centre + 0.5 cm; z: rim + 6 cm, then 1.4 cm below the rim.
   code:
       mv = robot.goto((0.199, 0.014, 1.074), pitch=60, yaw=0, roll=0, grip=0.5)
       mv = robot.goto((0.199, 0.014, 1.000), pitch=60, yaw=0, roll=0, speed=0.1)
   after: Closed on about 0.8 cm.
   why: Roll 0 closes the fingers across the wall.
2. Carry level over the tray, lower, open partly.
   before: x, y: tray centre plus the hand's offset from the mug centre. z: grasp + 7 cm, then grasp + tray height.
   code:
       print(robot.goto((0.280, -0.073, 1.045), speed=0.05))
       print(robot.gripper(0.4))
   after: No success yet.
3. Draw off along the tilt, then back and up, then home.
   before: 7 cm along the 60° direction; then 15 cm back, 8 cm up.
   code:
       print(robot.goto(by=(-0.035, 0, 0.0606), speed=0.1))
       print(robot.goto(by=(-0.15, 0, 0.08)))
       print(robot.home())
   after: Success while homing.

### CoffeeSetupMug: flat hand, slide in under a portafilter or low spout
Scene: Three kitchens. A: portafilter handle in the hand's way: body grip from the side. B: spout only 2 cm above the mug: handle grip, level hand. C: body too wide (9 cm), portafilter handle above, steam wand right: handle grip from the front, pitch 30.
Key: Slide in slowly with the mug just above the tray, release, retreat far. Success came only late in the retreat: A homing after 12 cm, B after 15 cm, C after 22 cm.
Decided: C: choose the grasp for the placement: handle from the front, hand beside the machine's centre line, not the rim at pitch 90 or 45. If a slide is blocked, do not release: back off with the mug and change the angle. A, not certain: come from the side (base 0.25 m sideways, yaw -50, pitch 25), not at yaw 0.
Evidence: C, 1 kitchen: handle grip reached x 0.518, rim grips stopped at 0.32-0.457. A, 1 kitchen: yaw -40, pitch 40 blocked 61 mm short; yaw -50, pitch 25 got within 1 cm; yaw 0, pitch 35 failed 100 mm short.
1. Back the base off first (B 0.28 m, C 0.47 m; A also 0.25 m aside, turned -20). A: grip the body at yaw -40, pitch 40, lift 7.5 cm, turn flatter, slide in, lower.
   before: First point 11 cm before the spout along the new yaw; second: spout x, y, tray height + 7 cm.
   code:
                   m1 = robot.goto((0.34, -0.05, 1.05), pitch=25, yaw=-50, roll=0, speed=0.12)
                       m2 = robot.goto((0.440, -0.105, 1.048), pitch=25, yaw=-50, roll=0, speed=0.10)
                           m3 = robot.goto(by=(0, 0, -0.015), speed=0.05)
   after: Mug under the spout.
   why: The hand seemed to hit the portafilter handle.
2. B, C: approach the handle along the hand's direction, close, lift 8.5-10 cm.
   before: B: H: handle's outer bar; u: unit vector handle to mug, y 35°. C: same bar, 4 mm past it at pitch 30, yaw 0.
   code:
                   print(robot.goto(tuple(H-u*0.11+[0,0,0.02]),pitch=0,yaw=y,roll=0,grip=0.6))
                   m=robot.goto(tuple(H+u*0.006),pitch=0,yaw=y,roll=0,speed=0.12);print(m)
   after: Holding.
   why: B: yaw 52 from farther right was blocked.
3. B, C: line up before the machine (B at yaw 18, C by base moves), then slide in.
   before: Hand target = mug target minus mug-to-hand offset. B: g2: under the spout, grasp + 7 cm; y2: 18. C: arm steps, stopping just short of the wand.
   code:
                       r=robot.goto(g2,pitch=0,yaw=y2,roll=0,speed=0.08);print(r)
   after: Mug over the tray.
   why: B: reachable at yaw 15-25, not 0-10. C: 4 cm short of the spout was enough.
4. Lower about 1 cm, open (B, C partly), retreat along the hand until success.
   before: B: t: yaw 18° in radians. C: 9 cm along the hand, 13 cm back, then 8 cm back and 5 cm up. A: 12 cm back, 4 cm up, home.
   code:
           print(robot.gripper(0.45))
                   print(robot.goto(by=(-0.16*math.cos(t),-0.16*math.sin(t),0.0),speed=0.15))
                   print(robot.goto(by=(-0.08,0,0.03)))
   after: Success during the last move.

### NavigateKitchen: back off, line up with the target, face it squarely, drive in
Scene: Four kitchens, start (0, 0) heading 0 facing a counter. Target: coffee machine on the same counter; dishwasher or sink behind; sink in an island behind.
Key: Back off 0.3-0.5 m, get level with the target's measured centre, face its front, close in. Success always came during the closing drive, not on being level.
1. Same counter: drive along it, then turn in.
   before: drive(forward m, left m, left turn°). y: machine centre; x 0.0: 0.47 m short of its centre.
   code:
       print(robot.drive(-0.3, 0, 90))
       print(robot.drive(to=(-0.3, y), heading=90))
       print(robot.drive(to=(0.0, y), heading=0))
   after: Success in the last drive.
2. Target behind: back off, turn round, then drive up square. A dishwasher slightly right took two short diagonal drives (0.6 and 0.25 m).
   before: yc: sink's middle; x -0.95: 0.2 m before the counter edge.
   code:
       print(robot.drive(-0.5, 0, 90))
       print(robot.drive(0, 0, 90))
       print(robot.drive(to=(-0.95,yc),heading=180)); robot.look('all',tile=True)
   after: Success in the closing drive.
   why: Facing the sink 0.64 m from the edge was not enough.
3. Island sink: after turning round, go through the aisle, face it, drive in.
   before: Sink centre (-2.645, -0.208); aisle line y 0.85, 1.06 m from it.
   code:
           d2 = robot.drive(to=(-2.65, 0.85), heading=-90)
       print(robot.drive(0.45, 0, 0))
   after: Success in the last drive.

### OpenCabinet: two doors, pull each by its handle, then widen by a base turn or a push from inside
Scene: Four kitchens. Upper cabinet, doors hinged at the outer edges, bar handles at the centre. Three had floor free for the base to swing round each hinge: base turn. If not, push from inside (one kitchen, arm pulls reached 50°).
Key: Per door: two arm arcs about the measured hinge (60-65°), then 28-30° by driving the base about it. Finish one door, retreat, then the other. Success came while widening the second door in all four.
Decided: One kitchen each, only the first certain. (1) Keep the first door open while leaving: arm about 65°, base turn 30°, hand 8 cm sideways off the door, base back 0.27 m, then home; not 80° by arm alone and homing beside the door. (2) Same; do not sweep to the other handle from a parked base; after BLOCKED re-measure the first handle. (3) 60° by arm plus 30° by base, not 85° by base alone. (4) Push both doors from inside; if one wide push does not end it, push the other.
Evidence: (1) Failure: home blocked, door later 15° open. (2) Failure: 70° by arm only, left handle later at its closed position. (3) Failure: 85° drive stopped at 42°. (4) One failure pushed only the right door; another lost the left handle 19° short.
1. Park in front of the left handle, grip it, swing with two arcs.
   before: Base about 0.69 m back at the handle's y; hand 12 cm in front, then 1 cm past it, part open (0.6). H_L: measured outer door edge at grip height. Negative opens a left door, positive a right one. a: -30 to -35, largest reachable in a dry run.
   code:
       print('arc -30:', robot.arc(H_L, -30))
       print('arc', a, robot.arc(H_L, a))
   after: Yaw -60 to -64, still holding.
   why: 9 cm further back the arm was almost straight and the move was refused.
2. Turn the base about the hinge.
   before: Handle held. H_L[:2]: hinge x, y.
   code:
       print('drive turn:', robot.drive(turn=-28, about=H_L[:2]))
   after: Door about 85° open. The handle may slip out; harmless.
   why: The arm could not reach much further.
3. Release, base back 25 cm, home, park at the right handle; repeat with positive angles.
   before: H_R: right door's outer edge; second arc 30-40.
   code:
       print('arc 30:', robot.arc(H_R, 30))
       print(robot.drive(turn=28, about=H_R[:2]))
   after: Success during the drive.
4. Instead of base turns: after both pulls, closed hand through the gap, push left, then right.
   before: y 0.08: midway between the closed handles; x 0.14: 30 cm before the door plane. Push at yaw 35 towards the left hinge's y (0.575) in short moves; return through the gap and push at yaw -35 to just past the right hinge's y (-0.42).
   code:
       print(robot.goto((-0.10,0.08,1.56),pitch=0,yaw=0,roll=0,grip='close'))
       print(robot.goto((0.14,0.08,1.56),pitch=0,yaw=20,roll=0))
       for p,y in (((0.14,0.28,1.56),35),((0.10,0.44,1.56),35),((0.08,0.53,1.56),35)):
           m=robot.goto(p,pitch=0,yaw=y,roll=0,speed=0.15);print(m)
   after: Left nearly 90° open; success on the way to y -0.38.

### OpenCabinet: single door, pull by the handle, then sweep it wider from behind
Scene: One kitchen. Door hinged on its right; another cabinet on the hinge side.
Key: Pulling by arcs of 30, 20, 15° stalled at 60° without success. Success came while the closed gripper, well behind the free edge, swept round the hinge in 8° steps, at 68-76°.
1. Release, home, take the closed gripper round the free edge and deep behind the door.
   before: Door fell back to 41°, edge at (0.007, -0.033): x 0.15 is 14 cm deeper, y -0.07 is 4 cm right of it.
   code:
       print(robot.goto((0.15,-0.01,1.5),yaw=-95))
       m=robot.goto((0.15,-0.07,1.5),speed=0.1);print(m)
   after: Hand behind the door.
   why: Near the free edge the push met nothing.
2. Repeat 8° moves round the hinge.
   before: Hinge (0.385, -0.46). r0, a0: hand's distance and angle about it (0.47 m, 44°); a starts at a0.
   code:
       a+=8
       r=max(0.40,r0-0.002*(a-a0)); t=math.radians(a)
       q=(0.385-r*math.sin(t),-0.46+r*math.cos(t),1.5)
       try: m=robot.goto(q,pitch=0,yaw=-95-0.3*(a-a0))
   after: Success on the way to 76°.
   why: A straight 22 cm push was blocked.

### OpenDrawer: grip the bar handle, or hook it from above, then back the base away
Scene: Five kitchens: drawer under a counter, bar handle at z 0.74-0.76, base heading 0, drawer opens towards -x. Four gripped the bar, at pitch 8 (one) or 34-45 (three). One, with only a few cm between bar and drawer face, needed closed fingers hooked behind it after three open-finger approaches failed.
Key: Grip: base in line with the handle's y, 0.70-0.74 m back, roll 90, last move at speed 0.1-0.15; close, drive straight back in stages, gripper closed to the end. Hook: closed fingers, pitch 57-58, roll 0.
Decided: One kitchen: nearly level pitch (8), base 0.74 m back. If the hand stops short, do not steepen or drive closer: back off, level at handle height, go straight in. Dry runs calling steep poses under a counter reachable are not to be trusted.
One kitchen, not certain: grasp depth. Come in at pitch 40-42 to within 2.5 cm of the handle. If 4 cm or more short and the width reads well above the bar's, reopen and approach shallower, even if it says holding.
Hook kitchen: fingertips must be behind the bar before pulling; start from above, not from a hand already low in front of it.
Evidence: Level: success at x 0.287 (handle 0.29); pitch 55-85 from closer bases stopped at x 0.19-0.243, grips empty.
Depth: success 24 mm short, grip 2.3 cm; failure 43 mm short, grip 3.7 cm, slipped out.
Hook: bar x 0.222; success reached x 0.241-0.245 unblocked; failure blocked at 0.206 and 0.211, a 35 cm drive did nothing.
1. Way A, level pose reachable: back off, level the hand, go straight in.
   before: Open hand blocked at pitch 37. Handle (0.29, 0.587, 0.742). Entries (target, pitch): 16 cm before it; same x at handle height; 7.5 cm before; at it.
   code:
       for q,pit in (((0.13,0.575,0.79),37),((0.13,0.587,0.745),8),((0.215,0.587,0.743),8),((0.292,0.587,0.743),8)):
           try: m=robot.goto(q,pitch=pit,yaw=0,roll=90,speed=0.15)
   after: Hand at the bar.
   why: Descending at pitch 30 and 37 was blocked by contact.
2. Way B, level poses ruled out by dry runs or joint limits: come in tilted 35-45.
   before: Handle (0.333, 0.694, 0.742). Points: 6 cm short and 5 cm above; the handle.
   code:
       print(robot.goto((0.275,0.692,0.795),pitch=42,yaw=0,roll=90))
       m=robot.goto((0.335,0.692,0.742),pitch=42,yaw=0,roll=90,speed=0.1);print(m)
   after: 24 mm short, close enough.
   why: Two kitchens started 10-12 cm in front at handle height instead. Home the arm first if a wrist limit stops it.
3. Close, check the hold, drive back in stages. If the base stops first, pull 10 cm more with the arm.
   before: Open fingers at the bar. d: metres back per pull.
   code:
       g=robot.gripper('close');print(g)
       for d in(0.15,0.15,0.1):
           r=robot.drive(-d,0,0);print(r)
           if r.blocked: break
       m = robot.goto(by=(-0.10, 0, 0))
   after: Holding, 2.1-4.2 cm wide; success during a drive (three kitchens) or the arm pull (one).
   why: A first pull of 15-20 cm was not enough in two kitchens. If it closes empty, reopen before retrying.
4. Way C, hook: home the arm, base about 0.64 m from the hook point, start 16 cm in front of and 21 cm above the bar, slide down behind it.
   before: Gripper closed. .663: bar's middle in y; x .248: 2.5 cm past the bar centre, before the drawer face (0.262). pt(k): k metres back along the 58° line.
   code:
       P=58
       def pt(k,x=.250,z=.757): return (x-k*math.cos(math.radians(P)),.663,z+k*math.sin(math.radians(P)))
       print(robot.goto((0.06,.663,.97),pitch=P,yaw=0,roll=0))
       a=robot.goto(pt(.10,x=.248,z=.758),pitch=P,yaw=0,roll=0);print(a)
       b=robot.goto(pt(0,x=.248,z=.758),pitch=P,yaw=0,roll=0,speed=0.1);print(b)
   after: Fingertips behind the bar, not blocked.
5. Hook: push 4 mm in and 12 mm down, then drive back twice, arm still.
   before: Fingers hooked. Metres.
   code:
       print(robot.goto(by=(0.004,0,-0.012),speed=0.1))
       print(robot.drive(forward=-0.15,left=0,turn=0))
       print(robot.drive(forward=-0.3,left=0,turn=0))
   after: Success during the second drive.

### OpenStandMixerHead: closed fingers under the free end, push up in an arc about the hinge
Scene: Five kitchens: mixer side-on, nose to the left (+y), hinge right (-y), hinge line along x. Three went in under the nose from the robot's side. Two had free space left of the nose and came from there: one slid under it, one was blocked and pushed from beside it.
Key: Push 19-24 cm from the hinge; no button. From the front, 80° succeeded during the push (two), 60° needed a further push (one). From beyond the nose, 60-65° succeeded only while backing off.
Decided: Not certain, one kitchen each:
- Fingers at least 1 cm past the front underside of the tip before pushing; a dry-run arc must end higher.
- Ask for about 80°, not 60°; if the arc ends without success, push higher from there, do not withdraw.
- Keep steps for a push past the hinge; a level hand 10 cm from the hinge stalled.
- From beyond: lower the hand 8 cm beyond the tip and 5 cm below it, and run push_arc even if a goto under the nose is blocked. Do not poke between bowl and head or lift by the front knob.
Evidence: Success from x 0.291 (tip 0.278); from 0.258-0.281 it slid off at 32-53°.
Success during an 80° push; failure did 61 of 60°, then moved away.
Success with 102 steps left after the arc; failure had 23.
From beyond: 60 of 60°; forward entries were blocked, a 25° arc at the knob left the head closed.
1. From the front, level hand not reachable by dry run: back off 12 cm, lower in front, slide under slowly.
   before: Front lower edge (0.271, 0.14, 1.155). Points: 4.5 cm in front at its height; at its x, 2.7 cm below.
   code:
       print(robot.drive(-0.12,0,0))
       print(robot.goto((0.225,0.14,1.15),pitch=35))
       m=robot.goto((0.272,0.14,1.128),pitch=30,speed=0.12);print(m)
   after: Hand 2 cm below the edge.
2. From the front, level hand reachable: slide in at pitch 0.
   before: Hinge (0.456, 0.003, 1.113). under: 22 cm from it to the nose side, 1 cm below; pre: 12 cm nearer the robot.
   code:
       pre = (0.32, 0.22, 1.10)
       under = (0.44, 0.22, 1.10)
           print('move under:', robot.goto(under, pitch=0, yaw=0))
   after: 14 mm short; the arc still worked.
3. Push up; if it ends without success, push on past the hinge.
   before: Center: hinge, at the fingers' x, 19 cm to their right, z near the head's lower edge. 80: degrees. by: 10 cm along -y.
   code:
       print(robot.push_arc((0.27,-0.05,1.16),80,axis='x'))
       print(robot.goto(by=(0.0, -0.10, 0.0)))
   after: Success during the push or the extra move.
4. From beyond the nose: slide under it at yaw -90. If blocked, move the base 25 cm back and 15 cm left and lower the hand beside the nose.
   before: m2: 2 cm past a nose at (0.37, 0.04, 1.15), 4 cm below. m1: other kitchen, 7 cm beyond and 6 cm below a tip at y 0.147, z 1.20.
   code:
       m2 = robot.goto((0.37, 0.02, 1.11), pitch=0, yaw=-90, roll=0)
       d = robot.drive(-0.25, 0.15, 0)
       m1 = robot.goto((0.340, 0.220, 1.140), pitch=30, yaw=0)
   after: About 2 cm short; still worked.
5. From beyond: push up, then back off.
   before: Center: hinge, 24 cm from the nose to -y, 9 cm below. 65: degrees. by: 10 cm to +y, 5 cm up.
   code:
       p = robot.push_arc((0.37, -0.20, 1.06), 65, axis='x')
       print(robot.goto(by=(0, 0.10, 0.05)))
   after: Success during the withdrawal.

### PickPlaceCounterToCabinet: small object from above, or tall bottle kept upright
Scene: Five kitchens. Ladle, brush, banana, sponge: open shelf about 0.5 m above the counter, base not moved. Spray bottle, 25.5 cm tall: opening only about 27 cm high, so gripped at pitch 30 and the base moved.
Key: Small: grip from above, tilt the hand before the cabinet, enter 10-14 cm above the shelf. Bottle: hand height = shelf top + grasp height above its base (8 cm) + under 1 cm. Success came only while backing out.
Decided: Brush: level hand blocked about 8 cm above the shelf, free at 14 cm. Bottle: entry height within 1 cm. Sponge, not certain: a second grasp held after re-centring; yaw and depth had also changed.
Evidence: One kitchen each. Brush: blocked at z 1.56, free at 1.62. Bottle: z 1.494 went in, 1.484 and 1.566 blocked; shelf top measured 1.407, not 1.40. Sponge: yaw 11, z 0.935 slipped; yaw 34, z 0.929 held.
1. Small: hover 10-12 cm above, measure again, go down to counter height, close, lift 12-15 cm.
   before: bx, by: measured centre; on_z: counter height; yaw -39: re-measured grip yaw.
   code:
       brush2 = robot.measure(brush)
       m_down = robot.goto((bx, by, brush2.on_z), pitch=90, yaw=-39)
       g = robot.gripper('close')
   after: Holding.
   why: The first measurement was 2.5 cm off.
2. Small: raise 13-16 cm before the shelf edge while tilting, go straight in; if blocked, raise and re-enter.
   before: Brush held. x 0.44: where it was blocked; x 0.62: release point; z 1.62: 14 cm above the shelf.
   code:
       m1 = robot.goto((0.44, -0.20, 1.62), pitch=0, yaw=0, roll=90)
       m2 = robot.goto((0.62, -0.20, 1.62), pitch=0, yaw=0, roll=90)
   after: Inside.
   why: Choose the pitch by dry runs of the inside poses: ladle 45, banana 35 (steeper out of reach), sponge and brush 0.
3. Small: lower to 3-10 cm above the shelf, open, back well out.
   before: approach: 27 cm back, 10 cm above the shelf.
   code:
       print("4. Open:", robot.gripper('open'))
       print("5. Back out:", robot.goto(approach, pitch=chosen_pitch, yaw=0, roll=0))
   after: Success 22-26 steps after opening (three kitchens).
   why: Banana: 10 cm back was not enough; a second retreat (15 cm) was.
4. Bottle: base 63 cm from it, in line; open hand around the body, close, lift 5 cm.
   before: Target: 1 cm past its centre, 8 cm above the counter; p = 30.
   code:
       m=robot.goto((.388,-.197,1.005),pitch=p,yaw=0,roll=0,speed=.12);print(m);break
       g=robot.gripper('close');print(g)
   after: Holding.
   why: Pitches 0-20 were out of reach.
5. Bottle: pull back 19 cm, raise 22 cm before the shelf edge, drive forward 0.22 m, set the exact height, slide in by short slow moves.
   before: servo (own helper) repeats a slow goto until within 3 mm and 0.8 deg. 32.5: pitch 30 corrected for a lean. x: 4 cm before the edge to 12.5 cm behind it.
   code:
       ok=servo(.33,1.4935,32.5);print(ok)
       for x in(.365,.40,.44,.49,.53):
       m=robot.goto((x,-.13,1.494),pitch=32.5,yaw=0,roll=0,speed=.07);print(m)
       if not m.ok or m.blocked: break
   after: Bottle inside.
   why: Inside poses were out of reach before the drive.
6. Bottle: lower 7 mm, open, back out along the hand axis, then to 15 cm before the edge.
   before: c, s_: cosine and sine of 32.5 deg.
   code:
       print(robot.gripper('open'))
       print(robot.goto(by=(-.03*c,0,.03*s_),speed=.08))
       print(robot.goto(by=(-.09,0,.02),speed=.12))
       print(robot.goto((.25,-.13,1.53)))
   after: Success during the last retreat.

### PickPlaceCounterToStove: food from a plate into a pan
Scene: Five kitchens (stick, mushroom, carrot, garlic, 7.5 cm tomato). They differed in whether driving gave depth on the food, in pan reach (garlic: too far) and in the arm being blocked around the pan (carrot).
Key: Grip across the narrow side, release low over the pan's centre. Success came not at the release or lift, but 11-12 steps into the home move, or while the base backed away (carrot).
1. Drive sideways towards the food, measure, hover 10-12 cm above; if its centre is doubtful, correct it from the wrist picture.
   before: -0.35: metres, negative is right; stick +0.45, garlic +0.6.
   code:
       d = robot.drive(0, -0.35, 0)
       ms = robot.find('wrist', 'mushroom')
       m = ms[0]
       spot = robot.to_world('wrist', m.centroid, z=mush.center[2])
   after: Mushroom spot moved 1.3 cm.
   why: From the start pose the food had no depth.
2. Small food: straight down, close lightly, lift 15-17 cm.
   before: sx, sy: corrected centre; on_z: surface under the food; 36: its grip_yaw.
   code:
       m_down = robot.goto((sx, sy, mush.on_z), pitch=90, yaw=36)
       g = robot.gripper('light')
   after: Holding.
3. Wide food without depth (tomato): locate by its pixel in two views, re-centre from the wrist picture at 14 and 7 cm, go down slowly, close.
   before: yaw 40: closes across the narrowest width; z: about mid-height.
   code:
       m=robot.goto((0.324,0.4045,0.952),pitch=90,yaw=40,grip='open',speed=.08);print(m)
       g=robot.gripper('close');print(g)
   after: Stopped 2 cm high; the grip held.
   why: The 8 cm opening leaves only millimetres.
4. Carry 12-15 cm above the pan's centre, lower to 4 cm, open. Pan too far for pitch 90: first drive in front of it, tilt the hand.
   before: px, py: pan centre. 0.10: the far pan's y; drop_pan: 4 cm above it; chosen_pitch 60: first of 60, 45, 30 that dry runs reached.
   code:
       m5 = robot.goto((px, py, pan.top + 0.04), pitch=90, yaw=carrot.grip_yaw)
       d = robot.drive(to=(0.0, 0.10), heading=0)
       print("Move drop:", robot.goto(drop_pan, pitch=chosen_pitch, yaw=0))
       g2 = robot.gripper('open')
   after: Food released.
   why: With partial depth on the pan measure() was up to 8 cm off; use its pixel in two views.
5. Lift straight up, then home. If the arm is blocked, drive straight back instead.
   before: Hand empty. Metres.
   code:
       print(robot.goto(by=(0,0,0.17)))
       print(robot.home())
       d = robot.drive(-0.25, 0, 0)
   after: Success during the home move or the drive.
   why: Carrot: lifting, homing twice and pulling back were blocked and cost 120 steps.

### PickPlaceDrawerToCounter: object in an open drawer, often partly under the counter edge
Scene: Five kitchens, counter top z 0.905 to 0.92. Spoon, rolling pin: middle under the counter, drawer pulled 16 to 23 cm further out. Tongs: hinge end free. Whisk: reachable. Measuring cup: handle towards the robot, base not moved.
Key: Grasp at pitch 82 to 90, fingers across the long axis, where the descent is clear of the counter edge. Success came only while the empty hand moved away or home, not at release.
Decided: 2 kitchens (spoon, pin): get the object's middle out from under the edge (drawer out, base back 0.3 to 0.38 m), measure again, grip the middle, lift straight up. Do not grip the exposed end or descend steeply beyond the edge. A "reachable" dry run does not foresee the counter, nor "holding" a slip.
Not certain (pin): pull early, from inside the front panel; if the position is unchanged after the pull, check another view.
Not certain (tongs): if the descent is blocked, move the base at once; do not close 2 to 4 cm high; pull clear of the counter before lifting; keep about 40 steps for the retreat.
Evidence: Spoon: success with grip at x 0.18, base x -0.383; with base 0, x 0.272 to 0.284 slipped, 0.315 to 0.351 was blocked. Pin: success re-measured at x 0.275 by step 371; failure pulled only at step 567, x 0.387 from one pixel, blocked. Tongs: success released at 558, ended 17 steps later; failure lost its grip in a straight lift, released at 727 with 3 steps left.
1. Middle under the counter: drag the drawer out with closed fingers behind its front panel (pin).
   before: Base backed 0.3 m. x .262: 5 cm beyond the panel's inner edge; z .722: below the panel top (about 0.77); .12: pull target; .785: height where the descent stopped.
   code:
       m=robot.goto((.262,-.13,.722),speed=.15);print(m)
       m=robot.goto(xyz=(.12,-.13,.785),speed=.12);print(m)
   after: Drawer about 23 cm out. Move off the panel, lift clear, measure again. Spoon: backing the base with the hand 11 cm above the drawer floor also opened it 16 cm.
   why: Reaching under the edge at pitch 52 or 68 was blocked and pushed the drawer in.
2. Graspable part free: raise the hand out and square the base up to it (tongs, whisk).
   before: -0.33: 0.6 m behind the grasp (whisk 0.42); -0.42: the grasp's y.
   code:
       print(robot.drive(to=(-0.33,-0.42),heading=0))
   after: Measure again.
   why: From the old base the descent stopped 3 to 6 cm high or hit wrist limits.
3. Descend slowly to the drawer floor, close, lift.
   before: Open hand 7 to 20 cm above. g: object's middle; yaw: its direction; 0.692: drawer-floor height (tongs, whisk 5 mm higher; pin mid-height).
   code:
       print(robot.goto((g[0],g[1],0.692),speed=0.12))
       G=robot.gripper('close');print(G)
       if G.holding: print(robot.goto(by=(0,0,0.1)))
   after: Holding 1.5 to 4.8 cm.
4. Cup: grip the handle, 13 cm nearer than the cup's centre.
   before: Hand at counter height, 10 cm nearer than the cup centre. (295, 360): handle's pixel; 0.765: its height; 0.755: 1 cm below.
   code:
       h = robot.to_world('wrist', (295, 360), z=0.765)
       m2 = robot.goto((hx, hy, 0.755), pitch=90, yaw=0)
       g = robot.gripper('close')
   after: Stopped 28 mm short, yet held.
   why: Above the cup's centre there was no depth.
5. Part still under the counter (tongs, cup): pull back before lifting.
   before: -.09: metres back; .03: up. Cup: 0.12 back, 0.02 up.
   code:
       print(robot.goto(by=(-.09,0,.03),speed=0.12))
   after: Tongs lifted after 14 cm back, still held.
6. Carry 10 to 15 cm above the counter to a free spot 11 to 13 cm behind its edge, lower, open, rise, retreat.
   before: Object 1 to 3 cm above the counter; cup: hand 7 cm above it, as the cup hangs below.
   code:
       print(robot.gripper('open'))
       print(robot.goto(by=(0,0,0.12)))
       print(robot.home())
   after: Success during the move away.

### PickPlaceSinkToCounter: food or carton from sink to plate
Scene: Five kitchens, plate on the counter to the side. Low food (orange, steak, mango, broccoli) 0.46 to 0.7 m ahead; only the broccoli's plate was in reach without driving. Milk carton (15 cm) upright.
Key: Pitch 90: low food lightly at its grip_yaw, fingers at the surface under it; carton near its top, hand turned 45° from grip_yaw. Release just above the plate, rise 11 to 16 cm, then home(): success came 6 to 18 steps into it, not before.
1. Low food: measure again from 10 cm above, descend, close lightly.
   before: mx2, my2, gyaw2: newest centre and grip yaw; grasp_z: surface under the food (on_z), up to 1 cm higher for orange and broccoli.
   code:
       m2 = robot.goto((mx2, my2, grasp_z), pitch=90, yaw=gyaw2)
       g = robot.gripper('light')
   after: Stopped 5 to 16 mm above the surface, holding 5 to 7 cm.
   why: Thin steak gave no depth from above; values from home worked.
2. Carton: from 13 cm above, centre by wrist pixel, descend, close.
   before: yaw -3: grip_yaw (-48) + 45; (230, 355): carton's pixel; 0.82: its top; 0.76: 6 cm below.
   code:
       spot = robot.to_world('wrist', (230, 355), z=0.82)
       m2 = robot.goto((tx, ty, 0.76), pitch=90, yaw=-3)
       g = robot.gripper('close')
   after: Blocked 1.7 cm below the top, but held.
   why: At grip_yaw the hand was blocked 6 cm above the top and closed empty.
3. Lift straight to 10 to 18 cm above the counter; if BLOCKED (steak), rise with the hand pulled back.
   before: 0.58: 8 cm nearer the base than the hand; -0.172: current y; 1.06: 14 cm above the counter; -61: grip yaw.
   code:
       m_lift = robot.goto((0.58, -0.172, 1.06), pitch=90, yaw=-61)
   after: Clear of the sink, held.
4. Plate out of reach: drive sideways, object held high.
   before: dy: plate y minus base y; 0.10 to 0.31 m short also worked.
   code:
       dr = robot.drive(0, dy, 0)
   after: Plate 0.32 to 0.48 m ahead.
5. Plate without good depth: project its mask centre onto a known height.
   before: cx, cy: mask centroid; 0.953: counter height by the plate plus 1 cm.
   code:
       plate_spot = robot.to_world('right', (cx, cy), z=0.953)
   after: Good enough to place on.
   why: measure('plate') was about 10 cm off with depth on 44% of the outline.
6. Go 12 cm over the plate, lower, open, rise, go home.
   before: px, py, pz: plate spot; low food 2.5 to 5 cm above it; carton 14 cm (grasp to base 13.4 cm), speed 0.10.
   code:
       print('Lower:', robot.goto((px, py, pz + 0.03), pitch=90))
       print('Open:', robot.gripper('open'))
       print('Lift:', robot.goto((px, py, pz + 0.15), pitch=90))
       print('Home:', robot.home())
   after: Success during home().

### PickPlaceToasterToCounter: toast from slot to plate, way chosen by room above and exposed height
Scene: Five kitchens, plate on the counter nearer the robot. Pitch 90 free above the toaster (one): top-down. Blocked, e.g. by a cabinet: level way if toast is well exposed (two), edge way if about 1 cm is (one), deep way if 5 cm is but the lift is blocked (one).
Key: No sideways or downward travel until the toast is clear of the toaster; yaw 0. After release keep moving away: success came only in the move after the first 10 to 17 cm of retreat.
Decided: Deep way: keep the first grip through the exit. Grip near the middle of the toast's length, about 3 cm below its top, not 1.5; when the lift is blocked, back straight out while rising. Not certain whether grip or path mattered more.
Evidence: One kitchen. Success: grip x 0.613, z 1.125, rose 7.3 cm, backed out at the same y to z 1.262, holding. Failure: grip x 0.581, z 1.143, rose 5.6 cm, moved diagonally down, fingers closed fully.
1. Top-down: locate the toast from above, grip, lift 12 cm above its top.
   before: Hand 12 cm above the toast. Pixels: same toast-top point in both pictures; 0.025: 2.5 cm below the top.
   code:
       sp = robot.to_world('right', (269, 223), pair=('wrist', (261, 223)))
       m2 = robot.goto((tx, ty, tz - 0.025), pitch=90, yaw=0)
       g = robot.gripper('close')
   after: Toast held. Release 12 cm above the plate: it hangs about 10 cm below the grasp.
   why: From home the point was 7 cm off.
2. Level way: push forward at toast height, grip, lift 7 to 10 cm straight up.
   before: Open hand 13 cm short of the toast (x 0.531). 0.51: 2 cm short; 1.18: 5 cm above the toaster top.
   code:
       m2 = robot.goto((0.51, -0.155, 1.18), pitch=20, yaw=0)
       g = robot.gripper('close')
       m3 = robot.goto((0.51, -0.155, 1.25), pitch=20, yaw=0)
   after: Toast free.
   why: At pitch 55 the lift stopped 53 mm short and the toast slipped out on the sideways move.
3. Edge way: pinch the top edge, lift slowly 5 cm, then level while rising.
   before: Come from 2 cm above with grip=0.29. 0.57: 2.5 cm past the toast's corner; 1.107: 1.5 cm below its top. Loop starts where the lift stuck.
   code:
       m=robot.goto((0.57,0.042,1.107),pitch=50,yaw=0,speed=0.1);print(m)
       g=robot.gripper('close');print(g)
       for z,p in ((1.165,40),(1.18,32),(1.20,24),(1.215,20)):
           m=robot.goto((0.56,0.043,z),pitch=p,yaw=0,speed=0.12);print(m)
   after: Held; rise 4 cm more, pull back 16 cm.
   why: At pitch 50 rising was blocked; with grip=0.38 the hand stopped 15 mm high.
4. Deep way: grip deep at pitch 60, lift, back out.
   before: Grip 0.5 above toast at x 0.56-0.68. 1.122: 2 cm above the rim; 0.40: 20 cm back.
   code:
       m=robot.goto((0.615,-0.140,1.122),speed=0.12);print(m)
       g=robot.gripper('close');print(g)
       m=robot.goto(by=(0,0,0.09),speed=0.12);print(m)
       m=robot.goto((0.40,-0.14,1.27),pitch=50,yaw=0);print(m)
   after: Lift stopped at z 1.198; backed out holding.
   why: Tilting to pitch 45 over the toaster was blocked.
5. Place, level way: carry high, lower with a steeper hand, open.
   before: px, py: plate centre; 1.03: 9 cm above it (other kitchen 5); p: 75, found by dry run.
   code:
       m_down = robot.goto((px, py, 1.03), pitch=p, yaw=0)
   after: Open, rise 12 to 17 cm, move on.
   why: Pitch 45 was out of reach low down.
6. Place, edge and deep ways: back the base 0.15 to 0.2 m, lay the toast over, open, withdraw.
   before: 0.988: 4 cm above the plate; roll 90 lays the toast flat. Deep: leaned 40°, opened 7 cm above.
   code:
       print(robot.drive(forward=-0.2))
       m=robot.goto((0.312,-0.158,0.988),pitch=35,yaw=0,roll=90,speed=0.12);print(m)
       print(robot.gripper(0.6))
       print(robot.goto(by=(-0.10,0,0.07)))
       print(robot.home())
   after: Success 9 to 18 steps into the second move.
   why: Low poses were out of reach before backing up.

### SlideDishwasherRack: pull the top rack out by its front rail, or push the pulled-out rack in
Scene: Five kitchens, robot facing +x, rack slides out towards -x. Pull out: A door open, B door part-way down, C counter edge overhangs the wire. Push in: D door half open, 16 cm gap between door edge and rack rim; E door open.
Key: Out: measure the rail in two views, grip near its middle (0.8-1.5 cm, holding), pull slowly straight back, base still. In: closed fingers before the rack at rim height near mid-width, push +x well past the first stop (27 cm in E).
Decided: Not certain, one kitchen each. B: match the rail's x and z in two views; pull only when the grip reports holding. C: measure the wire from its end corners in two views, again after a slip or BLOCKED pull; not from the smallest ray gap along the wire. D: back off until the hand can go down before the rim about 0.73 m ahead of the base, then push only by driving, not by stretching the arm.
Evidence: B: success within 3 mm of the rail; failure gripped empty 7 cm deeper, 5 cm higher. C: failure put the wire 4 cm too deep, 2 cm too high. D: driving at z 0.633-0.636 unblocked; arm push from a base 31 cm nearer blocked at z 0.650.
1. Grip the rail. B: tilted, fingers above-behind and below-front. A: from above, pitch 85, yaw 90, 3 cm below the edge (pitch 90 did not reach).
   before: B: base 0.46 m before the rail at x .31, z .645; first point 6 cm nearer and higher.
   code:
       m=robot.goto((.25,-.36,.71),pitch=45,yaw=0,roll=90,grip=0.55);print(m)
       m=robot.goto((.314,-.36,.645),pitch=45,yaw=0,roll=90);print(m)
       g=robot.gripper('close');print(g)
   after: Holding.
2. Pull.
   before: Rail held; -0.35: 35 cm outward (B: 23 cm).
   code:
       m2 = robot.goto(by=(-0.35, 0, 0), speed=0.15)
   after: Success during the pull in A and B.
3. C, grip slipped after 8 cm: lift clear, close the fingers, re-measure, hook behind the wire, pull.
   before: Wire at x .28, z .717; hook point 3 cm behind, 3 cm below.
   code:
       print(robot.goto((.298,-.46,.77),pitch=78,yaw=0,roll=0))
       m=robot.goto((.312,-.46,.685),speed=.15);print(m)
       m=robot.goto(by=(-.15,0,0),speed=.15);print(m)
   after: Success. Pull only if the hook point was reached unblocked.
4. D: lower the fingers into the gap, then drive forward 12, 8, 6 cm and on in 4 cm drives.
   before: Rim at x 0.2, z .635; x .115: 9 cm before it.
   code:
       print(robot.goto((.11,-.42,.85),pitch=50,yaw=0,roll=0,grip='close'))
       m=robot.goto((.115,-.42,.635),speed=.12);print(m)
       d=robot.drive(forward=f);print(d,robot.state().at)
   after: Success in the second 4 cm drive.
   why: The arm cannot hold low pitches close in.
5. E: push at pitch 90; when blocked, back off 9 cm and push deeper, tilting to 45 in one move.
   before: Base 0.49 m behind the rack front (x 0.23); z 0.55: rim height; blocked at x 0.348.
   code:
       m0 = robot.goto((0.26, -0.40, 0.55), pitch=90, yaw=0, roll=0)
       m = robot.goto((0.50, -0.40, 0.55), pitch=45, yaw=0, roll=0)
   after: Success during the last move.
   why: Pitch 90 cannot reach x 0.50, pitch 45 cannot reach 0.35.

### TurnOffStove: front knobs by roll, knobs reached from above by yaw
Scene: Five kitchens: three with front-panel knobs (z 0.815-0.85), two with knobs reachable from above (z about 0.92).
Key: Point the hand at the knob, grip, turn in place: front knobs by increasing roll from a low start, knobs from above by lowering yaw to 0 or just past. Success came during the turn.
Decided: Front: pick the knob by the burner icon beside it, not by which sits sideways. Grip with a level hand, base placed to allow it; no pushing with closed fingers. Not certain (one kitchen) that pitch caused the jams; pitch 40 worked at z 0.815.
Evidence: Same knob: at pitch 0 roll went from 35 past 132; at pitch 10-20 it stopped after 9-22° per grip. In a second kitchen pitch 60 blocked after 10°, then level succeeded.
1. Front, level: base 0.47-0.57 m from the knob (0.33-0.39 too close), grip, raise roll in stages.
   before: y, z: knob centre; x 0.145: 7 cm before the face, 0.215: the face; roll 35: knob angle in the wrist picture.
   code:
       m1 = robot.goto((0.145, y, z), pitch=0, yaw=0, roll=35, grip=0.5)
       m2 = robot.goto((0.215, y, z), pitch=0, yaw=0, roll=35)
       g = robot.gripper('close')
       for r in [90, 135, 175]:
           m = robot.goto(roll=r)
   after: Success between 132 and 180.
   why: A low start leaves room before the joint limit.
2. Front, only a tilted hand reaches: base 0.65 m back (0.23-0.55 too close), close at roll -20, turn to 35; if not done, open, back to pre, regrip, turn again.
   before: x, y, z: knob centre.
   code:
       pre = (x - 0.046, y, z + 0.039)
       print("pre:", robot.goto(pre, pitch=40, yaw=0, roll=-20, grip='open'))
       m1 = robot.goto((x - 0.01, y, z), pitch=40, yaw=0, roll=-20)
       m2 = robot.goto(roll=35)
   after: Success in the second turn.
   why: Grips at roll 0 blocked after 6-8°.
3. From above: match yaw to the knob's angle from off, descend, close, lower yaw.
   before: z 0.935: 1 cm above the knob point; yaw 77: its angle from off (35 in the other kitchen); -5: 5° past off. From 77: stages 50, 25, 0.
   code:
       m=robot.goto((0.253,0.212,0.935),pitch=90,yaw=77,roll=0,grip=0.5,speed=0.12);print(m)
       g=robot.gripper('close');print(g)
       m2 = robot.goto(yaw=-5)
   after: Success during the turn.
   why: The fingers close across the bar.

### TurnOnElectricKettle: press the lever down from the side or diagonally
Scene: Five kitchens. Small lever 2-5 cm above the counter, mostly on the right (-y), often with the handle 3-6 cm above it.
Key: Closed gripper goes under the handle to 1-3 cm above the lever, then slowly straight down to 1.5-4 cm below it. Choose the angle by dry runs (yaw 0 was unreachable or near a joint limit). Worked: yaw 90 with pitch 40-45, or pitch 0 where the handle was 3-4 cm above the lever and stuck out past it; pitch 30 yaw 45; pitch 45 yaw 60.
1. Side way (three kitchens).
   before: lx, ly, lz: lever point from two views; y -0.22: 10 cm outside it. At pitch 40-45 start 10-15 cm outside, 11-15 cm above.
   code:
       m1 = robot.goto((lx, -0.22, lz + 0.012), pitch=0, yaw=90, grip='close')
       m2 = robot.goto((lx, ly - 0.008, lz + 0.012), pitch=0, yaw=90, speed=0.1)
       m3 = robot.goto((lx, ly - 0.008, lz - 0.030), pitch=0, yaw=90, speed=0.1)
   after: Success during the press. If the hand stops and the episode still runs, push again to 4 cm below the lever.
2. Diagonal way (two kitchens).
   before: lx, ly, lz: lever tip.
   code:
       m1 = robot.goto((lx - 0.04, ly - 0.04, lz + 0.03), pitch=30, yaw=45, grip='close')
       m2 = robot.goto((lx - 0.006, ly - 0.006, lz + 0.015), pitch=30, yaw=45, speed=0.1)
       m3 = robot.goto((lx - 0.006, ly - 0.006, lz - 0.025), pitch=30, yaw=45, speed=0.05)
   after: Success during the press.

### TurnOnMicrowave: press the start button with the closed gripper, then pull the hand far back
Scene: Five kitchens, keypad facing the robot, button at z 1.17-1.23; find it by its label and measure it in the left and right views. In one the base first had to back up 0.20 m for a level hand to reach.
Key: Press slowly and straight until contact stops the hand, then pull straight back to 16-22 cm in front of the button. Success came only during that long retreat.
Decided: The retreat distance: after one firm press that stalls at the button, retreat 16-22 cm, not 4-10, before judging. A running episode or unchanged display after a short retreat does not show a miss. Not certain (one kitchen): press near level (pitch 4 succeeded, 24-25 failed).
Evidence: Five kitchens, clear in four: presses of success and failure stopped within about 5 mm of each other, but failures retreated only about 5-8 cm; up to 9 presses brought nothing.
1. Closed hand level before the button, nearer, press past the surface, retreat in one move.
   before: sx, sy, sz: measured button, sx 0.325. x targets: 12 cm in front (10-16 worked), 4.5 cm in front, 2 cm beyond, 20 cm in front.
   code:
       m = robot.goto((sx - 0.12, sy, sz), pitch=0, yaw=0, roll=0, grip='close')
       robot.goto((0.28, sy, sz), pitch=0, yaw=0, roll=0)
       robot.goto((0.345, sy, sz), pitch=0, yaw=0, roll=0, speed=0.08)
       robot.goto((0.12, sy, sz), pitch=0, yaw=0, roll=0)
   after: Press stops 26-35 mm short of target (contact); success during the retreat.
   why: Be within 5 mm in y and z before pressing; where the wrist limit left 23 mm, pitch 10 gave 7 mm.

### TurnOnSinkFaucet: push the lever sideways away from the faucet body, or grip, tilt, regrip and pull sideways
Scene: Five kitchens, robot facing +x, short upright lever. Three: lever on the -y side of the body, gap 3.5-6 cm: push (A gap open toward the robot, B enterable only from above). Two: small or thin lever with free space on its right (-y): grip (C).
Key: All ended while the lever moved 5-8 cm in -y. Push: closed fingers in the gap, as deep as the lever (2 cm short missed).
Decided: Push sideways from the body side, best as first action; do not swing the lever toward robot or wall or rely on a gripped sideways pull. Not certain (one kitchen): after one slip switch to the push while 100+ steps remain. Not certain (C, two kitchens): if tilting gives no water, regrip, tilt further, then pull -y, not toward the wall nor at roll about -77; keep 130 steps. Whether tilt or pull did it is open.
Evidence: Push: 3 kitchens (certain in one); swings of 40-58° gave nothing and gripped -y pulls slipped in all three. C: a first pull plus -y pull failed in one kitchen; a -y pull after a regrip without a new arc slipped in the other.
1. A: slide the closed hand in on a slanted line, push -y.
   before: Base 0.70 m short of the lever. P: gap point 2 cm from the lever at mid-height; q: 13 cm back from P along the pointing direction. A: pitch 20, yaw 30, roll 90.
   code:
       print(robot.goto(tuple(q+[-0.1,-0.06,0.06]),grip='close',**A))
       print(robot.goto(tuple(q),**A))
       m=robot.goto(tuple(P),speed=0.15,**A);print(m)
       print(robot.goto(by=(0,-0.06,-0.01),speed=0.15,**A))
   after: Success during the push. Lever already leaning toward the robot: enter 2-3 cm beyond its tip, 3 cm to the body side, sweep 7.5 cm in -y, keeping angles already reached.
   why: Roll 90 keeps the hand clear of the spout.
2. B: over the lever, down into the gap, pull -y.
   before: Tip (0.67, -0.051, 1.029), pipe y 0.01; hand closed.
   code:
       A=dict(pitch=42,yaw=90,roll=0)
       for q,s in [((0.672,-0.075,1.12),.25),((0.672,-0.028,1.075),.2),((0.672,-0.026,1.025),.12)]:
           m=robot.goto(q,speed=s,**A);print(m);ok=ok and m.ok
       print(robot.goto(by=(0,-0.08,-0.012),speed=.12,**A))
   after: Success during the last move.
   why: Pitch 60 blocked the descent.
3. C: grip from the right, tilt toward the robot.
   before: tg: lever at half height, approached from 6 cm to its right; pitch 20, yaw 90; pivot: lever's foot.
   code:
       m2 = robot.goto(tg, pitch=pitch, yaw=yaw, speed=0.1)
       g = robot.gripper('close')
       a1 = robot.arc(pivot, -60, axis='y', speed=0.08)
   after: Water not on. Totals of -75 to -80 worked; -90 unreachable.
4. C: open, regrip at roll 0, arc again, pull -y. If still held after the second arc without water: ease roll to -50, pull 3 cm nearer and lower, then 5 cm in -y.
   before: Target 3.3 cm nearer the robot than the pivot, 2.3 cm above it.
   code:
       m1 = robot.goto((0.714, -0.217, 1.032), pitch=20, yaw=90, roll=0, speed=0.15)
       g1 = robot.gripper('close')
       a1 = robot.arc(pivot, -50, axis='y', speed=0.12)
       m1 = robot.goto(by=(0.0, -0.06, -0.01), speed=0.15)
   after: Success during the -y pull.
   why: Roll 0 gives the wrist room again.
