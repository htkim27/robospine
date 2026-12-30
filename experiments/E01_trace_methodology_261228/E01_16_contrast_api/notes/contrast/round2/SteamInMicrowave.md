This is a summary of earlier episodes, done with the same tools in other kitchens. The steps are those of episodes that ended in success. Where others failed in the same scene, "Decided" says what made the difference and "Evidence" what shows it. Their tasks are not yours: a part of it may show how to do one part of yours. Layouts, appliances and all positions can differ. In each card, "before" says what the numbers of the code mean, so that you can put in your own.

### CloseBlenderLid: grip the knob from above, centre over the measured rim, lower until stopped, release, move away
Scene: 5 kitchens, lid on the counter, knob up. In 3 it lay 24-28 cm beside the jar: no base drive. In 2 it lay about 0.4 m left of the blender and could not be measured well from the start pose: drive sideways first and line up by pictures.
Key: Centre the lid over the rim, not over a guessed blender centre (one-sided views were 3-5 cm off). Lower slowly until the hand stops, release, then always move the hand away: success came only 17-22 steps after release, or while the hand moved clear.
Decided: Seen in 2 kitchens: where the lid was centred over the jar. Certain in one (5.5 cm too far forward failed), most likely in the other (1.5-2 cm off was too much). Measure the rim itself before grasping, from two views: left and right cameras, or two straight-down wrist views a few cm apart. Do not use the base plus a guessed depth, a single side-camera pixel, or a pair with rays 17 mm apart. If the hand is BLOCKED 1.5-2 cm higher than a seated lid should be, do not release, nudge or press: lift with the lid held, measure the rim again, re-centre.
Evidence: Kitchen 1: success came to rest at z 1.388; the failure, 4-5.5 cm further forward, was BLOCKED at 1.407 twice, and a later press at 1.420. Kitchen 2: success released unblocked at z 1.389, within 3 mm of the rim centre; the failure released blocked at 1.404. There home() was blocked after release in both and may also have tilted the failure's lid.
1. If the lid is out of reach, drive sideways until lid and blender are both reachable.
   before: Base (0, 0), heading 0. 0.35: metres left, to between blender (y 0.13) and lid (y 0.55).
   code:
               d = robot.drive(0, 0.35, 0)
   after: Both reachable. 0.20 was enough in the other kitchen.
2. Find the knob in the wrist picture from 10-14 cm above, descend slowly, close.
   before: kx, ky: knob centre from its wrist pixel projected onto the knob-top height (0.970). 1.0: 3 cm above the top; 0.956: 1.4 cm below it.
   code:
               print(robot.goto((kx,ky,1.0),pitch=90,yaw=0,speed=.15))
               m=robot.goto((kx,ky,0.956),pitch=90,yaw=0,speed=.08);print(m)
               g=robot.gripper('close');print(g)
   after: Holding, grip 4.9-6.4 cm wide, even where the hand stopped about 1 cm short.
   why: First estimates were 1.5-3 cm off the knob seen from above.
3. Lift beside the jar to 7-12 cm above the rim, cross over, then correct the position there.
   before: rim: centre fitted to edge pixels in left and right cameras; 1.445: 8 cm above the rim. servo: helper repeating goto with the measured error added, until within 3 mm.
   code:
               T=(rim[0]-.001,rim[1])
               servo((*T,1.445),n=3)
   after: Hand within 2 mm of the rim centre.
   why: The first move stopped 5 mm low. The 2 driven kitchens instead shifted the lid by eye from pictures, 2.5-3 cm in +x (one also 4 cm in -y).
4. Lower slowly in 1 cm steps until the hand stops following.
   before: Lid over the rim centre (0.347, 0.067), rim at z 1.365. z: from 4.5 cm above the rim to about rim height.
   code:
               for z in (1.41,1.40,1.39,1.38,1.37):
                   m=robot.goto((0.347,0.067,z),speed=0.04);print(m)
                   if not m.ok or m.at[2]-z>0.006: break
   after: Hand at rest 2.3 cm above the rim; 2.1 and 4.4 cm in two others.
   why: One driven kitchen checked contact with a light 2 cm press: BLOCKED without moving, lid seated.
5. Open and rise straight up 5-12 cm.
   before: Lid on the rim. 0.05: metres up.
   code:
               print(robot.gripper('open'))
               print(robot.goto(by=(0,0,0.05),speed=.1))
   after: Usually still running; in one kitchen success came during a 12 cm rise.
6. Move the empty hand back and sideways away from the jar.
   before: d: offsets toward the robot (-x) and away from the jar (here -y); the first reachable one is used.
   code:
               for d in [(-.08,-.12,0.0),(-.05,-.1,0),(0,-.15,0),(-.08,0,0.0)]:
                   m=robot.goto(by=d,dry_run=True);print(d,m)
                   if m.ok:
                       print(robot.goto(by=d));break
   after: SUCCESS during this move. In the 2 driven kitchens it came during home() after the rise.
   why: In one kitchen home() from straight above the jar pressed on something and stopped.

### CloseFridge: sweep the door about its hinge with the hand, then push it shut with the base
Scene: 4 kitchens, side-by-side or French doors open about 90° toward the robot; one or both to close. If the robot starts on a door's inner side, back off and drive round the free edge first.
Key: Put the closed hand round the free edge on the door's outer side, sweep as far as the arm goes (44-60°), then push straight toward the fridge, best with the base. The arc alone never shut a door.
Decided: Not certain: once outside a door, sweep with a few goto points to about 60° and finish with a forward base drive (0.18-0.19 m). Do not rely on push_arc to close a door: it is slow and can stop short. Do not count a door as closed after a strained push; push it on with the base.
Evidence: One kitchen. Right door: success needed 81 steps (67 sweep, 14 drive); the failure's push_arc did not succeed in 170. Left door: success drove the hand on to x 0.577; the failure's stopped at 0.496.
1. Bring the closed hand round the free edge to the outside.
   before: Left door, hinge (0.6, 0.41), free edge x 0.21. Base 0.95 m in front of the hinge, 0.15 m inward of it, heading -5. Points: in front of the edge, 0.11 m outward of the hinge line; then 4 cm past the edge, 0.12 m outward.
   code:
           print(robot.goto((0.08,0.52,1.1),pitch=45,yaw=-45,roll=0))
           print(robot.goto((0.25,0.53,1.05),pitch=45,yaw=-60))
   after: Hand outside the door.
   why: Pitch 45 from this base reached much further than pitch 0 from others.
2. Sweep on an arc about the hinge.
   before: Q(a, r, off) = (0.6 - r*cos a, 0.41 - r*sin a, 1.05) for off = 0; r 0.33 m push radius, a closing angle (0 = open 90°). Right door: y = hinge y + r*sin a, yaw 60 - a*60/90.
   code:
           yw=lambda a:-60+a*60/90
           for a in (12,30,45,60,75):
               q=Q(a,0.33,0.0)
               try:m=robot.goto(q,pitch=45,yaw=yw(a))
               except Exception as e: print(e);break
   after: Hand at 60° on both doors; 75° was out of reach.
3. Drive forward with the arm held to shut it.
   before: Hand at the 60° point; 0.18 m: about the distance from hand to fridge front.
   code:
           print(robot.drive(forward=0.18))
   after: Base stopped 14 mm short against resistance, door flush.
   why: The base gives the reach the arm lacks.
4. Alternative sweep: push_arc, starting close to the outer face.
   before: Hinge (0.70, 0.42) at hand height 1.1; closed hand 5 cm in from the free edge, 8 cm outside the door; 88: degrees to close (negative for a right door). Then 0.35 m forward, in line with the hinge.
   code:
           r=robot.push_arc((0.70,0.42,1.1),88,axis='z',push=(0,-1,0),press=0.04)
           print(robot.drive(to=(0.0,0.42),heading=0))
   after: Arc stopped at 58° (44° and 60° in two other kitchens); after the drive the door looked shut.
   why: Arm stretched out or at a joint limit. A start too far from the door touched nothing.
5. Or, after push_arc stops short, move in front of the fridge and push with the hand.
   before: Hand backed off 8 cm. Base 0.66 m in front of the hinge, 0.21 m toward the closed side. Hand 6 cm before the hinge's x, about mid-door, then 6 cm on.
   code:
           print(robot.drive(to=(-0.05, 0.35), heading=0))
           print(robot.goto((0.55, 0.30, 1.10), pitch=0, yaw=0))
           print(robot.goto(by=(0.06, 0, 0), roll=0))
   after: Success 7 steps into the last push.

### CloseFridge: hold the arm still and push the door with the base, sideways then forward
Scene: 3 kitchens, doors open about 90° with floor space to drive back and pass in front. One closed both doors this way; two only the second door, after an arc push on the first. Choose it when arm moves hit a joint limit or overstretch.
Key: Hold the closed hand on the door's outer side in a bent-arm pose (z 1.08-1.3). Drive sideways to swing the door past halfway, then forward to shut it.
1. Put the closed hand outside the door.
   before: Base 0.44 m short of the free edge, 0.10 m outside the outer face (y≈0.26). Hand 8 cm past the edge, 17 cm outside the face; z=1.3, p=15, y=0 (yaw).
   code:
           print(robot.drive(to=(-0.12,0.36),heading=0))
           m=robot.goto((0.40,0.43,z),pitch=p,yaw=y);print(m)
   after: Hand within 1 cm. Another kitchen: z 1.15, pitch 5, yaw -40, 0.2 m outside.
   why: From further back (x -0.36), moves to z 0.92-0.95 were blocked.
2. Drive sideways, then forward.
   before: Left door, so the base goes right (mirror for a right door). -0.30: hand to 14 cm past the open door's face; then 0.18 m more sideways and 0.24 m forward, to the fridge front.
   code:
           if m.ok: print(robot.drive(0,-0.30,0))
           print(robot.drive(0,-0.12,0))
           print(robot.drive(0.12,-0.06,0))
           print(robot.drive(0.12,0,0))
   after: Last drive stopped 11 mm short, door shut. Right doors: 0.42 left then 0.26 forward, or 0.28 left then 0.26 forward.
3. For a second door, open the gripper, back out, and cross in front of it with the arm pose kept.
   before: -0.36: hand 9 cm short of the other door's free edge. -0.70: hand y 21 cm outside its outer face; s.at[1]: hand y.
   code:
           print(robot.gripper(0.7))
           print(robot.drive(-0.36,0,0))
           s=robot.state()
           print(robot.drive(0,-0.70-s.at[1],0)); print(robot.state())
   after: Then drive 0.17 forward (hand 8-9 cm past the edge), close the gripper, and repeat the push mirrored.
   why: A gripper closed on the handle would pull the door open again.

### CloseToasterOvenDoor: lift the door from under its front edge with closed fingers, push it over the hinge, drive closer when the arm strains
Scene: Four kitchens. Door hinged at the bottom, open about level towards the robot, hinge 0.18-0.26 m behind the front edge, few cm free beneath. Base 0.94 m from the hinge: way 1. About 0.7 m: way 2; there one kitchen closed it without a second drive, two were blocked and had to drive to about 0.58 m.
Key: No grasp: closed fingers at a fixed pitch of 33-50° go under the front edge, then up and forward around the hinge, ending 14-18 cm above it.
Decided: Not certain (two kitchens): do not grip handle or edge and swing it; the wrist must turn with the door, the arm runs out of reach or the grip slips. When a result says the elbow is straight, drive closer instead of repeating pushes from far back. Keep steps in reserve for that.
Evidence: Kitchen A: success at pitch 33°, the drive closing the door; failure when pitch had to go from 31° to 96°, arm blocked 64 mm short, handle lost. Kitchen B: success when a 0.12 m drive after blocked pushes let three moves close it in 31 steps; failures when edge grips slipped and far-back push arcs cost 96 and 137 steps.
1. Close the gripper, back off to about 0.7 m from the hinge, go in front of the edge, then under it.
   before: Base at x 0, too close to reach low. fx, fy, fz: middle of the door's front edge. chosen_p: pitch whose dry runs pass for all points (45; 33 and 38 from further back).
   code:
       d = robot.drive(forward=-0.25)
       ('pre',   (fx - 0.06, fy, fz - 0.02)),
       ('under', (fx + 0.00, fy, fz - 0.02)),
       m = robot.goto(xyz, pitch=chosen_p, yaw=0, roll=0)
   after: Hand 1-6 cm short of the edge; lifting still worked.
2. Way 1 (0.94 m): hook the fingers 2-3 cm past the handle at speed 0.15, lift in small arc steps, then drive with the hand held.
   before: wp(a,r,o): a = door angle; r = distance from the hinge, 3 cm less than the handle's; o = hand's offset below the door plane. kw: pitch=33,yaw=0,roll=0. 0.12: slightly more than the 10 cm left from hand to hinge.
   code:
       m=robot.goto(wp(15,.225,.045),speed=.15,**kw);print(m)
       for a,o in ((30,.035),(46,.022)):
           m=robot.goto(wp(a,.225,o),speed=.2,**kw);print(m)
       m=robot.goto(wp(63,.22,.005),speed=.2,**kw);print(m)
       print(robot.drive(0.12,0,0))
   after: Hand 18 cm above the hinge after the lift; door shut 13 steps into the drive.
   why: Hooking 2 cm less deep and lifting at the handle's radius lost the door; an arm move to 72° from far back was refused.
3. Way 2 (0.7 m): push up and forward in straight moves.
   before: Hand at the front edge. Points: 8 cm above the handle; 16 cm above the hinge and 12 cm before it; 18 cm above and 3 cm before it.
   code:
       ('up1',   (0.26, -0.01, 1.04)),
       ('up2',   (0.33, -0.01, 1.12)),
       ('shut1', (0.42, -0.01, 1.15)),
   after: Shut, or arm blocked with the door partly raised.
4. If blocked: pull the hand back about 4 cm, drive closer, push again at pitch 45.
   before: Door partly raised, base 0.68-0.70 m from the hinge (x 0.42, z 0.97). Points rise from 8 to 18 cm above the hinge.
   code:
       d = robot.drive(forward=0.12)
       ('p1', (0.26, -0.06, 1.05)),
       ('p2', (0.35, -0.06, 1.11)),
       ('p3', (0.42, -0.06, 1.15)),
   after: Shut during p3. For a nearly upright door one push 16 cm above the hinge, aimed 4 cm beyond it, was enough.
   why: From further back the elbow was too wide open to press.

### CloseToasterOvenDoor: swing the door up from its side edge, then push its face shut from the front
Scene: One kitchen. Door open nearly level, with the gap of about 5 cm beneath it reachable from the right side.
Key: Closed fingers 7 cm under the side edge swing the door to about 20° short of closed; the hand then goes round and pushes the face in.
Decided: Not certain: raise the door only part way with the elbow still bent, then push the face, keeping about 100 steps for it. No long arc from under the front edge with the base 0.3 m back, no driving with the arm stretched.
Evidence: One kitchen. Success: base at -0.156, hand freed with 178 steps left. Failure: base at -0.308, long arc cost 172 steps, elbow straight at 57°, two blocked drives, steps ran out during the face push.
1. Back off 0.15 m, put the fingers beside the door, pointing sideways, and slide them under.
   before: Front edge x 0.20, hinge x 0.43, right edge y -0.03, underside z 0.975, counter 0.92. First point 10 cm outside the edge, second 7 cm inside.
   code:
       print(robot.goto((.28,-.13,.95),pitch=15,yaw=90,roll=0))
       m=robot.goto((.275,0.045,.945)); print(m)
   after: Fingers under the flat door.
   why: Only 3 cm under, at default speed, left the door flat.
2. Swing up slowly around the hinge, in pieces of 20, 25, 20, 20°, until blocked.
   before: (.43,0,.97): point on the hinge line; a: degrees.
   code:
       m=robot.arc((.43,0,.97),a,axis='y',speed=.12); print(m)
   after: Fourth piece blocked; door stayed up.
3. Take the hand out sideways, go to the front, push the face at a slant.
   before: by: 2 cm back, 13 cm right, 2 cm down. z 1.065: 10 cm above the hinge, below the handle. Last x: 2.5 cm past the hinge.
   code:
       print(robot.goto(by=(-.02,-.13,-.02)))
       print(robot.goto((.16,-.05,1.065),pitch=5,yaw=45,roll=0))
       m=robot.goto((.27,0.0,1.065),pitch=2,yaw=28,roll=0); print(m)
       print(robot.goto((.43,.07,1.065)))
       print(robot.goto((.455,.075,1.065)))
   after: Shut.
   why: Squaring up at yaw 0 first failed: too close to the base, elbow fully bent.

### CoffeeSetupMug: pinch the rim wall with a 60° tilted hand, if nothing hangs low over the tray
Scene: Two kitchens. Upright mug just in front of the machine; tray 4-5 cm above the counter, or 2 cm under an overhanging head. With a portafilter handle or low spout, use the other card.
Key: Hold the left rim wall (opposite a right-pointing handle) at pitch 60, yaw 0. Shift the hand by the mug-to-tray offset, lower, open partly. Success came 2-3 steps into the homing move, not at release.
Decided: Grasp already tilted 60°: a straight-down hand hits the machine before the mug is over the tray. A reachable dry run does not prove clearance. After a missed grasp, raise the hand clear before driving. Not certain: lift height (6.5 instead of 7 cm) or base distance may also have caused one block. After BLOCKED keep the grip, look, back out; never go on to release.
Evidence: 2 kitchens. Pitch 60 arrived in both; pitch 90 stopped twice about 10 cm short, pitch 81 stopped 108 mm short and opened far from the tray.
1. Back the base off.
   before: Mug 0.19-0.28 m ahead. Metres back, metres left (toward the mug's line), turn.
   code:
       print(robot.drive(-0.28,0.1,0))
   after: Mug 0.5-0.6 m ahead, reachable at pitch 60.
   why: From the start the mug was unreachable in one kitchen.
2. Go down over the left wall, close, lift 5-7 cm.
   before: Rim centre (0.194, -0.023, 1.014), left edge y 0.014. x: centre + 0.5 cm; z: rim + 6 cm, then 1.4 cm below the rim.
   code:
       mv = robot.goto((0.199, 0.014, 1.074), pitch=60, yaw=0, roll=0, grip=0.5)
       mv = robot.goto((0.199, 0.014, 1.000), pitch=60, yaw=0, roll=0, speed=0.1)
           g = robot.gripper('close')
   after: Holding, closed on about 0.8 cm.
   why: Roll 0 closes the fingers across the wall.
3. Carry level over the tray, lower, open partly.
   before: x, y: tray centre (0.269, -0.114) plus the hand's offset from the mug centre. z: grasp + 7 cm, then grasp + tray height.
   code:
                   mv3 = robot.goto((0.280, -0.073, 1.070), speed=0.1)
       print(robot.goto((0.280, -0.073, 1.045), speed=0.05))
       print(robot.gripper(0.4))
   after: Finger gap about 2.8 cm, no success yet.
4. Draw off along the hand's tilt, then back and up, then home.
   before: 7 cm back along the 60° direction; 15 cm back, 8 cm up.
   code:
       print(robot.goto(by=(-0.035, 0, 0.0606), speed=0.1))
       print(robot.goto(by=(-0.15, 0, 0.08)))
       print(robot.home())
   after: Success while homing.

### CoffeeSetupMug: hold body or handle with a flat hand, slide in under the portafilter or low spout
Scene: Three kitchens. A: portafilter handle in the hand's way: body grip from the side. B: spout only 2 cm above the mug: handle grip, level hand. C: body too wide (9 cm), portafilter handle above, steam wand right: handle grip from the front, pitch 30.
Key: Flat hand (A 25, B 0, C 30 pitch), mug bottom just above the tray, slide in slowly, release, then retreat far. Success came only late in the retreat: A while homing after 12 cm; B after more than 15 cm; C after about 22 cm.
Decided: C: choose the grasp for the placement: handle from the front, hand beside the machine's centre line, not the rim at pitch 90 or 45 on it. A reachable dry run does not show the path is free. A, not certain: come from the side (base 0.25 m sideways, yaw -50, pitch 25), not at yaw 0 under the portafilter. If a slide is blocked, do not lower or release: back off holding the mug and change the angle.
Evidence: C, 1 kitchen: handle grip reached x 0.518; rim grip stopped at 0.32-0.343 (pitch 90) and 0.435-0.457 (pitch 45). A, 1 kitchen: yaw -40, pitch 40 blocked 61 mm short, then yaw -50, pitch 25 got within 1 cm; the failure (yaw 0, pitch 35) stopped 100 mm short and opened 76 mm short.
1. Back the base off; A also aside and turned.
   before: A: target 0.6 m from the mug in x, 0.25 m to its side. B: mug 0.28 m ahead, straight back. C: 0.47 m back in all, handle then 0.75 m ahead.
   code:
       print(robot.drive(to=(-0.25, 0.15), heading=-20))
       print(robot.drive(forward=-0.28,left=0,turn=0))
   after: Mug reachable with a flat hand.
   why: From nearer, the needed poses were mostly unreachable.
2. A: grip the body along the yaw, lift 7.5 cm.
   before: mug_c: mug centre; yaw y -40, pitch p 40; start 11 cm back; z 1 cm above mid-height.
   code:
                   m2 = robot.goto((*mug_c, 0.980), pitch=p, yaw=y, roll=0, speed=0.12)
               g = robot.gripper('close')
   after: Fingers about 6.7 cm apart.
3. A: with the mug held, turn flatter and more sideways, slide in, lower.
   before: First point 11 cm before the spout along the new yaw; second: spout x, y, tray height + 7 cm.
   code:
               m1 = robot.goto((0.34, -0.05, 1.05), pitch=25, yaw=-50, roll=0, speed=0.12)
                   m2 = robot.goto((0.440, -0.105, 1.048), pitch=25, yaw=-50, roll=0, speed=0.10)
                       m3 = robot.goto(by=(0, 0, -0.015), speed=0.05)
   after: Mug under the spout.
   why: The hand seemed to hit the portafilter handle.
4. B, C: approach the handle along the hand's direction, close, lift 8.5-10 cm.
   before: B: H: handle's outer bar from two views; u: unit vector handle to mug, y 35°. C: h: same bar; d: direction at pitch 30, yaw 0; fingers 1.9 cm apart, aim 4 mm past h.
   code:
               print(robot.goto(tuple(H-u*0.11+[0,0,0.02]),pitch=0,yaw=y,roll=0,grip=0.6))
               m=robot.goto(tuple(H+u*0.006),pitch=0,yaw=y,roll=0,speed=0.12);print(m)
       mv=robot.goto(h+[0,-.003,0]+0.004*d,speed=0.08);print(mv)
   after: Holding. C's push stopped 16 mm short but held.
   why: B: yaw 52 from farther right was blocked.
5. B, C: line up before the machine, then slide in.
   before: Hand target = mug target minus mug-to-hand offset. B: turn to yaw 18 (y2) in front; g2: under the spout, grasp + 7 cm. C: base moves do the forward and sideways part, then arm steps; x 0.52 is just short of the wand.
   code:
                   r=robot.goto(g2,pitch=0,yaw=y2,roll=0,speed=0.08);print(r)
       for x in (0.487,0.52):
           mv=robot.goto((x,0.066,1.046),speed=0.08);print(mv)
           if not mv.ok: break
   after: Mug over the tray.
   why: B: the tray was reachable at yaw 15-25, not 0-10. C: about 4 cm short of the spout was enough.
6. Lower about 1 cm, open (B, C partly), retreat along the hand until success.
   before: B: t: yaw 18° in radians; 16 cm back, then 8 cm back and 3 cm up. C: 9 cm along -d, 13 cm back, then 8 cm back and 5 cm up. A: 12 cm back, 4 cm up, home.
   code:
       print(robot.gripper(0.45))
               print(robot.goto(by=(-0.16*math.cos(t),-0.16*math.sin(t),0.0),speed=0.15))
               print(robot.goto(by=(-0.08,0,0.03)))
   after: Success during the last move.

### NavigateKitchen: back off, line up with the target, face it squarely, drive in
Scene: Four kitchens, start (0, 0) heading 0 facing a counter. Target: coffee machine 2.1 m left on the same counter; dishwasher behind; sink in the counter behind; sink in an island 2.6 m behind.
Key: Back off 0.3-0.5 m, get level with the target's measured centre, face its front, close in. Success always came during the closing drive, not on being level.
1. Same counter: drive along it, then turn in.
   before: drive(forward m, left m, left turn°). y: measured machine centre; x 0.0: 0.47 m short of its centre.
   code:
       print(robot.drive(-0.3, 0, 90))
       print(robot.drive(to=(-0.3, y), heading=90))
       print(robot.drive(to=(0.0, y), heading=0))
   after: Success in the last drive.
2. Target behind: back off and turn round.
   before: At the start.
   code:
       print(robot.drive(-0.5, 0, 90))
       print(robot.drive(0, 0, 90))
   after: Heading 180; the island sink could be measured.
3. Dishwasher slightly right: short diagonal drives.
   before: Heading 180; negative left is right.
   code:
       print(robot.drive(forward=0.6, left=-0.1))
       print(robot.drive(forward=0.25, left=-0.15))
   after: Success in the second drive.
4. Sink in the counter behind: sidestep, then drive up square.
   before: yc: sink's middle; x -0.95: 0.2 m before the counter edge.
   code:
       print(robot.drive(to=(-0.95,yc),heading=180)); robot.look('all',tile=True)
   after: Success in this drive.
   why: Facing it 0.64 m from the edge was not enough.
5. Island sink: go round through the aisle, face it, drive in.
   before: Sink centre (-2.645, -0.208); aisle line y 0.85, 1.06 m from it.
   code:
       d1 = robot.drive(to=(-0.505, 0.85), heading=-180)
           d2 = robot.drive(to=(-2.65, 0.85), heading=-90)
       print(robot.drive(0.45, 0, 0))
   after: Success in the last drive.

### OpenCabinet: two doors, swing each by its handle with the arm, then further by a base turn
Scene: Three kitchens. Closed upper cabinet ahead, two doors hinged at the outer edges, vertical bar handles 8-12 cm apart at the centre. Floor in front free enough for the base to swing round each hinge; if the arm's pull must be finished without that, push from inside (next card).
Key: Per door: two arm arcs about the measured hinge (60-65° in all), then 28-30° by driving the base about the same hinge. Finish one door, retreat, then the other. Success came during the base turn on the second door in all three.
Decided: Seen in one kitchen each, the last two not certain. (1) Keep the first door open while leaving it: arm to about 65°, base turn about 30°, hand 8 cm sideways off the door, base back 0.27 m, then home. Not 80° by arm alone and homing beside the door. (2) Same with 65-70° by arm: add the base turn, back off about 25 cm before homing; do not sweep the hand to the other handle from a parked base. After any BLOCKED, re-measure the first handle. (3) Turn 60° by arm and 30° by base, not 85° by base alone. Without success, check both door angles before letting go.
Evidence: (1) Success: door still open after homing. Failure: side move refused, home blocked, door later about 15° open, 85° base turn did not re-open it. (2) Failure: 70° by arm only, blocked on the way to the right handle; left handle later measured at its closed position. (3) Failure: 85° drive stopped at 42°; an arc to yaw 87 gave no success, and the retreat was BLOCKED.
1. Park in front of the left handle and grip it.
   before: Handle measured at (0.406, -0.006). Base about 0.69 m back at its y; hand 12 cm in front, then 1 cm past the handle. grip 0.6: part open, as the other handle is close.
   code:
       print(robot.drive(to=(-0.28, -0.01), heading=0))
       print(robot.goto((0.29, -0.005, 1.55), pitch=0, yaw=0, grip=0.6))
       print(robot.goto((0.415, -0.005, 1.55), pitch=0, yaw=0))
       g = robot.gripper('close')
   after: Holding about 2 cm.
   why: From 9 cm further back the arm was almost straight and the move was refused.
2. Swing with two arm arcs.
   before: H_L: door's measured outer edge at grip height. Negative opens a left door, positive a right one. a: -30 to -35, the largest reachable in a dry run.
   code:
       H_L = (0.455, 0.450, 1.55)
       print('arc -30:', robot.arc(H_L, -30))
       print('arc', a, robot.arc(H_L, a))
   after: Yaw -60 to -64, still holding.
   why: Larger second arcs were out of reach.
3. Turn the base about the hinge.
   before: Handle held. H_L[:2]: hinge x, y; -28 to -30 worked.
   code:
       print('drive turn:', robot.drive(turn=-28, about=H_L[:2]))
   after: Door about 85° open where measured. The handle slipped out on the way; this did no harm.
   why: The arm could not reach much further.
4. Release, back the base away, home, park at the right handle.
   before: First target: 25 cm back; second: clear of the cabinet at the right handle's y; third: same standoff as before. In one kitchen the hand first moved 8 cm sideways off the door; in another that was refused, so only the base moved.
   code:
       print(robot.drive(to=(-0.65, 0.35)))
       print(robot.home())
       print(robot.drive(to=(-0.55, -0.10), heading=0))
       print(robot.drive(to=(-0.28, -0.10), heading=0))
   after: Left door still open.
5. Do the right door the same way with positive angles.
   before: Right handle held. H_R: right door's measured outer edge; a: 30-40.
   code:
       print('arc 30:', robot.arc(H_R, 30))
       print('arc', a, robot.arc(H_R, a))
       print(robot.drive(turn=28, about=H_R[:2]))
   after: Success during the drive.

### OpenCabinet: two doors, pull each by its handle, then push both outward from inside
Scene: One kitchen. Same kind of cabinet; the arm got each door to 50° (two 25° arcs).
Key: Closed hand through the middle gap at handle height, pushing each door outward. Success came during the push on the second door.
Decided: Not certain: most likely the left door stayed short of the needed angle in failures. After pulling each door 50-70°, push both from inside. Do not rely on a base turn or call a door done after a blocked turn. If a wide push on one door does not end it, push the other.
Evidence: Success pushed left to hand y 0.509, then right to between y -0.234 and -0.38. One failure pushed right to y -0.495 but never left; another had the right at yaw 90 but lost the left handle 19° short.
1. After both pulls, put the closed hand between the doors.
   before: Hand backed 7 cm along its direction after each pull; base x about -0.43. y 0.08: midway between the closed handles; x 0.14: inside the door edges, 30 cm before the door plane.
   code:
       print(robot.goto((-0.10,0.08,1.56),pitch=0,yaw=0,roll=0,grip='close'))
       print(robot.goto((0.14,0.08,1.56),pitch=0,yaw=20,roll=0))
   after: Hand between the doors.
2. Push the left door outward.
   before: Targets go towards the left hinge's y (0.575), yaw 35 towards that door.
   code:
       for p,y in (((0.14,0.28,1.56),35),((0.10,0.44,1.56),35),((0.08,0.53,1.56),35)):
           m=robot.goto(p,pitch=0,yaw=y,roll=0,speed=0.15);print(m)
           if m.blocked: break
   after: Stopped 27 mm short, door nearly 90° open, no success yet.
3. Return through the gap and push the right door.
   before: First two targets cross the gap; the rest go to just past the right hinge's y (-0.42).
   code:
       for p,y,s in (((0.13,0.30,1.56),10,.25),((0.14,-0.10,1.56),-30,.25),((0.12,-0.24,1.56),-35,.2),((0.09,-0.38,1.56),-35,.15),((0.08,-0.44,1.56),-35,.15)):
           m=robot.goto(p,pitch=0,yaw=y,roll=0,speed=s);print(m)
           if m.blocked: break
   after: Success on the way to y -0.38.

### OpenCabinet: single door, pull by the handle, then sweep it wider from behind
Scene: One kitchen. Upper door hinged on its right; another cabinet on the hinge side.
Key: The pull stalled at about 60° without success. Success came while the closed gripper, well behind the free edge, swept round the hinge in 8° steps, between 68° and 76° (hand angle).
1. Grip from 0.35 m further back, pull by arcs of 30, 20, 15°.
   before: H: measured right door edge, x slightly deeper, z at grasp height.
   code:
       H=(0.385,-0.46,1.54)
           m=robot.arc(H,30);print(m)
   after: Yaw 60, stalled.
2. Release, home, take the closed gripper round the free edge and deep behind the door.
   before: 5 cm back, 3 cm left, 8 cm down freed the hand. Door fell back to 41°. After rounding the edge from the left, it was at (0.007, -0.033): x 0.15 is 14 cm deeper, y -0.07 is 4 cm right of it.
   code:
       print(robot.goto((0.05,0.05,1.5),pitch=0,yaw=-90))
       print(robot.goto((0.15,-0.01,1.5),yaw=-95))
       m=robot.goto((0.15,-0.07,1.5),speed=0.1);print(m)
   after: Hand behind the door.
   why: Near the free edge push_arc met nothing.
3. Repeat 8° moves round the hinge.
   before: r0, a0: hand's measured distance and angle about the hinge (0.47 m, 44°); a starts at a0.
   code:
       a+=8
       r=max(0.40,r0-0.002*(a-a0)); t=math.radians(a)
       q=(0.385-r*math.sin(t),-0.46+r*math.cos(t),1.5)
       try: m=robot.goto(q,pitch=0,yaw=-95-0.3*(a-a0))
   after: Success on the way to 76°.
   why: A straight 22 cm push was blocked; short moves on the circle were not.

### OpenDrawer: grip the horizontal bar handle, then back the base straight away
Scene: Four kitchens: drawer under a counter, bar handle at z 0.74-0.76, base heading 0, drawer opens towards -x. They differed in the hand pitch that reached the bar: 8 in one, 34-45 in three.
Key: Base in line with the handle's y, 0.70-0.74 m back; roll 90, last move at speed 0.1-0.15; close, then drive straight back in stages, gripper closed until the episode ends.
Decided: One kitchen: a nearly level pitch (8) with the base 0.74 m back. If the hand stops short, do not steepen or drive closer: back off, level at handle height, go straight in. Dry runs calling steep poses under a counter reachable are not to be trusted.
Another kitchen, not certain: grasp depth. Come in at pitch 40-42, base 0.71 m back, to within 2.5 cm of the handle. If the hand stops 4 cm or more short and the width reads well above the bar's, reopen and approach shallower, not at 75-90, even if it says holding.
Evidence: Level: success at x 0.287 (handle 0.29), grip 2.1 cm; failure from closer bases, pitch 55-85 stopped at x 0.19-0.243, grips empty.
Depth: success 24 mm short, grip 2.3 cm; failure 43 mm short, pitch 57, grip 3.7 cm, slipped out in a 35 cm pull.
1. Way A, level pose reachable: back the hand off, level it, go straight in.
   before: Base 0.74 m back; open hand blocked at pitch 37. Handle (0.29, 0.587, 0.742). Entries (target, pitch): 16 cm before it; same x at handle height; 7.5 cm before; at it.
   code:
       for q,pit in (((0.13,0.575,0.79),37),((0.13,0.587,0.745),8),((0.215,0.587,0.743),8),((0.292,0.587,0.743),8)):
           try: m=robot.goto(q,pitch=pit,yaw=0,roll=90,speed=0.15)
   after: Hand at the bar.
   why: Descending at pitch 30 and 37 was blocked by contact.
2. Way B, level poses ruled out by dry runs or joint limits: come in tilted 35-45 down.
   before: Handle (0.333, 0.694, 0.742). Points: 6 cm short and 5 cm above; the handle.
   code:
       print(robot.goto((0.275,0.692,0.795),pitch=42,yaw=0,roll=90))
       m=robot.goto((0.335,0.692,0.742),pitch=42,yaw=0,roll=90,speed=0.1);print(m)
   after: 24 mm short, close enough.
   why: Two other kitchens started 10-12 cm in front at handle height, pitch 35 or 45. Home the arm first if a wrist limit stops it.
3. Close, check the hold, and drive back in stages.
   before: Open fingers at the bar. d: metres back per pull.
   code:
       g=robot.gripper('close');print(g)
       for d in(0.15,0.15,0.1):
           r=robot.drive(-d,0,0);print(r)
           if r.blocked: break
   after: Holding, 2.1-4.2 cm wide; success during a drive in three kitchens.
   why: A first pull of 15-20 cm was not enough in two kitchens. If it closes empty, reopen before retrying.
4. If the base stops first, keep the grip and pull with the arm.
   before: One kitchen: base stopped after 25 of 35 cm. by: 10 cm straight back.
   code:
       m = robot.goto(by=(-0.10, 0, 0))
   after: Success during this move.

### OpenDrawer: hook closed fingers behind the bar from above, then back away
Scene: One kitchen: bar at z 0.76, counter edge above it at about the same x, only a few cm between bar and drawer face. Used after three open-finger approaches at roll 90 failed.
Key: Closed fingers, pitch 57-58, roll 0, go behind the bar from above; the base drives back with the arm still.
Decided: Get the fingertips behind the bar before pulling: home the arm, start 16 cm in front of and 21 cm above the bar, slide to about 2.5 cm past its centre. Do not push from a hand already low in front of the bar, or drive back after a blocked move that ended short; reachable dry runs do not show a free way.
Evidence: Bar centre x 0.222: success reached x 0.241-0.245 unblocked; failure from x 0.202, z 0.733 was blocked at x 0.206 and 0.211, and a 35 cm drive did not end the episode.
1. With base about 0.64 m from the hook point, slide down along the finger direction behind the bar.
   before: Arm homed, gripper closed, base square to the handle. .663: bar's middle in y; x .248: between bar centre and drawer face (0.262). pt(k): k metres back along the 58° line.
   code:
       P=58
       def pt(k,x=.250,z=.757): return (x-k*math.cos(math.radians(P)),.663,z+k*math.sin(math.radians(P)))
       print(robot.goto((0.06,.663,.97),pitch=P,yaw=0,roll=0))
       a=robot.goto(pt(.10,x=.248,z=.758),pitch=P,yaw=0,roll=0);print(a)
       b=robot.goto(pt(0,x=.248,z=.758),pitch=P,yaw=0,roll=0,speed=0.1);print(b)
   after: Fingertips behind the bar, not blocked.
2. Push 4 mm in and 12 mm down, then drive straight back twice.
   before: Fingers hooked, heading 0. Drives in metres.
   code:
       print(robot.goto(by=(0.004,0,-0.012),speed=0.1))
       print(robot.drive(forward=-0.15,left=0,turn=0))
       print(robot.drive(forward=-0.3,left=0,turn=0))
   after: Drawer 15 cm out after the first drive; success during the second.

### OpenStandMixerHead: go in from the front under the free end, push up in one 80° arc
Scene: Three kitchens: mixer side-on, nose to the left (+y), hinge right (-y), hinge line along x, room to enter under the nose from the robot's side. Two used a pitched hand with the base 12 cm back, one a level hand without a base move.
Key: Closed fingers under the free end, 19-24 cm from the hinge, push up about the hinge; no button. 80° succeeded during the push (two kitchens); 60° needed a further push (one).
Decided: Not certain, one kitchen each:
- Have the fingers at least 1 cm past the front underside of the tip before pushing; positive angle here (a dry-run arc must end higher). Do not push from a short reach or back up 28-39 cm.
- Ask for about 80°, not 60°; if the arc ends without success, push higher from there, do not withdraw.
- Keep steps for a push past the hinge; do not fall back to a level hand 10 cm from the hinge, which stalled.
Evidence: - Success from x 0.291 (tip 0.278); from x 0.258-0.281 it slid off at 32-53°.
- Success during an 80° push; failure did 61 of 60°, then moved away.
- Success with 102 steps left after the arc; failure slid off at 45 of 75° and had 23 left after its last arc.
1. Pitched way, if dry runs cannot get a level hand under: back off 12 cm, lower in front, slide under slowly.
   before: Front lower edge (0.271, 0.14, 1.155). Points: 4.5 cm in front at its height; at its x, 2.7 cm below.
   code:
       print(robot.drive(-0.12,0,0))
       print(robot.goto((0.225,0.14,1.15),pitch=35))
       m=robot.goto((0.272,0.14,1.128),pitch=30,speed=0.12);print(m)
   after: Hand 2 cm below the edge.
   why: Come down from 12 cm in front and 11 cm above.
2. Level way: slide in at pitch 0.
   before: Gripper closed. Hinge (0.456, 0.003, 1.113). under: 22 cm from it to the nose side, 1 cm below; pre: 12 cm nearer the robot.
   code:
       pre = (0.32, 0.22, 1.10)
       under = (0.44, 0.22, 1.10)
           print('move pre:', robot.goto(pre, pitch=0, yaw=0))
           print('move under:', robot.goto(under, pitch=0, yaw=0))
   after: 14 mm short; the arc still worked.
   why: 8 cm higher touched nothing.
3. Push up in an arc.
   before: Center: hinge, at the fingers' x, 19 cm to their right, z near the head's lower edge. 80: degrees.
   code:
       print(robot.push_arc((0.27,-0.05,1.16),80,axis='x'))
   after: Success during the push.
4. If the arc ends without success, push on past the hinge.
   before: Hand at the end of a 60° arc. by: 10 cm along -y.
   code:
       print(robot.goto(by=(0.0, -0.10, 0.0)))
   after: Success during this move.

### OpenStandMixerHead: go in from beyond the nose, push up 60-65°, then back the hand off
Scene: Two kitchens: mixer side-on as above, free space left of the nose. In one the hand slid under the nose at yaw -90; in the other that was blocked and it pushed from beside the nose.
Key: Closed hand pushes up 60-65° about the hinge, no button; success came only 4 steps into backing the hand off.
Decided: Not certain, one kitchen: bring the hand down 8 cm beyond the nose tip and 5 cm below it, and run push_arc even if a goto under the nose is blocked. Do not poke from the robot's side between bowl and head, or lift by the front knob.
Evidence: Success from (0.323, 0.229, 1.149), tip (0.34, 0.147, 1.20): 60 of 60°. Failure: forward entries blocked; a 25° arc at the knob left the head closed.
1. If the nose can be reached under: slide in from beyond it.
   before: Nose (0.37, 0.04, 1.15). Points: 10 cm outside, 4 cm below; 2 cm past it.
   code:
       m1 = robot.goto((0.37, 0.14, 1.11), pitch=0, yaw=-90, roll=0, grip='close')
       m2 = robot.goto((0.37, 0.02, 1.11), pitch=0, yaw=-90, roll=0)
   after: Each 2 cm short; still worked.
   why: Do not make the slide depend on m1.ok.
2. Otherwise move the base 25 cm back and 15 cm left, then lower the closed hand beside the nose.
   before: Tip y 0.147, z 1.20. Target: 7 cm beyond, 6 cm below.
   code:
       d = robot.drive(-0.25, 0.15, 0)
       m1 = robot.goto((0.340, 0.220, 1.140), pitch=30, yaw=0)
   after: 24 mm short, low enough.
   why: From the original base it stopped 47-79 mm away.
3. Push up, then back off.
   before: Center: hinge, 24 cm from the nose to -y, 9 cm below. 65: degrees. by: 10 cm to +y, 5 cm up.
   code:
       p = robot.push_arc((0.37, -0.20, 1.06), 65, axis='x')
       print(robot.goto(by=(0, 0.10, 0.05)))
   after: Head tilted back; success during the withdrawal.
   why: One kitchen first nudged 6 cm towards the hinge; its effect is unclear.

### PickPlaceCounterToCabinet: small or flat object, gripped from above, into an open cabinet or shelf
Scene: Four kitchens (ladle, dish brush, banana, sponge): object on the counter below an open shelf about 0.5 m higher, all in reach without moving the base. They differed in the reachable hand pitch and the free entry height.
Key: Grip from above, raise in front of the cabinet, tilt the hand to pitch 0-45, enter 10-14 cm above the shelf, lower, release, then back well out. Success came only during the retreat.
Decided: Brush: entry height; level hand blocked about 8 cm above the shelf, free at 14 cm. Sponge, cause not certain: a second grasp held after the first slipped; centre, yaw and depth had all changed.
Evidence: Brush (1 kitchen): blocked at z 1.56, same entry at z 1.62 went through. Sponge (1 kitchen): yaw 11, z 0.935 slipped in the lift; re-centred from the wrist picture, yaw 34, z 0.929 held.
1. Hover 10-12 cm above, measure again, go down to counter height, close, lift 12-15 cm.
   before: Hand empty. bx, by, bz: measured centre; on_z: counter height; yaw -39: re-measured grip yaw.
   code:
       m1 = robot.goto((bx, by, bz + 0.12), pitch=90, yaw=brush.grip_yaw, grip='open')
       brush2 = robot.measure(brush)
       m_down = robot.goto((bx, by, brush2.on_z), pitch=90, yaw=-39)
       g = robot.gripper('close')
       m_up = robot.goto(by=(0, 0, 0.12))
   after: Holding. The banana was held with 'light'.
   why: The first measurement, from one camera, was 2.5 cm off.
2. Move in front of the opening, then up, tilting the hand. Choose the pitch by dry runs of the poses inside.
   before: Ladle held. x 0.25: 13-16 cm before the shelf edge; z 1.55: 12 cm above the shelf; last number: pitch.
   code:
       ("back", (0.25, -0.20, 1.15), 90),
       ("up", (0.25, -0.20, 1.55), 45),
   after: Hand tilted before the opening.
   why: Reach inside decides: ladle 45 (70 and 90 out of reach); banana 35 (45 and 60 out of reach); sponge and brush 0, the brush with roll 90.
3. Go straight in; if blocked, raise the hand and enter again.
   before: Brush held, blocked at z 1.56. x 0.44: about where the hand was; x 0.62: release point; z 1.62: 14 cm above the shelf.
   code:
       m1 = robot.goto((0.44, -0.20, 1.62), pitch=0, yaw=0, roll=90)
       m2 = robot.goto((0.62, -0.20, 1.62), pitch=0, yaw=0, roll=90)
   after: Inside, not blocked.
   why: 10 cm above the shelf was enough for ladle and sponge, 12 cm for the banana.
4. Lower to 3-10 cm above the shelf, open, back out.
   before: Sponge inside. inside_lo: 5.5 cm above the shelf; approach: 27 cm back, 10 cm above the shelf.
   code:
       print("3. Inside lo:", robot.goto(inside_lo, pitch=chosen_pitch, yaw=0, roll=0))
       print("4. Open:", robot.gripper('open'))
       print("5. Back out:", robot.goto(approach, pitch=chosen_pitch, yaw=0, roll=0))
   after: Success 22-26 steps after opening (ladle, brush, sponge).
   why: For the banana 10 cm back was not enough; success came in a second retreat (15 cm back, 4 cm up).

### PickPlaceCounterToCabinet: tall upright bottle into a low cabinet opening
Scene: One kitchen: upright spray bottle, 25.5 cm tall, below an open cabinet with an opening only about 27 cm high (shelf z 1.407).
Key: Grasp the body at pitch 30, keep the bottle upright and slide it in slowly at hand height = shelf top + grasp height above the bottle base (8 cm) + under 1 cm. Success came while backing out.
Decided: Hand height at entry: z 1.494 went in; 1.484 and 1.566 were blocked.
Evidence: One kitchen: after the block at 1.484, measuring put the shelf top at 1.407, not 1.40; at the corrected height there was no contact.
1. Back the base to 63 cm from the bottle, in line with it. Move the open hand around the body, close, lift 5 cm.
   before: First pose: 12 cm before the bottle, 14 cm above the counter. Second: 1 cm past its centre, 8 cm above the counter; p = 30.
   code:
       print(robot.goto((0.26,-0.2,1.065),pitch=30,yaw=0,roll=0,grip='open'))
       m=robot.goto((.388,-.197,1.005),pitch=p,yaw=0,roll=0,speed=.12);print(m);break
       g=robot.gripper('close');print(g)
       print(robot.goto(by=(0,0,.05)))
   after: Holding.
   why: Low poses were out of reach from the start position, and pitches 0-20 at grasp height.
2. Pull the bottle back, raise it before the cabinet, drive forward.
   before: Bottle held. Poses: 19 cm back; then 22 cm before the shelf edge, 16 cm above the shelf. 0.22: metres.
   code:
       for q in [(.2,-.18,1.10),(.18,-.15,1.57)]:
       m=robot.goto(q,pitch=30,yaw=0,roll=0);print(m)
       print(robot.drive(forward=0.22))
   after: Drive blocked 6 cm early (hand too high); insertion still worked.
   why: Poses inside were out of reach before the drive.
3. Set the exact height before the opening, then slide in by short slow moves.
   before: servo (own helper) repeats a slow goto, adding the remaining error, until within 3 mm and 0.8 deg. 32.5: pitch 30 corrected for a lean. x: 4 cm before the edge to 12.5 cm behind it.
   code:
       ok=servo(.33,1.4935,32.5);print(ok)
       for x in(.365,.40,.44,.49,.53):
       m=robot.goto((x,-.13,1.494),pitch=32.5,yaw=0,roll=0,speed=.07);print(m)
       if not m.ok or m.blocked: break
   after: Bottle inside.
   why: Only about 1 cm or less was free above and below.
4. Lower 7 mm, open, back out along the hand axis, then to 15 cm before the edge.
   before: c, s_: cosine and sine of 32.5 deg.
   code:
       print(robot.gripper('open'))
       print(robot.goto(by=(-.03*c,0,.03*s_),speed=.08))
       print(robot.goto(by=(-.09,0,.02),speed=.12))
       print(robot.goto((.25,-.13,1.53)))
   after: Success during the last retreat.

### PickPlaceCounterToStove: food from a plate into a pan
Scene: Five kitchens (thin stick, mushroom, carrot, garlic, 7.5 cm tomato). They differed in whether driving gave depth on the food, in pan reach (garlic: plate 0.6 m from a pan at x 0.77) and, for the carrot, in the arm being blocked around the pan.
Key: Drive sideways so the food can be measured, grip across its narrow side, release low over the pan's centre. Success came not at the release or the 14-18 cm lift, but 11-12 steps into the home move, or while the base backed away if the arm was blocked (carrot).
1. Drive sideways towards the food, measure, hover open 10-12 cm above it. If its centre is doubtful, correct it from the wrist picture.
   before: -0.35: metres, negative is right; stick +0.45, garlic +0.6. mx, my: measured centre.
   code:
       d = robot.drive(0, -0.35, 0)
       m1 = robot.goto((mx, my, mush.top + 0.12), pitch=90, yaw=mush.grip_yaw, grip=0.8)
       ms = robot.find('wrist', 'mushroom')
       m = ms[0]
       spot = robot.to_world('wrist', m.centroid, z=mush.center[2])
   after: Mushroom spot moved 1.3 cm.
   why: From the start pose the food had no depth.
2. Small food: go straight down, close lightly, lift 15-17 cm.
   before: sx, sy: corrected centre; on_z: surface under the food; yaw 36: its grip_yaw.
   code:
       m_down = robot.goto((sx, sy, mush.on_z), pitch=90, yaw=36)
       g = robot.gripper('light')
   after: Holding.
3. Wide food without depth (tomato, no driving): locate it by its pixel in two views, re-centre from the wrist picture at 14 and 7 cm, go down slowly, close.
   before: yaw 40: closes across the narrowest width; z: 7 cm above mid-height, then about mid-height.
   code:
       m=robot.goto((0.323,0.404,1.02),pitch=90,yaw=40,grip='open',speed=.1);print(m)
       m=robot.goto((0.324,0.4045,0.952),pitch=90,yaw=40,grip='open',speed=.08);print(m)
       g=robot.gripper('close');print(g)
   after: Descent stopped 2 cm high; the grip still held.
   why: The 8 cm gripper opening leaves only millimetres.
4. Pan in reach: carry about 15 cm above it to its centre, lower to about 4 cm, open.
   before: Food held. px, py: pan centre; pan.top + 0.04: 4 cm above its top.
   code:
       m5 = robot.goto((px, py, pan.top + 0.04), pitch=90, yaw=carrot.grip_yaw)
       g2 = robot.gripper('open')
   after: Food released.
   why: Where depth covered only part of the pan (stick, tomato), measure() was unreliable (8 cm off for the tomato); the centre came from its pixel in two views.
5. Pan too far for pitch 90 (garlic): drive in front of it and tilt the hand.
   before: Garlic held. 0.10: the pan's y; above_pan, drop_pan: 12 and 4 cm above its top; chosen_pitch 60: first of 60, 45, 30 that dry runs reached.
   code:
       d = robot.drive(to=(0.0, 0.10), heading=0)
       print("Move above:", robot.goto(above_pan, pitch=chosen_pitch, yaw=0))
       print("Move drop:", robot.goto(drop_pan, pitch=chosen_pitch, yaw=0))
   after: Garlic over the pan centre, ready to release.
6. Arm free: lift straight up, then home.
   before: Hand open and empty. 0.17: metres.
   code:
       print(robot.goto(by=(0,0,0.17)))
       print(robot.home())
   after: Success 11-12 steps into the home move.
7. Arm blocked: drive the base straight back.
   before: Carrot released, arm blocked on the way home. -0.25: metres backwards.
   code:
       d = robot.drive(-0.25, 0, 0)
   after: Success during this drive.
   why: Lifting, homing twice and pulling the hand back were all blocked and cost 120 steps.

### PickPlaceDrawerToCounter: long object partly under the counter edge
Scene: Four kitchens, drawer already open, counter top z 0.905 to 0.92. Spoon, rolling pin: middle under the counter, so the drawer was pulled 16 to 23 cm further out. Tongs: hinge end free, head under the counter; only the base moved. Whisk: blocked at x 0.374, reachable once a slipped grasp had left it 11 cm nearer.
Key: Grasp near-vertically (pitch 82 to 90, fingers across the long axis) where the descent is clear of the counter edge, with the base backed or squared up to it. Success came only while the empty hand moved away or home, not at release or after a 10 to 17 cm rise.
Decided: Seen in 2 kitchens (spoon, pin): get the object's middle out from under the edge first (drawer out, base back 0.3 to 0.38 m), measure again, grip the middle, lift straight up. Do not grip the exposed end or descend steeply beyond the edge. A "reachable" dry run does not foresee the counter, nor "holding" a slip.
Not certain (pin): pull early, from inside the front panel; if the position after the pull equals the old one, check another view.
Not certain (tongs): if the descent is blocked, move the base at once; do not close 2 to 4 cm high; pull the object out from under the counter before lifting; keep about 40 steps for the retreat after release.
Evidence: Spoon: success with base x -0.383, grip at x 0.18; with base 0, grips at x 0.272 to 0.284 slipped and x 0.315 to 0.351 was blocked. Pin: success with drawer out and pin re-measured at x 0.275 by step 371; failure with drawer out only at step 567 and x 0.387 from one pixel, blocked. Tongs: success released at 558, ended 17 steps into the retreat; failure lost its grip in a straight lift, released at 727, 3 steps left.
1. Middle under the counter, way A (spoon): lower the hand into the drawer and back the base with it inside.
   before: Base (0, 0), hand empty. z 0.80: 11 cm above the drawer floor; -0.25: metres back.
   code:
       print(robot.goto((0.265,0.236,0.80)))
       print(robot.drive(-0.25,0.0,0))
   after: Hand lifted out, base backed 0.12 more: drawer about 16 cm further open.
   why: The drawer's opening was not planned; the drive was to give the arm room.
2. Way B (pin; failed grasps had pushed the drawer in): back the base 0.3 m, put closed fingers behind the front panel, drag slowly.
   before: x .262: 5 cm beyond the panel's inner edge; y -.13: near the handle's y; z .722: below the panel top (about 0.77); x .12: pull target; .785: height where the descent stopped.
   code:
       print(robot.goto((.262,-.13,.90),pitch=88,yaw=0,roll=0,grip='close'))
       m=robot.goto((.262,-.13,.722),speed=.15);print(m)
       m=robot.goto(xyz=(.12,-.13,.785),speed=.12);print(m)
   after: Blocked at z 0.789, deep enough to pull about 23 cm in all. Move 3.5 cm off the panel, lift clear, measure again.
   why: Reaching under the edge at pitch 52 or 68 was blocked and pushed the drawer in.
3. A graspable part is free or nearer: raise the hand out and drive in line with it (tongs, whisk).
   before: Tongs: x -0.33: 0.6 m behind the grasp; y -0.42: the grasp's y.
   code:
       print(robot.drive(to=(-0.33,-0.42),heading=0))
   after: Base squared up. Whisk: 42 cm ahead, measured again.
   why: From the old base the descent stopped 3 to 6 cm high (tongs) or the arm hit wrist limits (whisk).
4. From 7 to 20 cm above, descend slowly to the drawer floor, close, lift.
   before: Open hand. g: the object's middle; yaw: its direction; 0.76: 7 cm above; 0.692: drawer-floor height (tongs, whisk: 5 mm above it; pin: mid-height).
   code:
       print(robot.goto((g[0],g[1],0.76),pitch=88,yaw=yaw,roll=0))
       print(robot.goto((g[0],g[1],0.692),speed=0.12))
       G=robot.gripper('close');print(G)
       if G.holding: print(robot.goto(by=(0,0,0.1)))
   after: Holding 1.5 to 4.8 cm.
5. If part is still under the counter (tongs), pull back while rising instead of lifting straight.
   before: Tongs held 2 cm from the hinge end, head 12 cm under the counter. -.09: metres back; .03: up.
   code:
       print(robot.goto(by=(-.09,0,.03),speed=0.12))
   after: After 14 cm back in total, lifted 20 cm, still holding.
6. Carry 10 to 15 cm above the counter to a free spot 11 to 13 cm behind its edge (drive forward if out of reach), lower to 1 to 3 cm, open, rise, retreat.
   before: Object low over the counter. 0.12: metres up.
   code:
       print(robot.gripper('open'))
       print(robot.goto(by=(0,0,0.12)))
       print(robot.home())
   after: Success during the move home; for the tongs, while backing 20 cm and rising 8 cm.

### PickPlaceDrawerToCounter: measuring cup gripped by its handle
Scene: One kitchen, drawer open, cup close to the counter edge (top z 0.92), handle towards the robot. Base and drawer not moved.
Key: Grip the handle, 13 cm nearer the robot than the cup's centre, where a vertical descent is clear of the counter. Success came during the move home.
1. View the handle from the near part of the drawer, locate it by wrist pixel, descend, close.
   before: Open hand at counter height, 10 cm nearer than the cup centre (above the centre there was no depth). (295, 360): handle's pixel; 0.765: its estimated height; 0.755: 1 cm below.
   code:
       h = robot.to_world('wrist', (295, 360), z=0.765)
       hx, hy, hz = h.xyz
       m1 = robot.goto((hx, hy, 0.85), pitch=90, yaw=0)
       m2 = robot.goto((hx, hy, 0.755), pitch=90, yaw=0)
       g = robot.gripper('close')
   after: Stopped 28 mm short, yet held 3.2 cm.
2. Pull towards the robot, then lift.
   before: Handle held. -0.12: metres towards the robot; 1.05: 13 cm above the counter.
   code:
       m3 = robot.goto(by=(-0.12, 0, 0.02))
       m4 = robot.goto((hx - 0.12, hy, 1.05), pitch=90, yaw=0)
   after: Cup at z 1.041. Carry at z 1.08, open 7 cm above the counter (the cup hangs below the hand), rise 12 cm, home().
   why: To clear the counter edge.

### PickPlaceSinkToCounter: food or carton from sink to plate
Scene: Five kitchens, plate on the counter to the side. Low food (orange, steak, mango, broccoli) 0.46 to 0.7 m ahead; only the broccoli's plate was in reach without driving. A milk carton (6.3×4.4×15 cm) stood upright. The plate often gave no stereo depth.
Key: Top-down grip (pitch 90): low food lightly at its measured grip_yaw, fingers down at the surface under it; the carton near its top with the hand turned 45° from grip_yaw. Release just above the plate, rise 11 to 16 cm, then home(): success came 6 to 18 steps into it, not at release or during the rise.
1. Low food: hover open 10 cm above its top, measure again, descend, close lightly.
   before: mx2, my2, gyaw2: newest centre and grip yaw; grasp_z: surface under the food (on_z), up to 1 cm higher for orange and broccoli.
   code:
       m2 = robot.goto((mx2, my2, grasp_z), pitch=90, yaw=gyaw2)
       g = robot.gripper('light')
   after: Hand stopped 5 to 16 mm above the surface, holding 5 to 7 cm.
   why: The thin steak (0.7 cm) gave no depth from above; values measured from home worked.
2. Carton: hover 13 cm above its top turned 45°, centre by wrist pixel, descend, close.
   before: yaw -3: grip_yaw (-48) + 45; (230, 355): carton's pixel; 0.82: its top; 0.76: 6 cm below.
   code:
       spot = robot.to_world('wrist', (230, 355), z=0.82)
       tx, ty, _ = spot.xyz
       m2 = robot.goto((tx, ty, 0.76), pitch=90, yaw=-3)
       g = robot.gripper('close')
   after: Blocked 1.7 cm below the top, but held.
   why: At grip_yaw the hand was blocked 6 cm above the top and closed empty.
3. Lift straight up to 10 to 18 cm above the counter; if BLOCKED, rise with the hand pulled back.
   before: Steak's straight lift stopped at z 0.84. 0.58: 8 cm nearer the base than the hand; -0.172: current y; 1.06: 14 cm above the counter; -61: grip yaw.
   code:
       m_lift = robot.goto((0.58, -0.172, 1.06), pitch=90, yaw=-61)
   after: Clear of the sink, held. The carton was lifted 27 cm, then drawn 13 cm closer and 7 cm higher.
4. Plate out of reach: drive sideways with the object held high.
   before: dy: plate y minus base y; stopping 0.10 to 0.31 m short also worked.
   code:
       dy = py - robot.state().base[1]
       dr = robot.drive(0, dy, 0)
   after: Plate 0.32 to 0.48 m ahead; the orange's plate could now be measured.
5. Plate without good depth: project its mask or outline centre onto a known height.
   before: cx, cy: mask centroid; 0.953: counter height by the plate's edge plus 1 cm.
   code:
       plate_spot = robot.to_world('right', (cx, cy), z=0.953)
       px, py, pz = plate_spot.xyz
   after: Good enough to place on.
   why: With depth on 44% of the outline, measure('plate') was about 10 cm off this centre (carton).
6. Move over the plate, lower, open, rise, go home.
   before: px, py, pz: plate spot; release 2.5 to 5 cm above plate or counter for low food. Carton: 14 cm above (grasp to base is 13.4 cm), speed 0.10.
   code:
       print('Move over plate:', robot.goto((px, py, pz + 0.12), pitch=90))
       print('Lower:', robot.goto((px, py, pz + 0.03), pitch=90))
       print('Open:', robot.gripper('open'))
       print('Lift:', robot.goto((px, py, pz + 0.15), pitch=90))
       print('Home:', robot.home())
   after: Success during home().

### PickPlaceToasterToCounter: hand can point straight down above the toaster
Scene: One kitchen. Toast stuck out of the slot, plate on the counter nearer the robot, no driving needed. If pitch 90 is blocked above the toaster, use the other card.
Key: Locate the toast only once the hand is above it, grip 2.5 cm below its top, lift straight out, release low over the plate. Then retreat well clear: success came 5 steps into the move home, not at release or in the 15 cm rise.
1. Locate the toast's top from above, descend, grip, lift straight out.
   before: Hand pointing down about 12 cm above the toast. Pixels: same toast-top point in the right and wrist pictures. tz - 0.025: 2.5 cm below the top; tz + 0.12: 12 cm above it.
   code:
       sp = robot.to_world('right', (269, 223), pair=('wrist', (261, 223)))
       tx, ty, tz = sp.xyz
       m2 = robot.goto((tx, ty, tz - 0.025), pitch=90, yaw=0)
       g = robot.gripper('close')
           m3 = robot.goto((tx, ty, tz + 0.12), pitch=90, yaw=0)
   after: Toast held (2.1 cm) and out.
   why: From home the two rays passed 30-41 mm apart and the point was 7 cm off; from above, 3.3 mm apart.
2. Carry at lift height, lower, release, rise, go home.
   before: px, py: plate centre from its centre pixel; pz: plate surface; 12 cm above it for release; 1.22: 15 cm higher.
   code:
       m2 = robot.goto((px, py, pz + 0.12), pitch=90, yaw=0)
       g = robot.gripper('open')
       m3 = robot.goto((px, py, 1.22), pitch=90, yaw=0)
       h = robot.home()
   after: Success during the move home.
   why: The toast hangs about 10 cm below the grasp.

### PickPlaceToasterToCounter: pitch 90 blocked above the toaster, e.g. by an upper cabinet
Scene: Four kitchens, plate on the counter nearer the robot; yaw 0 throughout the grasp. Level way (two kitchens): toast well exposed. Edge way (one): only about 1 cm above the rim. Deep way (one): 5 cm above the rim, lift blocked by the cabinet.
Key: No sideways or downward travel until the toast is clear of the toaster.
- Well exposed: grip from the front at pitch 20, lift 7-10 cm straight up. At pitch 55 the lift stopped 53 mm short and the toast slipped out on the sideways move.
- About 1 cm exposed: pinch the edge at pitch 50, level to pitch 20 while rising.
- Lift blocked: grip deep at pitch 60, back straight out toward the robot while rising.
After release keep moving the empty hand away: in all four, success came only in the move after the first 10-17 cm of retreat.
Decided: Deep way: keeping the first grip through the exit. Grip near the middle of the toast's length and about 3 cm below its top, not 1.5 cm; when the lift is blocked, back straight out while rising. Not certain whether grip or path mattered more.
Evidence: One kitchen. Success: grip at x 0.613, z 1.125, rose 7.3 cm, backed out at the same y to z 1.262, still holding. Failure: grip at x 0.581, z 1.143, rose 5.6 cm, moved diagonally down and the fingers closed fully.
1. Level way: approach at toast height, push forward, grip, lift.
   before: Open hand in front of the toaster. Toast point (0.531, -0.164, 1.165). x 0.40: 13 cm short; 0.51: 2 cm short; z 1.18: 5 cm above the toaster top; 1.25: 7 cm lift.
   code:
       m1 = robot.goto((0.40, -0.155, 1.18), pitch=20, yaw=0, grip='open')
       m2 = robot.goto((0.51, -0.155, 1.18), pitch=20, yaw=0)
       g = robot.gripper('close')
       m3 = robot.goto((0.51, -0.155, 1.25), pitch=20, yaw=0)
   after: Toast held (1.9-2.5 cm), free to move sideways.
   why: In the other kitchen, pushing in lower at pitch 30 stopped 54 mm short and pushed the base.
2. Edge way: pinch the top edge, lift slowly 5 cm, then rise in stages while levelling.
   before: Toast corner x 0.546, top z about 1.122. x 0.57: 2.5 cm past the corner; z 1.107: 1.5 cm below the top. Come from 2 cm above with grip=0.29. Loop starts at z 1.158, where the lift stuck.
   code:
       m=robot.goto((0.57,0.042,1.107),pitch=50,yaw=0,speed=0.1);print(m)
       g=robot.gripper('close');print(g)
       for z,p in ((1.165,40),(1.18,32),(1.20,24),(1.215,20)):
           m=robot.goto((0.56,0.043,z),pitch=p,yaw=0,speed=0.12);print(m)
   after: Toast held; rise 4 cm more at pitch 20, then pull back 16 cm.
   why: At pitch 50 rising was blocked. With grip=0.38 the hand stopped 15 mm too high.
3. Deep way: grip deep, lift, back out.
   before: Hand at pitch 60, grip 0.5, above the toast. Toast x 0.56-0.68, y -0.14; z 1.122: 2 cm above the rim. x 0.40: 20 cm back.
   code:
           m=robot.goto((0.615,-0.140,1.122),speed=0.12);print(m)
           g=robot.gripper('close');print(g)
       m=robot.goto(by=(0,0,0.09),speed=0.12);print(m)
       m=robot.goto((0.40,-0.14,1.27),pitch=50,yaw=0);print(m)
   after: Lift stopped at z 1.198; hand backed out still holding.
   why: Tilting to pitch 45 over the toaster was blocked.
4. Place, level way: carry high over the plate, lower with a steeper hand, open.
   before: px, py: plate centre; z 1.03: 9 cm above the plate (5 cm in the other kitchen); p: 75, first pitch a dry run found reachable.
   code:
       m_over = robot.goto((px, py, 1.22), pitch=45, yaw=0)
       m_down = robot.goto((px, py, 1.03), pitch=p, yaw=0)
       g_open = robot.gripper('open')
   after: Toast released at the plate.
   why: Pitch 45 low over the plate was out of reach.
5. Place, edge and deep ways: back the base up, lay the toast over, lower, open.
   before: Toast held high near the plate, centre (0.330, -0.159), top z 0.944. z 0.988: 4 cm above it. Deep way: backed 0.15 m, leaned the toast with the grasp rotated 40° about x, opened 7 cm above the plate and 5 cm short of its centre.
   code:
       print(robot.drive(forward=-0.2))
       m=robot.goto((0.312,-0.158,0.988),pitch=35,yaw=0,roll=90,speed=0.12);print(m)
       print(robot.gripper(0.6))
   after: Toast on the plate, episode still running.
   why: Low poses were out of reach before backing up. Roll 90 lays the toast flat; it sticks out ahead of the fingers.
6. Withdraw the open hand, then keep going away or home.
   before: by: 10 cm back, 7 cm up; the level way rose 12-17 cm straight up instead.
   code:
       print(robot.goto(by=(-0.10,0,0.07)))
       print(robot.home())
   after: Success 9-18 steps into the second move.

### SlideDishwasherRack: pull the top rack out by its front rail
Scene: Three kitchens, robot facing +x, rack slides out towards -x. A: door open, nothing above the edge. B: door part-way down, rail reachable above it. C: counter edge overhangs the wire.
Key: Measure the rail in two camera views, grip it near its middle (0.8-1.5 cm, holding), pull slowly straight back at constant height, base still. If the grip slips (C, after 8 cm), hook closed fingers behind the wire.
Decided: Not certain, one kitchen each. B: match the rail's x and z in two views and pull only when the grip reports holding; a hand that travels back does not show that the rack came along. C: measure the wire from its end corners in two views, again after a slip; pull only if the hook point is reached unblocked. Do not take depth from the smallest ray gap along a horizontal wire; do not repeat a BLOCKED pull, re-measure.
Evidence: B: success with the hand within 3 mm of the rail; failure with the grip closed empty 7 cm deeper and 5 cm higher, then hook pulls without effect. C: success with the wire re-measured at x 0.28, z 0.717; failure with it put at x 0.319, z 0.740, pulls blocked.
1. B: grasp tilted, one finger above and behind the rail, the other below and in front.
   before: Base 0.46 m before the rail. Rail at x .31, z .645; first point 6 cm nearer and 6 cm higher, along the 45° pitch.
   code:
       m=robot.goto((.25,-.36,.71),pitch=45,yaw=0,roll=90,grip=0.55);print(m)
       m=robot.goto((.314,-.36,.645),pitch=45,yaw=0,roll=90);print(m)
       g=robot.gripper('close');print(g)
   after: Holding 1.5 cm.
   why: Pushing the door down first gained only 2° for 120 steps.
2. A: grasp from above.
   before: Base 0.69 m before the edge (x 0.309, z 0.599), open hand above it. z 0.57: 3 cm below the edge.
   code:
       m1 = robot.goto((0.280, -0.500, 0.57), pitch=85, yaw=90)
       g = robot.gripper('close')
   after: Holding 0.8 cm.
   why: x 0.309 was not reached at pitch 90.
3. Pull towards the robot.
   before: Rail held. -0.35: 35 cm outward (B: 23 cm at speed 0.2).
   code:
       if g.holding:
           m2 = robot.goto(by=(-0.35, 0, 0), speed=0.15)
   after: Success during the pull in A and B.
4. After a slip (C): lift clear, close the fingers, re-measure, lower the hook behind the wire, pull in 15 cm stages.
   before: Wire at x .28, z .717. First point 2 cm behind and 5 cm above it; second 3 cm behind and 3 cm below.
   code:
       print(robot.goto((.298,-.46,.77),pitch=78,yaw=0,roll=0))
       m=robot.goto((.312,-.46,.685),speed=.15);print(m)
         m=robot.goto(by=(-.15,0,0),speed=.15);print(m)
   after: Success in the first stage.

### SlideDishwasherRack: push the pulled-out top rack in
Scene: Two kitchens, robot facing +x. D: door half open, 16 cm gap between its top edge and the rack rim. E: door open.
Key: Put closed fingers in front of the rack at rim height near mid-width and push straight in (+x), well past the first stop (27 cm in E). D: push by driving. E: push with the arm.
Decided: D only, not certain which part mattered: back off until the hand can go down in front of the rim, about 0.73 m ahead of the base at pitch 50, then push only by driving. Do not move the target onto the rim and push by stretching the arm.
Evidence: D: success from base x -0.617, hand down at x 0.114, driven to beyond x 0.429 at z 0.633-0.636 unblocked; failure from base x -0.305, hand down at x 0.236, arm push blocked at z 0.650.
1. D: back off, lower the fingers into the gap.
   before: Base 0.73 m behind the entry point. Rim at x 0.2; x .115: 9 cm before it; z .85: 19 cm above the door edge; z .635: rim height.
   code:
       print(robot.goto((.11,-.42,.85),pitch=50,yaw=0,roll=0,grip='close'))
       m=robot.goto((.115,-.42,.635),speed=.12);print(m)
   after: Hand before the rim.
   why: At this pitch and height the hand must be 0.66-0.78 m ahead of the base.
2. D: drive forward, then on in 4 cm drives until the episode ends.
   before: Arm pose held. f: metres forward.
   code:
       for f in (.12,.08,.06):
         d=robot.drive(forward=f);print(d,robot.state().at)
         if not d.reached: break
   after: Success in the second 4 cm drive.
   why: The arm cannot hold low pitches close in.
3. E: push with the hand pointing down; when blocked, back off 9 cm and push deeper while tilting to pitch 45 in one move.
   before: Base 0.49 m behind the rack front (x 0.23). x 0.16: 7 cm before it; z 0.55: rim height. The pitch 90 push was blocked at x 0.348.
   code:
       m1 = robot.goto((0.16, -0.40, 0.55), pitch=90, yaw=0, roll=0, grip='close')
       m2 = robot.goto((0.45, -0.40, 0.55), pitch=90, yaw=0, roll=0)
       m0 = robot.goto((0.26, -0.40, 0.55), pitch=90, yaw=0, roll=0)
       m = robot.goto((0.50, -0.40, 0.55), pitch=45, yaw=0, roll=0)
   after: Success during the last move.
   why: Pitch 90 cannot reach x 0.50; pitch 45 cannot reach 0.35, so do not stop on the way.

### TurnOffStove: front knobs by roll, knobs reached from above by yaw
Scene: Five kitchens. Three with knobs on a front panel: level hand at z 0.84-0.85 (two), pitch 40 at z 0.815 (one). Two with knobs reachable from above at z about 0.92.
Key: Point the hand at the knob, grip it and turn in place: front knobs by increasing the roll from a low start, knobs from above by lowering the yaw (clockwise) to 0 or just past. Success came during the turn, before release.
Decided: Front knobs: pick the knob by the burner icon beside it, not by which one sits sideways. Grip with the hand level, base placed so that this is reachable; do not settle for pitch 10-55 or push with closed fingers. (One kitchen; not certain that pitch caused the jams, as base and grip also differed; at z 0.815 pitch 40 succeeded.)
Evidence: Same knob: at pitch 0 the roll went from 35 past 132 unblocked; at pitch 10-20 it stopped after 9-22° per grip. The failure at pitch 47-55 was on the wrong knob. In a second kitchen pitch 60 was blocked after 10°, then the level hand succeeded.
1. Front, level: set the base 0.47-0.57 m from the knob, approach with the roll low, grip.
   before: y, z: knob centre; 0.145: 7 cm before the face, 0.215: the face; roll 35: the knob's angle in the wrist picture.
   code:
       m1 = robot.goto((0.145, y, z), pitch=0, yaw=0, roll=35, grip=0.5)
       m2 = robot.goto((0.215, y, z), pitch=0, yaw=0, roll=35)
       g = robot.gripper('close')
   after: Holding 3.7 cm.
   why: A low start leaves room before the joint limit. Bases at 0.33 and 0.39 m were too close.
2. Increase the roll in stages.
   before: Knob held at roll 35.
   code:
       for r in [90, 135, 175]:
           m = robot.goto(roll=r)
   after: Success between 132 and 175. The other kitchen, from roll 90, was blocked at 126 but succeeded on the next move, to 180.
3. Front, if only a tilted hand reaches: base 0.65 m back, grip at pitch 40, roll -20, turn to 35. If not done, open, return to pre, regrip and turn again.
   before: x, y, z: knob centre. pre: 4.6 cm before and 3.9 cm above it.
   code:
       pre = (x - 0.046, y, z + 0.039)
       print("pre:", robot.goto(pre, pitch=40, yaw=0, roll=-20, grip='open'))
       m1 = robot.goto((x - 0.01, y, z), pitch=40, yaw=0, roll=-20)
       m2 = robot.goto(roll=35)
   after: Close before the turn (4.0 cm). Success in the second turn.
   why: Bases at 0.23-0.55 m were too close; grips at roll 0 blocked after 6-8°.
4. From above: match the yaw to the knob's angle from off, descend, close.
   before: Knob centre from pairing two views. z 0.935: 1 cm above the knob point; yaw 77: its angle from off (35 in the other kitchen).
   code:
       m=robot.goto((0.253,0.212,0.935),pitch=90,yaw=77,roll=0,grip=0.5,speed=0.12);print(m)
       g=robot.gripper('close');print(g)
   after: Holding 2.1-3.8 cm.
   why: The fingers close across the bar.
5. Lower the yaw to off or just past, position fixed.
   before: Knob held at yaw 35; -5 is 5° past off. From 77: stages 50, 25, 0.
   code:
       m2 = robot.goto(yaw=-5)
   after: Success during the turn.

### TurnOnElectricKettle: press the lever down from the side or diagonally
Scene: Five kitchens. Small lever low on the kettle, 2-5 cm above the counter, mostly on the right (-y), often with the handle 3-6 cm above it. Side approach (yaw 90) in three, diagonal in two.
Key: Closed gripper goes in under the handle to 1-3 cm above the lever, then slowly straight down to a target 1.5-4 cm below it. Success came during the press. Choose the angle by dry runs: yaw 0 was unreachable or near a joint limit. Worked: yaw 90 with pitch 40-45, or pitch 0 where the handle was 3-4 cm above the lever and stuck out past it; pitch 30 yaw 45; pitch 45 yaw 60.
1. Side way: start outside the lever in the pressing orientation, move in, press.
   before: lx, ly, lz: lever point from two views; y -0.22: 10 cm outside it. With pitch 40-45: start 10-15 cm outside and 11-15 cm above.
   code:
       m1 = robot.goto((lx, -0.22, lz + 0.012), pitch=0, yaw=90, grip='close')
       m2 = robot.goto((lx, ly - 0.008, lz + 0.012), pitch=0, yaw=90, speed=0.1)
       m3 = robot.goto((lx, ly - 0.008, lz - 0.030), pitch=0, yaw=90, speed=0.1)
   after: Success during the descent.
2. Diagonal way: the same from in front of and above the lever.
   before: lx, ly, lz: lever tip. With pitch 45 yaw 60: start 2 cm back in x, 5 cm to -y, 5 cm up.
   code:
       m1 = robot.goto((lx - 0.04, ly - 0.04, lz + 0.03), pitch=30, yaw=45, grip='close')
       m2 = robot.goto((lx - 0.006, ly - 0.006, lz + 0.015), pitch=30, yaw=45, speed=0.1)
       m3 = robot.goto((lx - 0.006, ly - 0.006, lz - 0.025), pitch=30, yaw=45, speed=0.05)
   after: Success during the press; 15 mm off above the lever did no harm.
3. If the hand stops and the episode still runs, push again lower.
   before: Lever at z 0.970; a press to 0.95 stopped at 0.960. New target 4 cm below the lever.
   code:
       robot.goto((0.345,-0.067,0.93),speed=0.1)
   after: Success during this move.

### TurnOnMicrowave: press the start button with the closed gripper, then pull the hand far back
Scene: Five kitchens, keypad facing the robot at heading 0, button at z 1.17-1.23. Its place on the keypad differed: find it by its label and measure it from the left and right camera views. Four needed no driving; in one a level hand could not reach the points in front of the button, so the base first backed up.
Key: Press slowly and straight until contact stops the hand, then pull straight back to 16-22 cm in front of the button. Success came only during that long retreat.
Decided: The retreat distance. After one firm press that stalls at the button, retreat 16-22 cm, not 4-10 cm, before judging it. A running episode or unchanged display after a short retreat does not show a miss: do not re-press elsewhere first. Not certain (one kitchen): press near level; pitch was 4 in the success, 24-25 in the failure.
Evidence: Five kitchens, clear in four: presses of success and failure stopped within about 5 mm of each other, but the failures retreated only about 5-8 cm, and up to 9 presses brought nothing.
1. Only if a level hand cannot reach the points in front of the button: back up.
   before: Dry runs to 5 and 15 cm in front of the button failed. -0.20: metres backward.
   code:
       d = robot.drive(forward=-0.20)
   after: Button within reach.
   why: The button was too close for a level arm.
2. Bring the closed hand level in front of the button, then nearer.
   before: sx, sy, sz: measured button; -0.12: 12 cm in front (10-16 worked); 0.28: 4.5 cm in front.
   code:
       sx, sy, sz = 0.325, -0.302, 1.167
       m = robot.goto((sx - 0.12, sy, sz), pitch=0, yaw=0, roll=0, grip='close')
       robot.goto((0.28, sy, sz), pitch=0, yaw=0, roll=0)
   after: Within about 5 mm in y and z.
   why: Where the wrist limit left the hand 23 mm off, pitch=10 brought it within 7 mm.
3. Press slowly, aiming past the surface.
   before: 0.345: 2 cm beyond the button's x (1.5-2 worked).
   code:
       robot.goto((0.345, sy, sz), pitch=0, yaw=0, roll=0, speed=0.08)
   after: Hand stopped 26-35 mm short of the target, base often pushed: signs of contact. Episode still running.
4. Pull straight back in one move.
   before: 0.12: about 20 cm in front of the button.
   code:
       robot.goto((0.12, sy, sz), pitch=0, yaw=0, roll=0)
   after: SUCCESS during this move.

### TurnOnSinkFaucet: push the lever sideways away from the faucet body with closed fingers; or grip, tilt, regrip and pull sideways
Scene: Five kitchens, robot facing the counter (+x), short upright lever. In three it stood on the -y side of the faucet body with a narrow gap (3.5-6 cm): push (ways A, B). In two, a small or thin lever with free space on its right (-y) was gripped (way C).
Key: All five ended while the lever was moved 5-8 cm in -y. Push: closed fingers in the gap on the body side, as deep as the lever. Grip: tilt toward the robot, grip again and move it further, then pull -y.
Decided: Push sideways from the body side, best as the first action; do not swing the lever toward the robot or wall, or rely on a gripped sideways pull, which slips. A sweep 2 cm short of the lever missed. Not certain (one kitchen): if a gripped pull slips once, switch to the push while 100 or more steps remain. Not certain (way C, two kitchens): if tilting gives no water, regrip, tilt further, then pull -y; not toward the wall, nor at roll about -77. Keep 130 steps. Whether the extra tilt or the -y pull did it is open.
Evidence: Push: 3 kitchens (certain in one); swings of 40-58° gave nothing and gripped -y pulls slipped in all three. Way C: 2 kitchens; a first pull plus -y pull failed in one, and a -y pull after a regrip without a new arc slipped in the other.
1. Way A, gap open toward the robot: stage the closed hand on a slanted line, slide in, push -y.
   before: Base about 0.70 m short of the lever. P: gap point 2 cm from the lever, mid-lever height. q: 13 cm back from P along the pointing direction; staged first 10 cm back, 6 cm right and 6 cm up from q. A: pitch 20, yaw 30, roll 90.
   code:
       print(robot.goto(tuple(q+[-0.1,-0.06,0.06]),grip='close',**A))
       print(robot.goto(tuple(q),**A))
       m=robot.goto(tuple(P),speed=0.15,**A);print(m)
       print(robot.goto(by=(0,-0.06,-0.01),speed=0.15,**A))
   after: SUCCESS during the push.
   why: Roll 90 turns the hand's width vertical, clear of the spout.
2. Way A, lever already leaning toward the robot: enter behind its tip, sweep.
   before: Tip at (0.779, -0.144, 1.042). P: 2-3 cm beyond it, 3 cm to the body side; Q: 7.5 cm further in -y, 1 cm lower.
   code:
       C=dict(pitch=22,yaw=25,roll=-78)
       P=(0.803,-0.110,1.028);Q=(0.803,-0.185,1.018)
       m=robot.goto(P,**C);print(m)
       if m.at[1]>-0.125: print(robot.goto(Q,**C))
   after: SUCCESS during the sweep.
   why: Keep angles already reached; changing them blocked the entry and cost 62 steps.
3. Way B, gap enterable only from above: go over the lever, down, then pull -y.
   before: Tip (0.67, -0.051, 1.029), pipe y 0.01. Hand closed, staged 17 cm out in -y, 14 cm above the tip. Waypoints: outside and above, inside and above, inside at tip height.
   code:
       A=dict(pitch=42,yaw=90,roll=0)
       for q,s in [((0.672,-0.075,1.12),.25),((0.672,-0.028,1.075),.2),((0.672,-0.026,1.025),.12)]:
           m=robot.goto(q,speed=s,**A);print(m);ok=ok and m.ok
       print(robot.goto(by=(0,-0.08,-0.012),speed=.12,**A))
   after: SUCCESS during the last move.
   why: At pitch 60 the descent was blocked 5.4 cm too high.
4. Way C: grip from the right and tilt toward the robot.
   before: tg: lever's x, y at half height; st: 6 cm to its right (9 was out of reach); pitch 20, yaw 90. pivot: lever's foot.
   code:
       m1 = robot.goto(st, pitch=pitch, yaw=yaw, grip='open')
       m2 = robot.goto(tg, pitch=pitch, yaw=yaw, speed=0.1)
       g = robot.gripper('close')
       a1 = robot.arc(pivot, -60, axis='y', speed=0.08)
   after: Lever tilted, water not on. Totals of -75 to -80 worked; -90 was unreachable.
5. Way C, lever slipped or wrist at its limit: open, regrip at roll 0, arc again, pull -y.
   before: Pivot (0.747, -0.217, 1.009); target 3.3 cm nearer the robot, 2.3 cm above it.
   code:
       m1 = robot.goto((0.714, -0.217, 1.032), pitch=20, yaw=90, roll=0, speed=0.15)
       g1 = robot.gripper('close')
       a1 = robot.arc(pivot, -50, axis='y', speed=0.12)
       m1 = robot.goto(by=(0.0, -0.06, -0.01), speed=0.15)
   after: SUCCESS 17 steps into the pull.
   why: Roll 0 gives the wrist room again.
6. Way C, lever still held after the second grip and arc: ease the roll, pull further, then -y.
   before: Hand at (0.654, -0.045, 1.003), roll -73. Targets: 3 cm nearer and lower; then 5 cm right.
   code:
       m1 = robot.goto((0.625, -0.045, 0.970), pitch=15, yaw=75, roll=-50, speed=0.1)
       m2 = robot.goto((0.625, -0.095, 0.970), pitch=15, yaw=75, roll=-50, speed=0.1)
   after: SUCCESS during the second move.
   why: At roll about -76 a similar pull was unreachable.
