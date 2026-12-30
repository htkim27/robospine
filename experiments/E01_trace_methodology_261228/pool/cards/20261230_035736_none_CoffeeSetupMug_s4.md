### CoffeeSetupMug (354 steps)
Scene: An upright mug, with a body about 9 cm wide (too wide for the gripper), stood on the counter about 30 cm in front of the coffee machine, its handle pointing sideways to the robot's right (-y). The machine's portafilter handle stuck out above the tray and a steam wand hung on the right, so the mug had to go in low from the front.
Key: The mug was gripped by its handle from the front at pitch 30, carried in level, and released upright on the tray, about 4 cm short of the estimated spout position. Success did not come at release or with the hand about 22 cm away; it came during the further retreat (up and back, gripper closing), so the hand clearing the mug was most likely the last condition.
1. Back the base away from the counter so the arm can reach the mug handle at a shallow pitch.
   before: Base at x 0, handle bar at x 0.265, y 0.091. The two drives total about 0.48 m back, leaving the handle about 0.75 m ahead of the base and 0.09 m to its left.
   code:
       print(robot.drive(-0.33,0,0))
       print(robot.drive(-0.14,0,0))
   after: Base at (-0.484, 0), heading 0; the pitch 30 pre-grasp became reachable. (step 110)
   why: After the first drive alone, the pitch 30 pre-grasp was refused and dry runs at the handle with pitch 10 to 30 were mostly unreachable.
2. Line up in front of the handle, narrow the fingers and advance along the pointing direction.
   before: Hand in front of the mug, gripper empty. h: the handle's outer bar at mid-height (counter z 0.92); d: the pointing direction at pitch 30, yaw 0. Stops are 7 cm, then 3 cm before h.
   code:
       h=np.array([0.265,0.091,0.963]);d=np.array([math.cos(math.radians(30)),0,-.5])
       print(robot.goto(h-0.07*d,pitch=30,yaw=0,roll=0,grip=0.3))
       print(robot.gripper(0.22))
       print(robot.goto(h+[0,.0,0]-0.03*d,speed=0.08))
   after: Hand at (0.238, 0.096, 0.982), fingers about 1.9 cm apart, on either side of the bar's line. (step 154)
3. Push onto the handle, close, and lift 10 cm.
   before: Hand 3 cm short of the handle. Target is 4 mm past h; -.003 in y corrects the hand sitting slightly left.
   code:
       mv=robot.goto(h+[0,-.003,0]+0.004*d,speed=0.08);print(mv)
       g=robot.gripper('close');print(g)
       if g.holding:
           print(robot.goto(by=(0,0,0.1),speed=0.12)); print(robot.state())
   after: The push stopped 16 mm from target, but the gripper held about 1.1 cm of handle. Mug lifted level, hand at (0.269, 0.085, 1.073). (step 202)
4. Carry the mug to the machine with the base: forward, then sideways to line it up.
   before: Mug held, its centre about 8 cm left (+y) of the grasp. Hand y 0.066 puts the mug at the machine's centre, y about 0.144. 1.057: low enough to pass the portafilter handle (tip z about 1.14), with the mug above the tray (z about 0.99).
   code:
       print(robot.goto((0.27,0.066,1.057),speed=0.1))
       print(robot.drive(0.13,0,0))
       print(robot.drive(0.0,-0.017,0))
   after: Base at (-0.349, -0.017), hand at (0.407, 0.065, 1.065), mug still held. (step 240)
   why: The arm stopped 19 mm short, with y still at 0.083, so the base made the sideways correction.
5. Slide the mug in over the tray in short, slow arm moves.
   before: Hand in front of the machine; p: current hand position. x rises to 0.52, just short of the steam wand (x about 0.537, y 0.052, tip z 1.06); y 0.066 keeps the mug centred.
   code:
       print(robot.goto((p[0]+0.045,0.066,1.046),speed=0.08))
       for x in (0.487,0.52):
           mv=robot.goto((x,0.066,1.046),speed=0.08);print(mv)
           if not mv.ok: break
   after: Hand at (0.518, 0.065, 1.049), mug over the tray under the machine's head. (step 287)
6. Press down gently, open slightly, and back out along the pointing direction.
   before: Mug over the tray. z 1.036 is 1 cm below the last commanded height, to seat the mug; 0.25 opens the fingers about 2 cm, just off the handle; 0.09 is the retreat in metres.
   code:
       print(robot.goto((0.524,0.066,1.036),speed=0.06))
       print(robot.gripper(0.25))
       p=np.array(robot.state().at)
       print(robot.goto(p-0.09*d,speed=0.12))
   after: Mug upright on the tray, centre about (0.527, 0.143); hand at (0.450, 0.061, 1.090). Episode not yet over. (step 328)
7. Keep backing the hand away from the mug until the episode ends.
   before: Hand about 11 cm from the released mug. First 13 cm straight back, then 8 cm back and 5 cm up while closing the gripper.
   code:
       print(robot.goto(by=(-0.13,0,0.0)))
       print(robot.goto(by=(-0.08,0,0.05),grip='close'))
   after: No success after the first move (hand at x 0.323, step 349); success during the second. (step 354)
   why: With the mug standing still on the tray, the episode ended only as the hand moved farther away; the planned push toward the spout was not needed.
