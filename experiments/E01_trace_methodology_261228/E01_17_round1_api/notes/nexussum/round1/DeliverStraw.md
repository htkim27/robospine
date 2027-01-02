This is a summary of earlier episodes, done with the same tools in other kitchens. All of them ended in success. Their tasks are not yours: a part of it may show how to do one part of yours. Layouts, appliances and all positions can differ. In each card, "before" says what the numbers of the code mean, so that you can put in your own.

### CloseBlenderLid: lid and blender both in reach, no driving
Scene: Three kitchens. The lid lay on the counter, knob up, about 25-28 cm to one side of the open jar (right of it in two, left in one). The rim was 33-40 cm above the knob. Everything was in reach from the start pose.
Key: Hold the lid level by its knob, centre it over the measured rim, lower slowly until the hand stops following, release, then clear the hand. Success never came at release: it came while the empty hand moved away, in one kitchen during a 12 cm straight rise, in two only during a move back and sideways after a 5-7 cm rise.
1. Grip the knob from straight above.
   before: Open hand 10-12 cm above the knob, pointing down. kx, ky: knob centre from its wrist-camera pixel projected onto the knob-top height (0.970); 1.0: 3 cm above the knob top; 0.956: 1.4 cm below it.
   code:
       print(robot.goto((kx,ky,1.0),pitch=90,yaw=0,speed=.15))
       m=robot.goto((kx,ky,0.956),pitch=90,yaw=0,speed=.08);print(m)
       g=robot.gripper('close');print(g)
   after: Holding, grip width 5.4-6.4 cm. One hand stopped 13 mm short of its target and still held.
   why: Where the direct move to the knob was blocked near the pitcher, moving 12 cm sideways away from it and 5 cm up first freed the way.
2. Lift the lid above rim height while still beside the jar, then carry it across.
   before: Lid held at the counter. x 0.18-0.2: about 15 cm nearer the base than the jar centre; z 1.45-1.47: 8-10 cm above the rim (1.365); (0.347, 0.067): rim centre.
   code:
       for p in [(0.2,-0.18,1.2),(0.18,-0.17,1.46),(0.2,0.067,1.47),(0.347,0.067,1.445)]:
           m=robot.goto(p,speed=0.2);print(m)
   after: Lid level above the jar, still held.
   why: Two kitchens pulled the lid 7-15 cm back before raising it; the third lifted straight up to 12 cm above the rim and went across directly. Check reach first: in one kitchen 13 cm above the rim was out of reach over the jar, 8 cm was reachable.
3. Centre the lid precisely over the rim.
   before: Lid over the jar. rim: rim centre fitted to edge pixels in the left and right cameras; 1.445: about 8 cm above the rim. servo: the record's helper, repeating goto with the measured error added until within 3 mm.
   code:
       T=(rim[0]-.001,rim[1])
       servo((*T,1.445),n=3)
   after: Hand within about 1 mm of the rim centre.
   why: The rim centre also worked from the same point marked in the left and right pictures, or from two wrist views 7 cm apart. In one kitchen the hand yaw was set to the rim's fitted yaw (1 degree).
4. Lower slowly until the hand stops following.
   before: Lid centred. z list: hand heights from 4.5 cm above the rim (1.365) down to about rim height; the loop ends when the hand stays over 6 mm above its target.
   code:
       for z in (1.41,1.40,1.39,1.38,1.37):
           m=robot.goto((0.347,0.067,z),speed=0.04);print(m)
           if not m.ok or m.at[2]-z>0.006: break
   after: Hand stopped 2.3 cm above the rim: the lid rests on the jar. In the other kitchens the hand ended 2-4.5 cm above the rim.
   why: The lid hangs below the grasp point. A single descent at speed 0.05 to 3 cm above the rim also worked.
5. Open the gripper and rise straight up.
   before: Lid on the rim, hand on the knob. 0.05: 5 cm upward.
   code:
       print(robot.gripper('open'))
       print(robot.goto(by=(0,0,0.05),speed=.1))
   after: Hand empty above the jar, episode still running.
   why: In one kitchen a rise to 16 cm above the rim was enough for success.
6. If still running, move the open hand back and sideways away from the jar.
   before: Hand empty near the jar. d: offsets toward the robot (-x) and away from the jar (here -y); the first reachable one is used.
   code:
       for d in [(-.08,-.12,0.0),(-.05,-.1,0),(0,-.15,0),(-.08,0,0.0)]:
           m=robot.goto(by=d,dry_run=True);print(d,m)
           if m.ok:
               print(robot.goto(by=d));break
   after: SUCCESS during this move (8 cm back, 12 cm sideways). Another kitchen went about 16 cm back and 17 cm sideways.
   why: home() after only a 5 cm rise pressed on something and stopped beside the blender, episode still running.

### CloseBlenderLid: lid about 0.4 m left of the blender, drive sideways first
Scene: Two kitchens. The lid lay on the counter, knob up, about 0.4 m to the left (+y) of the blender. From the start pose the lid could not be measured (no depth, or seen by one camera only). The lid was too wide to grasp by the rim.
Key: Drive so that lid and blender are both in reach, find the knob again in the wrist picture from above, hold the lid by it, and correct the position over the blender by the pictures, not by the measured centre. Lower until BLOCKED, then release. Success came only during robot.home(), about 20 steps in, not at contact, release or rise.
1. Drive the base sideways towards the lid.
   before: Base at (0, 0), heading 0, hand empty. 0.35: metres left, to a point between blender (y 0.13) and lid (y 0.55). The other kitchen used 0.20 (blender y 0.08, lid y about 0.48).
   code:
       d = robot.drive(0, 0.35, 0)
   after: Lid and blender both in reach with no further driving.
   why: The lid could not be measured properly from the start pose.
2. Look down from above the lid, locate the knob again, then descend and grip.
   before: Open hand 10-14 cm above the rough lid or knob point, pointing down. (225, 330): knob pixel in the wrist picture; 0.940: assumed knob height, 2 cm above the counter; 1.02: approach height; 0.935: about 1 cm above the counter.
   code:
       knob_xy = robot.to_world('wrist', (225, 330), z=0.940)
       m1 = robot.goto((knob_xy.xyz[0], knob_xy.xyz[1], 1.02), pitch=90, yaw=0, grip='open')
       m2 = robot.goto((knob_xy.xyz[0], knob_xy.xyz[1], 0.935), pitch=90, yaw=0)
       g = robot.gripper('close')
   after: Holding, grip width 4.9 cm (6.1 cm in the other kitchen, where the hand stopped 1.2 cm short and still held).
   why: The first estimate was off by 1.5 cm in one kitchen and by 3 cm in both x and y in the other.
3. Lift the lid straight up, then carry it over the blender.
   before: Knob gripped. 1.32: 11 cm above the measured blender top (1.212); (0.29, 0.06): near the measured blender centre.
   code:
       m3 = robot.goto((knob_xy.xyz[0], knob_xy.xyz[1], 1.32), pitch=90, yaw=0)
       m = robot.goto((0.29, 0.06, 1.32), pitch=90, yaw=0)
   after: Lid above the blender but not yet lined up.
4. Correct the position by the pictures, then lower slowly until blocked.
   before: Lid above the blender. 0.315: measured centre x + 3 cm, by the pictures; 0.137: current hand y; 1.40 and 1.305: 11 and 2 cm above the measured blender top.
   code:
       m1 = robot.goto((0.315, 0.137, 1.40), pitch=90, yaw=0)
       m2 = robot.goto((0.315, 0.137, 1.305), pitch=90, yaw=0, speed=0.08)
   after: Hand BLOCKED 8 cm above the measured top. The other kitchen shifted 2.5 cm in +x and 4 cm in -y, and was blocked 4 cm above the top while pressing at speed 0.05.
   why: The blender was measured from one side only, so its centre was wrong and the lid visibly out of line. Being blocked shows that the lid bears on the blender.
5. Open the gripper, rise straight up and send the hand home.
   before: Hand blocked with the lid on the blender. 0.12: metres straight up (5 cm in the other kitchen).
   code:
       g = robot.gripper('open')
       m2 = robot.goto(by=(0, 0, 0.12))
       h = robot.home()
   after: Success during the move home.

### CloseFridge: arm arc about the hinge, then a straight push to shut
Scene: Side-by-side or French doors open about 90°, free edges toward the robot. Three kitchens: both doors open (two kitchens), or only the left one, with the robot starting on its inner side. There was room for the hand outside each open door.
Key: Put the closed hand round the free edge onto the door's outer side and sweep an arc about the hinge. The arm alone gets only about 44-60° (elbow straight, joint 7 at its limit or out of reach), so finish with a straight push toward the fridge: drive the base if the hand is still on the door, or first move the base in front of the fridge if the hand slid off or the elbow is straight.
1. Bring the closed hand round the free edge to the outer side.
   before: Left door: hinge (0.6, 0.41), free edge x 0.21. Base (-0.354, 0.262) heading -5: 0.95 m in front of the hinge, 0.15 m inward of it. Points: in front of the edge, 0.11 m outward of the hinge line; then 4 cm past the edge, 0.12 m outward.
   code:
       print(robot.goto((0.08,0.52,1.1),pitch=45,yaw=-45,roll=0))
       print(robot.goto((0.25,0.53,1.05),pitch=45,yaw=-60))
   after: Hand at (0.243, 0.533, 1.046). In the kitchen that started on the inner side, the base first backed 0.4 m and went round the edge to the outer side; the hand then stood 7 cm past the edge, 0.15 m outside, yaw -90.
   why: At pitch 0 from other bases the sweep was blocked at 20° or could not reach 42°; pitch 45 from this base reached much further.
2. Sweep the door by points on an arc about the hinge.
   before: Hand outside the left door. Q(a, r, off) = (0.6 - r*cos a, 0.41 - r*sin a, 1.05) for off = 0; r 0.33 m is the push radius, a the closing angle (0 = open 90°). For the right door mirror y and yaw: (0.6 - 0.33*cos a, -0.45 + 0.33*sin a, 1.05), yaw 60 - a*60/90.
   code:
       yw=lambda a:-60+a*60/90
       for a in (12,30,45,60,75):
           q=Q(a,0.33,0.0)
           try:m=robot.goto(q,pitch=45,yaw=yw(a))
           except Exception as e: print(e);break
   after: Hand at the 60° point, x 0.428; 75° was refused as out of reach.
3. Or sweep with push_arc.
   before: Hand outside the left door near its free edge. hinge: measured hinge corner x, y, with z at hand height; 65: degrees. A right door takes negative degrees.
   code:
       hinge = (0.61, 0.56, 1.05)
       pa = robot.push_arc(hinge, 65, axis='z')
   after: Went 60°, then the hand slid off with joint 7 at its limit. On a right door in another kitchen the first call met nothing because it started too far from the door; repeated from where the hand had ended, it went -44° until the elbow was straight.
4. Finish A, hand still on the door: drive the base forward with the arm held.
   before: Hand at the 60° point. 0.18 m is about the distance from the hand to the fridge front.
   code:
       print(robot.drive(forward=0.18))
   after: Base stopped 14 mm short against resistance; left door flush. The right door, done the same way with 0.19, gave success during the drive.
   why: The base gives the reach the arm lacks.
5. Finish B, hand slid off: back off, face the fridge, reach to mid-door and push.
   before: Left hinge (0.61, 0.56). Back 8 cm; base 0.66 m in front of the hinge and 0.21 m from it toward the closed side; hand 6 cm before the hinge's x and 0.26 m from it toward the free edge; then 6 cm more.
   code:
       print(robot.goto(by=(-0.08, 0, 0)))
       print(robot.drive(to=(-0.05, 0.35), heading=0))
       print(robot.goto((0.55, 0.30, 1.10), pitch=0, yaw=0))
       print(robot.goto(by=(0.06, 0, 0), roll=0))
   after: The reach stopped 31 mm short; success came during the last 6 cm push. In the kitchen where the elbow came straight, the base likewise moved in front of the half-closed door and drove forward, hand held about 0.55 m ahead, until blocked.
6. With a second door open, back off and cross in front of the free edges.
   before: Hand at the shut left door, right hinge (0.6, -0.45). Base x 0.95 m in front of the hinges; final base y 0.16 m inward of the right hinge.
   code:
       print(robot.drive(to=(-0.35,0.12),heading=0))
       print(robot.goto((0.06,-0.14,1.1),pitch=45,yaw=30,roll=0))
       print(robot.drive(to=(-0.35,-0.29),heading=5))
       print(robot.goto((0.24,-0.585,1.05),pitch=45,yaw=60))
   after: Hand outside the right door, 3 cm past its edge, 0.135 m outward; then the mirrored sweep and Finish A.

### CloseFridge: hold the arm still and push the doors with the base
Scene: Two side-by-side doors, both open about 90° toward the robot, with floor space to drive back and pass in front of them. In one kitchen both doors were shut this way; in another only the left, after the right had been shut by arm arc and base drive.
Key: Hold the closed hand outside the door, just past the free edge, in a bent-arm pose. The base does the pushing: sideways until the door is past halfway, then forward to the fridge front. Useful where low arm moves hit joint limits or the arm gets too stretched.
1. Place the base and the closed hand outside the left door.
   before: Free edge x 0.32, outer face y 0.26, fridge front x 0.63. Base 0.44 m short of the edge and 0.10 m outside the face; hand 8 cm past the edge and 17 cm outside. z=1.3 (handle height), p=15, y=0 (yaw), chosen by dry runs as free of joint limits.
   code:
       print(robot.drive(to=(-0.12,0.36),heading=0))
       m=robot.goto((0.40,0.43,z),pitch=p,yaw=y);print(m)
   after: Hand (0.398, 0.432, 1.308). The other kitchen used z 1.15, pitch 5, yaw -40, 7 cm past the edge and 0.2 m outside.
   why: From base x -0.36, moves to z 0.92-0.95 were blocked and push_arc touched nothing.
2. Drive sideways past halfway, then forward to shut the left door.
   before: Hand outside the door, arm held. -0.30 takes it from 17 cm outside to 14 cm past the open door's face; the further 0.18 m sideways takes it to where the free edge ends up when shut; 0.24 m forward takes it to the fridge front.
   code:
       if m.ok: print(robot.drive(0,-0.30,0))
       print(robot.drive(0,-0.12,0))
       print(robot.drive(0.12,-0.06,0))
       print(robot.drive(0.12,0,0))
   after: Last drive stopped 11 mm short against resistance; door shut. The other kitchen needed two drives: 0.42 m right with 0.10 forward, then 0.25 forward with 0.08 right; success came during the second.
3. Open the gripper, back away, and drive right past the right door.
   before: Hand at the shut left door. -0.36 puts it 9 cm short of the right door's free edge; -0.70 is a hand y 21 cm outside that door's outer face (y -0.49).
   code:
       print(robot.gripper(0.7))
       print(robot.drive(-0.36,0,0))
       s=robot.state()
       print(robot.drive(0,-0.70-s.at[1],0)); print(robot.state())
   after: Hand (0.245, -0.710, 1.300), same arm pose.
   why: The gripper might have closed on the handle and would pull the door open again.
4. Go in beside the right door, sweep left, then push forward.
   before: 0.17 puts the hand 9 cm past the free edge; 0.42 sweeps it to 17 cm past the door's open position; 0.12 + 0.14 is a little more than the 0.2 m left to the fridge front.
   code:
       print(robot.drive(0.17,-0.04,0)); print(robot.gripper('close'))
       d=robot.drive(0,0.42,0);print(d);print(robot.state().at)
       print(robot.drive(0.12,0.05,0));print(robot.state().at)
       print(robot.drive(0.14,0.0,0));print(robot.state().at)
   after: More than halfway shut after the sweep; success came during the last drive.

### CloseFridge (two French doors)
Scene: Two French doors open about 90°: hinges x 0.70, y ±0.42, free edges x 0.31, bottoms z 0.73. Base starts centred at (0, 0), heading 0; something blocks it on the right at y -0.245.
Key: Put the closed hand on the outer side of each door, sweep it toward the middle, then drive the base forward to push it shut. The arm alone strains partway.
1. Back off, go outside the left door, bring the closed hand near its free edge.
   before: Base at (0, 0). x 0.36: 5 cm in from the free edge; y 0.50: 8 cm outside the door; z 1.1: above its bottom; yaw -60: toward the door.
   code:
       print(robot.drive(-0.4,0,0))
       print(robot.drive(to=(-0.35,0.6),heading=0))
       print(robot.goto((0.2,0.66,1.1),pitch=20,yaw=-65,grip='close'))
       print(robot.goto((0.36,0.50,1.1),pitch=20,yaw=-60))
   after: Hand closed, just outside the door.
   why: A 12 cm push from y 0.62 touched nothing.
2. Push the door round its hinge, then drive forward with the hand held out.
   before: (0.70, 0.42, 1.1): left hinge at hand height; 88: degrees; push: toward the middle. (0.0, 0.42): 0.35 forward, in line with the hinge.
   code:
       r=robot.push_arc((0.70,0.42,1.1),88,axis='z',push=(0,-1,0),press=0.04)
       print(robot.drive(to=(0.0,0.42),heading=0))
   after: Arm strained at 58°; the drive stopped at x -0.092 at full force, door looked shut.
   why: The arm was stretched too far to finish alone.
3. Back out, cross right, then go forward along the outside of the right door.
   before: Hand still held out at (0.522, 0.154). -0.29: hand clears the door edge; 0.17: hand ends 8 cm past the edge, 9 cm outside the door.
   code:
       print(robot.drive(-0.29,0,0))
       print(robot.drive(to=(-0.36,-0.5),heading=0))
       print(robot.drive(0.17,0,0))
   after: Base blocked at y -0.245, but hand outside the door at (0.395, -0.510).
   why: An arm move to y -0.62 was blocked, so the base did the moving.
4. Drive left to sweep the right door, then forward to shut it.
   before: Arm held still. 0.28: left, hand crosses the hinge line; 0.26: forward toward the fridge.
   code:
       print(robot.drive(0.03,0.28,0))
       print(robot.drive(0.26,0.05,0))
   after: Door over halfway shut after the sweep; success during the forward drive.

### CloseToasterOvenDoor: push up and forward in an arc from the front, pitch 45
Scene: Two kitchens. Oven straight ahead (+x), door hanging open about level towards the robot, hinge 18-22 cm behind the handle or front edge. They differed in base distance: with the base at x -0.264 and the hinge at x 0.449 the arc went through at once; with the base near x -0.28 and the hinge at x 0.42 it was BLOCKED until the base drove 0.12 m closer.
Key: No grasp: back off 25 cm, then push the closed gripper at pitch 45 from the front edge up and forward to above the hinge. If the arm blocks when stretched, pull the hand back, drive 0.12 m closer and push again.
1. Close the gripper and back the base off.
   before: Base at x 0, door open. -0.25: metres straight back.
   code:
       g = robot.gripper('close')
       d = robot.drive(forward=-0.25)
   after: Base at about x -0.26, gripper closed and empty.
   why: From the start position, low points in front of the door were unreachable at pitch 0, 20 and 30. A top-down handle grasp had been blocked 6 cm high and the door slipped out.
2. Bring the hand in front of the door, then to its front edge.
   before: Handle at (0.272, -0.009, 0.956), front corner x 0.242. Points: 9 cm, then 3 cm before the handle, at handle height. chosen_p = 45, the first pitch whose dry run passed for all points.
   code:
       ('pre',   (0.18, -0.01, 0.95)),
       ('under', (0.24, -0.01, 0.95)),
       m = robot.goto(xyz, pitch=chosen_p, yaw=0, roll=0)
   after: Hand at the front edge; stopping 2 cm (other kitchen: 6 cm) short did no harm to the next move.
3. Push up and forward along an arc about the hinge.
   before: Hinge x 0.449, z 0.965. up1: 8 cm above the handle; up2: 12 cm before the hinge, 16 cm above it; shut1: 3 cm before the hinge, 18 cm above it.
   code:
       ('up1',   (0.26, -0.01, 1.04)),
       ('up2',   (0.33, -0.01, 1.12)),
       ('shut1', (0.42, -0.01, 1.15)),
       m = robot.goto(xyz, pitch=chosen_p, yaw=0, roll=0)
   after: Success during the move to shut1. In the other kitchen a similar arc was BLOCKED with the door at about 45°.
4. If blocked: pull the hand back, drive closer and repeat the arc.
   before: Hand blocked at (0.178, -0.057, 1.117), base near x -0.28, hinge (0.42, 0.97). First goto: 4 cm back, 8 cm lower. 0.12: metres forward. p1-p3 end at the hinge's x, rising from 8 to 18 cm above it.
   code:
       m0 = robot.goto((0.14, -0.06, 1.04), pitch=45, yaw=0, roll=0)
       d = robot.drive(forward=0.12)
       ('p1', (0.26, -0.06, 1.05)),
       ('p2', (0.35, -0.06, 1.11)),
       ('p3', (0.42, -0.06, 1.15)),
   after: Base at x -0.159; success during the move to p3 (same pitch, yaw, roll).
   why: The arm had pressed at full force with the elbow too wide open.

### CloseToasterOvenDoor: hook under the front edge, lift, then drive closer to shut
Scene: Two kitchens. Door open about level towards the robot, with room for closed fingers between front edge and counter (z 0.92). Kitchen A: hinge x 0.435, z 0.985, handle x 0.18, z 0.98; lifted near the door's middle with own arc points. Kitchen B: hinge x 0.36, free edge x 0.17, z 1.00; lifted 3 cm inside the left corner with push_arc.
Key: Closed fingers go under the front edge and lift the door slowly around its hinge. Near the top the arm runs out of reach, so the base drives 10-12 cm forward: in A the drive itself shut the door, in B an arm push after it.
1. Set the base about 0.94 m before the hinge (A) and lower the closed fingers in front of the door.
   before: A: base at x -0.438. Points: 8 cm before the handle, first 8 cm above it, then 3.5 cm below it.
   code:
       print(robot.drive(-0.062,0,0))
       kw=dict(pitch=33,yaw=0,roll=0)
       print(robot.goto((0.10,0,1.06),**kw))
       print(robot.goto((0.095,0,0.945),**kw))
   after: Hand low in front of the door. B: base x -0.344, 0.70 m before the hinge, pitch 38, roll 90.
   why: Pitch 0 (A) and pitch 15 and 30 (B, base x -0.408) could not reach this low.
2. Slide slowly under the door.
   before: x 0.212: 3 cm past the handle towards the hinge; z 0.937: 1.5 cm above the counter.
   code:
       m=robot.goto((0.212,0,0.937),speed=0.15,**kw);print(m)
   after: Fingers under the door at x 0.203. In B the wrist hit its limit at the edge; driving 0.035 m closer and pitch 42 got the lift started.
   why: A first try in A, only to x 0.182, lost the door.
3. A: lift in small steps along an arc around the hinge.
   before: wp(a,r,o): a = door angle in degrees; 0.435, 0.985 = hinge x, z; r = distance from the hinge, 3 cm less than the handle's 0.255; o = offset below the door plane.
   code:
       def wp(a,r,o):
           a=math.radians(a); return (0.435-r*math.cos(a)-o*math.sin(a),0,0.985+r*math.sin(a)-o*math.cos(a))
       for a,o in ((30,.035),(46,.022)):
           m=robot.goto(wp(a,.225,o),speed=.2,**kw);print(m)
       m=robot.goto(wp(63,.22,.005),speed=.2,**kw);print(m)
   after: Started with wp(15,.225,.045) at speed .15. Hand at (0.330, 0.000, 1.167), 10 cm before the hinge.
   why: r 0.255 with o 0.03 lost the door.
4. A: drive forward with the raised hand held in place.
   before: Base at x -0.504. 0.12: slightly more than the 10 cm from hand to hinge.
   code:
       print(robot.drive(0.12,0,0))
   after: Success during the drive.
   why: From further back (base x -0.563) a move to 72° was refused: arm almost straight.
5. B, instead of the last two steps: swing the door up with push_arc.
   before: Fingers under the partly lifted door, hand at (0.177, 0.016, 1.013). Hinge x 0.36, z about 0.985; 85: degrees to turn.
   code:
       p=robot.push_arc((0.36,0.016,0.985),85,axis='y',press=0.05)
   after: Strained after 29°, hand pulled back 5 cm; door nearly upright and staying up.
   why: Elbow opened too wide; the note advised driving closer.
6. B: back the hand off, drive closer, push the door's upper part.
   before: Base at x -0.323. x 0.20: 4 cm back from the hand; z 1.14: 14-15 cm above the hinge; x 0.40: 4 cm beyond the hinge.
   code:
       print(robot.goto((0.20,-0.01,1.14),pitch=50))
       print(robot.drive(0.1,0,0))
       m=robot.goto((0.40,-0.01,1.145),pitch=50,speed=0.15);print(m)
   after: Success during the final push.

### CloseToasterOvenDoor: hook under the side edge, swing up, then push the face
Scene: One kitchen. Door open nearly level: front edge x 0.20, hinge x 0.43, right side edge y -0.03, underside z 0.975 over a counter at z 0.92. The 5 cm gap was open from the right side.
Key: Closed fingers about 7 cm under the side edge swing the door most of the way up; the hand then goes round to the front and pushes the face shut.
1. Back off and put the closed fingers beside the door, pointing sideways into the gap.
   before: Base at x 0. -.15: metres back. x .28: 8 cm behind the front edge; y -.13: 10 cm outside the side edge; z .95: gap height; yaw 90: fingers point left.
   code:
       print(robot.drive(-.15,0,0))
       print(robot.goto((.28,-.13,.95),pitch=15,yaw=90,roll=0))
   after: Hand beside the flat door.
2. Slide deep under the door and swing it up slowly around the hinge.
   before: y .045: 7 cm inside the side edge. (.43,0,.97): point on the hinge line; a: degrees per piece.
   code:
       m=robot.goto((.275,0.045,.945)); print(m)
       for a in (20,25):
           m=robot.arc((.43,0,.97),a,axis='y',speed=.12); print(m)
       for a in (20,20,12):
   after: The second loop repeats the same arc line. Fourth piece blocked; door stayed up about 20° short of closed.
   why: Only 3 cm under the edge at default speed left the door flat.
3. Take the hand out sideways and round to the front.
   before: Hand at (0.302, 0.034, 1.107). by: 2 cm back, 13 cm right, 2 cm down; then a point in front of the raised door, just below its handle.
   code:
       print(robot.goto(by=(-.02,-.13,-.02)))
       print(robot.goto((.16,-.05,1.065),pitch=5,yaw=45,roll=0))
   after: Hand in front of the door.
   why: The arm was pressing at full force and could not finish the arc.
4. Push the face at an angle, then a little further.
   before: x .43: the hinge's x; .455: 2.5 cm further; z 1.065: below the handle; yaw 28: slanted from the right.
   code:
       m=robot.goto((.27,0.0,1.065),pitch=2,yaw=28,roll=0); print(m)
           print(robot.goto((.43,.07,1.065)))
       print(robot.goto((.455,.075,1.065)))
   after: Almost flush after the first push, success during the last.
   why: Squaring up at (.18, .13) with yaw 0 failed: too close to the base, elbow fully bent.

### CoffeeSetupMug: pinch the mug's side wall from above, carry it over the drip tray
Scene: Two kitchens. Upright mug, open at the top, just in front of the coffee machine; tray 2 to 5 cm above the counter. In one the handle pointed right (-y) and the machine had an overhanging head. The left (+y) wall was pinched in both. Use this way when the rim can be reached from above and the hand fits over the tray at pitch 60; for a tight spout or a portafilter handle in the way, see the other cards.
Key: Pinch the left rim wall at pitch 60, yaw 0, roll 0, and keep the same hand-to-mug offset at the tray. Success does not come at release: it came 2 to 3 steps into the final homing move, after the hand had backed well away. So always retreat and home.
1. Back the base off and shift it sideways, without turning.
   before: Base at (0, 0), mug centre only 0.19 to 0.28 m ahead. -0.28: metres back (-0.32 in the other kitchen); 0.1: metres left, roughly in line with the mug (-0.05 in the other, between mug and tray).
   code:
       print(robot.drive(-0.28,0.1,0))
   after: Mug about 0.52 to 0.57 m ahead; dry runs at mug and tray reachable at pitch 60.
   why: In one kitchen every dry run at the mug was unreachable from the start pose.
2. Put the half-open hand above the left wall, lower slowly over it, close, lift.
   before: Rim centre (0.281, 0.133), rim height 1.013, radius about 0.04, measured from pictures. x: rim centre + 0.5 cm; y: left wall (centre + 3.7 cm); z: first 6 cm above the rim, then 1.2 cm below it (1.4 in the other kitchen); lift 5 to 7 cm.
   code:
       print(robot.goto((0.286,0.170,1.07),pitch=60,yaw=0,roll=0,grip=0.5))
       mv=robot.goto((0.286,0.170,1.001),pitch=60,yaw=0,roll=0,speed=0.1);print(mv)
           g=robot.gripper('close');print(g)
               print(robot.goto(by=(0,0,0.05),speed=0.1)); print(robot.state())
   after: Holding, closed on about 0.8 cm (the wall).
   why: Roll 0 makes the fingers close across that wall, one inside the mug and one outside.
3. Carry the mug level over the tray, lower slowly, open partly.
   before: Mug held 5 cm above pick height. x, y: tray target plus the hand's offset from the mug centre (about 3.7 cm to +y); 1.052: lift height kept; 1.026: pick height + 2.5 cm, about the tray's height above the counter (+4.5 cm in the other kitchen); 0.4: partial opening.
   code:
       mv=robot.goto((0.398,0.115,1.052),speed=0.08);print(mv);print(robot.state())
       mv=robot.goto((0.398,0.115,1.026),speed=0.05);print(mv)
       print(robot.gripper(0.4))
   after: Mug on the tray, finger gap about 2.8 cm; episode still running.
4. Draw the hand off the rim along its tilt, back away, go home.
   before: Fingers open around the wall. First: 7 cm back along the 60° hand direction; second: 15 cm back and 8 cm up.
   code:
       print(robot.goto(by=(-0.035,0,0.0606),speed=0.1))
       print(robot.goto(by=(-0.15,0,0.08)))
       print(robot.home())
   after: Success during the homing move.

### CoffeeSetupMug: grip the mug's body, go in under the spout with a flat, sideways hand past the portafilter handle
Scene: Mug about 9.5 cm tall in front of and to one side of the machine, 13 cm from the point under the spout. The portafilter handle sticks out above the tray, in the way of the hand. Tray about 6 cm above the counter, spout about 16 cm above the tray.
Key: Going in at pitch 40, yaw -40 stopped 61 mm short, the hand apparently hitting the portafilter handle; pitch 25, yaw -50 got through. Success came neither at release nor in the 12 cm retreat, but 16 steps into the move home.
1. Drive the base back and to the side, turned towards the machine.
   before: Base at (0, 0) heading 0; mug (0.310, -0.096), spout (0.440, -0.099). New base: about 0.6 m from the mug in x, 0.25 m to its +y side.
   code:
       print(robot.drive(to=(-0.25, 0.15), heading=-20))
   after: Pre-grasp, grasp and place reachable at many yaw/pitch pairs.
   why: From the start base no yaw/pitch reached all three.
2. Approach along the hand's yaw with the gripper open, move slowly onto the mug, close, lift.
   before: mug_c: mug centre x, y; y, p: yaw -40, pitch 40; u: unit vector along the yaw; pre: 11 cm back, raised to follow the pitch; 0.980: 1 cm above the mug's centre height; 0.075: lift that clears the tray.
   code:
       pre = (*(mug_c - 0.11 * u), 0.980 + 0.11 * math.tan(math.radians(p)))
       m1 = robot.goto(pre, pitch=p, yaw=y, roll=0, grip='open')
           m2 = robot.goto((*mug_c, 0.980), pitch=p, yaw=y, roll=0, speed=0.12)
       g = robot.gripper('close')
           m = robot.goto(by=(0, 0, 0.075), speed=0.12)
   after: Hand stopped 17 mm short, but the mug was between the fingers; held at about 6.7 cm width.
3. Turn the hand flatter and more sideways clear of the machine, move in along the new yaw, lower.
   before: Mug held. (0.34, -0.05): about 11 cm from the spout point, back along yaw -50; (0.440, -0.105): spout x, y within 1 cm; 1.048: tray height (0.98) + grip height above the mug's base (7 cm); -0.015: lowering.
   code:
       m1 = robot.goto((0.34, -0.05, 1.05), pitch=25, yaw=-50, roll=0, speed=0.12)
           m2 = robot.goto((0.440, -0.105, 1.048), pitch=25, yaw=-50, roll=0, speed=0.10)
               m3 = robot.goto(by=(0, 0, -0.015), speed=0.05)
   after: Mug under the spout, shifted slightly in the fingers; hand 1 cm lower.
   why: Of pitch 15, 20 and 25, only 25 was reachable.
4. Release, back out along the hand's yaw while rising, go home.
   before: u: unit vector along yaw -50; 12 cm back, 4 cm up.
   code:
       print(robot.gripper('open'))
       u = np.array([math.cos(math.radians(y)), math.sin(math.radians(y))])
       print(robot.goto(by=(-0.12 * u[0], -0.12 * u[1], 0.04), speed=0.12))
       print(robot.home())
   after: Success during the move home.

### CoffeeSetupMug: hold the mug by its handle with a level hand, slide it in under a low spout
Scene: Mug about 10 cm tall in front of and slightly right of the machine, handle pointing back toward the robot and to the right. Tray about 6 cm above the counter; the spout left only about 2 cm above the mug at tray height.
Key: Grip the handle with a level hand and carry the mug upright at just over tray height until its centre is under the spout. Success came neither at release nor after a 15 cm retreat, but 7 steps into a further move back and up.
1. Home the arm and drive the base straight back.
   before: Mug centre 0.28 m ahead. -0.28: metres back.
   code:
       print(robot.home())
       print(robot.drive(forward=-0.28,left=0,turn=0))
   after: Level hand reaches mug and tray.
   why: From the start pose, level poses at the mug were unreachable or near a joint limit.
2. Line up behind the handle, advance slowly, close, lift.
   before: H: handle's outer bar, triangulated from two views; y: heading 35°, roughly from handle to mug; u: unit vector along it. Start 11 cm short and 2 cm higher, gripper 0.6 open; go 6 mm past the bar; lift 8.5 cm.
   code:
       print(robot.goto(tuple(H-u*0.11+[0,0,0.02]),pitch=0,yaw=y,roll=0,grip=0.6))
       m=robot.goto(tuple(H+u*0.006),pitch=0,yaw=y,roll=0,speed=0.12);print(m)
           g=robot.gripper('close');print(g)
           if g.holding: print(robot.goto(by=(0,0,0.085),speed=0.1))
   after: Holding about 1.8 cm.
   why: An earlier approach at yaw 52 from farther right was blocked by contact.
3. Turn the hand to yaw 18 in front of the machine, then slide the mug in under the spout.
   before: o: mug centre minus grasp point (measured at yaw 35), rotated to y2 = 18. (0.295, -0.105): mug centre before the machine; (0.418, -0.097): under the spout. 1.05: grasp height 0.98 + 7 cm, so the base just clears the tray and the rim passes under the spout.
   code:
       g1=(0.295-o[0],-0.105-o[1],1.052);g2=(0.418-o[0],-0.097-o[1],1.05)
       r=robot.goto(g1,pitch=0,yaw=y2,roll=0,speed=0.12);print(r)
           r=robot.goto(g2,pitch=0,yaw=y2,roll=0,speed=0.08);print(r)
   after: Both moves arrived within 3 mm, still holding.
   why: Tray poses were reachable at yaw 15 to 25, not at 0 to 10.
4. Lower, open partly, back out along the hand's yaw, then farther back and up.
   before: Mug just above the tray. -0.009: slightly more than the gap; 0.45: enough to free the handle; t: yaw 18 in radians; 16 cm back, then 8 cm back and 3 cm up.
   code:
       print(robot.goto(by=(0,0,-0.009),speed=0.05))
       print(robot.gripper(0.45))
       print(robot.goto(by=(-0.16*math.cos(t),-0.16*math.sin(t),0.0),speed=0.15))
       print(robot.goto(by=(-0.08,0,0.03)))
   after: Success during the last move.

### CoffeeSetupMug: carry the mug by its handle onto the coffee machine tray, then back well away
Scene: Upright mug, body about 9 cm wide (too wide for the gripper), on the counter about 30 cm in front of the machine, handle pointing to the robot's right (-y). The portafilter handle stuck out above the tray and a steam wand hung on the right, so the mug had to go in low from the front.
Key: Grip the handle from the front at pitch 30, carry the mug level, release it upright on the tray (about 4 cm short of the estimated spout was enough). Success came neither at release nor with the hand about 22 cm away, but during the further retreat, so the hand clearing the mug was most likely the last condition.
1. Back the base off until the handle is about 0.75 m ahead and 0.09 m to the left.
   before: Base at x 0, handle at x 0.265, y 0.091. Metres backwards, about 0.48 in all.
   code:
       print(robot.drive(-0.33,0,0))
       print(robot.drive(-0.14,0,0))
   after: The pitch 30 pre-grasp is reachable.
   why: After the first drive alone it was refused.
2. Line up before the handle, narrow the fingers, advance along the pointing direction.
   before: h: handle's outer bar at mid-height (counter z 0.92); d: pointing direction at pitch 30, yaw 0. Stops 7 cm, then 3 cm before h.
   code:
       h=np.array([0.265,0.091,0.963]);d=np.array([math.cos(math.radians(30)),0,-.5])
       print(robot.goto(h-0.07*d,pitch=30,yaw=0,roll=0,grip=0.3))
       print(robot.gripper(0.22))
       print(robot.goto(h+[0,.0,0]-0.03*d,speed=0.08))
   after: Fingers about 1.9 cm apart, on either side of the bar's line.
3. Push onto the handle, close, lift 10 cm.
   before: Target 4 mm past h; -.003 corrects a small y error of the hand.
   code:
       mv=robot.goto(h+[0,-.003,0]+0.004*d,speed=0.08);print(mv)
       g=robot.gripper('close');print(g)
       if g.holding:
           print(robot.goto(by=(0,0,0.1),speed=0.12)); print(robot.state())
   after: The push stopped 16 mm short, but the grip held; mug level.
4. Lower to carrying height and bring the mug to the machine with the base.
   before: Mug centre about 8 cm left of the hand, so hand y 0.066 centres it on the machine (y 0.144). z 1.057 passes under the portafilter handle (tip z 1.14) and above the tray (z 0.99).
   code:
       print(robot.goto((0.27,0.066,1.057),speed=0.1))
       print(robot.drive(0.13,0,0))
       print(robot.drive(0.0,-0.017,0))
   after: Hand at (0.407, 0.065, 1.065), mug held.
   why: The arm stopped 19 mm short, so the base made the sideways correction.
5. Slide the mug in over the tray in short, slow moves.
   before: p: current hand position. Last x 0.52 is just short of the steam wand (x 0.537, y 0.052, tip z 1.06).
   code:
       print(robot.goto((p[0]+0.045,0.066,1.046),speed=0.08))
       for x in (0.487,0.52):
           mv=robot.goto((x,0.066,1.046),speed=0.08);print(mv)
           if not mv.ok: break
   after: Mug over the tray under the machine's head.
6. Seat the mug, open slightly, back out along the pointing direction.
   before: z 1.036: 1 cm lower, to seat the mug; 0.25: fingers about 2 cm apart, just off the handle; 0.09: retreat in metres.
   code:
       print(robot.goto((0.524,0.066,1.036),speed=0.06))
       print(robot.gripper(0.25))
       p=np.array(robot.state().at)
       print(robot.goto(p-0.09*d,speed=0.12))
   after: Mug upright on the tray, hand about 11 cm away; no success yet.
7. Keep backing the hand away until the episode ends.
   before: 13 cm straight back, then 8 cm back and 5 cm up while closing.
   code:
       print(robot.goto(by=(-0.13,0,0.0)))
       print(robot.goto(by=(-0.08,0,0.05),grip='close'))
   after: Success during the second move.
   why: The planned push toward the spout was not needed.

### NavigateKitchen: line up with the target, face it squarely, drive in
Scene: Start at (0, 0), heading 0. Targets: a coffee machine on a counter ahead but 2.1 m to the left; a dishwasher behind; a sink in the opposite counter behind; a sink in an island 2.6 m behind, reached through the aisle on its +y side. The target's place decides the way round and the final heading.
Key: Level with the target's centre, facing its front, drive in. Success always came during this last approach drive, not on merely being level (side-on at the coffee machine) or facing it from too far (0.64 m from the sink's counter edge). Drive goals that worked: 0.47 m from the coffee machine's centre, 0.6 m from the island sink's centre, 0.2 m short of the opposite counter's edge.
1. Back away from the start counter and turn left; for a target behind, turn 90 more.
   before: Base at (0, 0), heading 0. Arguments: metres forward, metres left, degrees left.
   code:
       print(robot.drive(-0.5, 0, 90))
       print(robot.drive(0, 0, 90))
   after: Base at x about -0.5, heading 180. For the coffee machine: -0.3 m and one 90° turn.
   why: The coffee machine and island sink could be measured from the new pose.
2. Target along the same counter: drive parallel to it until level, then turn to face it while closing in.
   before: Base at (-0.3, 0), heading 90. y: machine's centre y; x 0.0: 0.47 m short of its centre.
   code:
       cm = robot.measure('coffee machine')
       y = cm.center[1]
       print(robot.drive(to=(-0.3, y), heading=90))
       print(robot.drive(to=(0.0, y), heading=0))
   after: Success during the last drive.
3. Sink in the opposite counter: sidestep until in front of it, locate it, drive in square on.
   before: Base at (-0.5, 0), heading about 180. 0.9: metres left (-y here); -1: heading trim. yc: sink's middle along the counter; x -0.95: 0.2 m before the counter edge (x -1.14).
   code:
       print(robot.drive(0.0,0.9,-1)); robot.look('all',tile=True)
       print(robot.drive(to=(-0.95,yc),heading=180)); robot.look('all',tile=True)
   after: Success during the second drive.
4. Island sink: shift into the aisle, drive along it until level while turning to the sink, then go straight in.
   before: Base at (-0.505, 0), heading -180. y 0.85: aisle line, 1.06 m from the sink's centre; x -2.65: sink's centre x; heading -90 faces it; 0.45: metres forward.
   code:
       d1 = robot.drive(to=(-0.505, 0.85), heading=-180)
       if d1.reached:
           d2 = robot.drive(to=(-2.65, 0.85), heading=-90)
       print(robot.drive(0.45, 0, 0))
   after: Success during the last drive.
5. Dishwasher, only judged from pictures: close in with short forward-and-right drives until the episode ends.
   before: Base at (-0.505, 0), heading -180, dishwasher ahead, slightly right. Metres; negative left is right.
   code:
       print(robot.drive(forward=0.6, left=-0.1))
       print(robot.drive(forward=0.25, left=-0.15))
   after: No success at (-1.114, 0.098) after the first; success 12 steps into the second.

### OpenCabinet: two doors, handle held, arm arcs then base turn about the hinge
Scene: Two kitchens: closed upper cabinet straight ahead, two doors (0.45 m or 0.6 m wide) hinged at the outer edges, vertical bar handles side by side at the middle (8 or 12 cm apart, z about 1.45 to 1.68). Floor in front free enough for the base to swing round each hinge. The wide doors allowed two 30° arcs; the narrow ones needed the second angle chosen by dry run.
Key: Grip each handle and swing the door about its measured hinge: arm arcs to about 60-65°, then turn the base about the same hinge by about 30° more. Do both doors. Both episodes ended during the base turn on the second (right) door; arcs to 60-65° had not been enough.
1. Grip the left handle at mid-height from a base about 0.7 m back.
   before: Base about 0.68-0.7 m from the handles, heading 0, y near the handle's. Handle measured at (0.342, -0.036), z 1.53 on the bar. First goto: 10 cm in front, gripper part open (0.6) because the other handle is close.
   code:
       print(robot.goto((0.24,-0.033,1.53),pitch=0,yaw=0,grip=0.6))
       print(robot.goto((0.342,-0.036,1.53),pitch=0,yaw=0))
       g=robot.gripper('close');print(g)
   after: Holding something about 2 cm wide.
   why: From about 0.77 m the move to the handle was refused in one kitchen (arm almost straight); driving 9 cm forward fixed it.
2. Swing the left door to about 60° with two arm arcs.
   before: Handle held, base still. H1: left hinge, x, y from the door's measured outer edge (x may be set 1-2 cm deeper), z = grip height. Negative angles open the left door.
   code:
       H1 = (0.445, 0.610, 1.565)
       print(robot.arc(H1, -30))
       print("arc -30:", robot.arc(H1, -30))
   after: Hand at yaw -60, still holding.
   why: With the 0.45 m door, 45° or more after the first 30° was out of reach; dry runs of -60, -55, -45, -35 picked -35.
3. Open it about 30° further by turning the base round the hinge.
   before: Handle held at yaw about -60. H1[:2]: hinge x, y.
   code:
       print("drive -30:", robot.drive(turn=-30, about=H1[:2]))
   after: Base heading -30. The handle slipped out on the way in both kitchens, but the one door measured afterwards was about 85° open.
   why: The arm alone cannot reach much beyond 60-65°.
4. Back away from the open door, home the arm, drive in front of the right handle.
   before: Hand empty beside the left door, base at (-0.475, 0.440) heading -30. First target: 28 cm back, 8 cm further left. x -0.60: sideways move clear of door and cabinet; x -0.27: 0.68 m from the handle; y -0.09: the right handle's y.
   code:
       print(robot.drive(to=(-0.75, 0.52)))
       print(robot.home())
       print(robot.drive(to=(-0.60, -0.09), heading=0))
       print(robot.drive(to=(-0.27, -0.09), heading=0))
   after: Base in front of the right handle, arm home, left door still open.
   why: Moving the hand 8 cm sideways first worked in one kitchen but was refused in the other (arm almost straight); there the base moved instead.
5. Grip the right handle the same way, then two arcs and a base turn.
   before: Right handle held, base heading 0. H2: right hinge from the measured outer edge, z = grip height. Positive angles open the right door.
   code:
       H2 = (0.445, -0.675, 1.565)
       print("arc +30:", robot.arc(H2, 30))
       print("arc +30 more:", robot.arc(H2, 30))
       print("drive +30:", robot.drive(turn=30, about=H2[:2]))
   after: Success during the drive (27° or 30° commanded).
   why: In the narrow-door kitchen the second arc was 40° and stalled 5° short at 65°; the base turn still worked.

### OpenCabinet: two doors, pull each 50°, then push both wider from inside
Scene: Wall cabinet above a counter, two doors hinged at their outer sides, vertical bar handles 9 cm apart at the middle, 3 cm in front of the door plane. Alternative to the base turn: both doors are first pulled part open, leaving a gap for the hand.
Key: Pulling each door about 50° did not end the episode; pushing both wider from the inside with the closed hand did. It ended during the push on the right door, after the left was nearly 90° open.
1. Grip the right handle and swing the door 50° in two arcs.
   before: Base about 0.66 m back from the handle, which is at (0.405, 0.032), z 1.56 mid-handle; approached from 10 cm in front, last move at speed 0.12. hR: hinge, x the door plane (3 cm behind the handle), y the door's outer edge. Positive opens the right door.
   code:
       hR=(0.43,-0.42,1.56)
       print(robot.arc(hR,25)); print(robot.state().holding)
       print(robot.arc(hR,25)); print(robot.state())
   after: Yaw 50, still holding, door about 50° open.
   why: From this base 25° more was out of reach.
2. Release, retreat along the hand's direction, drive clear, then go to the left handle.
   before: Hand on the right handle at yaw 50; d: its pointing direction, -0.07*d retreats 7 cm. Drive: 15 cm back, 15 cm left. Then return to the first base distance, y 3 cm left of the left handle.
   code:
       print(robot.gripper(0.9))
       d=np.array([math.cos(math.radians(50)),math.sin(math.radians(50)),0])
       print(robot.goto(by=tuple(-0.07*d),speed=0.15))
       print(robot.drive(-0.15,0.15,0))
       print(robot.drive(to=(-0.26,0.155),heading=0))
   after: Base in front of the left handle, hand free.
3. Grip the left handle likewise and swing that door 50°.
   before: Left handle held. hL: x the door plane, y the outer edge. Negative opens the left door.
   code:
       hL=(0.43,0.575,1.56)
           print(robot.arc(hL,-25)); print(robot.arc(hL,-25)); print(robot.state())
   after: Both doors about 50° open.
4. Release, back off, recentre the base and put the closed hand between the doors.
   before: Hand released and 7 cm back from the left handle. Drive: 17 cm back, 12 cm right. y 0.08: midway between the closed handles; x 0.14: inside the door edges, in front of the cabinet.
   code:
       print(robot.drive(-0.17,-0.12,0))
       print(robot.goto((-0.10,0.08,1.56),pitch=0,yaw=0,roll=0,grip='close'))
       print(robot.goto((0.14,0.08,1.56),pitch=0,yaw=20,roll=0))
   after: Closed hand between the doors, base about 0.86 m from the door plane.
5. Push the left door wider from inside.
   before: Targets move left towards the hinge's y (0.575), about 30 cm in front of the door plane; yaw 35 points the hand at that door.
   code:
       for p,y in (((0.14,0.28,1.56),35),((0.10,0.44,1.56),35),((0.08,0.53,1.56),35)):
           m=robot.goto(p,pitch=0,yaw=y,roll=0,speed=0.15);print(m)
           if m.blocked: break
   after: Hand stopped 27 mm short; door nearly 90° open, episode still running.
6. Cross to the right door and push it the same way.
   before: First two targets return through the gap; the rest go right to just past the right hinge's y (-0.42), yaw -35.
   code:
       for p,y,s in (((0.13,0.30,1.56),10,.25),((0.14,-0.10,1.56),-30,.25),((0.12,-0.24,1.56),-35,.2),((0.09,-0.38,1.56),-35,.15),((0.08,-0.44,1.56),-35,.15)):
           m=robot.goto(p,pitch=0,yaw=y,roll=0,speed=s);print(m)
           if m.blocked: break
   after: Success on the way from y -0.234 to y -0.38.

### OpenCabinet: single door, pull by the handle, then sweep it open from behind
Scene: Single-door upper cabinet, hinged on its right, vertical handle near the left edge (z about 1.41 to 1.69). Another cabinet on the right near the hinge, where the opening door and hand go.
Key: The pull stalled at about 60° without success. The closed gripper, placed behind the door well inside its free edge, then swept round the hinge in short 8° moves; success came past 68°, heading for 76° (hand angle).
1. Grip the handle and pull along an arc round the hinge.
   before: Base backed off to about 0.7 m from the handle; handle gripped with a level hand at z 1.54, last 13 cm at speed 0.12. H: hinge from the measured right door edge (0.368, -0.463), x slightly deeper. 30, then a = 20, 15.
   code:
       H=(0.385,-0.46,1.54)
           m=robot.arc(H,30);print(m)
               m=robot.arc(H,a);print(m)
   after: Yaw 60, still holding, stalled 38 mm short of 64°.
2. Release, get clear of the door, bring the arm home.
   before: Hand stalled on the handle. Two retreat moves were blocked; the last goes 5 cm back, 3 cm left, 8 cm down.
   code:
       print(robot.gripper('open'))
       print(robot.goto(by=(-0.05,0.03,-0.08)))
       print(robot.home())
   after: Door swung partly shut, about 41° open, free edge at (-0.013, -0.047).
3. Take the closed gripper round the free edge to the inner side.
   before: Arm home. First point: 25 cm left of the free edge, below push height; then up; then 8 cm deeper than the edge and 5 cm left of it. Yaw -80 to -85 points the fingers right.
   code:
       print(robot.goto((-0.03,0.2,1.35),pitch=0,yaw=-80,roll=0,grip='close'))
       print(robot.goto((-0.03,0.18,1.52)))
       print(robot.goto((0.07,0.0,1.52),yaw=-85))
   after: Hand behind the edge, not blocked.
4. Move deeper behind the door before pushing.
   before: Free edge now at (0.007, -0.033). First point backs off left; x 0.15: 14 cm deeper than the edge; y -0.07: 4 cm right of it. push_arc: hinge at hand height, 60°.
   code:
       print(robot.goto((0.05,0.05,1.5),pitch=0,yaw=-90))
       print(robot.goto((0.15,-0.01,1.5),yaw=-95))
       m=robot.goto((0.15,-0.07,1.5),speed=0.1);print(m)
       p=robot.push_arc((0.385,-0.46,1.5),60,press=0.04);print(p);print(robot.state())
   after: Hand 0.47 m from the hinge; push_arc reported 0° and no contact.
   why: From near the free edge, push_arc met nothing and a straight 22 cm push jammed.
5. Sweep round the hinge in 8° moves.
   before: r0, a0: the hand's measured distance and angle round the hinge (0.47 m, 44°); a starts at a0. q: next point, radius shrinking slightly; yaw turns 0.3° per degree.
   code:
           a+=8
           r=max(0.40,r0-0.002*(a-a0)); t=math.radians(a)
           q=(0.385-r*math.sin(t),-0.46+r*math.cos(t),1.5)
           try: m=robot.goto(q,pitch=0,yaw=-95-0.3*(a-a0))
   after: 52°, 60° and 68° all reached; success during the move to 76°.
   why: Short moves got through where the long push and push_arc failed.

### OpenCabinet: swing both doors of an upper cabinet by their handles, arm first, then base
Scene: Upper cabinet, two doors hinged at the outer edges (y 0.45 and -0.55, front x about 0.455). Vertical handles side by side at the middle seam (x 0.406, y -0.006 and -0.094, z about 1.46 to 1.58).
Key: Grip each handle and swing the door about its measured hinge edge: about 65° with the arm in two arcs, then further by driving the base around the same hinge. Success came during the base turn on the second (right) door, with the left already released.
1. Park in front of the left handle and grip it.
   before: Arm home, gripper open. Base target: about 0.69 m back from the handle, near its y. Hand x 0.29: about 12 cm in front of the handle; x 0.415: about 1 cm past its measured x; z 1.55: on the handle's length.
   code:
       print(robot.drive(to=(-0.28, -0.01), heading=0))
       print(robot.goto((0.29, -0.005, 1.55), pitch=0, yaw=0, grip=0.6))
       print(robot.goto((0.415, -0.005, 1.55), pitch=0, yaw=0))
       g = robot.gripper('close')
   after: Holding something about 2.1 cm wide.
2. Swing the left door with the arm in two arcs.
   before: Handle held. H_L: measured outer edge of the left door at grip height. Negative angles open the left door; a was -35, the largest tried that the dry run found reachable.
   code:
       H_L = (0.455, 0.450, 1.55)
       print('arc -30:', robot.arc(H_L, -30))
       print('arc', a, robot.arc(H_L, a))
   after: Hand yaw -64, still holding.
   why: After the first -30, a further -40 to -60 was not reachable from this base position.
3. Swing it further by driving the base around the hinge.
   before: Handle still held, base not moved since the grip. -28: further opening angle in degrees.
   code:
       print('drive turn:', robot.drive(turn=-28, about=H_L[:2]))
   after: Base at (-0.405, 0.392), heading -28. The handle slipped out on the way; the door's final angle was not measured.
   why: The arm alone could not reach much further.
4. Open the gripper, back the base away, home the arm, park in front of the right handle.
   before: Hand empty beside the open left door. (-0.65, 0.35): about 25 cm back; (-0.55, -0.10): clear of the cabinet at the right handle's y; (-0.28, -0.10): same standoff as for the left.
   code:
       print(robot.gripper('open'))
       print(robot.drive(to=(-0.65, 0.35)))
       print(robot.home())
       print(robot.drive(to=(-0.55, -0.10), heading=0))
       print(robot.drive(to=(-0.28, -0.10), heading=0))
   after: Base at (-0.272, -0.100), heading 0, arm home.
   why: Moving the hand away first was refused (arm almost straight); backing the base worked.
5. Grip the right handle as the left one.
   before: Arm home. y -0.094: the right handle; x and z as for the left.
   code:
       print(robot.goto((0.29, -0.094, 1.55), pitch=0, yaw=0, grip=0.6))
       print(robot.goto((0.415, -0.094, 1.55), pitch=0, yaw=0))
       g = robot.gripper('close')
   after: Holding something about 2.1 cm wide.
6. Swing the right door with two arm arcs, then the base turn.
   before: Handle held. H_R: measured outer edge of the right door. Positive angles open the right door; a was 35, again the largest tried that was reachable; 28: further angle by base.
   code:
       H_R = (0.455, -0.553, 1.55)
       print('arc 30:', robot.arc(H_R, 30))
       print('arc', a, robot.arc(H_R, a))
       print(robot.drive(turn=28, about=H_R[:2]))
   after: Hand yaw 63 after the arcs, still holding; success 13 steps into the base turn.

### OpenDrawer: grip the horizontal bar handle and back the base straight away
Scene: Four kitchens, each with a drawer under a counter and a horizontal bar handle at z 0.74 to 0.76, left or right of the start or straight ahead. They differed in the hand pitch that reached the bar: 35, 42, 45 or nearly level (8).
Key: Park square to the drawer, about 0.70 to 0.75 m behind the handle and at its y. Grip the bar with roll 90, moving slowly (speed 0.1 to 0.15), check that the gripper holds, then drive straight back with it closed until the episode ends. One pull of 15 to 25 cm was often not enough.
1. Park the base square in front of the measured handle.
   before: Handle measured from the left and right cameras, here at (0.248, 0.626, 0.760). -0.50: about 0.75 m short of its x; 0.626: its y; heading 0: facing the drawer.
   code:
       print(robot.drive(to=(-0.50, 0.626), heading=0))
   after: Base about 0.74 m behind the handle.
   why: From 0.39 to 0.47 m the elbow was fully bent and moves were blocked; from 0.65 m a pitch 50 approach was blocked and a later grip slipped.
2. Choose the pitch by dry runs, from arm home if a wrist joint is at its limit, and bring the open hand in front of the handle.
   before: hx, hy, hz: the measured handle; hx - 0.10: 10 cm in front of it. Roll 90: fingers close on a horizontal bar.
   code:
       m1 = robot.goto((hx - 0.10, hy, hz), pitch=35, yaw=0, roll=90, grip='open')
   after: Hand in front of the bar; 23 mm off target was good enough.
   why: Pitch 0 to 25 or 30 was often unreachable: pitch 35, 42 and 45 worked in three kitchens.
3. Way A, tilted approach reachable and not blocked: move slowly onto the bar.
   before: Open hand in front of the handle. Target: 1 cm short of and 1 cm below the measured handle.
   code:
       m = robot.goto((hx - 0.01, hy, hz - 0.01), pitch=35, yaw=0, roll=90, speed=0.1)
   after: Hand stopped about 2 cm short of the bar's x, close enough to grip. In other kitchens stops 2 to 4 cm short also held.
   why: Aiming 1.5 cm past the handle was blocked and the gripper closed empty. One kitchen came diagonally from 10 cm before and 9 cm above, at pitch 42 to 45. In another a reach from 0.74 m closed empty; reopening and driving 4 cm closer gave the grip.
4. Way B, tilted approaches (pitch 30 to 37) blocked by contact: back off, level the hand at handle height, go straight in.
   before: Open hand blocked short of a handle at (0.29, 0.587, 0.742). Targets with pitch: 16 cm before it; same x, lowered to handle height at pitch 8; 7.5 cm before; at the handle.
   code:
       for q,pit in (((0.13,0.575,0.79),37),((0.13,0.587,0.745),8),((0.215,0.587,0.743),8),((0.292,0.587,0.743),8)):
           try: m=robot.goto(q,pitch=pit,yaw=0,roll=90,speed=0.15)
   after: Hand at the bar, 3 cm off in y but still on the 19 cm long bar.
   why: The level approach was not blocked.
5. Close the gripper and pull only if it holds.
   before: Open fingers around the bar. -0.35: metres straight back.
   code:
       g = robot.gripper('close')
       if g.holding:
           d = robot.drive(forward=-0.35)
   after: Holding 2.1 to 4.2 cm; in one kitchen success came during this drive.
   why: An earlier grip about 5 cm short of the bar slipped out on the pull.
6. If the episode has not ended, keep the grip and drive back in more stages.
   before: Drawer partly open, handle held. d: metres straight back per pull.
   code:
       for d in(0.15,0.15,0.1):
           r=robot.drive(-d,0,0);print(r)
           if r.blocked: break
   after: Success during a second or third pull, in one kitchen after the hand had moved back about 31 cm.
7. If the base is blocked, pull on with the arm.
   before: Base stopped after 25 cm of a 35 cm pull, gripper still closed. -0.10: 10 cm straight back from the current hand position.
   code:
       m = robot.goto(by=(-0.10, 0, 0))
   after: Success during this move.

### OpenDrawer: hook closed fingers behind the bar from above and back the base away
Scene: Drawer under a countertop whose front edge sits above the bar at about the same x. Horizontal bar about 16 cm wide at z 0.76, only a few centimetres from the drawer face. Used when open-finger approaches with roll 90 stopped short or were blocked (three tries).
Key: Closed fingers, pitched 57-58° down with roll 0, go behind the bar from above, between its posts. The base then drives straight back with the arm still; success came in the second, longer drive.
1. Close the empty gripper, then drive square to the handle, close enough for the hook pose.
   before: Arm home, base backed off to x -0.618 at the handle's y, heading 0. 0.22: brings the base to about 0.64 m from the hook point in x.
   code:
       print(robot.gripper('close'))
       print(robot.drive(forward=0.22,left=0,turn=0))
   after: Base at (-0.390, 0.666); hook pose reachable at pitch 50, 58 and 65.
   why: From x -0.618 the arm would have been almost straight.
2. Go in front of and above the counter edge, then slide down along the finger direction behind the bar.
   before: 0.06, 0.97: about 16 cm before and 21 cm above the bar; .663: bar's middle in y; x .248, z .758: between bar centre (x 0.222, z 0.76) and drawer face (x 0.262). pt(k): k metres back along the 58° line; P=58.
   code:
       def pt(k,x=.250,z=.757): return (x-k*math.cos(math.radians(P)),.663,z+k*math.sin(math.radians(P)))
       print(robot.goto((0.06,.663,.97),pitch=P,yaw=0,roll=0))
       a=robot.goto(pt(.10,x=.248,z=.758),pitch=P,yaw=0,roll=0);print(a)
       b=robot.goto(pt(0,x=.248,z=.758),pitch=P,yaw=0,roll=0,speed=0.1);print(b)
   after: Not blocked; fingertips behind the bar.
3. Push the hook deeper, then drive straight back twice.
   before: Fingertips behind the bar. by: 4 mm towards the drawer, 12 mm down. -0.15, -0.3: metres back.
   code:
       print(robot.goto(by=(0.004,0,-0.012),speed=0.1))
       print(robot.drive(forward=-0.15,left=0,turn=0))
       print(robot.drive(forward=-0.3,left=0,turn=0))
   after: Drawer about 15 cm out after the first drive; success during the second.

### OpenStandMixerHead: push the free end up in an arc about the hinge with a closed hand
Scene: Five kitchens, mixer always side-on: free end (nose) to the robot's left (+y), hinge at the right (-y), hinge line along x (away from the robot). Differences: in two the head was reached from the front after backing the base 12 cm; in one level from the front without a base move; in one from the free end; in one the arm could not get down beside the nose until the base moved.
Key: Closed fingers under or beside the free end, then push_arc about the hinge with axis='x' (positive angle lifts a +y nose). No button or knob is needed. 80° arcs ended the episode during the push; 60-65° arcs did not, and a further move was needed (see the other card).
1. Give the arm room if the hand cannot get low enough at the nose.
   before: Base at start pose, heading 0. -0.12: 12 cm straight back. Second line, for a hand going beside the nose: 25 cm back and 15 cm left, base level in y with the nose.
   code:
       print(robot.drive(-0.12,0,0))
       d = robot.drive(-0.25, 0.15, 0)
   after: Base moved as asked, within 1 cm.
   why: From the start, a level hand mostly could not reach under the head; 10 cm further back, pitches of 20-50° could. In the kitchen of the second line, gotos beside the nose had stopped 47-79 mm away.
2. Way A, from the front, pitched (both 80° successes): close the gripper, come down in front of the head, slide slowly under the edge.
   before: Base 12 cm back. Head's lower front edge at (0.271, 0.14, 1.155), 2 cm inside the free end. Points: 12 cm in front and 11 cm above the edge; 6.5 cm in front, 5 cm above; 4.5 cm in front at edge height; at the edge's x, 2.7 cm below it.
   code:
       print(robot.goto((0.15,0.14,1.27),pitch=35,yaw=0,roll=0,grip='close'))
       print(robot.goto((0.205,0.14,1.205),pitch=35))
       print(robot.goto((0.225,0.14,1.15),pitch=35))
       m=robot.goto((0.272,0.14,1.128),pitch=30,speed=0.12);print(m)
   after: Hand about 2 cm below the edge, pitch 30. In the other kitchen: 2-3 cm inside the tip, 4-5 cm below its underside, 2 cm deeper than the measured tip point, pitch 27, speed 0.15.
3. Way B, from the front, level: slide the closed hand under the nose.
   before: Gripper closed, base not moved. Hinge (0.456, 0.003, 1.113). Points: y 22 cm from the hinge towards the nose, z 1 cm below the hinge; first 12 cm nearer the robot, then x about the hinge's.
   code:
       pre = (0.32, 0.22, 1.10)
       under = (0.44, 0.22, 1.10)
           print('move pre:', robot.goto(pre, pitch=0, yaw=0))
           print('move under:', robot.goto(under, pitch=0, yaw=0))
   after: 14 mm short, a wrist joint at its limit; the arc still worked.
   why: A try 8 cm higher touched nothing and its arc went 0 of 60°.
4. Way C, from the free end, when the space beyond the nose is free: point at the hinge and slide in under the nose.
   before: Nose point (0.37, 0.04, 1.15). Points: 10 cm outside the nose, then 2 cm past it, both 4 cm below it. yaw -90 points to -y.
   code:
       m1 = robot.goto((0.37, 0.14, 1.11), pitch=0, yaw=-90, roll=0, grip='close')
       m2 = robot.goto((0.37, 0.02, 1.11), pitch=0, yaw=-90, roll=0)
   after: Each stopped about 20 mm short; the push still worked.
   why: Do not make the second move depend on m1.ok: it was skipped that way for a 20 mm shortfall.
5. Way D, beside the nose, after the 25 cm back, 15 cm left base move.
   before: Hand closed. Nose (0.34, 0.147, 1.20). Point: 7 cm beyond the nose tip, 6 cm below the nose point.
   code:
       m1 = robot.goto((0.340, 0.220, 1.140), pitch=30, yaw=0)
   after: 24 mm short, but low enough. A goto to slide under the nose was blocked; the push worked from beside it.
6. Push the head up in an arc about the hinge; prefer 80°.
   before: Closed hand under the free end. Center: hinge point, x at the fingers, y 19 cm (other kitchens 21-31 cm) from the hand towards -y, z about the head's lower edge. 80: degrees.
   code:
       print(robot.push_arc((0.27,-0.05,1.16),80,axis='x'))
   after: Episode ended in success during the push in both 80° kitchens; final head angle not recorded.
   why: An estimated hinge is good enough: in the 60-65° pushes the hand's track turned about a line 7-15 cm from the given center, yet the head went up.

### OpenStandMixerHead: head is up after a 60-65° arc but the episode has not ended
Scene: Three kitchens (ways B, C, D) where the hand went the full 60-65° without success being reported, even with the head seen nearly vertical in one.
Key: Make a further move. What worked depended on the kitchen: pushing on towards the hinge side, or backing the hand off to the nose side and up. In one kitchen backing off alone did not end it, and the further push did.
1. Back the hand off the raised head.
   before: Hand where the push ended. by: 10 cm to the nose side (+y), 5 cm up.
   code:
       print(robot.goto(by=(0, 0.10, 0.05)))
   after: Way C: success 4 steps into this move.
2. Or nudge the head further open first, then back off.
   before: Hand at the arc's end, (0.319, -0.068, 1.441). by: 6 cm to the hinge side (-y) and 2 cm down; then 15 cm to +y and 5 cm up.
   code:
       m1 = robot.goto(by=(0, -0.06, -0.02))
       m2 = robot.goto(by=(0, 0.15, 0.05))
   after: Way D: still running after the nudge; success 4 steps into the withdrawal.
   why: The record does not separate the nudge's effect from the withdrawal's.
3. If backing off does not end it, return to the arc's end with roll 0 and push straight towards the hinge side.
   before: Hand backed off. Target: 1 cm above the arc's end point, 6 cm to the nose side of the hinge and 25 cm above it. by: 10 cm along -y, past the hinge.
   code:
       print(robot.goto((0.43, 0.06, 1.36), pitch=0, yaw=0, roll=0))
       print(robot.goto(by=(0.0, -0.10, 0.0)))
   after: Way B: success during the straight push.
   why: Neither the 60° arc nor backing off had met the success condition.

### PickPlaceCounterToCabinet: low, flat object, gripped from above, base never moved
Scene: Ladle, dish brush, banana or sponge lying on the counter (z about 0.93) within arm's reach; cabinet already open or an open shelf above, shelf surface at z 1.41-1.48. Kitchens differed in the hand pitch used over the shelf: 45 (ladle), 35 (banana), level (brush, sponge). Another object on the shelf (carrot, shrimp) was avoided by choosing a free y.
Key: Grip from above, rise in front of the shelf while tilting the hand from 90 to 45 or less, go in about 10-14 cm above the shelf, release 3-10 cm above it, then back well out. Success never came at the release, only while the empty hand was withdrawing (about 22-26 steps after opening for ladle, brush and sponge).
1. Go above the object pointing down, measure again from there, descend to counter height.
   before: Hand empty. bx, by, bz: first measured centre; +0.12: 12 cm above it; brush2.on_z: counter height (0.932); yaw -39: re-measured grip yaw.
   code:
       m1 = robot.goto((bx, by, bz + 0.12), pitch=90, yaw=brush.grip_yaw, grip='open')
       brush2 = robot.measure(brush)
       bx, by, _ = brush2.center
       m_down = robot.goto((bx, by, brush2.on_z), pitch=90, yaw=-39)
   after: Open fingers around the object, near the counter.
   why: The first measurement can be off: the brush centre moved 2.5 cm on re-measuring.
2. If the object slips out in the lift, grasp again lower, with centre and yaw taken from the wrist picture.
   before: Sponge (1.8 cm thick) slipped from a grasp at z 0.935, yaw 11. x, y: centre of its pixels in the wrist picture; long_yaw: direction of its long axis (34°); 0.922: 4 mm below the counter surface.
   code:
       m2 = robot.goto((x, y, 0.922), pitch=90, yaw=long_yaw)
   after: Hand at z 0.929; this grasp held.
   why: Centre, yaw and depth all changed, so which one mattered is unknown.
3. Close and lift 12-15 cm.
   before: Fingers on both sides of the object. 0.12: lift in metres. The banana was closed on with 'light' instead.
   code:
       g = robot.gripper('close')
       m_up = robot.goto(by=(0, 0, 0.12))
   after: Holding. The ladle's 22 cm lift stopped 18 mm short and its handle shifted in the fingers, but it stayed held.
4. Way A, tilted hand: back off in front of the shelf, rise while tilting, go in, lower.
   before: Ladle held at z 1.15. Shelf z 1.43, front edge x 0.38-0.41. x 0.25: 13-16 cm before the edge; x 0.50: about 10 cm behind it; z 1.55, 1.53, 1.46: 12, 10, 3 cm above the shelf. Last number: pitch.
   code:
               ("back", (0.25, -0.20, 1.15), 90),
               ("up", (0.25, -0.20, 1.55), 45),
               ("in", (0.50, -0.20, 1.53), 45),
               ("down", (0.50, -0.20, 1.46), 45),
   after: Ladle over the shelf. The banana went the same way at pitch 40, then 35, slowly (speed 0.15 in, 0.1 down), and was released 7 cm above the shelf.
   why: Which pitch is reachable inside decides; test it by dry runs. For the ladle 90 and 70 were out of reach and 45 worked; for the banana (x 0.65, z 1.47) 45 and 60 were out of reach, 0 and 30 worked.
5. Way B, level hand: from in front of the opening go straight in, then lower.
   before: Brush held, shelf z 1.48. x 0.44: at the opening; x 0.62: release point, 16 cm short of the back corner; z 1.62: 14 cm above the shelf; 1.56: 8 cm. roll 90 for the brush; the sponge used roll 0, entry 10 cm above its shelf.
   code:
       m1 = robot.goto((0.44, -0.20, 1.62), pitch=0, yaw=0, roll=90)
       m2 = robot.goto((0.62, -0.20, 1.62), pitch=0, yaw=0, roll=90)
       m3 = robot.goto((0.62, -0.20, 1.56), pitch=0, yaw=0, roll=90)
   after: Inside without being blocked. Lowering stopped about 2 cm short for brush and sponge; releasing there, 7-10 cm above the shelf, was good enough.
   why: The brush's entry at 8 cm above the shelf was blocked; 6 cm higher it went through.
6. Open the gripper and back out to the point in front of the shelf.
   before: Hand over the shelf. x 0.36: in front of the cabinet, 26 cm back; z 1.62: the entry height.
   code:
       g = robot.gripper('open')
       m4 = robot.goto((0.36, -0.20, 1.62), pitch=0, yaw=0, roll=90)
   after: The episode ended in success during this move. With the banana a first retreat of 10 cm back and 8 cm up was not enough; success came 7 steps into a second one (15 cm back, 4 cm up).
   why: Releasing alone does not end the episode; keep withdrawing.

### PickPlaceCounterToCabinet: tall upright bottle into a barely higher cabinet opening
Scene: A 25.5 cm spray bottle stood on the counter (z 0.925). The open cabinet above had an opening only about 27 cm high: shelf top z 1.407, front edge x 0.403, upper lip about z 1.675.
Key: Grip the bottle from the front, keep it upright and slide it in slowly at an exact hand height (z 1.494), with about 1 cm or less free above and below. Entries at z 1.566 and 1.484 were blocked. Success came after the release, while the hand was backing out.
1. Back the base away, in line with the bottle.
   before: Hand empty, bottle at (0.377, -0.195). x -0.25: about 63 cm short of it; heading 0: facing the counter.
   code:
       print(robot.drive(to=(-0.25,-0.2),heading=0))
   after: Base at (-0.256, -0.205).
   why: From the start position, low hand poses in front of the bottle were out of reach.
2. Open the hand in front of and above the bottle, move slowly down and forward around it, close, lift 5 cm.
   before: First pose: 12 cm before the bottle, 14 cm above the counter. Second: 1 cm past its centre, 8 cm above the counter. p = 30.
   code:
       print(robot.goto((0.26,-0.2,1.065),pitch=30,yaw=0,roll=0,grip='open'))
       m=robot.goto((.388,-.197,1.005),pitch=p,yaw=0,roll=0,speed=.12);print(m);break
       g=robot.gripper('close');print(g)
       print(robot.goto(by=(0,0,.05)))
   after: Held at 7.3 cm width, 8 cm above the bottle's base.
   why: Pitches 0 to 20 were not reachable at grasp height; 30 was.
3. Pull the bottle back, raise it in front of the cabinet, drive the base forward.
   before: Bottle held just above the counter. First pose: 19 cm back, 5 cm up. Second: 22 cm before the shelf edge, 16 cm above the shelf.
   code:
       for q in [(.2,-.18,1.10),(.18,-.15,1.57)]:
       m=robot.goto(q,pitch=30,yaw=0,roll=0);print(m)
       print(robot.drive(forward=0.22))
   after: The drive was blocked 6 cm early because the hand was too high for the opening; insertion worked from there (base x -0.100).
   why: Before the drive, poses inside the cabinet were not reachable.
4. Set exact height and pitch before the opening, then slide in by short slow moves.
   before: Bottle upright before the edge. 1.4935: shelf top 1.407 + 8 cm from bottle base to grasp + under 1 cm clearance. 32.5: pitch 30 plus a correction for a slight lean. servo (defined in the record) repeats a slow goto, adding the remaining error, until within 3 mm and 0.8 deg. x runs from 4 cm before the edge to 12.5 cm behind it.
   code:
       ok=servo(.33,1.4935,32.5);print(ok)
       for x in(.365,.40,.44,.49,.53):
       m=robot.goto((x,-.13,1.494),pitch=32.5,yaw=0,roll=0,speed=.07);print(m)
       if not m.ok or m.blocked: break
   after: Bottle inside, no contact.
   why: The blocked entry at z 1.484 led to measuring the shelf top again: 1.407, not 1.40.
5. Lower slightly, open, back out along the hand axis, then further.
   before: Bottle 12.5 cm behind the edge. 1.487: about 1 cm down. c, s_: cosine and sine of 32.5 deg, for a first 3 cm back along the hand axis; the last pose is 15 cm before the edge.
   code:
       print(robot.goto((.528,-.13,1.487),speed=.05))
       print(robot.gripper('open'))
       print(robot.goto(by=(-.03*c,0,.03*s_),speed=.08))
       print(robot.goto(by=(-.09,0,.02),speed=.12))
       print(robot.goto((.25,-.13,1.53)))
   after: Success came during the last retreat.

### PickPlaceCounterToStove: small object from a plate into a pan, base driven sideways first
Scene: Four kitchens: a thin stick (11 × 1 × 2 cm), a mushroom (6 cm long, 3 cm high), a carrot and garlic (4.5 cm), each on a plate on the counter left or right of a pan on the stove. From the start pose the object had no depth and could not be measured. Differences: with the object about 0.4 m sideways from the pan, one base position served both; with garlic 0.6 m away and the pan far ahead (x 0.77), a second drive and a tilted gripper were needed; in the carrot kitchen something blocked the raised arm around the pan.
Key: Drive sideways until the object can be measured, grip lightly at its measured grip_yaw, release low over the pan centre, then move the hand well away. Success never came at the release or a 14-17 cm lift, but 11-12 steps into home(), or, where the arm was blocked, while the base drove back.
1. Drive the base sideways towards the object, then measure object and pan.
   before: Base at start pose, heading 0, hand empty. Second number: metres sideways, positive left, negative right. -0.35 put the base between carrot (y -0.554) and pan (y -0.140), and also served the mushroom; the stick took 0.45 left (plate y 0.66, pan y 0.28); the garlic 0.6 left, in front of its plate.
   code:
       d = robot.drive(0, -0.35, 0)
       carrot = robot.measure('carrot')
       pan = robot.measure('pan')
   after: Object measured: centre, top, on_z (surface under it), grip_yaw.
   why: From the start pose only one side camera outlined the carrot, mushroom and garlic, without depth.
2. Hover above the object pointing down, and correct its x, y if the first measurement is doubtful.
   before: mx, my: measured centre; 0.12: metres above its top (10 cm also worked); grip 0.8: mostly open (0.5 was enough for the stick); mush.center[2]: measured mid-height.
   code:
       m1 = robot.goto((mx, my, mush.top + 0.12), pitch=90, yaw=mush.grip_yaw, grip=0.8)
       ms = robot.find('wrist', 'mushroom')
       m = ms[0]
       spot = robot.to_world('wrist', m.centroid, z=mush.center[2])
   after: Mushroom spot corrected by 1.3 cm. For the garlic, simply measuring again from the hover worked.
   why: The mushroom's first measurement came from one view with a warning about its centre, and measuring again from the hover found no depth.
3. Go straight down, close lightly, lift 15 cm.
   before: Open hand above the object. cx, cy: object centre; on_z: height of the surface under it. The stick was gripped 3 mm above its surface at speed 0.12, across its narrow side; the garlic at the lower of top - 0.022 and on_z + 0.015, yaw 0.
   code:
       m2 = robot.goto((cx, cy, carrot.on_z), pitch=90, yaw=carrot.grip_yaw)
       g = robot.gripper('light')
       m3 = robot.goto(by=(0, 0, 0.15))
   after: Gripper reports holding; the hand stops about 5 mm above on_z.
4. Pan within reach: carry over its centre, lower and release.
   before: Object held. px, py: measured pan centre; pan.top + 0.15 and + 0.04: metres above the pan's top. The stick was released about 2 cm below the rim.
   code:
       m4 = robot.goto((px, py, pan.top + 0.15), pitch=90, yaw=carrot.grip_yaw)
       m5 = robot.goto((px, py, pan.top + 0.04), pitch=90, yaw=carrot.grip_yaw)
       g2 = robot.gripper('open')
   after: Object released, episode still running. The carrot's carry was blocked 75 mm short, yet the lower move got through.
   why: If depth covers little of the pan (24% in the stick kitchen), its measured centre shifts between views; there the centre pixel in two views, through to_world, was used.
5. Pan too far for a vertical gripper: drive in front of it and tilt the gripper.
   before: Garlic held and lifted, pan at (0.768, 0.105). to: same x as before, y the pan's rounded. above_pan, drop_pan: pan centre at pan.top + 0.12 and + 0.04. chosen_pitch: 60, the first of 60, 45, 30 for which dry runs reached both points.
   code:
       d = robot.drive(to=(0.0, 0.10), heading=0)
       print("Move above:", robot.goto(above_pan, pitch=chosen_pitch, yaw=0))
       print("Move drop:", robot.goto(drop_pan, pitch=chosen_pitch, yaw=0))
       print("Open:", robot.gripper('open'))
   after: Hand reached the pan centre at pitch 60 without driving forward; garlic released.
   why: At pitch 90 dry runs found both points unreachable: the arm would be nearly straight.
6. Lift straight up, then send the arm home.
   before: Hand open and empty in the pan, arm free to move. 0.15: lift in metres.
   code:
       print("Lift:", robot.goto(by=(0, 0, 0.15)))
       print("Home:", robot.home())
   after: Success 11-12 steps into the home move (stick, mushroom, garlic).
   why: Release and lift alone did not end the episode.
7. If lift and home are blocked, drive the base straight back.
   before: Carrot released, gripper open, arm blocked 416 mm from home. -0.25: metres backwards.
   code:
       d = robot.drive(-0.25, 0, 0)
   after: Success during this call.
   why: A 12 cm lift, two homings and a 25 cm hand pull-back were all blocked and cost 120 steps. Taking the hand off the pan appears to have been decisive.

### PickPlaceCounterToStove: object nearly as wide as the gripper, no depth on it, no base move
Scene: A tomato about 7.5 cm across (gripper opening 8 cm) on a plate to the left, a black frying pan on the stove to the right, both in reach from the start pose. measure() found no depth on the tomato and covered only 40% of the pan, giving a centre 8 cm off in y.
Key: Place tomato and pan from pixels in two views, centre the open hand from close wrist pictures, grip across the narrowest width, release low over the pan centre, then lift and home. Success came 12 steps into home(), not at the release or the 18 cm lift.
1. Hover fully open, turn to the narrowest side, then come lower and re-centre.
   before: x, y: tomato centre from its pixel in two views (left + wrist), corrected from the wrist picture lower down. z: 14 cm, then 7 cm above its assumed mid-height (0.95). yaw 40: fingers close across the narrowest width in the wrist picture.
   code:
       m=robot.goto((0.322,0.4085,1.09),pitch=90,yaw=40,grip='open');print(m)
       m=robot.goto((0.323,0.404,1.02),pitch=90,yaw=40,grip='open',speed=.1);print(m)
   after: Hand about 2 mm from the tomato centre.
   why: The gripper leaves only millimetres to spare.
2. Go down slowly, close, and lift in two stages.
   before: Open hand 7 cm above mid-height. x, y: re-centred centre; z 0.952: about mid-height. by: 10 cm, then 5 cm up.
   code:
       m=robot.goto((0.324,0.4045,0.952),pitch=90,yaw=40,grip='open',speed=.08);print(m)
       g=robot.gripper('close');print(g)
       print(robot.goto(by=(0,0,.10),speed=.12)); print(robot.state())
       print(robot.goto(by=(0,0,.05),speed=.15))
   after: The descent stopped 2 cm high and 1 cm sideways, but closing there still held the tomato (6.6 cm between the fingers).
3. Carry over the pan centre, lower in stages and open.
   before: Tomato held. x, y: pan centre from the same point in two views (right + wrist), pan surface z 0.934. z: 19, 6, then 4.5 cm above that surface, the last close to the height at which it was gripped.
   code:
       m=robot.goto((0.605,-0.273,1.12),pitch=90,yaw=0,speed=.18);print(m)
       print(robot.goto((0.605,-0.273,0.995),speed=.1))
       print(robot.goto((0.604,-0.273,0.978),speed=.06))
       print(robot.gripper('open'))
   after: Tomato released in the pan, episode still running.
4. Lift straight up and send the arm home.
   before: Open, empty hand over the pan. by: 18 cm up.
   code:
       print(robot.goto(by=(0,0,.18),speed=.15))
       print(robot.home())
   after: Success 12 steps into the home move.
   why: Release and lift alone did not end the episode.

### PickPlaceDrawerToCounter: open the drawer further, then grasp from above
Scene: Drawer already open, but a long object (rolling pin, spoon) lay flat in it, partly under or beyond the counter's front edge (edge x about 0.33, top z 0.905 to 0.92; object z about 0.69). Pin kitchen: closed fingers dragged the drawer out. Spoon kitchen: the drawer came out about 16 cm, unplanned, when the base backed up with the hand still inside. If the object can be gripped by a near part, or already lies in front of the edge, see the other card.
Key: With the drawer further out, the object's middle was clear of the counter edge and a nearly vertical grasp (pitch 82 to 88) across its long axis worked. Tilted reaches under the edge (pitch 52, 68) were blocked and pushed the drawer in about 10 cm. Success came neither at release nor after a 10 to 12 cm lift, but while the arm moved home.
1. Back the base away, then lower closed fingers behind the drawer's front panel.
   before: Base at its start pose, hand empty. -0.3: metres back. x .262: about 5 cm beyond the panel's inner edge; y -.13: near the drawer handle's y; z .90: above the drawer; .722: below the panel top (about 0.77).
   code:
       print(robot.drive(-0.3,0,0))
       print(robot.goto((.262,-.13,.90),pitch=88,yaw=0,roll=0,grip='close'))
       m=robot.goto((.262,-.13,.722),speed=.15);print(m)
   after: Descent blocked at (0.285, -0.129, 0.789), still deep enough to pull.
   why: From the start pose the base was too close for most grasp poses.
2. Drag the drawer out slowly in two pulls, then lift the hand clear and measure the object again.
   before: Closed fingers behind the panel. x .12, then .05: about 23 cm of pull in all; z .785: the height where the descent stopped. Last line: off the panel and up.
   code:
       m=robot.goto(xyz=(.12,-.13,.785),speed=.12);print(m)
       print(robot.goto((.05,-.13,.785),speed=.12))
       print(robot.goto(by=(.035,0,.05)))
   after: Pin centre moved from x 0.39 to 0.275, its middle in front of the counter edge.
3. Other way (spoon): with the hand down in the drawer, drive back; then lift out, back up more and measure again.
   before: Base at (0, 0). First line: hand near the spoon's near end, about 11 cm above the drawer bottom. -0.25, -0.12: metres back; z 1.0: above the counter.
   code:
       print(robot.goto((0.265,0.236,0.80)))
       print(robot.drive(-0.25,0.0,0))
       print(robot.goto((0.26,0.237,1.0),pitch=80,yaw=-22,roll=0))
       print(robot.drive(-0.12,0.0,0))
   after: Spoon at x 0.10 to 0.25, clear of the edge; base at x -0.383.
   why: The drive was only meant to give the bent arm room. The second one was needed because the spoon was now closer to the robot.
4. Grasp the object at its middle from above and lift.
   before: Hand open above the object. P: x, y of far, middle and near points along it from the wrist picture, on the object's height plane; g: the middle; yaw: its direction. z 0.76: 7 cm above; 0.692: drawer-bottom height.
   code:
       d=P[0]-P[2];yaw=math.degrees(math.atan2(d[1],d[0]));g=P[1];print(yaw,g)
       print(robot.goto((g[0],g[1],0.76),pitch=88,yaw=yaw,roll=0))
       print(robot.goto((g[0],g[1],0.692),speed=0.12))
       G=robot.gripper('close');print(G)
       if G.holding: print(robot.goto(by=(0,0,0.1)))
   after: Spoon held (1.5 cm). The pin was held (4.8 cm) at pitch 82, yaw 0, roll 43, at pin mid-height, approached from 17 cm and then 10 cm back at speed .15.
5. Raise above the counter in front of its edge, then drive forward if the counter spot is out of reach.
   before: Spoon held, base at x -0.383. z 1.05: about 15 cm above the counter; 0.12, 0.07: metres forward.
   code:
       print(robot.goto((0.20,0.215,1.05)))
           print(robot.drive(0.12,0,0))
       print(robot.drive(0.07,0,0))
   after: Base at x -0.182; a spot at x 0.46 was reachable. With the pin no drive was needed from base x -0.308: x 0.42 was reachable at z 1.05, but 0.46 to 0.50 was not at z 1.06.
   why: From x -0.383 the target was 8.3 cm out of reach; from -0.257 the arm would have been almost straight.
6. Lower onto a clear part of the counter, 11 to 13 cm past its edge.
   before: Pin held above the counter. x .45: 11 cm past the edge; y .03: 26 cm from a bottle; z down to about 2 cm above the counter top.
   code:
       print(robot.goto((.42,.03,1.05)))
       print(robot.goto((.45,.03,.965),speed=.15))
       m=robot.goto((.45,.03,.942),speed=.08);print(m)
   after: Hand at z 0.947, pin still held. The spoon was first moved 6 cm sideways, away from a sponge, and released at z 0.929.
7. Open, lift straight up and send the arm home.
   before: Object at the counter. .8: gripper opening; .1: 10 cm up.
   code:
       print(robot.gripper(.8))
       print(robot.goto(by=(0,0,.1)))
       print(robot.home())
   after: SUCCESS during the move home (25 steps into it with the spoon).
   why: The lift, and a 5-step wait after it, did not end the episode.

### PickPlaceDrawerToCounter: grasp the near part, or bring the object nearer
Scene: Drawer already open, object partly under or beyond the counter's front edge (counter top z about 0.92), drawer not moved. Measuring cup: its handle pointed to the robot, so it was gripped there and the base never moved. Whisk: reaches at x 0.374 were blocked at every pitch tried, until a slipped grasp had left it 11 cm nearer.
Key: Cup: grip the handle, about 13 cm nearer the robot than the cup centre, and pull towards the robot before lifting. Whisk: once it lay nearer (x 0.262), line the base up with it, measure again and grasp vertically at its yaw. Success came neither at release nor after an 11 to 15 cm rise, but 10 to 12 steps into the arm's move home.
1. Cup: look at the handle with the wrist camera, go above it, descend and close.
   before: Hand open, pointing down at counter-top height, about 10 cm nearer the robot than the cup centre. (295, 360): the handle's wrist pixel; z=0.765: handle height, just under the cup top; 0.85: about 8 cm above it; 0.755: 1 cm below it.
   code:
       h = robot.to_world('wrist', (295, 360), z=0.765)
       hx, hy, hz = h.xyz
       m1 = robot.goto((hx, hy, 0.85), pitch=90, yaw=0)
       m2 = robot.goto((hx, hy, 0.755), pitch=90, yaw=0)
       g = robot.gripper('close')
   after: The descent stopped 28 mm short, yet the handle was held (about 3.2 cm).
   why: From above the cup centre, measuring gave no depth readings.
2. Cup: pull towards the robot, then lift.
   before: Handle held in the drawer at z 0.761. -0.12: 12 cm towards the robot; 1.05: 13 cm above the counter top.
   code:
       m3 = robot.goto(by=(-0.12, 0, 0.02))
       m4 = robot.goto((hx - 0.12, hy, 1.05), pitch=90, yaw=0)
   after: The pull stopped 29 mm short near a joint limit; the lift still reached z 1.041 with the cup held.
   why: To clear the counter edge.
3. Whisk: grasp what can be reached; it slipped but came nearer (not planned).
   before: Base at (-0.208, 0.358), whisk at (0.374, 0.493). cx, cy: its centre; 0.670: 1 cm above the drawer floor; yaw 44: its grip yaw; roll 180: the same grip turned round.
   code:
       m = robot.goto((cx, cy, 0.670), pitch=75, yaw=44, roll=180, speed=0.10)
       g = robot.gripper('close')
       print("lift:", robot.goto((cx, cy, 0.78), pitch=75, yaw=44))
   after: Reach blocked; fingers closed on 0.8 cm at x 0.276 and the whisk slipped out, now at x 0.262.
4. Whisk: raise the hand, bring the base in line, measure again and grasp vertically.
   before: Hand low and empty. 0.05: forward; 0.13: sideways, base y to whisk y. cx, cy, yaw: from the new measurement, taken after the drive; 0.82: 12 cm above the whisk; on_z + 0.005: 5 mm above the drawer floor.
   code:
       print("drive:", robot.drive(0.05, 0.13, 0))
       whisk = robot.measure('whisk')
       m1 = robot.goto((cx, cy, 0.82), pitch=90, yaw=yaw, roll=0, grip=0.8)
       m2 = robot.goto((cx, cy, whisk.on_z + 0.005), pitch=90, yaw=yaw, roll=0, speed=0.10)
       g = robot.gripper('close')
   after: Base 42 cm behind the whisk; whisk held (2.9 cm).
   why: From the earlier base position the arm kept stopping at wrist and hand-twist limits.
5. Carry high over a free counter spot, lower and open.
   before: Cup held above the counter top. 0.50, -0.05: free spot; 1.08: 16 cm above the counter; 0.99: 7 cm above it, as the cup hangs below the hand (whisk: about 2 cm above).
   code:
       m1 = robot.goto((0.50, -0.05, 1.08), pitch=90, yaw=0)
       m2 = robot.goto((0.50, -0.05, 0.99), pitch=90, yaw=0)
       g = robot.gripper('open')
   after: Object released; episode not ended.
6. Lift the empty hand straight up and send the arm home.
   before: Open hand at the release point. 0.12: 12 cm up.
   code:
       m3 = robot.goto(by=(0, 0, 0.12))
       h = robot.home()
   after: Success during the move home.

### PickPlaceDrawerToCounter: tongs from an open drawer
Scene: Drawer already open, tongs flat on its floor, hinge end towards the robot, head under the counter. Only about 20 cm between counter edge and drawer front for the hand.
Key: Move the base back and square behind the drawer; from the first pose three tries stopped short. Success came only while the empty hand moved back and up after release.
1. Raise the hand out, then drive the base back and in line with the tongs.
   before: Hand stuck in the drawer, gripper empty. x -0.33: 0.6 m behind the grasp; y -0.42: y of the grasp; heading 0 faces the drawer.
   code:
       print(robot.goto(by=(0,0,.15)))
       print(robot.drive(to=(-0.33,0.0),heading=0))
       print(robot.drive(to=(-0.33,-0.42),heading=0))
   after: Hand clear, base in line.
   why: From the old base the descent stopped 3 to 6 cm high at pitch 72 to 87.
2. Go above the hinge end, then down slowly and close.
   before: Gripper open 0.70. First point 20 cm above the tongs; g2: 2 cm from the hinge end towards the head, 0.5 cm above the drawer floor; yaw: along the tongs.
   code:
       print(robot.goto((0.26,-0.432,0.90),pitch=80,yaw=14))
       g2=np.array([0.272,-0.430,0.706])
       m=robot.goto(tuple(g2),pitch=82,yaw=13,speed=0.12);print(m)
       g=robot.gripper('close');print(g)
   after: Holding, 2.5 cm wide.
3. Lift a little, pull back from under the counter, then lift straight up.
   before: Head 12 cm under the counter. by: 3.5 cm up, 14 cm back in all while rising, 20 cm up.
   code:
       print(robot.goto(by=(0,0,.035),speed=0.12))
       print(robot.goto(by=(-.09,0,.03),speed=0.12))
       for a in [dict(by=(-.015,0,.065)),dict(by=(-.035,0,.01))]:
       m=robot.goto(speed=.12,**a);print(m)
       m=robot.goto(by=(0,0,.20),speed=.15);print(m)
   after: Hand above the counter, still holding.
4. Carry over the counter, lower, release, rise, back away.
   before: Counter top z 0.92; x 0.44: 11 cm in from its edge; z 0.929: 1 cm above it. by: 12 cm up, then 20 cm back and 8 cm up.
   code:
       m=robot.goto((0.40,-0.40,1.02),pitch=82,yaw=13);print(m)
       print(robot.goto((0.44,-0.39,0.929),pitch=82,yaw=13,speed=.08))
       print(robot.gripper('open'))
       print(robot.goto(by=(0,0,.12)))
       print(robot.goto(by=(-.2,0,.08)))
   after: Success during the last move.

### PickPlaceSinkToCounter: low object (orange, steak, mango, broccoli) from sink to plate
Scene: Four kitchens. The object lay in the open on the sink floor, 0.46-0.7 m ahead of the base; the plate was on the counter, its height 0.92-0.94. Orange, steak, mango: plate 0.55-0.68 m to the right, so the base had to drive. Broccoli: plate 0.57 m to the left, within arm's reach, no drive. The plate often gave no stereo depth.
Key: Light top-down grip close to the sink floor at the measured grip yaw, lift to z 1.05 or more, base driven sideways if the plate is out of reach, release 2.5-4.5 cm above the plate or counter height. Success never came at the release or the 11-17 cm rise after it, but 11-18 steps into home(), as the empty hand moved away: always finish with home().
1. Hover open-handed above the object, pointing straight down, then measure it again.
   before: Hand empty, base at its start position. mx, my, mango.top: measured centre and top; 0.10: 10 cm above the top; gyaw: measured grip yaw. The others hovered 10 cm above the top or 14-15 cm above the sink floor.
   code:
       m1 = robot.goto((mx, my, mango.top + 0.10), pitch=90, yaw=gyaw, grip='open')
       mango2 = robot.measure(mango)
   after: Open hand above the object; for the mango the centre moved by 8 mm and the yaw from 54 to 64°.
   why: For the thin steak (0.7 cm) measuring again from above gave no depth; the measurement made from home was used and worked.
2. Go straight down almost to the sink floor and close with a light grip.
   before: Open hand above the object. o2: the new measurement; on_z: height of the surface under the object; grasp_z: 5 mm above it for the orange, 1 cm for the broccoli, on_z itself for the thin steak and the 2.5 cm high mango.
   code:
       grasp_z = o2.on_z + 0.005
       m2 = robot.goto((ox, oy, grasp_z), pitch=90, yaw=yaw)
       g = robot.gripper('light')
   after: Hand stopped 0.5-1.3 cm above the sink floor; grip reports holding, 5-7 cm wide.
3. Lift straight up out of the sink.
   before: Object held. ox, oy, yaw: as at the grasp; 1.05: about 11 cm above the plate top.
   code:
       m3 = robot.goto((ox, oy, 1.05), pitch=90, yaw=yaw)
   after: Orange and mango: hand at z 1.04, clear of the sink.
4. If the straight lift is BLOCKED, pull the hand back toward the robot while rising.
   before: Steak held 0.71 m ahead, straight lift blocked at z 0.84. 0.58: 8 cm nearer the base than the hand; -0.172: the hand's current y; 1.06: 14 cm above the counter; -61: the grip yaw.
   code:
       m_lift = robot.goto((0.58, -0.172, 1.06), pitch=90, yaw=-61)
   after: Hand clear of the sink at z 1.05, still holding.
   why: The arm pressed on something. The broccoli's 0.36 m lift was also blocked, but ended tilted above the counter, still holding; the next goto, to a point about halfway to the plate at z 1.1 with pitch=90 and roll=0, set it upright.
5. If the plate is out of reach, drive the base sideways toward it with the object held high.
   before: Object held at z 1.04-1.05, base heading 0. dy: plate y minus base y. The orange used -0.45 (to within 10 cm of the plate's y), the mango -0.35 (plate then 0.33 m ahead, 0.31 m right).
   code:
       dy = py - robot.state().base[1]
       dr = robot.drive(0, dy, 0)
   after: Plate 0.32-0.48 m ahead of the base and within reach; object still held.
   why: From the start position the arm would be stretched almost straight, or the plate could not be reached at all.
6. Locate the plate from its pixel on a known height.
   before: cx, cy: centroid of the plate's mask in the right picture; 0.953: counter height read at a pixel by the plate's edge, plus 1 cm. The left picture served for a plate on the left.
   code:
       plate_spot = robot.to_world('right', (cx, cy), z=0.953)
       px, py, pz = plate_spot.xyz
   after: Plate centre px, py known.
   why: measure() failed on the plate for lack of depth. For the orange, measure('blue white plate') worked once the base stood beside the plate.
7. Move over the plate, then lower.
   before: Object held. px, py, pz: the plate spot; hover 12 cm above it, release 3 cm above it. Others: 4.5 cm above the measured plate top (orange), 2.4 cm above the counter (steak). Broccoli: lowered at speed 0.12, then 0.08, until the hand stopped 3 cm above plate z.
   code:
       print('Move over plate:', robot.goto((px, py, pz + 0.12), pitch=90))
       print('Lower:', robot.goto((px, py, pz + 0.03), pitch=90))
   after: Object just above or on the plate centre.
8. Open, rise straight up, then send the arm home.
   before: Object held at the plate. 0.15: lift to 15 cm above the plate spot.
   code:
       print('Open:', robot.gripper('open'))
       print('Lift:', robot.goto((px, py, pz + 0.15), pitch=90))
       print('Home:', robot.home())
   after: Success during home().
   why: The release and the straight rise did not end the episode; the further retreat did.

### PickPlaceSinkToCounter: tall upright milk carton from sink to plate
Scene: One kitchen. A milk carton (6.3×4.4×15 cm) stood upright in the sink, top at z 0.822. The plate was on the counter (z 0.935) to the left, beyond a base drive of 0.45 m.
Key: Turning the hand 45° from the measured grip_yaw let the fingers get 1.7 cm below the carton's top and hold it there. It was carried high and released with the hand 14 cm above the plate, because the carton hangs 13.4 cm below the grasp point. Success came 6 steps into home().
1. Raise the open hand above the carton and turn it 45°.
   before: First grasp failed, hand empty. cx, cy: measured carton centre, shifted 1.5 cm in x and y; 0.95: 13 cm above the top; yaw -3: measured grip_yaw (-48) + 45.
   code:
       m1 = robot.goto((cx + 0.015, cy - 0.015, 0.95), pitch=90, yaw=-3, grip='open')
   after: Open hand above the carton, which is in the wrist picture.
   why: At the measured grip_yaw the hand was blocked 6 cm above the carton top and closed empty.
2. Centre from the wrist picture, descend and close fully.
   before: (230, 355): carton pixel in the wrist picture; z=0.82: carton top; 0.94: 12 cm above the top; 0.76: 6 cm below it.
   code:
       spot = robot.to_world('wrist', (230, 355), z=0.82)
       tx, ty, _ = spot.xyz
       m1 = robot.goto((tx, ty, 0.94), pitch=90, yaw=-3)
       m2 = robot.goto((tx, ty, 0.76), pitch=90, yaw=-3)
       g = robot.gripper('close')
   after: Descent blocked at z 0.806, 1.7 cm below the top, but the grip held, 6.2 cm wide.
3. Lift straight up, draw the carton in toward the robot, then drive left.
   before: Carton held. 1.08: 27 cm above the grasp height; (0.40, 0.20, 1.15): 13 cm closer in x and 7 cm higher; 0.45: metres to the left, toward the plate.
   code:
       m3 = robot.goto((tx, ty, 1.08), pitch=90, yaw=-3)
       m_in = robot.goto((0.40, 0.20, 1.15), pitch=90, yaw=-3)
       d = robot.drive(0, 0.45, 0)
   after: Base beside the plate, plate outlined in the left picture.
4. Locate the plate from its outline and lower the carton slowly.
   before: u, v: centre of the plate outline in the left picture; z=0.935: plate height; 1.16: 22.5 cm above the plate; 1.075: 14 cm above it.
   code:
       spot = robot.to_world('left', (u, v), z=0.935)
       px, py, pz = spot.xyz
       m1 = robot.goto((px, py, 1.16), pitch=90, yaw=-3)
       m2 = robot.goto((px, py, 1.075), pitch=90, yaw=-3, speed=0.10)
   after: Carton just above or on the plate centre, not blocked.
   why: measure('plate') had depth on only 44% of the outline and gave a centre about 10 cm away from this one.
5. Open, rise straight up and send the arm home.
   before: Carton at the plate. 1.24: 16.5 cm above the release height.
   code:
       g = robot.gripper('open')
       m3 = robot.goto((px, py, 1.24), pitch=90, yaw=-3)
       h = robot.home()
   after: Success 6 steps into the move home.

### PickPlaceToasterToCounter: space above the toaster free, hand straight down
Scene: Toast stuck out of the toaster slot (top z 1.156); the plate lay on the counter (z 0.930) in front. Moves at pitch 90 above the toaster went through and the base never moved. If they are blocked, use a tilted or level hand (other cards).
Key: Locate the toast again from above, grip 2.5 cm below its top, lift straight out, release low over the plate. Success came neither at release nor during the 15 cm rise, but 5 steps into the move home: always retreat well clear.
1. Move above the toaster, then locate the toast top from the right and wrist pictures.
   before: Arm at home. (0.52, -0.16, 1.28): rough toast position, 12 cm above its top. Pixels: the same toast-top point in both pictures. tz + 0.07: 7 cm above the top.
   code:
       m = robot.goto((0.52, -0.16, 1.28), pitch=90, yaw=0, grip=0.8)
       sp = robot.to_world('right', (269, 223), pair=('wrist', (261, 223)))
       tx, ty, tz = sp.xyz
       m1 = robot.goto((tx, ty, tz + 0.07), pitch=90, yaw=0, grip=0.55)
   after: Rays 3.3 mm apart; the toast was 7 cm further forward than the rough point.
   why: From home, measure('toast') gave no depth and the two-view rays passed 30-41 mm apart.
2. Descend, grip and lift straight up.
   before: Hand 7 cm above the toast. tz - 0.025: 2.5 cm below its top; tz + 0.12: 12 cm above it.
   code:
       m2 = robot.goto((tx, ty, tz - 0.025), pitch=90, yaw=0)
       g = robot.gripper('close')
           m3 = robot.goto((tx, ty, tz + 0.12), pitch=90, yaw=0)
   after: Holding about 2.1 cm width, toast out of the toaster.
3. Carry at lift height over the plate, then lower.
   before: px, py: plate centre pixel projected onto z 0.940; pz: plate surface, 0.940; 1.27: lift height; pz + 0.12: allows for toast hanging about 10 cm below the grasp.
   code:
       m1 = robot.goto((px, py, 1.27), pitch=90, yaw=0)
       m2 = robot.goto((px, py, pz + 0.12), pitch=90, yaw=0)
   after: Hand at z 1.064 over the plate.
   why: measure('white plate') saw only 25% of the outline and gave an off-centre point.
4. Open, rise straight up, go home.
   before: Toast low over the plate. 1.22: 15 cm above the release height.
   code:
       g = robot.gripper('open')
       m3 = robot.goto((px, py, 1.22), pitch=90, yaw=0)
       h = robot.home()
   after: Success 5 steps into the move home.
   why: Release and rise alone did not end the episode.

### PickPlaceToasterToCounter: steep moves blocked above the toaster, nearly level hand
Scene: Toast stuck out of the toaster (toaster top z 1.127, measured toast point z 1.165); the plate (top z 0.947) lay about 23 cm nearer the robot. Moves at pitch 90 above the toast were blocked. Everything was in reach without driving.
Key: Grip and lift at pitch 20, and lift fully before moving sideways. At pitch 55 the lift stopped 53 mm short (z 1.183) and the toast slipped out on the way. Success came only during the move home.
1. Bring the open hand level in front of the toast, move forward over it and close.
   before: Toast point (0.531, -0.164, 1.165). x 0.40: 13 cm short of it; x 0.51: 2 cm short; z 1.18: 1.5 cm above it, 5 cm above the toaster top.
   code:
       m1 = robot.goto((0.40, -0.155, 1.18), pitch=20, yaw=0, grip='open')
       m2 = robot.goto((0.51, -0.155, 1.18), pitch=20, yaw=0)
       g = robot.gripper('close')
   after: Holding about 1.9 cm width.
2. Lift straight up, then carry over the plate.
   before: Toast gripped at z 1.179. z 1.25: 12 cm above the toaster top. (0.30, -0.15): plate centre; z 1.20: 25 cm above it.
   code:
       m3 = robot.goto((0.51, -0.155, 1.25), pitch=20, yaw=0)
       m4 = robot.goto((0.30, -0.15, 1.20), pitch=20, yaw=0)
   after: Lift reached z 1.241; toast held over the plate.
3. Tilt steeply down while lowering, then open.
   before: p = 75, z = 1.00 (5 cm above the plate top): first reachable pair in a dry run.
   code:
       m5 = robot.goto((0.30, -0.15, z), pitch=p, yaw=0)
       g2 = robot.gripper('open')
   after: Hand at z 1.008, pitch 72, open; episode not over.
   why: Pitch 45 at this point was out of reach.
4. Raise the empty hand and go home.
   before: z 1.18: 23 cm above the plate top; p still 75.
   code:
       m6 = robot.goto((0.30, -0.15, 1.18), pitch=p, yaw=0)
       h = robot.home()
   after: No success after the rise; it came 9 steps into the move home.

### PickPlaceToasterToCounter: cabinet over the toaster, tilted grasp and base backed up
Scene: An upper cabinet hung over the toaster; the toast's long side pointed away from the robot (along x), so yaw 0 closes across its thickness. The plate lay nearer the robot, to the left or right. Kitchen A: toast about 5 cm above the rim, pitch 60. Kitchen B: only about 1 cm above the rim, pitch 50 and a narrow gripper.
Key: Come in tilted, as pitch 90 was blocked. Lift as far as the cabinet allows, then back out (A) or level the hand while rising (B). Turn the toast over sideways, back the base up to reach low over the plate, and release. Success came only as the empty hand moved on after a first 10-12 cm retreat.
1. A, toast well exposed: come down over it at pitch 60 and close.
   before: Toast x 0.56-0.68, y -0.14, top z 1.157, rim z 1.105. First target: short of the toast, 4 cm above its top. Second: x near its middle, z 2 cm above the rim.
   code:
       m=robot.goto((0.55,-0.140,1.20),pitch=60,yaw=0,grip=0.5);print(m)
           m=robot.goto((0.615,-0.140,1.122),speed=0.12);print(m)
           g=robot.gripper('close');print(g)
   after: Holding about 1.8 cm width.
2. A: lift, then back out toward the robot.
   before: 0.09: lift in metres. Second target: same y, about 20 cm back and higher.
   code:
       m=robot.goto(by=(0,0,0.09),speed=0.12);print(m)
       m=robot.goto((0.40,-0.14,1.27),pitch=50,yaw=0);print(m)
   after: Lift stopped 15 mm short at z 1.198; backing out worked.
   why: Tilting to pitch 45 over the toaster was blocked; the hand was first pulled back about 4 cm.
3. B, toast barely exposed: pinch the front part of its top edge, then lift slowly.
   before: Toast near top corner (0.546, 0.044, 1.121). x 0.57: 2.5 cm past it; z 1.145: 2 cm above the top; z 1.107: 1.5 cm below. 0.05: lift in metres.
   code:
       print(robot.goto((0.555,0.042,1.145),pitch=50,yaw=0,grip=0.29))
       m=robot.goto((0.57,0.042,1.107),pitch=50,yaw=0,speed=0.1);print(m)
       g=robot.gripper('close');print(g)
       m=robot.goto(by=(0,0,0.05),speed=0.08);print(m)
   after: Holding 1.8 cm width; toast up about 4 cm, not yet out.
   why: With grip=0.38 the hand stopped 15 mm too high.
4. B: level the hand from pitch 50 to 20 while rising in stages, then go 4 cm higher, back 16 cm and towards the plate at pitch 20.
   before: Hand stuck under the cabinet at (0.560, 0.043, 1.158), toast partly out. x, y stay; z rises 5 cm.
   code:
       for z,p in ((1.165,40),(1.18,32),(1.20,24),(1.215,20)):
           m=robot.goto((0.56,0.043,z),pitch=p,yaw=0,speed=0.12);print(m)
           if not m.ok: break
   after: Hand at z 1.212, toast almost out; the next moves freed it.
   why: At pitch 50, rising straight or while pulling back was blocked at z 1.158.
5. Turn the toast on its side above the plate and back the base up. B, shown: drive back 0.2 m, then roll 90°. A: turn first (pitch 41.6, yaw 48, roll 59), then drive back 0.15 m.
   before: Toast held near the plate, base at (0, 0). ok = (90, 35): roll and pitch found by dry runs. x 0.26: 5.5 cm short of the plate centre (0.315, -0.159); z 1.12: 18 cm above the plate.
   code:
       print(robot.drive(forward=-0.2))
           print(robot.goto((0.26,-0.159,1.12),pitch=ok[1],yaw=0,roll=ok[0]))
   after: Toast held flat above the plate.
   why: The low poses were out of reach from the first base position. The toast sticks out ahead of the fingers, so aim short of the centre.
6. Lower, shift if needed, and open. A: released tilted, 5 cm short of the centre in x and 7 cm above the plate, with gripper(0.6).
   before: B: plate top z 0.944, centre re-measured at x 0.330. z 0.985: 4 cm above the plate, toast touching. It was then raised about 1 cm. x 0.312: 2 cm short of the centre.
   code:
       m=robot.goto((0.277,-0.159,0.985),pitch=35,yaw=0,roll=90,speed=0.1);print(m)
       print(robot.goto((0.275,-0.158,1.0),pitch=35,yaw=0,roll=90))
       m=robot.goto((0.312,-0.158,0.988),pitch=35,yaw=0,roll=90,speed=0.12);print(m)
       print(robot.gripper(0.6))
   after: Gripper open, episode still running.
7. Back the empty hand out, then keep moving away. A: 12 cm back along the pointing direction at speed 0.15, then 8 cm sideways away from the plate and 12 cm up.
   before: B: open gripper around the toast. by: 10 cm back, 7 cm up.
   code:
       print(robot.goto(by=(-0.10,0,0.07)))
       print(robot.home())
   after: No success after the first retreat; it came 18 steps later on the way home (A: about 10 steps into the up-and-away move).

### PickPlaceToasterToCounter: take the toast with a nearly level hand
Scene: Toast stuck up out of a slotted toaster under an upper cabinet that left little room for the hand. A plate (top z 0.943) lay nearer the robot on the same counter. No base drive.
Key: A hand at pitch 20, at the height of the protruding toast, reached it from the front; pitch 90 was blocked. Success came only 11 steps into the homing move after the release.
1. Tilt the hand in front of the toaster, flatten it at toast height, push forward around the toast.
   before: Toast at x 0.537-0.568, y 0.02, z 1.205-1.218. First point: 20 cm short and 6 cm below; last: at the toast.
   code:
       m1 = robot.goto((0.35, 0.02, 1.15), pitch=45, yaw=0, grip=0.8)
       m1 = robot.goto((0.47, 0.02, 1.20), pitch=20, yaw=0, grip=0.8)
       m2 = robot.goto((0.56, 0.02, 1.20), pitch=20, yaw=0)
   after: Open fingers around the toast.
   why: At z 1.17, pitch 30 the hand stopped 54 mm short and the base was pushed.
2. Close and lift straight up.
   before: by: 6 cm, then 4 cm up.
   code:
       g = robot.gripper('close')
       m3 = robot.goto(by=(0, 0, 0.06))
       m_up = robot.goto(by=(0, 0, 0.04))
   after: Holding about 2.5 cm width.
3. Carry over the plate, lower with a steeper hand, open.
   before: px, py: plate centre; z 1.22 and 1.03: 28 and 9 cm above the plate top; p: 75.
   code:
       m_over = robot.goto((px, py, 1.22), pitch=45, yaw=0)
       m_down = robot.goto((px, py, 1.03), pitch=p, yaw=0)
       g_open = robot.gripper('open')
   after: Toast released.
   why: Pitch 45 at z 1.02 was out of reach.
4. Raise the empty hand and home the arm.
   before: by: 12 cm up.
   code:
       m_lift = robot.goto(by=(0, 0, 0.12))
       h = robot.home()
   after: Success during homing.
   why: The episode was still running after the release and the rise.

### SlideDishwasherRack: pull the rack out by its front edge
Scene: Front edge along y at x 0.31-0.36, z 0.60-0.72. A: door open; hand down on the edge. B: door part-way down, rail reachable above it; hand at 45°. C: wire reachable from the start pose, counter edge overhanging it; pinch, then hook.
Key: Grip the front edge and pull slowly, straight towards the robot at constant height, base still; success came during the pull. If the grip slips, hook closed fingers behind the wire. B: do not lower the door first; pushing it moved it 2° and cost 120 steps.
1. A: back off, then centre on the rack. B: back off 0.45 m, then park left of the door. C: no drive.
   before: Base at (0, 0), heading 0. A: y -0.50 is the rack middle, x -0.38 is 0.69 m before its edge. B: y 0.18 is 30 cm left of the door, x -0.15 behind its free edge (x 0.0).
   code:
       print(robot.drive(forward=-0.35))
       print(robot.drive(to=(-0.38, -0.50), heading=0))
       print(robot.drive(to=(-0.15,0.18),heading=0))
   after: Base facing the counter side.
2. A: open hand pointing down over the edge, lower, close.
   before: Edge middle (0.309, -0.500, 0.599). Points: 16 cm nearer and 8 cm above; 6 cm above; 3 cm below edge height, at the x and pitch where the hand had stopped.
   code:
       m1 = robot.goto((0.15, -0.50, 0.68), pitch=90, yaw=90, grip='open')
       m2 = robot.goto((0.309, -0.500, 0.66), pitch=90, yaw=90)
       m1 = robot.goto((0.280, -0.500, 0.57), pitch=85, yaw=90)
       g = robot.gripper('close')
   after: Holding about 0.8 cm width.
   why: The second move stopped 29 mm short, which was close enough.
3. B: go in diagonally with the hand rolled 90°, then close.
   before: Rail at x 0.31, z 0.645. First point: 6 cm nearer and 6 cm higher.
   code:
       m=robot.goto((.25,-.36,.71),pitch=45,yaw=0,roll=90,grip=0.55);print(m)
       m=robot.goto((.314,-.36,.645),pitch=45,yaw=0,roll=90);print(m)
       g=robot.gripper('close');print(g)
   after: Holding about 1.5 cm width.
   why: Roll 90 puts one finger above and behind the rail, the other below and in front.
4. A, B: pull straight out with the arm.
   before: Edge held. A: 35 cm towards the robot. B: 23 cm, to x 0.08.
   code:
       m2 = robot.goto(by=(-0.35, 0, 0), speed=0.15)
       print(robot.goto((.08,-.36,.65),speed=.2)); print(robot.state())
   after: Success during the pull.
5. C: pinch the wire, pull in 10 cm stages.
   before: T: point near the wire's middle; d: forward and 30° down. Start 12 cm short of T, end 1.2 cm past it.
   code:
       print(robot.goto(T-d*.12,pitch=30,yaw=0,roll=90,grip=.7))
       m=robot.goto(T+d*.012,speed=.12);print(m)
       g=robot.gripper('close');print(g)
       try: m=robot.goto(by=(-.1,0,0),speed=.15)
   after: Wire slipped in the second stage, but was 8 cm out, clear of the counter edge.
6. C: lift clear with closed fingers, re-measure, hook the wire from behind, pull.
   before: Wire at x 0.28, z 0.717. Points: 16 cm in front, 20 cm above; 2 cm behind, 5 cm above; 3 cm behind, 3 cm below. Pull: 15 cm.
   code:
       print(robot.goto((0.12,-.44,.92),pitch=50,yaw=0,roll=0,grip=0.0))
       print(robot.goto((.298,-.46,.77),pitch=78,yaw=0,roll=0))
       m=robot.goto((.312,-.46,.685),speed=.15);print(m)
       m=robot.goto(by=(-.15,0,0),speed=.15);print(m)
   after: Success 7 steps into the pull.
   why: A hook does not depend on grip.

### SlideDishwasherRack: push a partly extended rack in
Scene: Rack front at x 0.20-0.23, z 0.56-0.65. D: door half open, 16 cm gap between its top edge (x 0.035, z 0.66) and the rack; the base pushes. E: door open; the arm pushes.
Key: Push with the closed hand at about rim height near mid-width, straight in (+x), until the episode ends; the first push was not enough in either kitchen.
1. Back off and stand in front of the rack, facing it.
   before: Base at (0, 0), heading 0. D: y -0.42 is the rack middle, x -0.61 is 0.73 m behind the gap point. E: 0.25 m back, 0.35 m right.
   code:
       print(robot.drive(to=(-0.45,-0.0)))
       print(robot.drive(to=(-0.42,-0.42),heading=0))
       print(robot.drive(to=(-0.61,-0.42),heading=0))
       print(robot.drive(-0.25, -0.35, 0))
   after: D uses the first three lines, E the last.
   why: D: at rim height pitch 50 needs the hand 0.66-0.78 m ahead of the base.
2. D: closed fingers above the gap, then slowly down into it.
   before: x .115: 8 cm past the door edge; z .85: 19 cm above it; z .635: rim height.
   code:
       print(robot.goto((.11,-.42,.85),pitch=50,yaw=0,roll=0,grip='close'))
       m=robot.goto((.115,-.42,.635),speed=.12);print(m)
   after: Fingers between door and rack.
3. D: drive the base forward, arm pose held.
   before: Rim 9 cm ahead of the hand. f: metres; the second loop follows the first.
   code:
       for f in (.12,.08,.06):
       for f in (.04,.04,.04):
       d=robot.drive(forward=f);print(d,robot.state().at)
   after: Success in the second 4 cm push, hand last read 0.31 m beyond its start.
   why: The arm cannot hold low pitches close in.
4. E: closed hand pointing down in front of the rack, then push.
   before: Rack front x 0.226, rim z 0.560. x 0.16: 7 cm in front; x 0.45: deepest reachable at pitch 90.
   code:
       m1 = robot.goto((0.16, -0.40, 0.55), pitch=90, yaw=0, roll=0, grip='close')
       m2 = robot.goto((0.45, -0.40, 0.55), pitch=90, yaw=0, roll=0)
   after: Blocked at x 0.348, no success yet.
   why: Pitch 0-60 could not reach the start point.
5. E: back off, then push deeper, tilting to 45 in the same move.
   before: x 0.26: 9 cm back; x 0.50: 27 cm past the starting rack front.
   code:
       m0 = robot.goto((0.26, -0.40, 0.55), pitch=90, yaw=0, roll=0)
       m = robot.goto((0.50, -0.40, 0.55), pitch=45, yaw=0, roll=0)
   after: Success during the tilted push.
   why: Pitch 90 cannot reach x 0.50; pitch 45 can, but not 0.35, so make no stop there.

### TurnOffStove: knobs reachable from above, turn by yaw
Scene: Two kitchens with a row of knobs at z about 0.92, reachable from above. The leftmost knob, for the front left burner, was on. Its bar stood about 35° counter-clockwise of off in one, about 77° from off in the other.
Key: Point the gripper straight down, match its yaw to the bar's angle from off, close, then turn clockwise by lowering yaw towards 0 or slightly past. Success came during the turn, before any release.
1. Move above the knob, pointing down and partly open.
   before: Hand empty. x, y: about the knob centre (0.253, 0.212); z 1.06: 14 cm above the measured knob point; yaw 77: the bar's angle from off.
   code:
       print(robot.goto((0.253,0.208,1.06),pitch=90,yaw=77,roll=0,grip=0.6))
   after: Hand above the knob, yaw 74. In the other kitchen 8 cm above at yaw 0 also worked, with yaw matched on the descent.
   why: Where depth readings were missing, the knob was located by pairing its pixels in the left and wrist pictures.
2. Descend slowly with yaw at the bar's angle, then close.
   before: Open hand above the knob. z 0.935: about 1 cm above the measured knob point (6 mm in the other kitchen); yaw 77: the bar's angle (35 in the other).
   code:
       m=robot.goto((0.253,0.212,0.935),pitch=90,yaw=77,roll=0,grip=0.5,speed=0.12);print(m)
       g=robot.gripper('close');print(g)
   after: Holding about 2.1 cm (3.8 cm in the other kitchen).
   why: The fingers then close across the bar.
3. Turn clockwise by lowering yaw at a fixed position.
   before: Knob held at yaw 77; position is the grasp point. y is the yaw: 0 is the estimated off angle, -8 slightly past it.
   code:
       if g.holding:
           for y in (50,25,0,-8):
               print(robot.goto(m.at if y==99 else (0.253,0.212,0.935),pitch=90,yaw=y,roll=0))
   after: Success during the move from yaw 28 to 0. In the other kitchen, one move from yaw 32 towards -5 was enough.

### TurnOffStove: knobs on a vertical front, level hand, turn by increasing roll
Scene: Two kitchens with knobs on an upright stove front at z 0.84-0.85, x about 0.22, base heading 0. One target was the leftmost knob, the other the rear left burner's, with a guard rail just above the row.
Key: With the hand level (pitch 0) and facing the knob, grip at a low roll (35 or 90) and increase roll in place. Success came on the way from roll 126 or 132 towards 175-180. Gripping at a low roll leaves room for a long turn one way.
1. Park the base back from the knob.
   before: Knob at x 0.215; base at x -0.171, about 0.39 m short. -0.08: metres backwards.
   code:
       d = robot.drive(-0.08, 0, 0)
   after: Base about 0.47 m from the knob face, 0.23 m to the side of it; level poses 1 and 8 cm in front of the knobs were reachable.
   why: At 0.39 m the point in front was out of reach; at 0.57 m a level hand reached neither point. The other kitchen did work from 0.57 m, square to the knob, but level poses became reachable only after the arm had first gone to the knob tilted at pitch 60; from 0.33 m pitch 0 to 45 was unreachable.
2. Approach level at a low roll and grip.
   before: Hand open in front of the knob. y, z: knob centre; x 0.145: 7 cm in front, 0.215: the knob face; roll 35: the knob's angle read from the wrist picture (90 used in the other kitchen).
   code:
       m1 = robot.goto((0.145, y, z), pitch=0, yaw=0, roll=35, grip=0.5)
       m2 = robot.goto((0.215, y, z), pitch=0, yaw=0, roll=35)
       g = robot.gripper('close')
   after: Holding about 3.7 cm (3.1 cm in the other kitchen).
   why: Turning with the hand at pitch 60 was blocked after 4-10°. Gripping at roll 195 and turning down to 148, then up to 207, did not end the episode.
3. Increase roll in stages, position unchanged.
   before: Knob held at roll 35. r: roll targets in degrees.
   code:
       if g.holding:
           for r in [90, 135, 175]:
               m = robot.goto(roll=r)
   after: Success during the move to 175. From roll 90, the targets were 135, 180, 200 at speed 0.1: the first was reported blocked at a joint limit at 126, yet success came during the next.
   why: The finger gap may shrink during the turn (3.7 to 1.6 cm); carrying on still worked.

### TurnOffStove: low front knob, hand pitched 40° down, repeated roll turns
Scene: Knobs on the front panel; the rear right burner's was at z 0.815, low enough that the hand reached it only pitched down about 40°.
Key: Grip at roll -20, roll towards +35, release, return to -20 and repeat. Success came during the second positive turn, with the knob held.
1. Back the base to 0.65 m from the knob.
   before: Base 0.23 m short of the knob in x and about level with it in y. x: knob; bx: base x; 0.65: wanted distance.
   code:
       print("drive:", robot.drive((x - 0.65) - bx, 0, 0))
   after: Knob reachable at pitch 40.
   why: At 0.23 m every pitch tried from 0 to 70 was unreachable. At pitch 40, 0.65 and 0.70 m passed dry runs; 0.35 to 0.55 m did not.
2. Go in along the pitch line, already rolled to -20, and grip.
   before: x, y, z: measured knob. pre: about 6 cm back along the 40° line; x - 0.01: 1 cm short of the knob point.
   code:
       pre = (x - 0.046, y, z + 0.039)
       print("pre:", robot.goto(pre, pitch=40, yaw=0, roll=-20, grip='open'))
       m1 = robot.goto((x - 0.01, y, z), pitch=40, yaw=0, roll=-20)
       g = robot.gripper('close')
   after: Holding about 4.0 cm.
   why: From grips at roll 0, turns blocked at roll -6 and +8.
3. Turn, release and back out; then repeat the approach, grip and turn.
   before: Knob held at roll -20. 35: target roll, a 55° positive turn; pre as before.
   code:
       m2 = robot.goto(roll=35)
       robot.gripper('open')
       robot.goto(pre, pitch=40, yaw=0, roll=-20)
   after: The first turn reached roll 33 without success; the second, after regripping at -20, ended the episode.
   why: One turn was not enough.

### TurnOnElectricKettle: press the lever down with the closed gripper, coming in from the side under the handle
Scene: Five kitchens, each with an electric kettle on a counter within arm's reach (base not moved). The lever is a small tab low on the kettle's right side (-y), 2 to 5 cm above the counter, with free space to the right. In four kitchens the handle was noted above it (3 to 6 cm where measured), blocking a straight descent from above. The kitchens differed in lever position and in which hand angles were reachable.
Key: Triangulate the lever from two camera views. With the gripper closed, stage outside the lever, slip in under the handle to 1 to 3 cm above the lever, then press slowly (speed 0.05 to 0.1) straight down with a target 1.5 to 3 cm below its measured height. Success came during the press, with no lift needed. Choose the angle by dry runs of the staging and pressed poses: yaw 90 (pointing +y at the kettle) worked with pitch 0, 40 and 45. Diagonal ways that worked: pitch 30 yaw 45, and pitch 45 yaw 60. Yaw 0 failed at pitch 20, 30 and 60, and was near a joint limit at pitch 70, as was pitch 45 yaw 30.
1. Close the gripper and stage outside the lever, already at the pressing angle.
   before: Nothing held. lx, ly, lz: measured lever point. Line 2, yaw 90 horizontal: about 10 cm outside the lever (-y), 1.2 cm above it. Line 3, diagonal, used instead when yaw 0 was unreachable: 4 cm back in x and y, 3 cm above the lever tip (there 0.425, -0.086, 0.983). With pitch 40 to 45 at yaw 90, staging was 10 to 15 cm outside and 11 to 15 cm above.
   code:
       lx, ly, lz = 0.420, -0.117, 0.984
       m1 = robot.goto((lx, -0.22, lz + 0.012), pitch=0, yaw=90, grip='close')
       m1 = robot.goto((lx - 0.04, ly - 0.04, lz + 0.03), pitch=30, yaw=45, grip='close')
   after: Closed hand clear of kettle and handle.
   why: The handle is above the lever, so a vertical approach risks hitting it.
2. Move in under the handle to just above the lever.
   before: Hand staged. Line 1, yaw 90: 8 mm short of the lever point, 1.2 cm above it. Line 2, diagonal: 6 mm short in x and y, 1.5 cm above. At pitch 40 to 45, 2 to 3 cm above also worked.
   code:
       m2 = robot.goto((lx, ly - 0.008, lz + 0.012), pitch=0, yaw=90, speed=0.1)
       m2 = robot.goto((lx - 0.006, ly - 0.006, lz + 0.015), pitch=30, yaw=45, speed=0.1)
   after: Fingertips over the lever. Stopping 9 to 15 mm off target was still close enough.
3. Press slowly straight down through the lever.
   before: Closed fingertips just above the lever; same x, y and angle. Line 1, yaw 90: target 3 cm below the lever point. Line 2, diagonal: 2.5 cm below.
   code:
       m3 = robot.goto((lx, ly - 0.008, lz - 0.030), pitch=0, yaw=90, speed=0.1)
       m3 = robot.goto((lx - 0.006, ly - 0.006, lz - 0.025), pitch=30, yaw=45, speed=0.05)
   after: Success reported during the descent in four kitchens.
4. If the episode is still running, push again with a lower target.
   before: One kitchen, pitch 40 yaw 90: lever measured at z 0.970, counter at 0.929. The press aimed at z 0.95 (2 cm below the lever) stopped at 0.960. New target: 4 cm below the lever, about counter level, x and y within 5 mm of the last target.
   code:
       robot.goto((0.345,-0.067,0.93),speed=0.1)
   after: Success 4 steps into this move.
   why: The first press stopped 1 cm short of its target and did not end the episode.

### TurnOnMicrowave: press start with the closed gripper, then back well away
Scene: Five kitchens. The microwave keypad faced the robot (heading 0) at about hand height, ahead and to the right: start button x 0.28 to 0.34, y -0.21 to -0.34, z 1.17 to 1.23 with the base at (0, 0). The start button's place on the keypad differed: bottom left (left of 0 and stop, stop about 8 cm to its right in one kitchen), bottom right, upper-right oval, or just below digit 9. So find it in the pictures each time. In four kitchens the arm reached it without driving; in the one with start below 9 (y -0.206) the base had to back up first (see the other card).
Key: Push the closed gripper level and straight into the button, aiming 1.5 to 2 cm behind its surface, until contact stops the hand; then pull straight back 16 to 22 cm. In all kitchens the episode was still running after the press and success came only during the retreat (about 15 steps in). In one kitchen a stop at 10 cm back was not enough; moving on towards 22 cm was.
1. Measure the start button from two camera views.
   before: Arm at home, base at (0, 0) heading 0. Pixel pairs: the same button in the right and left pictures; ur is the start button in one kitchen.
   code:
       ur = robot.to_world('right', (318, 254), pair=('left', (450, 230)))
   after: ur at (0.328, -0.311, 1.230). A closer camera check, once the hand is in front of the panel, confirmed the START label in one kitchen and shifted the aim 5 mm sideways in another.
2. Close the gripper and bring it level in front of the button.
   before: sx, sy, sz: the measured start button. -0.12: 12 cm in front of it (10 to 16 cm worked). pitch, yaw, roll 0: pointing straight at the panel.
   code:
       sx, sy, sz = 0.325, -0.302, 1.167
       m = robot.goto((sx - 0.12, sy, sz), pitch=0, yaw=0, roll=0, grip='close')
   after: Closed hand in front of the button, within about 1 cm of the target.
3. Line up just before the button.
   before: 0.28: 4.5 cm short of the button's x (4 to 5 cm worked); sy, sz: the button's y and z.
   code:
       robot.goto((0.28, sy, sz), pitch=0, yaw=0, roll=0)
   after: Hand about 5 cm from the button, within 5 mm of its y and z.
4. Press slowly, straight in, aiming past the surface.
   before: 0.345: 2 cm beyond the button's x (0.325); speed=0.08: slow press.
   code:
       robot.goto((0.345, sy, sz), pitch=0, yaw=0, roll=0, speed=0.08)
   after: Hand stopped 26 to 28 mm short of the target, and the base was pushed in most kitchens: signs of contact. Episode still running.
   why: Stopping short is expected here; it shows the hand is blocked by the panel.
5. Pull the hand straight back, far from the panel.
   before: Closed hand against the button. 0.12: about 20 cm in front of the button's x, same y and z.
   code:
       robot.goto((0.12, sy, sz), pitch=0, yaw=0, roll=0)
   after: Success was reported during this move, before it finished.
   why: The press alone did not end the episode in any kitchen.

### TurnOnMicrowave: button too close for a level hand, back the base up first
Scene: START was just below digit 9, at (0.337, -0.206, 1.185). From the starting base, dry runs to 5 and 15 cm in front of it with a level hand were not reachable. Use this way when dry runs fail like that; otherwise press without driving.
Key: Back the base 0.20 m and pitch the hand 10 degrees near the panel, then press and retreat as in the other card.
1. Back the base away from the microwave.
   before: Base at (0, 0) heading 0. -0.20: metres backward, chosen because dry runs with targets shifted 0.20 m farther away were reachable.
   code:
       d = robot.drive(forward=-0.20)
   after: Base at (-0.208, 0.000), heading 0.
2. Bring the closed gripper 10 cm in front of the button, then align closer with the hand pitched 10 degrees.
   before: start_est: the button, extrapolated 1.15 key spacings below 9 from digits 3, 6 and 9 triangulated in two views. x 0.28: about 6 cm in front of it; y, z: the button's.
   code:
       m = robot.goto((float(start_est[0] - 0.10), float(start_est[1]), float(start_est[2])), pitch=0, yaw=0, roll=0, grip='close')
       m1 = robot.goto((0.28, -0.206, 1.185), pitch=10, yaw=0, roll=0)
   after: First move ended about 2 cm too low; the second within 7 mm of target.
   why: At pitch 0 the wrist joint hit its limit and the hand stopped 23 mm off target.
3. Press slowly straight in, then pull straight back.
   before: x 0.355: about 2 cm beyond the button; x 0.15: about 19 cm in front of it; y, z unchanged.
   code:
       m2 = robot.goto((0.355, -0.206, 1.185), pitch=10, yaw=0, roll=0, speed=0.08)
       m3 = robot.goto((0.15, -0.206, 1.185), pitch=10, yaw=0, roll=0)
   after: Press stopped 35 mm short with the base pushed, no success yet; success came 15 steps into the retreat.

### TurnOnSinkFaucet: push the lever sideways with closed fingers from the gap beside the faucet body
Scene: Three kitchens, robot facing +x: a short upright lever on the -y side of the faucet column or spout. They differed in the way into the gap: A) lever to column about 3.5 cm, entered from the front; B) lever to pipe about 6 cm, entered from above; C) spout close beside the lever, which had first been tilted about 50° toward the robot, entered from the front.
Key: Put the closed fingers between faucet body and lever, then move 6-8 cm in -y, away from the body, and about 1 cm down. No grip is needed. All three episodes ended during this push; the final lever position was not seen. In C, tilting the lever toward the robot had not ended it, and two gripped outward pulls slipped off after moving the tip only about 1 cm.
1. A: line up the closed hand in front of the gap.
   before: Base about 0.70 m short of the lever in x, level with it in y, heading 0. Lever at (0.755, -0.305), z 1.025-1.10. P: gap point at the lever's x, 2 cm from it toward the column, mid-lever height. d: pointing direction for yaw 30, pitch 20 down. q: 13 cm back from P. The hand goes first to q plus 10 cm back, 6 cm right, 6 cm up, then to q.
   code:
       P=np.array([0.76,-0.284,1.065]);best=None
       y=30;A=dict(pitch=20,yaw=y,roll=90)
       q=P-0.13*d
       print(robot.goto(tuple(q+[-0.1,-0.06,0.06]),grip='close',**A))
       print(robot.goto(tuple(q),**A))
   after: Hand 13 cm back from P on the approach line.
   why: Roll 90 turns the hand's width vertical, to keep it clear of the spout. Roll -90 was partly out of reach or near a joint limit in dry runs at yaw 15.
2. A: slide slowly into the gap, then push sideways.
   before: Hand at q, same angles A. by: 6 cm in -y, 1 cm down.
   code:
       m=robot.goto(tuple(P),speed=0.15,**A);print(m)
               print(robot.goto(by=(0,-0.06,-0.01),speed=0.15,**A))
   after: Success during the push.
3. B: lower the closed fingertip into the gap from above, over the lever.
   before: Lever tip (0.67, -0.051, 1.029), pipe y 0.01. Hand first staged closed 17 cm out in -y and 14 cm above the tip, yaw 90 (pointing +y). Waypoints at the lever's x: 2.4 cm outside the lever and 9 cm above its tip; 2.3 cm inside and 4.6 cm above; 2.5 cm inside at tip height.
   code:
       A=dict(pitch=42,yaw=90,roll=0)
       for q,s in [((0.672,-0.075,1.12),.25),((0.672,-0.028,1.075),.2),((0.672,-0.026,1.025),.12)]:
           m=robot.goto(q,speed=s,**A);print(m);ok=ok and m.ok
   after: Fingertip between lever and pipe, no block.
   why: At pitch 60 the descent was blocked 5.4 cm too high, presumably by the wrist-camera side of the hand on the pipe; pitch 42 went through.
4. B: pull the lever away from the pipe.
   before: Fingertip in the gap, same angles A. by: 8 cm in -y, 1.2 cm down.
   code:
               print(robot.goto(by=(0,-0.08,-0.012),speed=.12,**A))
   after: Success during this move.
5. C: enter from the front to the body side of the tilted lever, check y, then sweep outward.
   before: Lever tip at (0.779, -0.144, 1.042). Fingers closed, hand in front at (0.677, -0.183, 1.112). C: about the angles the hand already had. P: 2-3 cm beyond the tip in x, 3 cm to its +y side, 1-2 cm below it. Q: 7.5 cm from P in -y, 1 cm lower.
   code:
       C=dict(pitch=22,yaw=25,roll=-78)
       P=(0.803,-0.110,1.028);Q=(0.803,-0.185,1.018)
       m=robot.goto(P,**C);print(m)
       if m.at[1]>-0.125: print(robot.goto(Q,**C))
   after: P was missed by 17 mm (joint 7 at its limit), but the hand was on the +y side of the tip; success during the sweep.
   why: An entry at yaw 20, roll -90 was blocked, so the angles already reached were kept.

### TurnOnSinkFaucet: grip the lever, arc it toward the robot, then pull it sideways
Scene: Two kitchens: a small upright lever 5-7 cm high, 0.70-0.75 m ahead of the start pose, with free space on its right (-y). In D it was almost straight ahead and one grip was enough; in E it was a thin rod 0.22 m to the right, which slipped out and had to be gripped again.
Key: Grip the lever from the right, turn it toward the robot (-x) about a y-axis at its foot, then pull 5-6 cm to the right (-y) with the gripper still closed. Both episodes ended during that sideways pull; the arcs alone had not ended them. In D it is not known whether the pull moved the lever or only let it go. In E a sideways pull straight after a regrip, without a fresh arc, let the lever slip out.
1. Drive forward and right until the lever is within reach.
   before: Base at (0, 0), heading 0. Numbers are metres forward and left (negative = right). The second drive was needed only in E, where the point beside the lever was still out of reach.
   code:
       d = robot.drive(forward=0.10, left=-0.30, turn=0)
       d = robot.drive(forward=0.0, left=-0.20, turn=0)
   after: The drives were blocked early, at (0.026, -0.133) in D and (0.033, -0.209) in E, but the lever was reachable.
2. Move in from the right with open fingers and close on the lever.
   before: stage: 6.5 cm to the right of the lever at grip height. target: the lever, 4 cm above its pivot (3-4 cm in E). Yaw 90 points the hand left (+y).
   code:
       stage = (0.690, -0.11, 1.025)
       target = (0.688, -0.045, 1.025)
       m1 = robot.goto(stage, pitch=20, yaw=90, roll=0, grip='open')
           m2 = robot.goto(target, pitch=20, yaw=90, roll=0, speed=0.1)
           g = robot.gripper('close')
   after: Lever held.
   why: In D, pushes with the closed hand down, toward and away from the robot were all blocked. In E a stage 9 cm to the side was out of reach, 6 cm was not.
3. Arc the lever toward the robot about its foot.
   before: Lever held. pivot: the lever's foot. A negative angle about y brings the top toward the robot and down. D: -75 in one arc (first line). E: -60, then -20.
   code:
               a1 = robot.arc(pivot, ang, axis='y', speed=0.08)
       a1 = robot.arc(pivot, -60, axis='y', speed=0.08)
       a2 = robot.arc(pivot, -20, axis='y', speed=0.08)
   after: Roll -73 to -77, near a joint limit; no success yet.
   why: Not reachable: -90 in D, a further -35 after the -60 in E.
4. D: draw the lever further toward the robot and down with less roll, then pull right.
   before: Hand at (0.654, -0.045, 1.003), gripping. First target: 3 cm nearer the robot and 3 cm lower, roll back from -73 to -50. Second: 5 cm further right.
   code:
       m1 = robot.goto((0.625, -0.045, 0.970), pitch=15, yaw=75, roll=-50, speed=0.1)
       m2 = robot.goto((0.625, -0.095, 0.970), pitch=15, yaw=75, roll=-50, speed=0.1)
   after: The first move stopped 23 mm short; success during the second.
   why: A similar pull keeping roll about -76 was unreachable.
5. E: regrip the tilted lever at roll 0, arc again, then pull right.
   before: Lever slipped out; hand at roll 0, 5 cm to its right. Target: the tilted lever, 3.3 cm nearer the robot than the pivot and 2.3 cm above it. by: 6 cm right, 1 cm down.
   code:
       g0 = robot.gripper('open')
       m1 = robot.goto((0.714, -0.217, 1.032), pitch=20, yaw=90, roll=0, speed=0.15)
       g1 = robot.gripper('close')
       a1 = robot.arc(pivot, -50, axis='y', speed=0.12)
       m1 = robot.goto(by=(0.0, -0.06, -0.01), speed=0.15)
   after: The arc stopped 22 mm short at roll -52 without success; success came during the pull.
   why: Pulling on toward the robot and down from the first grip, near the joint limit, was blocked and lost the lever; pressing down on it was blocked too.
